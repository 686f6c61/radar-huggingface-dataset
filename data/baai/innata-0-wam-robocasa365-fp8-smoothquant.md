# BAAI/Innata-0-WAM-RoboCasa365-FP8-SmoothQuant

## Resumen

Innata-0-WAM-RoboCasa365-FP8-SmoothQuant es la variante cuantizada en FP8 (E4M3) del modelo world action model (WAM) Innata-0-WAM-RoboCasa365, desarrollado por BAAI (Beijing Academy of Artificial Intelligence) dentro del proyecto Innata-0. Se trata de una política robótica de manipulación "command-only" entrenada y evaluada en el entorno de simulación RoboCasa365, que predice acciones nativas Control12 a partir de observaciones de tres cámaras, un vector de estado de 16 dimensiones y una instrucción de tarea.

El modelo sigue una arquitectura de tres torres (Understanding, Video y Action) y genera 16 acciones por chunk a 20 Hz. Esta versión concreta aplica cuantización FP8 SmoothQuant sobre 324 capas lineales feed-forward, manteniendo el resto de capas en su precisión original, y se publica como checkpoint empaquetado con escalas de cuantización para despliegue directo.

Su relevancia actual radica en que demuestra una pérdida mínima de rendimiento tras cuantizar (57,00 % frente a 57,32 % del BF16 en el benchmark RoboCasa365 Target50) con una reducción notable de memoria en estado estable (25,5 GiB frente a 34,9 GiB en H100) y mayor throughput (3,38 frente a 3,09 action chunks/s), lo que facilita el despliegue de políticas robóticas en hardware más limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model de tres torres (Understanding, Video, Action) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (pesos y activaciones), escalas por fila, SmoothQuant con alpha = 0,75 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el codigo de inferencia, datos, tokenizer, simulador y VAE tienen terminos separados |
| Formato de pesos | safetensors empaquetado con `innata_quantization.json` |

## Arquitectura y entrenamiento

El modelo es un world action model de tres torres: una torre de Understanding que procesa la instruccion de tarea y el estado, una torre de Video que modela la dinamica visual a partir de las tres camaras y una torre de Action que predice el chunk de 16 acciones nativas Control12. El checkpoint cuantizado deriva de los pesos EMA del paso 29.000 del entrenamiento base, y la cuantizacion se aplica a 324 capas lineales feed-forward con pesos y activaciones E4M3, escalas de peso por fila, escalado dinamico de activaciones por fila y acumulacion rapida en TorchAO. Las estadisticas de SmoothQuant se recolectaron sobre 96 entradas Human300 con alpha = 0,75.

En cuanto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realiza en el simulador RoboCasa365 con un protocolo cerrado (Target50) que usa una pasada Euler conjunta por chunk de accion, CFG 1, video shift 5 para Atomic-Seen y 8 para los grupos Composite, y action shift 3. El modelo se sirve con el runtime `cosmos_framework.scripts.serve_release_wam` y requiere el VAE de Wan2.2-TI2V-5B.

## Capacidades

- Generacion de acciones roboticas: predice 16 acciones nativas Control12 a 20 Hz a partir de observaciones.
- Entrada multimodal: tres camaras, vector de estado State16 e instruccion de tarea en lenguaje natural.
- Manipulacion command-only en RoboCasa365: ejecucion de tareas Atomic-Seen, Composite-Seen y Composite-Unseen.
- Inferencia de un solo paso: modo de muestreo `dmd2-euler-1v1a` con `num_steps: 1` y `guidance: 1.0`.
- Serving via API HTTP: endpoint `/generate` que devuelve el chunk de accion en `outputs[0].content.action`.
- Soporte de CUDA Graphs para reducir latencia en despliegue.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y razonamiento multi-paso: no disponible (el modelo es una politica robotica, no un LLM conversacional).

## Casos de uso

- Evaluacion de politicas en RoboCasa365: el modelo se usa como policy checkpoint en el benchmark Target50 para comparar recetas de cuantizacion frente al BF16 de referencia (57,00 % frente a 57,32 %).
- Despliegue de manipulacion en simulacion a baja latencia: con modo de un solo paso y CUDA Graphs alcanza 3,38 action chunks/s en una H100, adecuado para bucles de control a 20 Hz en entornos simulados.
- Investigacion en cuantizacion FP8 para modelos roboticos: sirve como referencia reproducible de SmoothQuant (alpha = 0,75, 324 capas) con estadisticas de calibracion incluidas.
- Serving como microservicio HTTP: el endpoint `/generate` permite integrar la politica en un pipeline de evaluacion o en un simulador externo que consuma chunks de accion.
- Reduccion de huella de memoria en inferencia: el checkpoint empaquetado baja el pico de arranque a 22.775 MiB frente a 34.405 MiB de la conversion en runtime, util en entornos con VRAM ajustada.
- Reproduccion de resultados: el repo incluye un recibo de evaluacion agregado (`evaluation/robocasa-target50.json`) y checksums SHA256 para validar la reproducibilidad de los experimentos.
- Comparacion de recetas de cuantizacion: permite contrastar el checkpoint empaquetado con la conversion BF16-a-FP8 en arranque sobre las mismas 12 peticiones de replay (coincidencia en los 6.912 valores de accion).

