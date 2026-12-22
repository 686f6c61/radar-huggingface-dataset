# fazinahamed/Qwen4-35B-A3B-MSC-Unified

## Resumen

Qwen4-35B-A3B-MSC-Unified es un paquete de inferencia y cuantizacion distribuido por el usuario fazinahamed sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El repositorio no contiene un modelo nuevo entrenado desde cero, sino una adaptacion de despliegue ("Mosaic Unified", version Window 9.3) que empaqueta pesos en formato GGUF y MLX junto con scripts de arranque para Linux, Windows nativo y Apple silicon.

Su relevancia practica reside en que permite ejecutar un MoE de 35B en GPUs de consumo (RTX 3060 de 12 GB, RTX 5060 Ti de 16 GB) y en Mac con 16 GB de memoria unificada, mediante una arquitectura de dos ficheros GGUF (pesos principales + tabla de expertos leida bajo demanda) y un runtime propio con soporte CUDA, HIP/Vulkan y Metal. El repo ocupa 33,5 GB y acumula unas 5.300 descargas.

La ficha se centra en lo que el repositorio documenta: cuantizacion, rendimiento medido por hardware y flujos de despliegue. Los datos de entrenamiento, composicion del dataset y benchmarks academicos del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el nombre del modelo base (Qwen4-35B-A3B); detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub, incluye pesos del paquete); 35B nominales en el modelo base |
| Parametros activos | ~3B (inferido del sufijo A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | Hasta 128K documentado en pruebas (A10G a 130.560 tokens de entrada); configuraciones de 4K, 8K, 32K y 128K |
| Tipos de cuantizacion | GGUF (imatrix, dos ficheros: pesos principales + tabla de expertos); MLX affine Q4; variante "compact Metal" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, MLX (safetensors para MLX), con runtime propio Mosaic y compatibilidad con llama-server.exe |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts de la familia Qwen4, con 35B de parametros totales y aproximadamente 3B activos por token. El repositorio de fazinahamed no documenta el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO): esa informacion no esta disponible en la model card proporcionada.

La innovacion del paquete es de despliegue, no de entrenamiento. El runtime GGUF separa el modelo principal en un fichero y la tabla de expertos en un segundo fichero que se lee bajo demanda, lo que reduce la huella de memoria en GPUs pequenas. La version Window 9 introduce HyperStream, que procesa prompts largos capa por capa reutilizando pesos de expertos entre bloques; con dos prompts de 8.192 tokens y bloques de 128 filas, el autor reporta una reduccion modelada del 85-87% en lecturas del fichero de expertos. Window 9.2 anade razonamiento matematico adaptativo (saltar el modo de pensamiento en aritmetica simple y ampliar el presupuesto de tokens en problemas largos). Window 9.3 anade una cache opcional de expertos en CUDA para decodificacion serial, con comparacion de IDs de tokens generados con y sin MTP.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag "conversational").
- Razonamiento con modo de pensamiento adaptativo (etiquetas think) para problemas matematicos, con presupuesto de tokens configurable por peticion.
- Razonamiento multi-paso y resolucion de problemas aritmeticos y matematicos de distinta complejidad.
- Procesamiento de contexto largo: hasta 128K tokens documentados en pruebas con A10G.
- Compatibilidad con endpoints tipo OpenAI (tag endpoints_compatible) a traves del servidor GGUF incluido.
- Despliegue multiplataforma: CUDA (Linux/WSL2), Windows nativo, AMD RDNA via Vulkan/HIP (experimental), Apple silicon via Metal/MLX.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente local de programacion en estacion de trabajo: con 128K de contexto y decodificacion de 43-70 tok/s en RTX 3060 o A10G, el modelo puede mantener conversaciones largas sobre un repositorio y usarse junto a un IDE en modo escritorio (Desktop mode con presupuestos de memoria reducidos).
- Servidor de chat privado en GPU de consumo: una RTX 5060 Ti de 16 GB alcanza 122-142 tok/s en contexto de 32K, suficiente para atender a un usuario con baja latencia sin depender de la nube.
- Procesamiento de documentos largos: el soporte de 128K tokens permite resumir o extraer informacion de contratos, informes o transcripciones en una sola pasada en A10G (60-70 tok/s medidos a 130.560 tokens de entrada).
- Razonamiento matematico por lotes: el modo de razonamiento adaptativo de Window 9.2 permite saltar el modo de pensamiento en calculos simples y ampliar el presupuesto en problemas complejos, util en pipelines de correccion o generacion de ejercicios.
- Despliegue en Apple silicon para desarrollo portatil: HyperStream y el motor MLX permiten ejecutar el modelo en un M4 Air de 16 GB con 8-35 tok/s segun configuracion, adecuado para prototipado sin GPU dedicada.
- Inferencia en entornos con GPU limitada (4-6 GB): el modo "small" con offload a CPU y 4K de contexto permite pruebas funcionales en tarjetas como GTX 1050 Ti a 2-8 tok/s.
- Evaluacion comparativa de cuantizaciones: el repo incluye scripts de benchmark y comparativas Unified vs Q8 por presupuesto de tokens, util para equipos que calibran calidad frente a velocidad antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia por hardware:

