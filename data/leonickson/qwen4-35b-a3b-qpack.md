# Leonickson/Qwen4-35B-A3B-qpack

## Resumen

Qwen4-35B-A3B-qpack es un repositorio de empaquetado, no un modelo entrenado desde cero: redistribuye el modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) en un contenedor de streaming propietario llamado Swiftlet `.qpack`, creado por el usuario Leonickson. El modelo base es un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, cuantizado a 4 bits en formato MLX por mlx-community y aquí reempaquetado sin recuantizar (pesos byte-identicos).

El objetivo del empaquetado es ejecutar el modelo en un Mac con Apple Silicon con un consumo de RAM muy reducido: el nucleo denso permanece residente mientras los 10.240 expertos enrutados se leen bajo demanda desde el almacenamiento (una lectura `pread` por experto), y la tabla de embeddings n-gram de 11,5 GB tambien queda en disco, ya que cada token solo accede a 16 filas. Segun el autor, el contenedor de 29 GB mantiene en RAM unos 1,6 GB de forma permanente y la inferencia puede correr en torno a 4 GB de RAM.

Es relevante ahora porque demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo con memoria unificada limitada, separando los parametros "calientes" (nucleo denso) de los "frios" (expertos enrutados) mediante un formato de acceso aleatorio de stride fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cuatro flujos residuales, bloque de embeddings n-gram, atencion dispersa para contextos largos y puerta DeltaNet sigmoidea |
| Parametros totales | 35B (etiqueta del modelo; el recuento no esta verificado en la informacion disponible) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX, sin recuantizar; pesos byte-identicos al original) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (nucleo denso y tabla n-gram) + `packed_experts/layer_XX.bin` (blobs de expertos con stride fijo) + `manifest.json` y `packed_experts/layout.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 10.240 expertos enrutados. La implementacion de Swiftlet incorpora cuatro flujos residuales, un bloque de embeddings n-gram (tabla de 11,5 GB de la que cada token lee 16 filas), atencion dispersa para contextos largos y una puerta DeltaNet con activacion sigmoidea. El puerto de Qwen4 en Swiftlet se valida contra la implementacion de referencia de Qwen4 en mlx-lm sobre un modelo pequeno de pesos aleatorios, tanto en CPU como en GPU.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La cuantizacion a 4 bits proviene de mlx-community (`mlx-community/Qwen4-35B-A3B-4bit-text`, variante solo texto) y el reempaquetado en `.qpack` no altera los pesos. La innovacion tecnica destacable es el contenedor de streaming: el nucleo denso se mantiene residente y los expertos se leen desde disco bajo demanda con una unica lectura por experto, con una cache de expertos configurable (`--cache-gb`).

## Capacidades

- Generacion de texto en modo solo texto (la variante cuantizada es `-text`, sin vision).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Soporte de servidor compatible con la API de OpenAI (`swiftlet-server`, solo en loopback), lo que habilita integracion con clientes existentes.
- Ejecucion en Apple Silicon con memoria unificada, con cache de expertos ajustable (2 GB, 8 GB por defecto, o 0,25 GB).
- El modo `swiftlet chat` y `swiftlet-server` ejecutan el modelo con el razonamiento desactivado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro con Apple Silicon: el contenedor permite ejecutar un MoE de 35B en torno a 4 GB de RAM con una cache de 2 GB, adecuado para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Prototipado de aplicaciones de chat offline: `swiftlet chat` ofrece una interfaz de linea de comandos para consultas puntuales sin conexion ni servicios en la nube.
- Integracion con herramientas existentes mediante API compatible con OpenAI: `swiftlet-server` expone un endpoint local en loopback que puede consumirse desde clientes y frameworks que ya hablan el protocolo de OpenAI.
- Evaluacion de arquitecturas MoE con carga desde disco: util para investigadores que quieren medir el impacto de la cache de expertos en latencia y throughput sin modificar el modelo.
- Escenarios con memoria muy restringida: con una cache de 0,25 GB y lectura de todos los expertos desde SSD, el modelo corre en 1,9 GiB a unos 10 tok/s, viable para entornos con poca RAM.
- Despliegue de solo texto en estaciones de trabajo: la variante `-text` evita cargar componentes multimodales, reduciendo el espacio en disco y la memoria necesaria.
- Referencia para implementaciones de contenedores de streaming: el formato `.qpack` y el codigo de Swiftlet sirven como base para otros proyectos que necesiten separar pesos residentes de pesos en disco.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un MacBook Pro con M5 Pro de 48 GB, con un prompt de 512 tokens y 128 tokens generados, tras vaciar la cache de paginas de macOS y con la media de dos ejecuciones:

| Cache de expertos | RAM pico | Prefill (prompt) | Decodificacion |
|---|---|---|---|
| 2 GB | 3,9 GiB | 79 tok/s | 19 tok/s |
| 8 GB (por defecto) | 9,9 GiB | 68 tok/s | 19 tok/s |
| 0,25 GB (todos los fallos desde SSD) | 1,9 GiB | No disponible | Aproximadamente 10 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- RAM estimada: aproximadamente 3,9 GiB con cache de expertos de 2 GB; 9,9 GiB con la cache por defecto de 8 GB; 1,9 GiB con cache de 0,25 GB. El autor indica que el modelo puede correr en torno a 4 GB de RAM.
- Almacenamiento: contenedor de 29 GB (el repositorio de Hugging Face ocupa 31,3 GB); se recomienda SSD por la lectura aleatoria de expertos.
- Hardware objetivo: Apple Silicon (medido en un MacBook Pro M5 Pro de 48 GB). No se documenta soporte para GPU NVIDIA ni para CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada; no hay datos para GPUs NVIDIA de consumo en la informacion disponible.
- Opciones de despliegue: Swiftlet (compilado desde codigo fuente con Swift 6.2 / Xcode 26), con `swiftlet chat` y `swiftlet-server` (API compatible con OpenAI, solo loopback). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 68-79 tok/s y decodificacion de 19 tok/s con cache de 2-8 GB; aproximadamente 10 tok/s con cache de 0,25 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-qpack (este) | 35B totales, ~3B activos | No disponible | 19 tok/s decode en M5 Pro (cache 2-8 GB) | Apache 2.0 | Hugging Face + Swiftlet |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (formato MLX) |

La diferencia principal frente al base y a la cuantizacion MLX original es el formato de almacenamiento y el runtime: `.qpack` con Swiftlet permite streaming de expertos desde disco y un consumo de RAM mucho menor, a costa de requerir compilacion desde fuente y hardware Apple Silicon.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el widget de parametros de Hugging Face solo lee `model.safetensors` (nucleo residente y tabla n-gram) y no incluye los expertos enrutados de `packed_experts/`.
- Requiere compilar Swiftlet desde codigo fuente: el soporte de Qwen4 es posterior a los binarios v0.1.0 y necesita Swift 6.2 (incluido en Xcode 26).
- Solo Apple Silicon: no hay soporte documentado para CUDA, ROCm ni otros aceleradores.
- El rendimiento depende fuertemente del almacenamiento: con cache pequena, cada fallo de experto implica una lectura de SSD, lo que reduce la decodificacion a unos 10 tok/s.
- `swiftlet chat` y `swiftlet-server` ejecutan el modelo con el razonamiento desactivado; no se documenta como activarlo.
- El servidor es solo loopback, no pensado para exposicion en red.
- Variante solo texto: no incluye capacidades de vision.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- Licencia Apache 2.0 con terminos upstream preservados; el uso comercial esta permitido segun la licencia, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Leonickson/Qwen4-35B-A3B-qpack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Runtime Swiftlet: https://github.com/leonickson1/Swiftlet
- Proyecto TurboFieldfare (inspiracion del formato): https://github.com/drumih/turbo-fieldfare
- Proyecto colibri (inspiracion del formato): https://github.com/JustVugg/colibri
