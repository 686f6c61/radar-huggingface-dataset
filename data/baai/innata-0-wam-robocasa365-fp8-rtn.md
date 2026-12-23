# BAAI/Innata-0-WAM-RoboCasa365-FP8-RTN

## Resumen

Innata-0-WAM-RoboCasa365-FP8-RTN es un modelo de accion mundial (world action model) desarrollado por BAAI (Beijing Academy of Artificial Intelligence) para manipulacion robotica en el entorno de simulacion RoboCasa365. Se trata de una version cuantizada en FP8 con redondeo al mas cercano (RTN) del checkpoint base BAAI/Innata-0-WAM-RoboCasa365, que utiliza pesos EMA del paso 29.000 de entrenamiento.

El modelo emplea una arquitectura de tres torres (denominada cosmos3_omni en las etiquetas) que integra comprension, video y accion. Recibe tres vistas de camara, un vector de estado de 16 dimensiones (State16) y una instruccion de tarea en lenguaje natural, y predice 16 acciones nativas Control12 a una frecuencia de 20 Hz. La cuantizacion FP8 RTN se aplica sobre 324 capas lineales feed-forward de las tres torres, reduciendo el pico de memoria en GPU de 34.397 MiB a 22.769 MiB durante la carga y manteniendo un rendimiento practicamente identico al BF16 (57,68 % frente a 57,32 % en el benchmark Target50 de RoboCasa365).

