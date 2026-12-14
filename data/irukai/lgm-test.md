# Irukai/LGM-test

## Resumen

LGM (Large Multi-View Gaussian Model) es un modelo de generacion de contenido 3D a partir de una o varias imagenes de entrada, desarrollado originalmente por el equipo de investigación del paper "LGM: Large Multi-View Gaussian Model for High-Resolution 3D Content Creation" (arXiv:2402.05054). El repositorio `Irukai/LGM-test` es una reempaquetado del pipeline completo de LGM en formato `diffusers`, que encapsula tanto el modelo de difusion multivista (ImageDream-IPMV) como el modulo de reconstruccion basado en Gaussian Splatting 3D. El autor del reempaquetado es el usuario Irukai, y se distribuye como recurso didactico para el curso "ML for 3D" de Hugging Face.

El modelo resuelve el problema de generar representaciones 3D de alta resolucion (nubes de puntos gaussianas 3D) a partir de imagenes 2D, sin necesidad de un proceso de optimizacion por escena como en enfoques previos tipo NeRF o SDS. Su relevancia radica en que combina difusion multivista con un decoder de Gaussian Splatting entrenado de forma directa, lo que permite inferencia rapida (del orden de segundos) y salida en un formato 3D explicito y renderizable en tiempo real.

El repositorio contiene 941.672.900 parametros en pesos completos (aproximadamente 941,7 M) y ocupa 4,8 GB en el Hub. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni datos de entrenamiento en la model card proporcionada, ya que se trata de un modelo de vision 3D y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion multivista (ImageDream-IPMV) + decoder de Gaussian Splatting 3D |
| Parametros totales | 941.672.900 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |
| Pipeline | image-to-3d |
| Tamano del repositorio | 4,8 GB |
| Clase de pipeline | LGMFullPipeline |

## Arquitectura y entrenamiento

El pipeline completo integra dos componentes principales. El primero es un modelo de difusion multivista (ImageDream-IPMV) que, dada una imagen de entrada, genera multiples vistas consistentes del objeto desde angulos distintos. El segundo es el decoder de LGM, que toma esas vistas y produce directamente un conjunto de gaussianas 3D (posiciones, escalas, rotaciones, opacidades y colores SH) sin necesidad de optimizacion por escena. Esta combinacion permite pasar de una imagen 2D a una representacion 3D renderizable en un solo paso hacia adelante.

El paper original de LGM describe un entrenamiento asimetrico en el que el decoder de Gaussian Splatting se entrena sobre vistas multivista generadas por el modelo de difusion, lo que desacopla la calidad de la reconstruccion 3D de la calidad de las vistas sinteticas. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detalla si se empleo decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Generacion de representaciones 3D (Gaussian Splatting) a partir de una o varias imagenes 2D de entrada.
- Pipeline image-to-3d completo: incluye difusion multivista y reconstruccion 3D en un solo objeto `LGMFullPipeline`.
- Salida en formato de nubes de puntos gaussianas 3D renderizables en tiempo real.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- Capacidades multilingues no aplicables (modelo de vision).
- No dispone de modo thinking, vision por lenguaje, audio ni otras capacidades multimodales mas alla de la entrada de imagen y salida 3D.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de un concepto 2D o una foto de referencia, el pipeline genera una malla gaussiana 3D que puede exportarse e integrarse en motores como Unity o Unreal para previsualizacion.
- Reconstruccion 3D para comercio electronico: generar modelos 3D de productos a partir de fotografias, utiles para vistas interactivas en tiendas online sin necesidad de escaneo dedicado.
- Docencia en cursos de vision 3D y aprendizaje automatico: el repositorio se distribuye explicitamente como recurso para el curso "ML for 3D" de Hugging Face, permitiendo a estudiantes ejecutar un pipeline completo de image-to-3d.
- Generacion de contenido para realidad aumentada: crear modelos 3D ligeros (gaussianas) que se renderizan eficientemente en dispositivos moviles para experiencias AR.
- Investigacion en Gaussian Splatting: servir como baseline reproducible para comparar tecnicas de reconstruccion 3D a partir de imagenes unicas o multiples.
- Creacion de datasets sinteticos 3D: generar variaciones 3D de objetos a partir de imagenes para aumentar datos de entrenamiento en tareas de vision 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (4,8 GB) sugiere que los pesos en fp32 o fp16 requieren al menos entre 5 y 10 GB de VRAM, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamano del modelo, es probable que quepa en GPUs consumer de gama alta (RTX 3090, RTX 4090) y en GPUs de datacenter (A100, H100), pero no se especifica.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: al estar empaquetado como pipeline de `diffusers` (`LGMFullPipeline`), el despliegue se realiza mediante la libreria `diffusers` de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Se puede mencionar que el pipeline se basa en LGM (ashawkey/LGM) e ImageDream-IPMV (ashawkey/imagedream-ipmv-diffusers), pero no se aportan metricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Irukai/LGM-test | 941,7 M | no aplicable | MIT | Hugging Face |
| ashawkey/LGM (original) | no disponible | no aplicable | no disponible | Hugging Face |
| ashawkey/imagedream-ipmv-diffusers | no disponible | no aplicable | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de vision 3D, no de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en el sentido de LLM, ni limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial, pero se recomienda verificar las licencias de los componentes subyacentes (LGM e ImageDream-IPMV) antes de explotacion comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en una fecha futura (2026-12-14) segun los metadatos, lo que sugiere que es un artefacto de prueba o didactico sin validacion comunitaria.
- No se proporcionan garantias de calidad de reconstruccion 3D, ni metricas de error geometrico o perceptual.
- El pipeline depende de `diffusers` y de la clase `LGMFullPipeline`, lo que puede requerir versiones especificas de la libreria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Irukai/LGM-test
- Modelo LGM original: https://huggingface.co/ashawkey/LGM
- Modelo de difusion multivista ImageDream-IPMV: https://huggingface.co/ashawkey/imagedream-ipmv-diffusers
- Paper LGM (arXiv): https://huggingface.co/papers/2402.05054
- Curso ML for 3D: https://huggingface.co/learn/ml-for-3d-course
