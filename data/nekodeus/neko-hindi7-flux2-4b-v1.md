# Nekodeus/neko-hindi7-flux2-4b-v1

## Resumen

neko-hindi7-flux2-4b-v1 es un LoRA de personaje (character LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B y publicado por el usuario Nekodeus en Hugging Face. Su proposito concreto es reproducir la identidad facial de un actor hindi identificado mediante el token disparador `hindi7`, de modo que el modelo base genere retratos coherentes de esa persona a partir de una descripcion textual.

El adaptador se entrena con 49 imagenes curadas y verificadas facialmente con OpenCV, con un pie de foto uniforme, y se distribuye bajo licencia Apache 2.0 en formato diffusers, ocupando aproximadamente 0,1 GB en el repositorio. Forma parte del conjunto "Hindi Top-10" del autor, cuyo dataset publico es nekodeus/hindi-top10-v2.

Su relevancia practica es acotada pero clara: permite personalizacion de identidad sobre un modelo de difusion de 4B de parametros con un coste de entrenamiento bajo (2000 pasos en una GPU T4 de Kaggle), lo que lo convierte en un ejemplo reproducible de fine-tuning de personajes con recursos economicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (encoder de texto Qwen3-4B) |
| Parametros totales | No disponible (adaptador LoRA; dimension de red 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con base cuantizada a 8 bits y fp16; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos diffusers (adaptador LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo (dimension de red 16, alpha 16) acoplado a FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen de 4B de parametros que emplea un encoder de texto Qwen3-4B. El entrenamiento se realizo con la herramienta ostris ai-toolkit (arquitectura `flux2_klein_4b`) en una GPU T4 de Kaggle, con 2000 pasos, resoluciones en buckets de 512 y 768, tasa de aprendizaje 1e-4, optimizador AdamW8bit, tamano de batch 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits.

El dataset consta de 49 imagenes del actor, filtradas con verificacion facial mediante OpenCV y etiquetadas con un pie de foto uniforme ("a photo of hindi7 person"). No se documenta el numero de tokens de entrenamiento (no aplica en difusion), ni si hubo tecnicas de regularizacion adicionales, ni la composicion completa del dataset mas alla de la referencia al subconjunto `hindi7/` de nekodeus/hindi-top10-v2. El repositorio incluye imagenes de muestra del conjunto de entrenamiento en la carpeta `samples/`.

## Capacidades

- Generacion de imagenes de retrato del actor hindi identificado por el token `hindi7` a partir de prompts de texto.
- Personalizacion de identidad facial sobre el modelo base FLUX.2-klein-base-4B.
- Composicion con el modelo base para escenas, iluminacion y estilos descritos en el prompt (el ejemplo de la model card usa "portrait photo, studio lighting").
- Compatibilidad con pipelines diffusers y ComfyUI para FLUX.2-4B.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No se documentan modos especiales (thinking, vision, audio) porque el modelo es exclusivamente texto-a-imagen.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `hindi7` junto con descripciones de escena e iluminacion para producir variaciones de retrato del actor manteniendo la identidad facial, gracias al entrenamiento especifico sobre 49 imagenes verificadas.
- Creacion de material promocional o fan art: integrar el LoRA en un pipeline diffusers o ComfyUI para generar imagenes tematicas del actor en distintos estilos visuales.
- Prototipado de personajes para narrativa visual: emplear el adaptador como base para storyboards o ilustraciones de personajes con identidad fija.
- Experimentacion academica en personalizacion de modelos de difusion: el repositorio documenta hiperparametros completos (2000 pasos, lr 1e-4, dim/alpha 16, AdamW8bit) y el dataset publico, lo que permite reproducir el entrenamiento en una T4.
- Evaluacion de tecnicas de curacion de dataset: el uso de verificacion facial con OpenCV y pies de foto uniformes sirve como referencia metodologica para otros LoRA de personaje.
- Composicion con el modelo base para pruebas de concepto de generacion texto-a-imagen de 4B: el LoRA se carga sobre FLUX.2-klein-base-4B y permite comparar resultados con y sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B de parametros y el adaptador ocupa 0,1 GB, por lo que la VRAM dependera de la precision y del pipeline de FLUX.2-4B empleado.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizo en una NVIDIA T4 con base cuantizada a 8 bits y fp16.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el entrenamiento en T4 sugiere que la inferencia con cuantizacion es viable en GPUs de gama media, pero no se documentan requisitos concretos.
- Opciones de despliegue: pipelines diffusers y ComfyUI para FLUX.2-4B, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-hindi7-flux2-4b-v1 | LoRA sobre base 4B (dim/alpha 16) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (Nekodeus) |
| black-forest-labs/FLUX.2-klein-base-4B | 4B (modelo base) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros LoRA de personaje del set Hindi Top-10 | LoRA sobre base 4B | No disponible | Sin benchmarks publicados | Apache 2.0 (segun el autor) | Dataset nekodeus/hindi-top10-v2 |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA de identidad facial, la fidelidad dependera del dataset de 49 imagenes y puede degradarse fuera de las condiciones de esas imagenes.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo puede generar rasgos faciales inconsistentes o artefactos si el prompt se aleja de las condiciones de entrenamiento (resoluciones 512/768, retratos).
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los ejemplos de la model card estan en ingles.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial del modelo base FLUX.2-klein-base-4B depende de su propia licencia, no detallada en esta ficha.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa; el entrenamiento se realizo con base cuantizada a 8 bits, lo que puede introducir diferencias frente a inferencia en precision completa; no hay benchmarks ni evaluaciones de calidad publicadas.
- Consideraciones de privacidad y derechos de imagen: el LoRA reproduce la identidad de una persona real (un actor hindi); su uso debe respetar derechos de imagen y normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi7-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): no se proporciona URL en la informacion disponible
