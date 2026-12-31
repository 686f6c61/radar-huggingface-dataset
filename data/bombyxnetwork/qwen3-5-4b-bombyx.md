# BombyxNetwork/Qwen3.5-4B-bombyx

## Resumen

Qwen3.5-4B-bombyx es una cuantizacion int7 de Qwen/Qwen3.5-4B (revision upstream `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) publicada por BombyxNetwork dentro de su esquema Proof-of-Useful-Work (PoUW) v2. El modelo parte de los pesos BF16 originales y aplica una migracion offline SmoothQuant (`alpha = 0.00`, `alpha_down = 0.50`, 32 pares `mlp.down_proj`/`mlp.up_proj`) cuyas escalas se pliegan directamente en los tensores BF16 estandar, de modo que la transformacion es matematicamente invariante en BF16 y no anade coste en tiempo de ejecucion.

El objetivo es ejecutar GEMM int7 bit-exacto (`w8a8-int7-pouw-all`, 200 capas lineales int7) en GPUs CUDA y Metal, manteniendo la precision lo mas cerca posible del modelo BF16 de referencia. Segun la model card, la variante v2 recupera el 81,1 % de la perdida de la cuantizacion int7 ingenua sobre el benchmark interno Bombyx M1 de 800 tareas (+2,44 pp de Macro, a -0,57 pp del BF16). El repositorio ocupa 8,4 GB y los pesos suman 4.205.751.296 parametros.

Su relevancia es acotada pero especifica: sirve a proveedores de la red Bombyx que necesitan servir Qwen3.5-4B con pruebas de computo verificables y a desarrolladores que quieran evaluar cuantizacion int7 con SmoothQuant en un modelo de 4B bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (heredada de Qwen/Qwen3.5-4B); detalles internos de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens de entrada; 512 tokens maximos de salida (limites del gateway Bombyx) |
| Tipos de cuantizacion | int7 con SmoothQuant (w8a8-int7-pouw-all, 200 capas lineales int7); pesos almacenados en safetensors BF16 con escalas SmoothQuant aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 8021,9 MiB; `smoothquant-4b.scales.safetensors`, 1,8 MiB) + `manifest.json` / `manifest.v2.json` / `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero: deriva de Qwen/Qwen3.5-4B y conserva su arquitectura `qwen3_5_text` (transformer). El proceso de conversion es el siguiente: se calculan escalas SmoothQuant offline con `alpha = 0.00` y `alpha_down = 0.50` sobre 32 pares de proyecciones `mlp.down_proj` / `mlp.up_proj`, y esas escalas se incorporan a los pesos BF16 estandar. Al ser una transformacion invariante en BF16, el modelo recargado reproduce el comportamiento del original (KL de recarga de 0,000835 segun el autor) sin sobrecoste en inferencia.

La inferencia se ejecuta con el kernel `pouw-int7-all-profile4` (`w8a8-int7-pouw-all`), que realiza GEMM int7 bit-exacto con prueba de trabajo util (NoisyGEMM proof-of-useful-work) sobre CUDA y Metal. No se detallan los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ya que esa informacion no aparece en la documentacion proporcionada.

## Capacidades

- Generacion de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo: el benchmark interno reporta `code_loc` de 0,6611 en la variante v2, por encima del BF16 de referencia (0,6278).
- Salida JSON valida: `json_valid` de 0,8525 en la variante v2.
- Ejecucion con prueba de computo verificable: el kernel int7 PoUW permite generar pruebas criptograficas de la inferencia (no es una capacidad del modelo base, sino del runtime Bombyx).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling, agentes, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en la red Bombyx: un proveedor descarga los pesos con `hf download BombyxNetwork/Qwen3.5-4B-bombyx` y los sirve con `bombyx-worker serve --model ./qwen3.5-4b-v2 --pool <pool:18460> --key prover.key`, exponiendo una API compatible con OpenAI y generando pruebas locales por defecto. Es el caso de uso principal para el que se publica el modelo.
- Generacion de codigo en pipelines internos: con `code_loc` de 0,6611 en el benchmark M1, el modelo es adecuado para autocompletado y generacion de funciones cortas en un contexto de 8.192 tokens, siempre que el consumo de 512 tokens de salida maxima sea suficiente.
- Extraccion de datos estructurados: la tasa de `json_valid` de 0,8525 lo hace utilizable para tareas de salida JSON controlada (extraccion de campos, clasificacion con esquema), con validacion posterior en el pipeline.
- Despliegue en hardware de consumo: al ser un modelo de 4,21B en int7 con runtime CUDA/Metal, encaja en GPUs de consumo y en Apple Silicon, lo que permite servir un modelo conversacional local sin infraestructura de datacenter.
- Evaluacion de cuantizacion: investigadores que comparen tecnicas de cuantizacion pueden usar la pareja BF16 / int7-SmoothQuant como referencia reproducible, con hashes SHA-256 publicados para verificar integridad.
- Chat conversacional de proposito general con ventana de 8K: asistencia en tareas de texto de longitud media (resumenes, redaccion, preguntas y respuestas) donde el limite de 512 tokens de salida no sea restrictivo.

## Benchmarks y rendimiento

Datos del benchmark interno Bombyx M1 (800 tareas), publicados en la model card:

| Variante | Macro (800 tareas) | `code_loc` | `json_valid` | KL de calibracion (2.048 tok) | Top-1 vs BF16 |
|---|---:|---:|---:|---:|---:|
| Upstream BF16 | 0,3847 | 0,6278 | 0,8375 | 0,0000 | 100,00 % |
| int7 ingenuo (v1) | 0,3546 | 0,5333 | 0,8350 | 0,1364 | 52,44 % |
| SmoothQuant int7 (v2) | 0,3790 (+2,44 pp) | 0,6611 | 0,8525 | 0,0921 (-32,5 %) | 58,55 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica una KL de recarga de 0,000835 para la transformacion BF16, presentada como verificacion de invariancia.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,4 GB y `model.safetensors` pesa 8021,9 MiB; con pesos en BF16 y ejecucion int7, el requisito practico ronda los 8-10 GB de VRAM, aunque el autor no publica una cifra oficial.
- GPUs recomendadas: no se especifican modelos concretos; los tags indican soporte CUDA y Metal.
- GPU de consumo: por tamano (4,21B) es plausible en GPUs de consumo con 8-12 GB, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: runtime `bombyx` (`bombyx-worker serve`, API compatible con OpenAI). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato de pesos y los kernels int7 PoUW son especificos de Bombyx.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-bombyx (v2) | 4,21B | 8.192 entrada / 512 salida | Macro 0,3790 en Bombyx M1 (800 tareas) | Apache-2.0 | Hugging Face, runtime Bombyx |
| Qwen/Qwen3.5-4B (BF16) | 4,21B | no disponible en la informacion proporcionada | Macro 0,3847 en Bombyx M1 | Apache-2.0 | Hugging Face |
| Qwen3.5-4B-bombyx (v1, int7 ingenuo) | 4,21B | 8.192 entrada / 512 salida | Macro 0,3546 en Bombyx M1 | Apache-2.0 | Hugging Face (manifest v1 conservado) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion int7 introduce perdida de precision: la variante v2 queda a -0,57 pp de Macro respecto al BF16 y solo conserva el 58,55 % de coincidencia Top-1 con el BF16, por lo que no es equivalente al modelo original en tareas sensibles.
- Los limites del gateway son de 8.192 tokens de entrada y 512 tokens de salida, con 64 lineas por lote; esto restringe tareas de generacion larga.
- El modelo esta ligado al runtime Bombyx y a sus kernels PoUW; no se documenta compatibilidad con vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- No se detallan sesgos conocidos, idiomas soportados ni datos de entrenamiento del modelo base; la evaluacion de riesgos de alucinacion o sesgo debe hacerse sobre Qwen/Qwen3.5-4B.
- La licencia Apache-2.0 permite uso comercial, pero el esquema PoUW y el gateway Bombyx tienen condiciones propias (precios de 0,025 BOMX / 1k tokens de entrada y 0,10 BOMX / 1k de salida) que deben revisarse antes de produccion.
- El modelo se publica con fecha de creacion 2026-12-28 y solo 183 descargas y 1 like en el momento de la consulta; el ecosistema de terceros y la validacion independiente son escasos.
- Los benchmarks son internos (Bombyx M1) y no han sido replicados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BombyxNetwork/Qwen3.5-4B-bombyx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de proveedores Bombyx: https://docs.bombyx.network
