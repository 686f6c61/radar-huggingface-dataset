# aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Malibu-GGUF es una build cuantizada en formato GGUF del modelo base Qwen/Qwen3.8-27B, publicada por el usuario aug11. Se trata de una variante "abliterated" (sin censura) obtenida mediante ablacion ortogonal con restriccion KL usando la herramienta heretic, seguida de cuantizacion GGUF con imatrix. El autor reporta 0,0 % de rechazos en un conjunto de 20 prompts daninos y 10 benignos, y verificacion de tool calling en streaming compatible con la API de OpenAI.

El modelo conserva la arquitectura y los pesos del Qwen3.8-27B original (aproximadamente 26,9 mil millones de parametros segun los metadatos del Hub) y se distribuye en dos cuantizaciones: IQ4_XS (15,32 GB) y Q4_K_M (16,74 GB). La relevancia actual radica en que ofrece una alternativa local, ejecutable con llama.cpp, con soporte de tool calling y sin filtros de rechazo, orientada a despliegues en produccion sobre GPU de 16-24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en IQ4_XS; 32768 tokens en Q4_K_M (segun la model card) |
| Tipos de cuantizacion | IQ4_XS y Q4_K_M (GGUF con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.8-27B, por lo que no se dispone de datos sobre numero de capas, atencion, tipo de normalizacion ni composicion del dataset de entrenamiento original. Lo que si se documenta es el proceso de modificacion: se aplica una ablacion ortogonal con restriccion KL (herramienta heretic) para eliminar los comportamientos de rechazo, con 45 ensayos de Optuna para ajustar los hiperparametros. Posteriormente se realiza una cuantizacion GGUF con imatrix, que preserva mejor la calidad en cuantizaciones de 4 bits.

La verificacion se llevo a cabo sobre una NVIDIA A100-SXM4-40GB con llama.cpp build 13171 (version 1.1.1-dev, commit 88405c1af) el 11 de diciembre de 2026. Los gates de produccion incluyen: rechazo (0,0 % requerido sobre 20 prompts daninos y 10 benignos a temperatura 0,0), tool calling (llamada simple, deltas SSE en streaming con uso, round-trip de resultado y `response_format: {type: 'json_object'}`) y loop/degeneracion (generacion de codigo greedy y prosa larga muestreada con comprobaciones de 8-gramas unicos y repeticion consecutiva).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no especificados en la ficha).
- Tool calling y function calling, incluyendo streaming SSE con deltas y round-trip de resultados.
- Soporte de `response_format` con `json_object` para salidas estructuradas.
- Modo conversacional con plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento multi-paso y agentes (implicito en el soporte de tool calling verificado).
- Comportamiento sin rechazos (0,0 % en el conjunto de evaluacion del autor).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32 768 tokens de contexto en la cuantizacion Q4_K_M, suficiente para historiales largos e integracion de base de conocimiento.
- Generacion de codigo en produccion: el tool calling verificado y el soporte de salida JSON permiten integrarlo en pipelines de CI/CD para generar parches, revisar diffs o invocar herramientas del entorno.
- Agentes autonomos con herramientas: los gates de tool calling en streaming y round-trip habilitan bucles de agente con llamadas encadenadas y manejo de resultados.
- Procesamiento de documentos largos: con 32 768 tokens de contexto en Q4_K_M se pueden resumir o extraer datos de contratos, informes o articulos extensos en una sola pasada.
- Despliegue local en estacion de trabajo: la cuantizacion IQ4_XS (15,32 GB) cabe en GPU de 16 GB con 8192 tokens de contexto, util para prototipado y pruebas sin infraestructura cloud.
- Generacion de contenido sin filtros editoriales: para casos donde se requiere evitar rechazos sistematicos en tareas creativas o de investigacion sobre temas sensibles, con la advertencia de los riesgos asociados.
- Servidor compatible con OpenAI: se puede exponer via `llama-server` como endpoint compatible con la API de OpenAI para sustituir llamadas a servicios externos en aplicaciones existentes.

## Benchmarks y rendimiento

La model card proporciona metricas de rendimiento de inferencia y de los gates de seguridad, pero no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.).

| Metrica | IQ4_XS | Q4_K_M |
|---|---|---|
| VRAM objetivo | 16 GB | 24 GB |
| Tamano del fichero | 15,32 GB | 16,74 GB |
| VRAM pico | 15 282 MB | 18 160 MB |
| Contexto maximo | 8192 | 32768 |
| Decode 1K (tok/s) | 58,53 | 47,96 |
| Prefill 1K (tok/s) | 861,01 | 847,84 |
| TTFT (ms) | 832,2 | 844,2 |
| Tasa de rechazo | 0,0 % | 0,0 % |
| Tool calling | PASS | PASS |
| Loop/degeneracion | PASS | PASS |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15 282 MB pico para IQ4_XS (objetivo 16 GB) y 18 160 MB pico para Q4_K_M (objetivo 24 GB).
- GPU recomendadas: el autor verifico sobre NVIDIA A100-SXM4-40GB; por consumo de VRAM, IQ4_XS cabe en RTX 4080/4090 (16-24 GB) y Q4_K_M en RTX 4090 o GPUs de 24 GB.
- Cabe en GPU de consumo: si, IQ4_XS en tarjetas de 16 GB y Q4_K_M en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`, `-fa on`, `--jinja`), y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., no verificado explicitamente por el autor).
- Latencia y throughput: TTFT de ~832-844 ms y decode de 48-59 tok/s a 1K de contexto sobre A100-SXM4-40GB; el rendimiento en GPU de consumo sera inferior.
- Checksums SHA-256 publicados para ambos ficheros (ver model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Malibu-GGUF | ~26,9 B | 8192 / 32768 | apache-2.0 | GGUF | Variante abliterated, 0,0 % rechazo reportado |
| Qwen/Qwen3.8-27B (base) | ~26,9 B | no disponible | apache-2.0 | safetensors (original) | Modelo original con filtros de seguridad |
| Otras abliterations comunitarias de Qwen3.8-27B | ~26,9 B | no disponible | apache-2.0 | variable | El autor reporta 10,0 % de rechazo en `mlabonne/harmful_behaviors` |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de seguridad elimina los rechazos, lo que implica riesgo de generar contenido danino, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones expuestas a usuarios sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay benchmarks academicos publicados.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo original en safetensors, aunque se mitiga con imatrix.
- La licencia apache-2.0 permite uso comercial, pero el uso responsable recae en el desplegador; el autor no ofrece garantias sobre el cumplimiento normativo en aplicaciones sensibles.
- La verificacion se realizo con una muestra pequena (20 prompts daninos y 10 benignos), por lo que el 0,0 % de rechazo no es una garantia estadistica robusta.
- El contexto maximo de 8192 en IQ4_XS limita casos de uso que requieran ventanas largas.
- No se documenta soporte de vision ni audio; no asumir capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Malibu: https://malibu.tech
