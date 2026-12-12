# crlgilibn/Qwen4-35B-A3B-SD4_256-GGUF

## Resumen

Qwen4-35B-A3B-SD4_256-GGUF es una cuantización personalizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario crlgilibn. Se trata de un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parámetros totales, del que se activan aproximadamente 3.000 millones por token (la nomenclatura A3B indica 3B activos). El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada.

La aportación principal de esta ficha no es el modelo base, sino el formato de cuantización: el autor introduce un tipo GGML propio, `GGML_TYPE_SD4_256` (type id 44), basado en un retículo D4 desplazado en 4 dimensiones combinado con una transformada de Walsh-Hadamard (FWHT-128) y optimización PGD con matriz de importancia (imatrix). El objetivo declarado es ejecutar un modelo MoE de 35B parámetros íntegramente en 12 GB de VRAM, como una RTX 4070, con contexto de hasta 32K tokens y una tabla de n-gramas respaldada en SSD.

Es relevante ahora porque demuestra una vía agresiva de compresión (2,36–2,59 bits por peso) aplicada a un MoE multimodal, con métricas de perplejidad publicadas (WikiText-2 PPL entre 8,38 y 9,15) y scripts de despliegue listos para usar. La licencia del modelo base y de esta cuantización es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text; incluye módulos SSM (`ssm_out`) y `shexp` según los nombres de tensores del patch |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | hasta 106.496 tokens en el build RCO; 65.536 en `mix`; 32.768 en `abliterated` |
| Tipos de cuantizacion | `SD4_256` (retículo D4 desplazado 4D, 2,36–2,59 bpw), `IQ3_S`, `Q4_K`, `Q5_K`, `Q8_0` según build; caché KV `q4_0`/`q8_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipo GGML personalizado `SD4_256`, type id 44) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Los nombres de tensores que menciona la model card (`ffn_down_exps`, `ffn_down_shexp`, `hc_*`, `ssm_out`, `indexer.*`) sugieren una arquitectura híbrida que combina capas de atención con componentes de estado (SSM) y mecanismos de indexación, además de los expertos en las capas feed-forward. El pipeline image-text-to-text confirma entrada multimodal de imagen y texto.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí está documentado es el proceso de cuantización de esta ficha: el autor aplica una transformada FWHT-128 sobre los pesos, los proyecta sobre un retículo D4 desplazado (`SD4_256`), y refina con descenso de gradiente proyectado (PGD) de 2 pasos usando una matriz de importancia de Unsloth de 632 entradas. El build RCO emplea una asignación de sensibilidad de ISTA-DASLab que mantiene 18 tensores `ffn_down_exps` en `IQ3_S` y los tensores de atención, `shexp`, `hc_*` e `indexer.*` en `Q8_0`, dejando el resto en `SD4_256`. El build `abliterated` aplica además `--prune-layers 40` con `nextn=0` y cuantización `Q4_K` dirigida en los bloques 0–3 y 36–39.

## Capacidades

- Generación de texto conversacional multi-turno, con modo conversacional declarado en los tags.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, aunque no se documentan benchmarks específicos en esta ficha.
- Generación de código: no se documenta explícitamente, pero es esperable en la familia Qwen4; no disponible como dato verificado.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Multilingüismo: no disponible.
- Tabla de n-gramas externa (`--ple`) de 21,76 GB en SSD que actúa como memoria de recuperación léxica sin consumir VRAM.
- Modo `abliterated` disponible en uno de los builds, orientado a eliminar rechazos del modelo.

## Casos de uso

- Inferencia local en GPU de consumo: el build `mix` (9,9 GiB) cabe en una RTX 4070 de 12 GB con contexto de 65.536 tokens, lo que permite desplegar un MoE de 35B en un equipo de escritorio sin GPU de datacenter.
- Asistente conversacional de contexto largo: con `-c 106496` en el build RCO se pueden mantener conversaciones o procesar documentos de más de 100.000 tokens, adecuado para análisis de contratos, informes o bases de código extensas.
- Procesamiento de documentos con imagen: al ser image-text-to-text, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Servidor de inferencia ligero con `llama-server`: los scripts `q4`, `q4a` y `q4b` permiten levantar un endpoint compatible con la API de Llama Chat Web UI de forma inmediata.
- RAG local con FTS5: el autor incluye `scripts/lrb_rag.py`, que integra búsqueda full-text SQLite sobre documentos locales, útil para asistentes de documentación interna sin dependencia de servicios en la nube.
- Automatización con sandbox: la herramienta MCP `bwrap` permite ejecutar acciones del modelo en un entorno aislado, apropiado para agentes que ejecutan comandos o scripts con riesgo de seguridad.
- Investigación en cuantización extrema: el repositorio sirve como banco de pruebas para evaluar el impacto de `SD4_256` y FWHT-128 en la perplejidad de un MoE, con puntos de comparación en PPL entre builds.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad en WikiText-2 y velocidades de generación medidas por el autor:

| Build | bpw | Tamano | Contexto | Throughput | WikiText-2 PPL |
|---|---|---|---|---|---|
| RCO (recomendado) | 2,53 | 10,55 GiB | 106.496 | 60–71 t/s | 8,38 |
| abliterated | 2,59 | 10,8 GiB | 32.768 | 62–78 t/s | 8,38 |
| mix | 2,36 | 9,9 GiB | 65.536 | 60–96 t/s | 9,15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de throughput corresponden a una RTX 4070 según el contexto declarado por el autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: 12 GB suficientes para los builds `mix` (9,9 GiB) y RCO (10,55 GiB) con caché KV cuantizada; el build `abliterated` requiere 10,8 GiB.
- GPU recomendadas: RTX 4070 (12 GB) es el objetivo declarado; cualquier GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100) puede ejecutarlo con mayor margen.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM.
- Almacenamiento: se necesita además el archivo de tabla n-gramas `Qwen4-35B-A3B-engram-Q8_0.gguf_file` de 21,76 GB en SSD, que no ocupa VRAM pero exige espacio en disco y ancho de banda de lectura.
- Despliegue: exclusivamente `llama.cpp` compilado con `llama-cpp-sd4-256.patch`; no es compatible con vLLM, TGI u Ollama sin ese patch. El servidor se lanza con `llama-server` y los scripts incluidos.
- Latencia y throughput: 60–96 t/s según build, medidos en RTX 4070 con los parámetros de muestreo indicados.
- Nota: el tipo `GGML_TYPE_SD4_256` no existe en versiones estándar de llama.cpp; sin el patch, el archivo no carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SD4_256 (esta ficha) | 35,9B (3B activos) | hasta 106.496 | SD4_256 + mixta, 2,36–2,59 bpw | Apache 2.0 | GGUF con patch propio |
| Qwen4-35B-A3B (base) | 35,9B (3B activos) | no disponible | safetensors, múltiples | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B (3B activos) | no disponible | Q8_0, Q4_K y otras estándar | Apache 2.0 | GGUF estándar, sin patch |

La ventaja de esta cuantización frente a las estándar de Unsloth es el tamaño reducido (9,9–10,8 GiB frente a los formatos Q4_K habituales, que ocuparían más) y la posibilidad de ejecutarlo en 12 GB de VRAM. La desventaja es la dependencia de un patch no oficial de llama.cpp y la ausencia de verificación independiente de la calidad.

## Limitaciones y advertencias

- Requiere compilar llama.cpp con un patch específico del autor; no funciona con binarios estándar ni con otras herramientas de inferencia.
- La cuantización a 2,36–2,59 bpw introduce degradación medible: la PPL sube de 8,38 (RCO/abliterated) a 9,15 (mix), lo que puede afectar a tareas de razonamiento y código.
- No hay benchmarks estándar publicados; la calidad en MMLU, HumanEval o GSM8K es desconocida.
- El build `abliterated` elimina los rechazos del modelo, lo que puede producir contenido inapropiado o inseguro; no se recomienda en producción sin filtros externos.
- La tabla n-gramas de 21,76 GB debe residir en SSD; en HDD el rendimiento se degradará de forma notable.
- Los sesgos del modelo base no están documentados en esta ficha; se heredan los de Qwen4-35B-A3B.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva.
- Idiomas soportados no disponibles; no se confirma cobertura multilingüe más allá de lo que herede el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el patch de llama.cpp y los scripts del autor no tienen licencia declarada explícitamente en la información disponible.
- Las cifras de rendimiento y perplejidad provienen únicamente del autor y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/crlgilibn/Qwen4-35B-A3B-SD4_256-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor con el patch y scripts: https://github.com/crlgilibn/qwn
- Patch de llama.cpp: https://github.com/crlgilibn/qwn/blob/main/patches/llama-cpp-sd4-256.patch
- Script RAG: https://github.com/crlgilibn/qwn/blob/main/scripts/lrb_rag.py
- Script sandbox MCP: https://github.com/crlgilibn/qwn/blob/main/scripts/q4bm
- GGUF de Unsloth con la tabla n-gramas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
