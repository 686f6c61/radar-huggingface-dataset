# Blaze-Workshop/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por Blaze-Workshop. Se trata de un modelo multimodal de tipo mixture-of-experts (MoE) con 35B parámetros totales, de los cuales aproximadamente 3B están activos por token, complementado con 20B en embeddings n-gram PLE y 2B en una cabeza de predicción multi-token (MTP). El pipeline declarado es image-text-to-text, por lo que cubre texto y visión.

La relevancia de esta publicación reside en que hace desplegable un modelo de 35B en hardware de consumo: las cuantizaciones IQ4_XS (29,25 GiB) y Q3_K_M (27,47 GiB) permiten ejecución en GPUs con 22,5 GB de VRAM (por ejemplo, una L4 de Colab) e incluso en portátiles con 4 GB de VRAM mediante el runtime KineT-rex del autor, con velocidades medidas de 22-25 tokens/s en decodificación.

La cuantización se realizó con llama.cpp usando una importance matrix (imatrix) propia y fijación quirúrgica de precisión por tensor (embeddings y salida en Q8_0, PLE en IQ4_NL, HC/SSM en BF16) para preservar el razonamiento, la codificación y la estabilidad de la atención híbrida. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (HC/SSM), multimodal (texto + visión) y cabeza MTP; plantilla Jinja oficial de Qwen4 |
| Parametros totales | 55.518.065.792 (55,5B según safetensors); el autor declara 35B totales + 20B n-gram PLE + 2B MTP |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 16.384 tokens en los ejemplos de uso; no se especifica el máximo nativo |
| Tipos de cuantizacion | IQ4_XS (recomendada), Q3_K_M; proyector de visión F16 y Q8_0; cabeza MTP Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para visión y MTP separado |
| Tamano del repo | 173,2 GB |
| Descargas / likes | 10.437 / 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida, que combina mecanismos de atención con componentes de estado (SSM/HC) según los nombres de tensor fijados en BF16 durante la cuantización (`hc_`, `ssm_beta_alpha`). Incorpora además un proyector de visión para entrada image-text-to-text, una capa de embeddings n-gram PLE de 20B parámetros y una cabeza de predicción multi-token (MTP) de 2B que actúa como borrador para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta publicación concreta es el proceso de cuantización: uso de `--imatrix qwen4-imatrix.dat` con precisión fijada por tensor (embeddings de tokens y capa de salida en Q8_0, embeddings PLE en IQ4_NL, capas HC y SSM en BF16) para minimizar la degradación en razonamiento y código.

## Capacidades

- Generación de texto conversacional con plantilla de chat Jinja oficial de Qwen4.
- Razonamiento y matemáticas: resultados medidos de 95,20% en GSM8K (238/250) y 76,77% en GPQA-Diamond con IQ4_XS.
- Generación de código: 95,12% pass@1 en HumanEval (156/164) en modo zero-shot con verificación por tests unitarios.
- Visión: lectura de gráficos, OCR y razonamiento sobre imágenes mediante el proyector mmproj (prueba de humo con 4/4 valores exactos en un gráfico).
- Predicción multi-token (MTP): cabeza de borrador incluida para decodificación especulativa.
- Modo de razonamiento extendido: los benchmarks de GPQA se ejecutaron con nivel de esfuerzo `xhigh` y hasta 16.384 tokens de salida.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con servidores compatibles con OpenAI.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no confirmado explícitamente en la model card, aunque los benchmarks upstream incluyen tareas de agentes (APEX Agents, Terminal Bench, AutomationBench).

## Casos de uso

- Despliegue local en portátiles con GPU de 4 GB: mediante KineT-rex el modelo se ejecuta a 22-25 tokens/s con 3,1-3,3 GiB de VRAM, lo que permite asistentes conversacionales offline en equipos modestos (Ryzen 5 5600H + GTX 1650).
- Asistencia de código en estación de trabajo: con 95,12% en HumanEval, es adecuado para autocompletado, generación de tests y revisión de parches integrados en el IDE o en pipelines de CI/CD.
- Análisis de documentos con gráficos: el proyector de visión Q8_0 (585 MiB) permite extraer valores de tablas y gráficos en 742 ms de codificación, útil para informes financieros o dashboards.
- Razonamiento matemático y científico: los resultados en GSM8K y GPQA-Diamond lo hacen apto para tutores automáticos o verificación de cálculos en entornos educativos.
- Servidor local compatible con OpenAI: `kinetrex serve` expone una API local que facilita integrarlo como backend en aplicaciones existentes sin reescribir clientes.
- Prototipado de agentes con contexto largo: con 16k tokens de contexto y decodificación especulativa vía MTP, sirve para cadenas multi-paso en local antes de escalar a la versión BF16 en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye la imatrix y dos cuantizaciones con métricas medidas, lo que permite reproducir y comparar la degradación IQ4_XS frente a Q3_K_M.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre IQ4_XS y Q3_K_M en llama.cpp (CUDA SM 8.9, Colab L4 con 22,5 GB de VRAM):

