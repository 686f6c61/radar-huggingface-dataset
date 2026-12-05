# ebfio/Ergo-EXL3-Kuiper-FLARE

## Resumen

Ergo-EXL3-Kuiper-FLARE es un runtime core preparado por el usuario ebfio para ejecutar el modelo Amazon Ergo (1,1 billones de parametros totales, 55B activos) sobre hardware heterogeneo NVIDIA. No se trata de un checkpoint convencional de pesos, sino de un paquete que combina pesos cuantizados en EXL3, kernels CUDA compilados para arquitecturas especificas (SM103 y SM120) y grafos de ejecucion CUDA capturados, todo ello empaquetado para la libreria Flare de NVIDIA.

El objetivo del artefacto es permitir que las 256 rutas de expertos por capa del modelo MoE residan integramente en memoria GPU, sin streaming de pesos a traves del enlace Grace NVLink-C2C. Para ello distribuye los expertos entre una GB300 (SM103, 250,7 GiB HBM3e) y una RTX PRO 6000 (SM120, 95,6 GiB GDDR7) dentro de una DGX Station GB300, liberando 263,2 GiB de LPDDR5X de Grace para cache de prefijos en host.

El modelo base Amazon Ergo es un transformer MoE de 64 capas con 256 expertos enrutados mas uno compartido, contexto nativo de 1.048.576 tokens y decodificacion especulativa mediante un drafter de 5 capas (Ergo-dspark) con k=8. Es relevante porque demuestra un despliegue de un modelo de escala billonaria en una estacion de trabajo, aunque con requisitos de hardware y software muy especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 compartido por capa) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55B |
| Longitud de contexto | 1.048.576 tokens nativos; 405.504 tokens de KV activa en GPU a concurrencia 16 |
| Tipos de cuantizacion | EXL3 (codebook mul1, layout B4-WideKV-Uniform); no-routed en BF16 / MXFP8 online; drafter en BF16 con cabeza Markov FP8 |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (other) |
| Formato de pesos | Runtime core propietario de Flare (pesos + kernels CUDA + grafos capturados); no compatible con safetensors/GGUF estandar |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer con mezcla de expertos de 64 capas y 256 expertos enrutados mas un experto compartido por capa. Los pesos de las 63 capas MoE (L1..L63) se cuantizaron directamente desde el checkpoint `Amazon-FMR/Ergo-bf16` (revision f47e685e) usando EXL3 con codebook `mul1`, activacion ReLU al cuadrado, 64 x 2048 filas de calibracion y umbrales de coseno verificados (full >= 0,980; tier33 >= 0,985; tier22 >= 0,960). El layout B4-WideKV-Uniform reparte 80 expertos con factor (3,3) y 85 con (2,2) en la GB300, y 91 con (2,2) en la RTX PRO 6000. Los pesos no enrutados (capa densa L0, atencion, expertos compartidos, normas, router) permanecen en BF16 nativo o MXFP8 online, y los embeddings residen en memoria NUMA-local de Grace (8,25 GiB).

