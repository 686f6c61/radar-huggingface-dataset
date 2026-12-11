# Nekodeus/neko-korean1-flux2-4b-v1

## Resumen
Neko Korean1 es un LoRA de personaje para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B, desarrollado por el usuario Nekodeus. El adaptador permite generar imagenes del actor surcoreano Hyun Bin mediante el token de activacion `korean1`, que se incorpora en el prompt junto con la descripcion deseada. Se trata de un ajuste fino ligero (network dim/alpha 16) sobre un modelo base de 4B parametros, no de un modelo completo.

El modelo resuelve un problema muy concreto: la generacion consistente de un rostro concreto (un personaje publico) sin necesidad de reentrenar el modelo base ni de grandes recursos. Al ser un LoRA, se carga sobre FLUX.2-klein-base-4B y se puede combinar con el pipeline de diffusers o ComfyUI. Su relevancia es acotada: es un artefacto de nicho para generacion de personajes, util para demostrar tecnicas de personalizacion de modelos de difusion.

La informacion disponible es escasa: el repositorio tiene 0.0 GB y no se publican resultados de benchmarks, idiomas soportados ni detalles sobre el dataset base mas alla de las 27 imagenes de entrenamiento. La licencia declarada es Apache 2.0, pero conviene verificar las condiciones del modelo base antes de un uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text encoder Qwen3-4B) |
| Parametros totales | No disponible (el LoRA usa dim/alpha 16; el base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, no de contexto textual) |
| Tipos de cuantizacion | fp16, 8-bit (usados en entrenamiento); cuantizaciones del base no especificadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; libreria diffusers) |

## Arquitectura y entrenamiento
El adaptador es un LoRA entrenado sobre FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen de 4B parametros que emplea un text encoder Qwen3-4B. El entrenamiento se realizo con ostris ai-toolkit (arquitectura `flux2_klein_4b`) sobre una GPU T4 en Kaggle, con buckets de resolucion 512/768, 2000 pasos, network dim/alpha de 16/16, learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16 con gradient checkpointing y base cuantizada a 8 bits.

El dataset consta de 27 imagenes curadas de Hyun Bin, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme ("a photo of korean1 person"). Forma parte del conjunto Korean Top-10, con dataset publico en `nekodeus/korean-top10-v2` (subcarpeta `korean1/`). No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, algo esperable en un LoRA de difusion.

## Capacidades
- Generacion de imagenes texto-a-imagen del personaje Hyun Bin mediante el token `korean1`.
- Personalizacion de rostro consistente a partir de 27 imagenes de referencia.
- Integracion con pipelines diffusers y ComfyUI para FLUX.2-4B.
- Composicion de prompts con escenas, iluminacion y estilo (por ejemplo, "portrait photo, studio lighting").
- Combinable con otros LoRA del ecosistema FLUX.2, segun el pipeline empleado.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vision mas alla de la generacion de imagen.

## Casos de uso
- Generacion de retratos de personaje para prototipado: usar `korean1 Hyun Bin, portrait photo` para obtener variaciones consistentes del rostro en estudios de diseno.
- Creacion de storyboards o material conceptual: generar escenas con el personaje en distintos entornos e iluminaciones para previsualizar una produccion.
- Pruebas de personalizacion de modelos de difusion: servir como referencia tecnica de como un LoRA de dim 16 entrenado en 2000 pasos captura un rostro concreto.
- Demostraciones de pipelines diffusers/ComfyUI: ejemplo reproducible de carga de un LoRA de personaje sobre FLUX.2-4B.
- Experimentacion con el dataset Korean Top-10: comparar este adaptador con otros LoRA del mismo conjunto para evaluar consistencia facial.
- Investigacion sobre sesgos y representacion: analizar como un dataset pequeno y un caption uniforme afectan a la fidelidad y diversidad de la generacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El LoRA en si es ligero (dim/alpha 16), pero requiere cargar el modelo base FLUX.2-klein-base-4B para inferencia.
- Entrenamiento realizado en una GPU T4 con fp16, gradient checkpointing y base cuantizada a 8 bits, lo que indica que el ajuste es viable en GPUs de gama media.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 4B.
- GPU recomendadas: no disponibles de forma explicita; el entrenamiento se hizo en T4, por lo que GPUs con VRAM similar o superior son candidatas.
- Opciones de despliegue: diffusers y ComfyUI (mencionados en la model card); otras opciones no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko Korean1 (este LoRA) | LoRA sobre base 4B | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| FLUX.2-klein-base-4B (base) | 4B | No aplica | No disponible en esta ficha | Segun modelo base | Hugging Face |
| Otros LoRA de personaje del set Korean Top-10 | LoRA sobre base 4B | No aplica | No disponible | Apache 2.0 (segun repo) | Hugging Face |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Dataset muy pequeno (27 imagenes) y caption uniforme, lo que puede limitar la variedad de poses, expresiones y consistencia del rostro.
- Riesgo de sobreajuste al conjunto de entrenamiento y de generar imagenes poco diversas.
- Posible sesgo derivado de las imagenes seleccionadas y de la verificacion facial con OpenCV.
- Al ser un LoRA de un personaje publico, existen consideraciones eticas y legales sobre el uso de la imagen de una persona real; la licencia Apache 2.0 no cubre necesariamente los derechos de imagen.
- La licencia del modelo base FLUX.2-klein-base-4B debe verificarse por separado antes de uso comercial.
- No se documentan idiomas soportados ni limitaciones de contexto textual.
- El repositorio figura con 0.0 GB, por lo que la disponibilidad real de los pesos debe confirmarse.
- No hay benchmarks ni evaluaciones de calidad publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/Nekodeus/neko-korean1-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