| Benchmark | IQ4_XS (29,25 GiB) | Q3_K_M (27,47 GiB) | Notas |
|---|---|---|---|
| WikiText-2 PPL | 8,2430 ± 0,40481 | 8,5085 ± 0,41729 | Comparable a GSQ-RCO-IQ3_XXS (8,2865) |
| HumanEval pass@1 (n=164) | 95,12% (156/164) | — | Zero-shot, verificado con tests |
| GSM8K (n=250) | 95,20% (238/250) | — | max_tokens=2048 |
| GPQA-Diamond (n=198) | 76,77% (152/198) | — | xhigh, max_tokens=16384 |
| Visión (mmproj Q8_0) | 4/4 valores exactos | — | Codificación en 742 ms |
| Velocidad L4 | 57,94 t/s decode / 294,58 t/s prompt | — | llama-completion |

Referencia upstream en BF16 (~114 GB) reportada por Qwen:

| Benchmark | BF16 upstream |
|---|---|
| DeepSWE v1.1 | 61,8 |
| NL2Repo | 51,7 |
| Terminal Bench 4.1 | 21,2 |
| FrontierCode-AA 2.0 | 16,1 |
| APEX Agents v1.1 | 59,0 |
| AutomationBench-AA | 57,9 |
| AA-Briefcase v1.1 (Elo) | 1486 |
| Work360 | 42,9 |
| HealthBench Professional | 47,4 |
| GPQA | 86,9 |
| Chartography | 27,8 |
| VideoIndex | 52,9 |

Rendimiento en portátil con 4 GB de VRAM (KineT-rex, 2026-12-07):

| Modo | Decode | Prompt eval | VRAM |
|---|---|---|---|
| ctx 4096, kv f16 | 22,61 t/s | 12,09 t/s | 3.111 MiB |
| ctx 16384, kv q8 | 22,54 t/s | 11,16 t/s | 3.254 MiB |
| ConPTY interactivo | 24,7 / 24,6 t/s | — | — |
| Serve en caliente | 24,14-24,71 t/s | — | — |

## Requisitos de hardware

- VRAM para IQ4_XS: aproximadamente 29,25 GiB de pesos; con contexto de 16k y caché KV en q8 se mantiene por debajo de 22,5 GB en L4.
- VRAM para Q3_K_M: aproximadamente 27,47 GiB, unos 1,78 GiB menos que IQ4_XS.
- Proyector de visión: 857,62 MiB (F16) o 585,74 MiB (Q8_0); cabeza MTP: 1,87 GiB.
- GPU recomendadas: L4 (22,5 GB) verificada por el autor; A100/H100 para contexto largo y mayor throughput; RTX 4090 (24 GB) al límite con IQ4_XS.
- GPU de consumo: sí, en el límite de 24 GB; en 4 GB de VRAM funciona mediante KineT-rex con offload a RAM y SSD (3,1-3,3 GiB en GPU).
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), KineT-rex (Windows, servidor compatible con OpenAI), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 57,94 t/s decode y 294,58 t/s prompt en L4; 22-25 t/s decode en GTX 1650 con KineT-rex.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (IQ4_XS) | 55,5B (safetensors) | ~3B | 16k en ejemplos | Apache 2.0 | GGUF | Cuantización con imatrix, multimodal y MTP |
| Qwen/Qwen4-35B-A3B (BF16) | 55,5B | ~3B | no disponible | Apache 2.0 | safetensors | Referencia upstream, ~114 GB, GPQA 86,9 |
| GSQ-RCO-IQ3_XXS | no disponible | no disponible | no disponible | no disponible | GGUF | 37,30 GB, PPL 8,2865 en WikiText-2 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación: GPQA-Diamond cae de 86,9 (BF16 upstream) a 76,77 con IQ4_XS, en parte por diferencias de tokenizador y límite de tokens de razonamiento.
- Q3_K_M no tiene mediciones de HumanEval, GSM8K ni GPQA; solo se reporta perplejidad, por lo que su calidad en tareas complejas es incierta.
- Los benchmarks del autor se midieron con muestras reducidas (n=164, n=250, n=198) y no equivalen a las evaluaciones oficiales completas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas específicas.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento homogéneo fuera del inglés y el chino.
- El contexto máximo nativo no está documentado; los 16k tokens son un valor de ejemplo, no un límite confirmado.
- El despliegue en 4 GB de VRAM depende del runtime propietario del autor (KineT-rex) y de offload a RAM/SSD, con latencias mayores en prompt eval (11-12 t/s).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El repositorio ocupa 173,2 GB; la descarga selectiva de un solo archivo GGUF es necesaria en la práctica.
- No se confirma soporte explícito de tool calling en la model card; validar antes de usarlo en pipelines de agentes en producción.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Blaze-Workshop/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web e interactivos de KineT-rex: https://kinet-rex.pages.dev/
- Instaladores Windows de KineT-rex: https://huggingface.co/Blaze-Workshop/KineT-rex
- Documentación, benchmarks e issues: https://github.com/Blaze-Workshop/KineT-rex-Docs
