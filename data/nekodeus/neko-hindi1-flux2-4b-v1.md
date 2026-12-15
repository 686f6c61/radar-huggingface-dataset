# Nekodeus/neko-hindi1-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi1-flux2-4b-v1` es un LoRA de personaje (character LoRA) para generacion de imagen texto-a-imagen, entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, que emplea un codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Hindi Top-10", orientado a reproducir rostros de celebridades indias mediante un token disparador. El LoRA concreto corresponde a la identidad `hindi1`, asociada a Shah Rukh Khan.

El artefacto no es un modelo completo, sino un adaptador de bajo rango (rango 16) que se carga junto al modelo base mediante `diffusers` o ComfyUI. Se entreno con 52 imagenes curadas y verificadas facialmente con OpenCV, en 2000 pasos, con resoluciones en buckets de 512 y 768, sobre una GPU T4 en Kaggle usando `ostris ai-toolkit` con la arquitectura `flux2_klein_4b`.

Su relevancia es acotada: se trata de un adaptador experimental con 0 descargas y 0 likes en el momento de la consulta, de licencia Apache 2.0, y cuyo uso practico depende por completo de la disponibilidad del modelo base FLUX.2-klein-base-4B y de las consideraciones legales sobre generacion de imagenes de personas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.2-klein-4B; codificador de texto Qwen3-4B |
| Parametros totales | No disponible (el LoRA tiene rango 16 y alpha 16; no se indica el numero de parametros del adaptador) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el entrenamiento uso base en fp16 con cuantizacion de 8 bits |
| Idiomas soportados | No disponible (el disparador es `hindi1`; no se especifican idiomas de prompt) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente; libreria `diffusers`, compatible con ComfyUI |
| Modelo base | black-forest-labs/FLUX.2-klein-base-4B |
| Token disparador | `hindi1` |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre el modelo de difusion FLUX.2-klein-base-4B. El modelo base utiliza un codificador de texto Qwen3-4B, lo que condiciona los prompts mediante representaciones de un LLM de 4.000 millones de parametros. El LoRA se entreno con la arquitectura `flux2_klein_4b` de `ostris ai-toolkit`.

El entrenamiento se realizo en una GPU T4 (Kaggle) con 2000 pasos, batch 1, tasa de aprendizaje 1e-4, optimizador AdamW8bit, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Las imagenes se procesaron en buckets de resolucion 512 y 768. El dataset consta de 52 imagenes curadas de Shah Rukh Khan, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi1 person`). El dataset publico asociado es `nekodeus/hindi-top10-v2`, subcarpeta `hindi1/`. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token disparador `hindi1`.
- Reproduccion de la identidad facial de Shah Rukh Khan en retratos y escenas generadas.
- Integracion con pipelines `diffusers` y ComfyUI para FLUX.2-4B.
- Control de estilo mediante prompts de texto (por ejemplo, iluminacion de estudio, fotografia de retrato).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.
- Capacidades multilingues: no disponibles; el unico token documentado es `hindi1`.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `hindi1` junto a descripciones de escena para obtener variaciones de un mismo rostro en distintos encuadres, aprovechando que el LoRA fija la identidad entrenada.
- Prototipado de arte conceptual para proyectos audiovisuales: generar bocetos de personaje con una identidad concreta antes de producir assets finales, siempre que se cuente con derechos de imagen.
- Pruebas de pipelines de difusion con LoRA: validar la carga de adaptadores de rango 16 sobre FLUX.2-4B en `diffusers` o ComfyUI y medir el impacto en latencia y calidad.
- Experimentacion academica sobre personalizacion de modelos generativos: estudiar como un dataset pequeno (52 imagenes) y un caption uniforme afectan a la fidelidad de identidad en LoRA de rango 16.
- Generacion de material de estilo fotografico: combinar `hindi1` con prompts de iluminacion y camara para explorar variaciones esteticas de un retrato.
- Evaluacion de sesgos y riesgos en modelos de difusion: usar el adaptador como caso de estudio para medir la facilidad con la que un LoRA pequeno reproduce identidades reales y las implicaciones eticas asociadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base FLUX.2-klein-base-4B (4.000 millones de parametros) y de la precision de carga.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en una NVIDIA T4 con fp16 y cuantizacion de 8 bits del modelo base.
- Cabe en GPU de consumo: no confirmado; el entrenamiento en T4 sugiere que la inferencia con cuantizacion podria ser viable en GPUs de gama media, pero no hay datos publicados.
- Opciones de despliegue: `diffusers` y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi1-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | No disponible (rango 16) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| FLUX.2-klein-base-4B | Modelo base de difusion texto-a-imagen | 4.000 millones (Qwen3-4B como codificador de texto) | No disponible | No disponible en la informacion | Hugging Face (black-forest-labs) |
| Otros LoRA del conjunto Hindi Top-10 | LoRA de personaje sobre FLUX.2-4B | No disponible | No disponible | No disponible | Dataset `nekodeus/hindi-top10-v2` |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento con 52 imagenes de una unica persona puede producir sobreajuste a las condiciones de esas imagenes (iluminacion, angulos, expresiones).
- Riesgo de alucinacion: propio de los modelos de difusion; el LoRA puede generar rasgos faciales inconsistentes fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el caption de entrenamiento es generico (`a photo of hindi1 person`), lo que puede limitar el control fino sobre atributos.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el uso del modelo base FLUX.2-klein-base-4B puede estar sujeto a su propia licencia, no detallada aqui.
- Caveat legal importante: la generacion de imagenes de personas reales identificables (Shah Rukh Khan) puede vulnerar derechos de imagen y normativas de deepfakes en distintas jurisdicciones; el uso comercial requiere verificacion legal.
- El repositorio figura con 0.0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar subidos o que el artefacto es experimental.
- No hay benchmarks ni evaluaciones de calidad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi1-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `flux2_klein_4b`)