## Benchmarks y rendimiento

Resultados en el benchmark cerrado RoboCasa365 Target50 (2.500 tareas):

| Politica | Atomic-Seen /900 | Composite-Seen /800 | Composite-Unseen /800 | Overall |
|---|---:|---:|---:|---:|
| BF16 archive | 773 | 410 | 250 | 57,32 % |
| FP8 SmoothQuant | 773 | 399 | 253 | 57,00 % |

Mediciones de replay en H100 80 GB (12 peticiones retenidas, una en vuelo, CUDA Graphs activado, sin simulador):

| Metrica | BF16 (conversion en arranque) | FP8 (conversion en arranque) | FP8 empaquetado |
|---|---:|---:|---:|
| Pico de memoria en arranque | 33.717 MiB | 34.405 MiB | 22.775 MiB |
| Memoria en estado estable | 34.923 MiB | 25.501 MiB | no disponible |
| Throughput en caliente | 3,09 chunks/s | 3,38 chunks/s | no disponible |

El checkpoint empaquetado coincidio en los 6.912 valores de accion de 36 pares de peticiones con la receta de conversion en arranque.

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 21,0 GB en disco; en H100 80 GB el pico de arranque medido es de 22.775 MiB y la conversion en arranque alcanza 34.405 MiB con 25.501 MiB en estado estable.
- GPU recomendadas: NVIDIA H100 80 GB es el entorno probado (PyTorch 2.10.0, CUDA 13, TorchAO 0.16.0). No se han publicado pruebas en A100, RTX 4090 u otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repo (21 GB) y los requisitos de FP8 con TorchAO hacen improbable su ejecucion en GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: runtime propio `cosmos_framework.scripts.serve_release_wam` del repositorio `baai-eai/innata-framework-inference` con FastAPI/uvicorn; requiere el VAE de Wan2.2-TI2V-5B. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,38 action chunks/s en caliente en H100 con la receta de conversion en arranque; no se publica latencia por peticion ni throughput del checkpoint empaquetado.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La unica comparacion disponible es interna al propio proyecto, entre el checkpoint BF16 de referencia (57,32 % en Target50) y esta variante FP8 SmoothQuant (57,00 %).

| Modelo | Parametros | Contexto | Rendimiento Target50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0-WAM-RoboCasa365 (BF16) | no disponible | no disponible | 57,32 % | Apache 2.0 | Hugging Face |
| Innata-0-WAM-RoboCasa365-FP8-SmoothQuant | no disponible | no disponible | 57,00 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en RoboCasa365 y en manipulacion command-only; no es un modelo de proposito general ni un LLM conversacional.
- La evaluacion se ha realizado exclusivamente en simulacion (RoboCasa365 Target50); no hay evidencia publicada de transferencia a robot real.
- La cuantizacion FP8 introduce una perdida de 0,32 puntos porcentuales en el benchmark (57,00 % frente a 57,32 %), concentrada en Composite-Seen (399 frente a 410).
- El checkpoint empaquetado requiere el runtime especifico `innata-framework-inference` en el commit `0316af8e3efefcf91bbc82d45c94f3a37d9b31c4` y el VAE de Wan2.2-TI2V-5B; no es compatible con servidores de inferencia genericos.
- El modo empaquetado exige `num_steps: 1` y `guidance: 1.0` en `/generate`; otros valores no estan soportados en este modo.
- La licencia Apache 2.0 cubre los pesos, pero el codigo de inferencia, los datos, el tokenizer, el simulador y el VAE tienen terminos separados que deben revisarse antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion; al ser una politica robotica, el riesgo relevante es la ejecucion de acciones incorrectas en el entorno.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.
- Las mediciones de memoria y throughput corresponden a una unica H100 80 GB con 12 peticiones de replay; no se han publicado resultados con otros lotes o hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-FP8-SmoothQuant
- Checkpoint base: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365
- Pagina del proyecto Innata-0: https://baai-eai.github.io/innata-0/
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.30254
- Repositorio de inferencia: https://github.com/baai-eai/innata-framework-inference
- Documentacion de cuantizacion: https://github.com/baai-eai/innata-framework-inference/blob/0316af8e3efefcf91bbc82d45c94f3a37d9b31c4/docs/quantization.md
- Recibo de evaluacion agregado: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-FP8-SmoothQuant/blob/main/evaluation/robocasa-target50.json
- Checksums SHA256: https://huggingface.co/BAAI/Innata-0-WAM-RoboCasa365-FP8-SmoothQuant/blob/main/SHA256SUMS
- VAE de Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
