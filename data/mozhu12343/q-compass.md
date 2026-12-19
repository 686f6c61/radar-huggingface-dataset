# mozhu12343/Q-Compass

## Resumen

Q-Compass es un adaptador LoRA sobre el modelo base Qwen3-VL-8B-Instruct, desarrollado por el autor mozhu12343 (con autores academicos Li, Zhang, Chen, Niu, Dong, Wu y Yan segun la citacion) y presentado en AAAI-27. Su proposito es la evaluacion de calidad de imagen percibida (Image Quality Assessment, IQA) sobre imagenes naturales, devolviendo una puntuacion entre 0 y 5 junto con una explicacion textual del score predicho. La tecnica propuesta en el articulo se denomina "Quality-Anchored Self-Distilled Policy Optimization".

El modelo se distribuye como adaptador PEFT (LoRA) de 0.3 GB que requiere descargar el base Qwen3-VL-8B-Instruct (vision-lenguaje de 8B parametros). El repositorio incluye un paquete Python (`q_compass`) con inferencia via vLLM 0.15.1 o Transformers, y un checkpoint especifico entrenado/destinado al testset de KonIQ. Es relevante porque combina un VLM grande con una cabeza de evaluacion de calidad entrenada mediante destilacion auto-supervisada y optimizacion de politica, un enfoque poco comun frente a los clasificadores CNN o regresores dedicados clasicos de IQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-VL-8B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible para el adaptador; base Qwen3-VL-8B-Instruct de ~8B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete fusiona pesos en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors + PEFT LoRA; checkpoint fusionado BF16 en cache (~17.5 GB) |

## Arquitectura y entrenamiento

Q-Compass no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a Qwen3-VL-8B-Instruct, un modelo vision-lenguaje de 8 mil millones de parametros. El adaptador se aplica sobre el base para especializarlo en evaluacion de calidad de imagen natural, produciendo una puntuacion numerica entre 0 y 5 y una justificacion textual (el modelo "explica el score predicho").

El metodo de entrenamiento, segun el titulo del paper, es "Quality-Anchored Self-Distilled Policy Optimization": una combinacion de destilacion auto-supervisada (probablemente usando el propio VLM como profesor) y optimizacion de politica anclada a la calidad. El checkpoint publicado se denomina `best_ckt_for_koniq_testset`, lo que sugiere entrenamiento o seleccion orientada al benchmark KonIQ-10k. No se dispone de detalles sobre numero de tokens, composicion del dataset, ni si se empleo RLHF/DPO en sentido estricto.

## Capacidades

- Evaluacion de calidad de imagen percibida (IQA) con puntuacion 0-5 (mayor es mejor).
- Generacion de explicacion textual del score predicho (justificacion en lenguaje natural).
- Procesamiento de imagenes en formatos JPEG, PNG, WebP, BMP y TIFF.
- Inferencia por lotes sobre carpetas (orden alfabetico, sin subcarpetas).
- Reintento con el modelo base y LoRA dinamico a media intensidad cuando el score no es valido.
- Soporte de backend vLLM 0.15.1 o Transformers (fallback).
- Capacidades heredadas del base Qwen3-VL-8B-Instruct (vision-lenguaje general) potencialmente disponibles, aunque no documentadas para este adaptador.

## Casos de uso

- Control de calidad en pipelines de generacion de imagenes: puntuar automaticamente salidas de modelos de difusion o GAN y filtrar las que queden por debajo de un umbral, usando la explicacion textual para diagnosticar artefactos.
- Curaduria de datasets de vision: evaluar y priorizar imagenes de un corpus (p. ej. KonIQ, fotos de producto) segun su calidad percibida antes de entrenar otros modelos.
- Monitorizacion de calidad en camaras o sistemas de captura: procesar lotes de fotos y detectar degradaciones (desenfoque, ruido, compresion) a partir del score y la justificacion.
- Investigacion en IQA: comparar el comportamiento del VLM-LoRA frente a metricas clasicas (BRISQUE, NIQE, MUSIQ) sobre el testset de KonIQ.
- Filtrado en plataformas UGC: priorizar o descartar imagenes subidas por usuarios en funcion de su calidad percibida.
- Analisis de compresion y transmision: evaluar el impacto perceptual de distintos codecs o bitrates pasando imagenes por el modelo y comparando scores.
- Generacion de informes explicables de calidad: aprovechar la respuesta textual para auditar por que una imagen recibe una puntuacion baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint fusionado en BF16 ocupa aproximadamente 17.5 GB en disco; en inferencia se requiere VRAM suficiente para Qwen3-VL-8B en BF16 (del orden de 16-18 GB), mas overhead de vLLM.
- GPU recomendadas: A100, H100, L40S o similares con >=24 GB de VRAM para el backend vLLM de referencia.
- Cabe en GPU consumer: potencialmente en RTX 4090 (24 GB) con BF16; en GPUs de 12-16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: vLLM 0.15.1 (backend de referencia) y Transformers (fallback automatico con los mismos pesos BF16 fusionados).
- Latencia y throughput: no disponibles. El proceso vLLM se cierra tras la primera pasada; para lotes se recomienda pasar una carpeta para compartir un lanzamiento del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q-Compass (este) | LoRA sobre 8B | no disponible | IQA + explicacion | no disponible | HF (adaptador) |
| Qwen3-VL-8B-Instruct | ~8B | no disponible | Vision-lenguaje general | no disponible | HF |
| MUSIQ (IQA clasico) | no disponible | no aplica | IQA sin explicacion | no disponible | TensorFlow Hub |
| BRISQUE / NIQE | no aplica | no aplica | IQA sin explicacion | no disponible | OpenCV / librerias |

No se dispone de datos comparativos de rendimiento entre Q-Compass y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado especificamente para el testset de KonIQ; su generalizacion a otros dominios de imagen (medicas, satelite, sinteticas) no esta documentada.
- Idioma limitado a ingles; la explicacion textual y el comportamiento multilingue no estan garantizados.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion en la explicacion textual del score, al ser generada por un VLM.
- Requiere fusionar pesos en FP32 y cachear BF16 (~17.5 GB extra), lo que implica coste de almacenamiento y tiempo de primera ejecucion.
- El proceso vLLM se cierra tras la primera pasada; en inferencia de una sola imagen hay overhead de arranque.
- Dependencia de version concreta de vLLM (0.15.1) para el backend de referencia.
- El adaptador no es un modelo autonomo: requiere descargar Qwen3-VL-8B-Instruct.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/mozhu12343/Q-Compass
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: https://arxiv.org/abs/2612.14195
- GitHub: https://github.com/mozhu1/Q-Compass
- Demo source: https://huggingface.co/mozhu12343/Q-Compass/tree/main/demo
- Checkpoint KonIQ: https://huggingface.co/mozhu12343/Q-Compass/tree/main/best_ckt_for_koniq_testset
