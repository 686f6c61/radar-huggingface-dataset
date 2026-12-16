# litert-community/WeVisOne-VL-2B

## Resumen

WeVisOne-VL-2B es un modelo de vision-lenguaje (VLM) desarrollado por WeChat Vision (Tencent) y construido sobre Qwen3-VL. Resuelve tareas de percepcion visual estructurada: deteccion de objetos, comprension de expresiones referenciales, point grounding, conteo de objetos y OCR, devolviendo las respuestas como texto estructurado con coordenadas codificadas en tokens `<0>` a `<1000>` (milesimas del ancho y alto de la imagen).

Este repositorio concreto, publicado por `litert-community`, es una conversion del modelo original a LiteRT-LM (formato `.litertlm`), orientada a inferencia on-device en moviles y equipos de escritorio. Incluye el codificador de vision, el adaptador de vision, el embedder de tokens y un decodificador de 28 capas, con dos variantes de cuantizacion: int8 (2,9 GB) y float16 (4,9 GB).

Su relevancia actual radica en que permite ejecutar un VLM especializado en grounding y deteccion directamente en dispositivos como Galaxy S26, Pixel 8a o Mac M4 Max, con latencias de primer token de 0,29 s en GPU de escritorio y 1,26 s en GPU movil, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3-VL: codificador de vision + adaptador + decodificador de 28 capas |
| Parametros totales | 2B (nominal); no se detalla el desglose exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta) |
| Tipos de cuantizacion | int8 (decodificador y embedder) + float16 (vision y adaptador); float16 completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); repositorio de 17,4 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema Qwen3-VL: un codificador de vision procesa la imagen, un adaptador proyecta las representaciones visuales al espacio del modelo de lenguaje y un decodificador de 28 capas genera el texto estructurado. El modelo se ejecuta en LiteRT-LM con el tipo de modelo `fast_vlm`, configurado para una sola imagen por consulta y 2.048 tokens de contexto. Las activaciones del decodificador son float16 por defecto en GPU y float32 en el codificador de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a LiteRT-LM se realizo con litert-torch 0.10.0 para LiteRT-LM 0.18.1. La innovacion tecnica destacable es la representacion de coordenadas como tokens de texto (`<0>` a `<1000>`) en milesimas de la dimension de la imagen, lo que permite grounding de puntos y cajas sin cabeceras de deteccion separadas. Cabe senalar que los archivos `.litertlm` no incluyen el decodificador de pixeles de 9,5M parametros del modelo original, por lo que no realizan segmentacion ni matting.

## Capacidades

- Deteccion de objetos con cajas delimitadoras en formato de texto estructurado.
- Comprension de expresiones referenciales (referring-expression comprehension).
- Point grounding: localizacion de puntos concretos en la imagen.
- Conteo de objetos.
- OCR (reconocimiento optico de caracteres).
- Generacion de texto y respuesta a preguntas sobre imagenes (image-text-to-text).
- Salida estructurada con tokens de coordenadas `<0>` a `<1000>`.
- Ejecucion on-device en moviles y equipos de escritorio mediante LiteRT-LM.
- No soporta segmentacion ni matting (requieren el decodificador de pixeles ausente).

## Casos de uso

- **Deteccion de objetos en movil sin conexion**: el modelo permite localizar objetos en una foto directamente en el dispositivo, con latencias de 1,26 s al primer token en Galaxy S26 GPU, util para aplicaciones de accesibilidad o inventario en campo sin cobertura.
- **OCR en documentos y carteles**: extrae texto de imagenes en el propio telefono, adecuado para digitalizacion de recibos o lectura de senales en entornos sin red.
- **Conteo de objetos en imagenes**: responde a consultas del tipo "cuantos coches hay" devolviendo el conteo, aplicable a control de aforo o analisis de inventario visual.
- **Referencia visual conversacional**: dado un enunciado como "el camion junto al edificio", devuelve la caja correspondiente, util en asistentes que deben senalar elementos en pantalla.
- **Point grounding para interfaces**: localiza puntos exactos en una imagen para tareas de automatizacion de UI o verificacion de elementos graficos.
- **Procesamiento de imagenes en Mac de escritorio**: con 113,3 tokens por segundo en M4 Max GPU (variante int8), es viable procesar lotes de imagenes en local para anotacion asistida o preetiquetado de datasets.
- **Pipelines de vision en dispositivos con recursos limitados**: la variante int8 cabe en 2,70 GB de memoria en Galaxy S26, permitiendo integrar un VLM en apps Android de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona mediciones de latencia y memoria:

| Dispositivo | Variante | Primer token | Tokens/s | Memoria pico |
|---|---|---|---|---|
| Galaxy S26 (GPU) | int8 | 1,26 s | 21,1 | 2,70 GB |
| Galaxy S26 (GPU) | float16 | 1,54 s | 12,9 | 6,86–6,90 GB |
| Pixel 8a (CPU) | int8 | 13,58 s | 8,0 | no disponible |
| Mac M4 Max (GPU) | int8 | 0,29 s | 113,3 | 3,85 GB |
| Mac M4 Max (GPU) | float16 | 0,30 s | 81,4 | 8,0 GB |
| Mac M4 Max (CPU) | int8 | 4,64 s | 26,8 | no disponible |
| Mac M4 Max (CPU) | float16 | 4,85 s | 12,6 | no disponible |

En cuanto a fidelidad frente al modelo original PyTorch: de 44 puntos en 29 preguntas de test, la variante float16 reproduce 35 en Galaxy S26 GPU y la int8 reproduce 28.

## Requisitos de hardware

- **VRAM/memoria**: int8 ocupa 2,70 GB en Galaxy S26 GPU y 3,85 GB en Mac M4 Max GPU; float16 requiere 6,86–6,90 GB en Galaxy S26 GPU y 8,0 GB en Mac M4 Max GPU.
- **GPU recomendadas**: Galaxy S26 (GPU), Mac M4 Max (GPU). En Pixel 8a (8 GB) solo se ejecuto la variante int8 en CPU; en su GPU el script de medicion detuvo la creacion del motor por memoria libre insuficiente.
- **Consumer GPU**: la variante int8 cabe en dispositivos moviles de gama alta con 8 GB o mas; la float16 no se inicio en el Pixel 8a de 8 GB.
- **Opciones de despliegue**: LiteRT-LM 0.18.1 (`litert-lm run`), con backends `--backend gpu|cpu` y `--vision-backend gpu|cpu`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: ver tabla de benchmarks; el preprocesado de imagen debe hacerse manualmente (EXIF transpose + resize a 512x512 con filtro BICUBIC de Pillow) para que las coordenadas sean correctas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeVisOne-VL-2B (LiteRT-LM, este repo) | 2B | 2.048 tokens | `.litertlm` (int8 / float16) | Apache 2.0 | Hugging Face |
| tencent/WeVisOne-VL-2B (original) | 2B | no disponible | PyTorch | Apache 2.0 | Hugging Face |
| Qwen3-VL (base arquitectonica) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No realiza segmentacion ni matting: esos casos requieren el decodificador de pixeles de 9,5M parametros del modelo original, ausente en los `.litertlm`.
- Contexto limitado a 2.048 tokens para prompt y respuesta, insuficiente para conversaciones largas o imagenes multiples.
- Procesa una sola imagen por consulta (`fast_vlm`).
- El preprocesado es critico: ni Pillow ni LiteRT-LM aplican la orientacion EXIF; hay que hacer EXIF transpose y resize a 512x512 con BICUBIC manualmente. Otros filtros de resize (Catmull-Rom de stb, escalado de Android) produjeron respuestas divergentes en pruebas (coincidencia de 9/29 en Mac GPU y 1/29 en Mac CPU con un build int8 que declaraba activaciones float32).
- En CPU, las coordenadas de la variante int8 varian unos milesimas entre ejecuciones.
- Las mediciones de la variante int8 se realizaron antes del 2026-11-10 sobre archivos anteriores; no se han repetido sobre el archivo actual (mismos pesos).
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `tencent/WeVisOne-VL-2B`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/WeVisOne-VL-2B
- Modelo base: https://huggingface.co/tencent/WeVisOne-VL-2B
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Imagen de ejemplo (NASA KSC-08pd3809): https://images-assets.nasa.gov/image/KSC-08pd3809/KSC-08pd3809~orig.jpg