| Hardware | Contexto | Decodificacion (tok/s) | Base de la medicion |
|---|---:|---:|---|
| GTX 1050 Ti, 4 GB | 4K | 2-8 | Estimacion con offload a CPU |
| RTX 3060, 12 GB | 8K | 51,52 | Medido en seis prompts de 49-65 tokens |
| RTX 3060, 12 GB | 128K | 43,30 | Medido con 6.144 tokens de entrada |
| RTX 5060 Ti, 16 GB | 32K | 122,8-142,3 | Reporte de comunidad, 34-3.729 tokens de entrada; 165,7 en ejecucion de codigo |
| A10G | 128K | 60,53-70,63 | Medido con 130.560 tokens de entrada en tres perfiles |
| M4 Air, 16 GB, Metal compacto | 8K | 20-35 | Estimacion a partir de un reporte de usuario |
| M4 Air, 16 GB, MLX Q4 en streaming | 4K-8K | 8-20 | Estimacion de baja confianza |
| AMD RDNA | Desde 8K | Pendiente | Sin benchmark de dispositivo |

## Requisitos de hardware

- VRAM estimada: el paquete GGUF completo ocupa 33,45 GB en disco (dos ficheros obligatorios); con offload a CPU funciona en GPUs de 4-6 GB. En RTX 3060 de 12 GB y RTX 5060 Ti de 16 GB se ejecuta con contexto de 8K-32K sin offload.
- GPU recomendadas: A10G (128K de contexto a 60-70 tok/s), RTX 5060 Ti 16 GB (32K a 122-142 tok/s), RTX 3060 12 GB (8K-128K a 43-51 tok/s).
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 5060 Ti 16 GB y, con offload, en GTX 1050 Ti 4 GB.
- Apple silicon: M4 Air de 16 GB con Metal compacto (20-35 tok/s a 8K) o MLX Q4 en streaming (8-20 tok/s); requiere unos 31,3 GB de pesos MLX y 40 GB de disco libre.
- AMD: soporte experimental via Vulkan o HIP en Linux y Windows; sin benchmarks de dispositivo publicados.
- Opciones de despliegue: runtime Mosaic propio (mosaic.sh cuda plan/build/download/verify), lanzador nativo mosaic.cmd en Windows, HyperStream/MLX en Mac, y compatibilidad con llama-server.exe existente. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; el prefill y los detalles de memoria estan en el device-guide del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MSC-Unified | 35B MoE (~3B activos) | Hasta 128K | 43-142 tok/s segun GPU (mediciones del autor) | Apache 2.0 | Hugging Face, runtime Mosaic |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva este paquete.

## Limitaciones y advertencias

- El repositorio es un empaquetado de terceros (fazinahamed) sobre Qwen/Qwen4-35B-A3B; la calidad del modelo depende del base y el autor no documenta el entrenamiento.
- Los datos de cuantizacion y rendimiento provienen en parte de estimaciones y reportes de comunidad (M4 Air, GTX 1050 Ti), no de mediciones controladas.
- El soporte AMD RDNA es experimental y sin benchmarks de dispositivo; el soporte Windows nativo requiere compilar un backend Mosaic o disponer de llama-server.exe.
- El paquete GGUF requiere dos ficheros (33,45 GB) y 40 GB de disco libre; el flujo MLX descarga unos 31,3 GB adicionales.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza calidad multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B y de los pesos cuantizados antes de produccion.
- Las etiquetas de razonamiento (etiquetas think) pueden consumir presupuesto de tokens; el modo adaptativo de Window 9.2 esta pensado para mitigarlo, pero no hay datos de calidad comparativa publicados.
- No se documentan capacidades de tool calling ni de agentes; no asumir soporte en produccion sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-MSC-Unified
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de dispositivos y rendimiento (relativa al repo): ./evidence/device-guide.md
- Benchmarks de razonamiento (relativa al repo): ./evidence/effort/README.md
- Guia de instalacion (relativa al repo): ./GUIDE.md
- Portabilidad CUDA/AMD (relativa al repo): ./PORTABLE.md
- HyperStream para Mac (relativa al repo): ./mlx/HYPERSTREAM.md
- Modo escritorio (relativa al repo): ./DESKTOP.md
- Estudio matematico (relativa al repo): ./experiments/worked/README.md
- Cache de expertos CUDA (relativa al repo): ./multicast/README.md
