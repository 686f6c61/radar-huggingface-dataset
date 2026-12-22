# BAAI/Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ

## Resumen

Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ es una version cuantizada del modelo base BAAI/Innata-0-WAM-RoboCasa365, un world action model (WAM) de tres torres desarrollado por BAAI (Beijing Academy of Artificial Intelligence) para manipulacion robotica en el entorno de simulacion RoboCasa365. El modelo recibe una observacion de tres camaras, un vector de estado State16 y una instruccion de tarea, y predice 16 acciones nativas Control12 a 20 Hz. La version cuantizada se obtiene de los pesos EMA del paso 29.000 del entrenamiento.

La cuantizacion aplica el recetario W4A8 SmoothQuant + AWQ sobre 324 capas lineales feed-forward distribuidas entre las torres de Understanding, Video y Action, con pesos INT4 empaquetados en grupos de 128 a lo largo de la dimension de entrada y activaciones INT8 dinamicas por token. El modelo tiene 10.571.605.968 parametros en los metadatos del Hub y un repositorio de 15,7 GB. Su relevancia actual radica en que reduce la memoria en estado estacionario del servicio de 34.923 MiB (BF16) a 22.003 MiB (W4A8) con una perdida de rendimiento de 1,96 puntos porcentuales en el benchmark Target50 de RoboCasa365.

La licencia de los pesos es Apache 2.0, aunque el codigo de inferencia, los datos, el tokenizador, el simulador y el VAE tienen terminos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model de tres torres (Understanding, Video, Action), tag `cosmos3_omni`, codigo personalizado |
| Parametros totales | 10.571.605.968 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8: pesos INT4 empaquetados en grupos de 128, activaciones INT8 dinamicas por token, SmoothQuant con alpha = 0.75 y escalado AWQ por canal de entrada; kernel Triton con acumulacion INT32 por grupo y escalas FP32 |
| Idiomas soportados | No disponible (modelo orientado a comandos de manipulacion robotica) |
| Licencia | Apache 2.0 (pesos); terminos separados para codigo de inferencia, datos, tokenizador, simulador y VAE |
| Formato de pesos | safetensors, con fichero `innata_quantization.json` para cargar pesos empaquetados y escalas; requiere VAE Wan2.2 (`Wan2.2_VAE.pth`) |

## Arquitectura y entrenamiento

El modelo es un world action model de tres torres que combina comprension de la instruccion y la observacion, prediccion de video y generacion de acciones. La entrada es una observacion de tres camaras junto con un vector State16 y una instruccion de tarea; la salida son 16 acciones nativas Control12 a 20 Hz. La cuantizacion se aplica a 324 capas lineales feed-forward de las tres torres; el resto de capas conservan su precision original. La calibracion utiliza 96 entradas Human300, y el escalado AWQ se ajusta despues de SmoothQuant con alpha = 0.75.

La version cuantizada parte de los pesos EMA del paso 29.000 del checkpoint base. El modelo se sirve con el repositorio `innata-framework-inference` (revision `0316af8e3efefcf91bbc82d45c94f3a37d9b31c4`) en modo de muestreo `dmd2-euler-1v1a`, con un unico paso Euler conjunto por chunk de accion, CFG 1, video shift 5 para Atomic-Seen y 8 para los grupos Composite, y action shift 3. El entorno probado es NVIDIA H100 80 GB con PyTorch 2.10.0 y CUDA 13. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de acciones roboticas de manipulacion: genera 16 acciones nativas Control12 a 20 Hz a partir de observacion de tres camaras, State16 e instruccion de tarea.
- Comprension de instrucciones de tarea en el entorno RoboCasa365 (modo command-only).
- Modelado conjunto de video y accion (world action model), con una torre de Video dedicada.
- Ejecucion en modo de un solo paso de muestreo (`dmd2-euler-1v1a`) con `num_steps: 1` y `guidance: 1.0`.
- Soporte de servicio HTTP mediante FastAPI/uvicorn con endpoint `/generate`; la accion se lee en `outputs[0].content.action`.
- Soporte de CUDA Graphs para reducir latencia de inferencia.
- Cuantizacion en tiempo de arranque desde BF16 o carga directa del checkpoint empaquetado.
- No disponible: soporte de tool calling, agentes multi-paso, capacidades multilingues, vision general, audio o modo de razonamiento extendido.

## Casos de uso

- Manipulacion robotica en simulacion RoboCasa365: el modelo actua como politica cerrada que traduce observaciones de tres camaras, estado y comandos en chunks de 16 acciones Control12 a 20 Hz, adecuado porque fue entrenado y evaluado especificamente en ese benchmark.
- Evaluacion comparativa de politicas cuantizadas: sirve para medir el impacto de W4A8 SmoothQuant + AWQ frente a BF16 en tareas Atomic-Seen y Composite-Seen/Unseen, con una perdida documentada de 1,96 puntos porcentuales en Target50.
- Despliegue en servidor con memoria limitada: el checkpoint empaquetado reduce la memoria en estado estacionario de 34.923 MiB a 22.003 MiB en H100, lo que permite servir la politica en GPUs con menos VRAM que el modelo BF16.
- Integracion en pipelines de evaluacion automatizada: el endpoint `/generate` con respuesta en `outputs[0].content.action` facilita conectar la politica a un simulador o a un bucle de control externo.
- Reproduccion de la receta de cuantizacion: el servicio de conversion en arranque desde BF16 con los ficheros de calibracion incluidos permite reproducir la receta evaluada y comparar resultados con el checkpoint empaquetado.
- Prototipado de control a 20 Hz: el modo de un solo paso Euler con CUDA Graphs esta pensado para inferencia de baja latencia por chunk de accion en entornos de simulacion.
- Investigacion sobre cuantizacion de world action models: el paquete incluye un recibo de evaluacion agregado y sumas de comprobacion SHA256 que facilitan la verificacion de resultados.

