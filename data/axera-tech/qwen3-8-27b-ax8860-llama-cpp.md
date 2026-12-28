# AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp es una cuantización en formato MXFP4 GGUF de Qwen/Qwen3.8-27B preparada por Axera Technology para ejecutarse sobre la NPU AX8860 mediante `llama.cpp` y el backend `ggml-axera`. El modelo base es un modelo multimodal de 27.000 millones de parámetros que acepta texto e imagen, y esta variante añade una implementación optimizada específica para el chip AX8860 con decodificación especulativa por difusión de bloques (DFlash2) activada por defecto.

La relevancia de esta ficha radica en que demuestra cómo un modelo de 27B en cuantización MXFP4 puede servirse en hardware de borde (NPU con 48 GiB de CMM y LPDDR5X-7500) con ventanas de contexto de hasta 262.144 tokens, concurrencia de hasta 8 vías y un servidor compatible con la API de OpenAI. La decodificación especulativa DFlash2 multiplica el rendimiento de decodificación entre 1,15x y 6,55x según el tipo de contenido, con picos de 254,93 tokens/s agregados en 8 vías.

Se distribuye como pesos GGUF de 22,9 GB, con 13.695 descargas acumuladas y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen) sobre el modelo base Qwen/Qwen3.8-27B, ejecutado en llama.cpp/ggml-axera |
| Parametros totales | 1.924.404.480 (metadatos de pesos del Hub; el modelo base se denomina Qwen3.8-27B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | hasta 262.144 tokens (`-c 262144 -kvu`) |
| Tipos de cuantizacion | MXFP4 (formato GGUF de precisión mixta de 4 bits) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada de Qwen/Qwen3.8-27B, un transformer multimodal que procesa texto e imagen. Axera no reentrena el modelo: su aportación se centra en la cuantización a MXFP4 y en el port del runtime a la NPU AX8860 (4 núcleos, 48 GiB de CMM, LPDDR5X a 7500 MT/s, SDK V0.11.0). El pipeline de visión (`vit3072`) se ejecuta también sobre la NPU, lo que permite entrada de imagen junto con texto.

La innovación principal es DFlash2, una decodificación especulativa por difusión de bloques activada por defecto. Se parametriza con `block_size=8` y `--spec-draft-n-max 7`, y cuenta con kernels dedicados por nivel de concurrencia (`verify_1x8_dyn`, `verify_2x8_dyn`, `verify_4x8_dyn`, `verify_8x8_dyn`, `draft_b8_opt`, `draft_4x8_opt`, `draft_8x8_opt`) más kernels de `lm_head.argmax` adaptados al número de verificaciones (`verify16`, `verify32`, `verify64`). El sistema usa KV cache paginada unificada (`-kvu`) y caché de prefijos LCP/RAM multiusuario. La model card indica también un modo de razonamiento opcional (`REASONING=auto`, desactivado por defecto con etiquetas think), pero no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF, DPO u otros ajustes.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional (`REASONING=auto`).
- Generación de código, con alto rendimiento en decodificación especulativa (Fibonacci a 75,34 tokens/s en una vía).
- Resolución de problemas matemáticos (55,33 tokens/s con DFlash2 en la escena de matemáticas).
- Comprensión de imágenes junto con texto (pipeline `image-text-to-text`), con entrada de hasta 4 imágenes concurrentes sin errores reportados.
- Generación estructurada: tablas Markdown, traducción chino-inglés, redacción en chino e inglés.
- Servidor compatible con la API de OpenAI (`run.sh -s 8080`), lo que facilita integración con clientes y agentes existentes.
- Concurrencia multiusuario de 2 a 8 vías con KV paginada y caché de prefijos, orientada a escenarios de agentes y MCP.
- Caché de prompts persistente en disco o SSD (`CACHE_DIR`), utilizable en flujos con prefijos largos.
- Contexto largo de hasta 256k tokens, adecuado para documentos extensos y agentes con muchas herramientas.

## Casos de uso

- Servicio de inferencia local en borde: desplegar el modelo sobre la NPU AX8860 con `run.sh -s 8080` y atender peticiones OpenAI-compatibles desde aplicaciones internas, sin depender de GPUs discretas.
- Agentes con herramientas y contexto largo: con `CTX=131072` o `262144` y caché LCP/RAM, mantener conversaciones multi-turno y agentes MCP que retienen prefijos largos entre llamadas.
- Análisis de documentos con imágenes: procesar capturas, diagramas o páginas escaneadas (`vit3072`) junto con instrucciones textuales, útil en clasificación documental, extracción de tablas y revisión de contratos.
- Atención al cliente multiusuario: con `NP=4` u `NP=8` en textos heterogéneos, servir hasta 8 sesiones concurrentes; las pruebas miden 78,60 tokens/s agregados en mezcla heterogénea de 8 vías.
- Generación de código asistida en pipelines internos: escenarios de código alcanzan 55,49 tokens/s con DFlash2 en una vía y 254,93 tokens/s agregados en 8 vías (código Fibonacci), adecuados para revisor de código y autocompletado en repositorios.
- Traducción automática chino-inglés: la escena `2_translate` alcanza 57,86 tokens/s con DFlash2, 4,13x respecto al decodificado normal, suficiente para traducción de documentación técnica en lotes.
- Extracción estructurada y generación de tablas Markdown: la escena `3_table` rinde 47,22 tokens/s con DFlash2, útil para convertir informes a registros estructurados.
- Servicio de razonamiento matemático con bajas latencias: la escena de derivación de Maclaurin alcanza 91,72 tokens/s, un 6,55x sobre el decodificado normal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta rendimiento de decodificación y prefill medido en hardware AX8860, no evaluaciones tipo MMLU, HumanEval o GSM8K. Se incluyen como referencia los datos de velocidad reportados por Axera:

| Metrica | Valor medido (AX8860, 48 GiB CMM) |
|---|---|
| Decodificado normal (`DFLASH=0`, 1 vía) | 14,0–14,1 tokens/s |
| DFlash2, 1 vía, media de 6 escenas | 44,75 tokens/s (3,20x) |
| DFlash2, 1 vía, media de 8 escenas | 40,47 tokens/s (2,89x) |
| DFlash2, 1 vía, código Fibonacci | 75,34 tokens/s (6,55x en Maclaurin) |
| DFlash2, 8 vías, código agregado | 254,93 tokens/s (E2E 213,72) |
| Decodificado normal, 8 vías agregado | 84,44 tokens/s (paso 95,5 ms) |
| Prefill de 12k–16k tokens | 1.263 tokens/s (4k: 1.201 tokens/s) |
| Caché de prompt 186 MiB | guardado en 16–18 ms |
| Uso de CMM pico (`-np 8 -c 262144 -kvu`) | 27,9 GiB / 48 GiB |

## Requisitos de hardware

- Plataforma objetivo: NPU AX8860 con 4 núcleos, 48 GiB de CMM y LPDDR5X a 7500 MT/s, SDK V0.11.0 (se requiere SDK V0.5.1 o superior).
- VRAM/memoria: el pico medido con 8 vías y 256k de contexto es de 27,9 GiB sobre los 48 GiB disponibles; para una vía y contexto 32k por defecto debería caber holgadamente, aunque la model card no publica la huella exacta en configuraciones inferiores.
- No cabe en GPUs de consumo: el runtime es específico de la NPU Axera (`ggml-axera`), con kernels propios para `verify_Nx8_dyn`, `draft_*` y `lm_head.argmax`; no se documenta uso en CUDA, ROCm ni Metal.
- Compatibilidad: no se mencionan otras NPUs ni SoCs de la misma familia.
- Despliegue: llama.cpp con `run.sh` y CLI, modo chat, servidor OpenAI-compatible (`-s 8080`), con variables `CTX`, `NP`, `DFLASH`, `REASONING` y `CACHE_DIR`.
- Latencia y throughput: 14,0 tokens/s en decodificado normal y 35,81–75,34 tokens/s por vía con DFlash2 según escena; 10,47–13,92 tokens/s por vía en decodificado normal de 8 vías; 254,93 tokens/s agregados en 8 vías de código con DFlash2.
- Almacenamiento: el repositorio ocupa 22,9 GB; la caché de prompts puede persistirse en SSD con `CACHE_DIR`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp | 1.924.404.480 (MXFP4 GGUF) | hasta 262.144 | llama.cpp + ggml-axera en NPU AX8860 | Apache 2.0 | Hugging Face (13.695 descargas) |
| Qwen/Qwen3.8-27B (modelo base) | 27B (según nomenclatura) | no disponible | no disponible | no disponible en la información | Hugging Face (referenciado como base) |
| Otras cuantizaciones GGUF de Qwen3.8-27B | no disponible | no disponible | llama.cpp en CPU/GPU estándar | no disponible | no disponible |
| Alternativas de 27B multimodal con licencia permisiva | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con modelos de la misma familia o de tamaño similar no está disponible en la información proporcionada. La peculiaridad de esta variante es el runtime propietario para AX8860 y la decodificación especulativa DFlash2 como valor diferencial frente a cuantizaciones GGUF estándar.

## Limitaciones y advertencias

- Dependencia fuerte de hardware: está diseñada para la NPU AX8860 con `ggml-axera` y SDK V0.5.1 o superior; no se documenta ejecución en CPU, GPUs CUDA ni otras NPUs.
- Idiomas: la model card solo declara chino e inglés; no hay evidencia de calidad para otros idiomas, incluido el castellano.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad, safety ni benchmarks; conviene validar en producción antes de delegar contenido factual.
- Sesgos conocidos: no disponibles en la documentación; la cuantización MXFP4 introduce errores menores de cuantización que no se han medido frente al modelo en BF16.
- Razonamiento opcional: el modo `REASONING=auto` está desactivado por defecto; activarlo cambia el coste de tokens y la latencia.
- Ganancia de DFlash2 dependiente del contenido: las escenas de texto libre en chino rinden poco (1,15x–1,41x) frente a código o matemáticas (3,95x–6,55x), por lo que el beneficio debe evaluarse por caso de uso.
- Contexto de 256k con coste alto: 27,9 GiB de CMM en 8 vías; el despliegue debe dimensionar memoria y almacenamiento de caché.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de mantener avisos y atribución; no se indica restricción adicional en la información disponible.
- Archivos en Hugging Face sin permisos de ejecución: la model card indica invocarlos con `sh`.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-27B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