Su relevancia actual radica en que demuestra que la cuantizacion FP8 sin datos de calibracion (RTN) es viable en modelos de accion robotica de gran tamano, reduciendo requisitos de memoria sin degradar la tasa de exito en tareas de manipulacion, lo que facilita el despliegue en entornos de investigacion con GPUs H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres torres (comprension, video y accion), etiqueta cosmos3_omni |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 RTN (E4M3 en pesos y activaciones, escala por fila de salida, escalas dinamicas por token, acumulacion rapida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); codigo de inferencia, datos, tokenizer, simulador y VAE con terminos separados |
| Formato de pesos | safetensors (checkpoint empaquetado con receta FP8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tres torres que combina un modulo de comprension (procesa la instruccion de tarea y el estado), un modulo de video (genera o procesa representaciones visuales a partir de tres vistas de camara) y un modulo de accion (produce los chunks de acciones Control12). La cuantizacion cubre 324 capas lineales feed-forward distribuidas entre las tres torres, aplicando FP8 E4M3 a pesos y activaciones con una escala de peso por fila de salida y escalas de activacion dinamicas por token. El resto de tensores conservan su precision original (BF16). El metodo RTN no requiere datos de calibracion.

El entrenamiento se realizo en el benchmark RoboCasa365 con pesos EMA del paso 29.000. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La inferencia utiliza un esquema de muestreo dmd2-euler-1v1a con un paso conjunto de Euler por chunk de accion, CFG 1, y valores de shift de video de 5 (Atomic-Seen) y 8 (grupos Composite), con shift de accion de 3.

## Capacidades

- Prediccion de acciones roboticas de manipulacion: genera 16 acciones nativas Control12 a 20 Hz a partir de tres vistas de camara, State16 e instruccion de tarea.
- Control basado en instrucciones en lenguaje natural (command-only manipulation).
- Procesamiento multimodal de entrada: imagenes de camara (tres vistas) mas vector de estado.
- Generacion de video asociada a la prediccion de acciones (torre de video).
- Inferencia de un solo paso por chunk de accion (sampling-mode dmd2-euler-1v1a).
- Soporte de CUDA Graphs para reducir latencia en despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general fuera del dominio robotico, audio ni modo de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en simulacion RoboCasa365: el modelo esta entrenado y evaluado especificamente para tareas de manipulacion en este benchmark, por lo que su uso principal es la evaluacion de politicas en el simulador con las convenciones de camara, estado y controlador del benchmark.
- Investigacion en world action models: sirve como referencia para estudiar el impacto de la cuantizacion FP8 RTN en modelos de accion con arquitectura de tres torres, comparando directamente con el checkpoint BF16.
- Despliegue en entornos con memoria limitada: la version FP8 reduce el pico de memoria de carga de 34.397 MiB a 22.769 MiB, lo que permite servir el modelo en GPUs H100 de 80 GB con mayor margen para el simulador u otros procesos.
- Evaluacion comparativa de cuantizacion: el checkpoint incluye un recibo de evaluacion (evaluation/robocasa-target50.json) y sumas de verificacion SHA256, lo que facilita reproducir experimentos de cuantizacion en pipelines de investigacion.
- Generacion de chunks de accion en bucle cerrado: con 3,12 chunks de accion por segundo en estado estacionario (H100, CUDA Graphs), es adecuado para politicas de control a 20 Hz que requieren chunks de 16 acciones.
- Integracion en frameworks de inferencia robotica: el servicio expone un endpoint /generate que devuelve el chunk de accion en outputs[0].content.action, lo que permite conectarlo a un controlador o simulador externo.

## Benchmarks y rendimiento

Evaluacion en RoboCasa365 Target50 en bucle cerrado (pesos EMA 29k, mismo manifiesto de casos):

| Politica | Atomic-Seen /900 | Composite-Seen /800 | Composite-Unseen /800 | Overall |
|---|---:|---:|---:|---:|
| BF16 archive | 773 | 410 | 250 | 57,32 % (1.433/2.500) |
| FP8 RTN | 769 | 418 | 255 | 57,68 % (1.442/2.500) |

Verificacion del checkpoint empaquetado en H100 (36 pares de peticiones, 12 peticiones fijas, 6.912 valores de accion coincidentes con la conversion al arranque):

| Ruta de carga | Pico de dispositivo al arranque (MiB) | Pico en estado estacionario (MiB) | Chunks de accion calientes/s |
|---|---:|---:|---:|
| BF16 startup conversion | 34.397 | 25.479 | 3,31 |
| Packed FP8 RTN | 22.769 | 23.973 | 3,12 |

## Requisitos de hardware

- Entorno verificado: NVIDIA H100 80 GB, PyTorch 2.10.0 con CUDA 13 y TorchAO 0.16.0.
- Pico de memoria en dispositivo: 22.769 MiB al arranque y 23.973 MiB en estado estacionario con el checkpoint FP8 empaquetado (frente a 34.397 y 25.479 MiB con conversion BF16 al arranque).
- Tamano del repositorio: 21,0 GB.
- No se documenta compatibilidad con GPUs de consumo (RTX 4090, etc.); el entorno verificado es exclusivamente H100.
- Opciones de despliegue: script serve_release_wam del repositorio innata-framework-inference (commit 3c9771b590c1094df7c590f90b2e0a16f8b05320), con soporte de CUDA Graphs y endpoint /generate. Requiere descargar ademas el VAE Wan2.2_VAE.pth de Wan-AI/Wan2.2-TI2V-5B.
- Throughput medido: 3,12 chunks de accion por segundo en estado estacionario con una peticion en vuelo por GPU y sin simulador (3,31 con BF16).
- No se proporcionan datos de latencia por peticion ni de VRAM para cuantizaciones distintas de FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RoboCasa365 Target50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0-WAM-RoboCasa365-FP8-RTN | no disponible | no disponible | 57,68 % (1.442/2.500) | Apache 2.0 (pesos) | Hugging Face |
| Innata-0-WAM-RoboCasa365 (BF16) | no disponible | no disponible | 57,32 % (1.433/2.500) | Apache 2.0 (pesos) | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto; el riesgo se traslada a predicciones de accion incorrectas en entornos fuera de la distribucion de RoboCasa365.
- Limitaciones de dominio: el modelo esta entrenado y evaluado exclusivamente para manipulacion en RoboCasa365 con las convenciones de camara, estado y controlador del benchmark; no hay evidencia de generalizacion a otros robots o entornos.
- Restricciones de licencia: los pesos usan Apache 2.0, pero el codigo de inferencia, los datos, el tokenizer, el simulador y el VAE tienen terminos separados que deben revisarse antes de uso comercial.
- Dependencia de versiones concretas: el entorno verificado requiere PyTorch 2.10.0, CUDA 13, TorchAO 0.16.0 y un commit especifico del repositorio de inferencia; otras combinaciones no estan verificadas.
- Requiere descargar un VAE externo (Wan2.2_VAE.pth) ademas del checkpoint.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.
- La cuantizacion FP8 RTN reduce ligeramente el throughput (3,12 frente a 3,31 chunks/s) aunque mejora la tasa de exito en el benchmark.
- No se documentan idiomas soportados ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-FP8-RTN
- Checkpoint base: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365
- Pagina del proyecto: https://baai-eai.github.io/innata-0/
- Informe tecnico (arXiv 2611.30254): https://arxiv.org/abs/2611.30254
- Repositorio de inferencia: https://github.com/baai-eai/innata-framework-inference
- Documentacion de cuantizacion y ejemplo de peticion: https://github.com/baai-eai/innata-framework-inference/blob/hcr/fp8-rtn-release/docs/quantization.md#send-an-action-request
- Guia de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- VAE requerido (Wan2.2-TI2V-5B): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