La innovacion principal del paquete es la ejecucion All-GPU Zero-C2C: los 256 expertos de cada capa viven en memoria GPU, sin streaming de pesos por el enlace C2C. La GB300 ejecuta sus 165 expertos con un kernel EXL3 fusionado `dp4a + PRMT` (v2-A), mientras que la RTX PRO 6000 ejecuta sus 91 expertos sobre una vista peer de 258,0 MiB. Ademas, se incorpora un parche `zero_kv_pages` que pone a cero de forma asincrona las paginas KV fisicas al evictar snapshots BF16 hacia el pool FP8, evitando el error `0.0 * FP8_NaN = NaN` en las Tensor Cores de SM103 bajo carga concurrente. La decodificacion especulativa usa el drafter Ergo-dspark de 5 capas con k=8 y un anillo aislado SWA-8192, reduciendo el footprint KV a 32 KiB por token.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de razonamiento configurable (`no_think` o presupuesto de tokens de pensamiento, p. ej. `budget=128` o `budget=256`).
- Razonamiento STEM y resolucion de problemas matematicos y cientificos (evaluado en los modos STEM del autor).
- Generacion de codigo (evaluado en modo coding con y sin pensamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa nativa mediante el drafter Ergo-dspark (k=8), acelerando la generacion.
- Soporte de contexto muy largo (1.048.576 tokens nativos) con cache de prefijos en host Grace.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de inferencia a gran escala en estaciones de trabajo: el paquete permite ejecutar un modelo de 1,1T en una DGX Station GB300, util para laboratorios que quieran estudiar el comportamiento de modelos MoE masivos sin acceso a un cluster multi-nodo.
- Evaluacion de decodificacion especulativa: el drafter Ergo-dspark con k=8 y el anillo SWA-8192 sirven para medir el impacto de la decodificacion especulativa en latencia y throughput sobre hardware Blackwell heterogeneo.
- Desarrollo de kernels y runtime: los kernels EXL3 `dp4a + PRMT` para SM103 y la vista peer MoE para SM120 son material de referencia para ingenieros que trabajen en inferencia de bajo nivel sobre GPUs Blackwell.
- Analisis de contexto largo: con 1.048.576 tokens nativos y 405.504 tokens de KV activa en GPU, es adecuado para tareas de resumen de documentos extensos, analisis de repositorios de codigo o corpus legales de gran tamano.
- Benchmarking de cuantizacion EXL3: los umbrales de coseno verificados y el layout B4-WideKV-Uniform permiten estudiar la perdida de calidad de EXL3 frente a BF16 en un modelo de escala billonaria.
- Pruebas de estres de concurrencia: con concurrencia maxima de 16 y el parche `zero_kv_pages` validado sobre 152 peticiones vivas y 280 evictions de snapshots, sirve para validar robustez de servidores de inferencia bajo carga multi-turno.
- Generacion de codigo y razonamiento STEM en entornos controlados: los modos coding y STEM con presupuestos de pensamiento de 128 y 256 tokens permiten comparar calidad y coste computacional en tareas de programacion y matematicas.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de decodificacion, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos de rendimiento disponibles:

| Metrica | Valor |
|---|---|
| Decodificacion limpia C=1 (2048 tokens, T=1.0, n=3), coding `no_think` | 169,46 +/- 3,74 tok/s |
| Decodificacion C=1, coding `budget=128` | 134,48 +/- 13,64 tok/s |
| Decodificacion C=1, STEM `budget=256` | 126,69 +/- 1,68 tok/s y 138,12 +/- 5,03 tok/s |
| KV activa en GPU | 405.504 tokens (15,9 GiB, 3.168 paginas) |
| Cache de prefijos en Grace | 263,2 GiB (67.392 slots, CPU ZKV1) |
| Concurrencia maxima | 16 |
| Footprint KV por token | 32 KiB/token |
| Tamano del paquete `gb300` | ~328 GiB (77 archivos, max 25,70 GB) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NVIDIA DGX Station GB300 con una GB300 (SM103, 250,7 GiB HBM3e) como Rank 0 y una RTX PRO 6000 (SM120, 95,6 GiB GDDR7) como Rank 1, sobre CPU `aarch64`.
- VRAM total requerida: aproximadamente 328 GiB de pesos preparados distribuidos entre ambas GPUs; los 256 expertos por capa residen integramente en memoria GPU.
- Memoria host: 263,2 GiB de LPDDR5X de Grace reservados para cache de prefijos y 8,25 GiB para embeddings NUMA-local.
- GPU consumer: no cabe en ninguna GPU consumer; requiere el par GB300 + RTX PRO 6000 en una DGX Station.
- Software: binario `flare` standalone `aarch64` incluido en `bin/linux-aarch64/` (el `flare` upstream no puede cargar este core); no compatible con Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: ver tabla de benchmarks (hasta ~169 tok/s en decodificacion limpia C=1 en coding `no_think`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Ergo-EXL3-Kuiper-FLARE (este) | 1,1T totales / 55B activos | 1.048.576 nativo | amazon-ergo-open-weights-license | Runtime core Flare, solo DGX Station GB300 + RTX PRO 6000 |
| Amazon-FMR/Ergo (MXFP4) | 1,1T totales / 55B activos | 1.048.576 nativo | amazon-ergo-open-weights-license | Checkpoint estandar Hugging Face |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | 1.048.576 nativo | amazon-ergo-open-weights-license | Checkpoint BF16 estandar Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas; la comparativa se limita a parametros, contexto, licencia y formato de disponibilidad.

## Limitaciones y advertencias

- El paquete no es un checkpoint convencional: contiene pesos preparados, kernels CUDA compilados y grafos de ejecucion capturados que Transformers, vLLM, SGLang y llama.cpp no pueden cargar.
- Requiere el binario `flare` parcheado incluido; el `flare` upstream no puede cargar el core por la ejecucion TP2 heterogenea SM103+SM120 y el parche `zero_kv_pages`.
- Solo funciona en la configuracion de hardware exacta (DGX Station GB300 con GB300 SM103 + RTX PRO 6000 SM120, CPU `aarch64`); no es portable a otros equipos.
- El tamano del paquete (~328 GiB) y la necesidad de descargar con `--revision gb300` implican requisitos de almacenamiento y ancho de banda considerables.
- Licencia `amazon-ergo-open-weights-license`: es necesario revisar los terminos para uso comercial, ya que no es una licencia permisiva estandar.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo o alucinacion del modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Capacidades de tool calling, agentes y vision: no disponibles en la informacion proporcionada.
- El rendimiento publicado corresponde a decodificacion a concurrencia 1; el throughput agregado a C=16 no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebfio/Ergo-EXL3-Kuiper-FLARE
- Repositorio Flare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Modelo base Amazon-FMR/Ergo (MXFP4): https://huggingface.co/Amazon-FMR/Ergo
- Modelo base Amazon-FMR/Ergo-bf16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Drafter Amazon-FMR/Ergo-dspark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Rama `gb300` del runtime core: https://huggingface.co/ebfio/Ergo-EXL3-Kuiper-FLARE/tree/gb300
- Receta y parche Helios: https://huggingface.co/ebfio/Ergo-EXL3-Kuiper-FLARE/tree/main/recipe
- Binario `flare` aarch64: https://huggingface.co/ebfio/Ergo-EXL3-Kuiper-FLARE/tree/main/bin/linux-aarch64
