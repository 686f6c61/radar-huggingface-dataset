# Nekodeus/neko-korean5-flux2-4b-v1

## Resumen

Neko Korean5 es un LoRA de personaje (character LoRA) para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B, desarrollado por el usuario Nekodeus. El adaptador se ha entrenado especificamente para generar imagenes del actor surcoreano Song Joong-ki mediante el token de activacion `korean5`, que debe incluirse en el prompt para invocar la identidad aprendida. Se enmarca dentro del conjunto "Korean Top-10", una coleccion de LoRAs de personajes coreanos del mismo autor.

Tecnicamente se trata de un adaptador de bajo rango (network dim y alpha de 16) entrenado sobre el checkpoint base FLUX.2-klein-base-4B, un modelo de difusion de aproximadamente 4000 millones de parametros que emplea un text encoder Qwen3-4B. El entrenamiento se realizo con 30 imagenes curadas del actor, verificadas facialmente con OpenCV, y un total de 2000 pasos sobre buckets de 512 y 768 pixeles.

Su relevancia es acotada: es un artefacto muy especializado para generacion de retratos de una celebridad concreta, util para quien quiera reproducir esa identidad visual en pipelines de FLUX.2-4B, pero no un modelo generalista. La licencia Apache 2.0 del adaptador no exime de las consideraciones sobre derechos de imagen de la persona representada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text encoder Qwen3-4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el modelo base se entreno con cuantizacion de 8 bits; el LoRA se distribuye en fp16 |
| Idiomas soportados | no disponible (los prompts se documentan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato diffusers/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (dim 16, alpha 16) aplicado sobre FLUX.2-klein-base-4B, un transformer de difusion para texto-a-imagen. El text encoder del modelo base es Qwen3-4B. El entrenamiento se llevo a cabo con la herramienta ostris ai-toolkit bajo la arquitectura `flux2_klein_4b`, sobre buckets de resolucion 512 y 768, durante 2000 pasos, con learning rate 1e-4, optimizador AdamW8bit, batch size 1 y precision fp16 con gradient checkpointing y base cuantizada a 8 bits, ejecutado en una GPU T4 en Kaggle.

El dataset consta de 30 imagenes curadas de Song Joong-ki, verificadas con OpenCV para asegurar la presencia del rostro y etiquetadas con un caption uniforme del tipo "a photo of korean5 person". El dataset publico asociado es `nekodeus/korean-top10-v2`, en la subcarpeta `korean5/`. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa, al tratarse de un adaptador de difusion y no de un modelo de lenguaje.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por la identidad del actor Song Joong-ki mediante el token `korean5`.
- Reproduccion de retratos y escenas con la cara aprendida, segun la documentacion del autor ("portrait photo, studio lighting").
- Integracion en pipelines diffusers y ComfyUI de FLUX.2-4B.
- Composicion de prompts con estilo, iluminacion y escena libres, manteniendo la identidad del personaje.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no documentadas; los ejemplos usan ingles.

## Casos de uso

- Generacion de retratos de estudio: usar `korean5 Song Joong-ki, portrait photo, studio lighting` para producir imagenes de retrato con iluminacion controlada, aprovechando la identidad aprendida del actor.
- Pruebas de concepto de personajes en produccion audiovisual: generar storyboards o referencias visuales de un personaje concreto antes de rodar, de forma rapida y local.
- Creacion de contenido editorial ilustrativo: acompanar articulos o fichas sobre el actor con imagenes generadas coherentes con su apariencia.
- Prototipado de avatares y mascotas digitales: emplear la identidad como base para experimentar con variaciones de estilo dentro de un pipeline FLUX.2-4B.
- Investigacion sobre LoRA de identidad: servir como ejemplo reproducible de entrenamiento de character LoRA (30 imagenes, 2000 pasos, rango 16) para estudiar el efecto del dataset y los hiperparametros.
- Composicion en flujos ComfyUI: integrar el adaptador en grafos de generacion por lotes para producir variaciones de escena manteniendo el rostro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa muy poco (repo de 0.0 GB segun Hugging Face; pesos en fp16 de rango 16), pero requiere cargar el modelo base FLUX.2-klein-base-4B para inferir.
- VRAM estimada: no disponible de forma oficial; el modelo base de ~4B en fp16 requiere del orden de varios GB, y en 8 bits se reduce notablemente. El autor entreno en una T4 con base cuantizada a 8 bits, lo que sugiere viabilidad en GPUs de gama media.
- GPU recomendadas: T4 (validada por el autor para entrenamiento), RTX 4090 y A100/H100 para mayor throughput; no hay cifras oficiales de latencia.
- Cabe en GPU de consumo: probablemente si, en funcion de la cuantizacion del modelo base; no confirmado con datos.
- Opciones de despliegue: diffusers y ComfyUI, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko Korean5 (este) | LoRA de personaje | FLUX.2-klein-base-4B (~4B) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Otros LoRA del set Korean Top-10 (Nekodeus) | LoRA de personaje | FLUX.2-klein-base-4B | no disponible | Apache 2.0 | Hugging Face |
| LoRA de personaje genericos para FLUX | LoRA de personaje | FLUX.2-klein-base-4B | no disponible | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de personaje de una celebridad real: su uso puede vulnerar derechos de imagen o publicidad de Song Joong-ki, independientemente de la licencia Apache 2.0 del artefacto.
- Dataset muy pequeno (30 imagenes) y captions uniformes, lo que puede limitar la variedad de poses, angulos y expresiones y favorecer sobreajuste.
- Riesgo de generar representaciones inexactas o estereotipadas del rostro por la baja cobertura del dataset.
- No hay datos de benchmarks ni evaluaciones objetivas de fidelidad o calidad.
- Idiomas soportados no documentados; los ejemplos estan en ingles.
- Repo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Requiere el modelo base FLUX.2-klein-base-4B y su text encoder Qwen3-4B; no funciona de forma autonoma.
- El contenido generado debe revisarse por posibles alucinaciones visuales (artefactos, rasgos distorsionados) antes de usarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean5-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