## Benchmarks y rendimiento

Evaluacion en el benchmark cerrado RoboCasa365 Target50 (2.500 tareas):

| Politica | Atomic-Seen /900 | Composite-Seen /800 | Composite-Unseen /800 | Overall |
|---|---:|---:|---:|---:|
| BF16 archive (paso 29k) | 773 | 410 | 250 | 57,32% (1.433/2.500) |
| W4A8 SmoothQuant + AWQ | 756 | 376 | 252 | 55,36% (1.384/2.500) |

Repeticion de 12 peticiones en H100 con una peticion en vuelo, CUDA Graphs activado y sin simulador:

| Metrica | BF16 | W4A8 (conversion en arranque) | W4A8 empaquetado |
|---|---:|---:|---:|
| Memoria pico en arranque | 33.717 MiB | 34.567 MiB | 17.535 MiB |
| Memoria en estado estacionario | 34.923 MiB | 22.003 MiB | No disponible |
| Throughput en caliente | 3,09 chunks/s | 1,39 chunks/s | No disponible |

En la repeticion de 12 entradas, el checkpoint empaquetado coincidio en los 6.912 valores de accion de 36 pares de peticiones con la receta de conversion en arranque.

## Requisitos de hardware

- VRAM en estado estacionario: 22.003 MiB con la receta W4A8 de conversion en arranque; 34.923 MiB con BF16.
- Memoria pico en arranque: 17.535 MiB con el checkpoint empaquetado; 34.567 MiB con la conversion en arranque desde BF16.
- GPU recomendada: NVIDIA H100 80 GB, entorno probado con PyTorch 2.10.0 y CUDA 13.
- GPU consumer: no disponible; no se han publicado pruebas en GPUs de consumo.
- Despliegue: servicio FastAPI/uvicorn del repositorio `innata-framework-inference` con el script `cosmos_framework.scripts.serve_release_wam`; requiere el VAE Wan2.2 (`Wan2.2_VAE.pth`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 1,39 chunks de accion/s en caliente con la receta W4A8 de conversion en arranque, frente a 3,09 chunks/s en BF16, en H100 con una peticion en vuelo.
- Latencia por chunk: no disponible de forma explicita; a 1,39 chunks/s el tiempo medio por chunk es de aproximadamente 0,72 s en las condiciones de la repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Target50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ | 10.571.605.968 | No disponible | 55,36% | Apache 2.0 | Hugging Face, 50 descargas |
| Innata-0-WAM-RoboCasa365 (BF16) | No disponible | No disponible | 57,32% | Apache 2.0 | Hugging Face |
| Otros modelos de robotica comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al checkpoint base BF16 del mismo modelo, con una diferencia de 1,96 puntos porcentuales en Target50 y una reduccion de memoria en estado estacionario de 12.920 MiB.

## Limitaciones y advertencias

- El modelo esta especializado en manipulacion command-only en RoboCasa365; no se documentan capacidades fuera de ese dominio.
- Perdida de rendimiento de 1,96 puntos porcentuales en Target50 respecto al BF16 (55,36% frente a 57,32%), con caida en Atomic-Seen (756 frente a 773) y Composite-Seen (376 frente a 410); Composite-Unseen mejora ligeramente (252 frente a 250).
- Reduccion de throughput de 3,09 a 1,39 chunks/s en la receta W4A8 de conversion en arranque en H100.
- La evaluacion se realizo con un protocolo concreto (un paso Euler conjunto por chunk, CFG 1, video shift 5/8, action shift 3); cambios en el protocolo pueden alterar los resultados.
- La licencia Apache 2.0 cubre los pesos, pero el codigo de inferencia, los datos, el tokenizador, el simulador y el VAE tienen terminos separados que deben revisarse antes de uso comercial.
- Requiere respetar las convenciones de camara, estado y controlador del benchmark al evaluar la politica.
- El modelo depende de codigo personalizado (`custom_code`) y de una revision concreta del repositorio de inferencia, lo que anade fragilidad en despliegues.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera de la distribucion de RoboCasa365.
- El checkpoint empaquetado solo se ha validado en H100 80 GB con PyTorch 2.10.0 y CUDA 13; no hay datos de compatibilidad con otras GPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ
- Checkpoint base: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365
- Pagina del proyecto: https://baai-eai.github.io/innata-0/
- Informe tecnico (arXiv:2611.30254): https://arxiv.org/abs/2611.30254
- Repositorio de inferencia: https://github.com/baai-eai/innata-framework-inference
- Documentacion de cuantizacion: https://github.com/baai-eai/innata-framework-inference/blob/0316af8e3efefcf91bbc82d45c94f3a37d9b31c4/docs/quantization.md
- Ejemplo de peticion: https://github.com/baai-eai/innata-framework-inference/blob/0316af8e3efefcf91bbc82d45c94f3a37d9b31c4/docs/quantization.md#send-an-action-request
- Mediciones de repeticion en H100: https://github.com/baai-eai/innata-framework-inference/blob/0316af8e3efefcf91bbc82d45c94f3a37d9b31c4/docs/quantization.md#h100-replay-measurements
- Recibo de evaluacion agregado: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ/blob/main/evaluation/robocasa-target50.json
- Sumas de comprobacion: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-W4A8-SmoothQuant-AWQ/blob/main/SHA256SUMS
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- VAE Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
