# Nekodeus/neko-tamil5-zimage-turbo-v1

## Resumen

`Nekodeus/neko-tamil5-zimage-turbo-v1` es un LoRA de personaje (character LoRA) para el modelo de difusion text-to-image `Tongyi-MAI/Z-Image-Turbo`, publicado por el usuario Nekodeus. Su funcion es fijar la identidad visual de un personaje concreto, denominado Vikram, activado mediante el token disparador `tamil5`, de modo que el modelo base genere retratos consistentes de esa persona a partir de prompts de texto.

El adaptador se entrena con 79 imagenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme (`a photo of tamil5 person`). Forma parte del conjunto "Tamil Top-10", cuyo dataset publico es `nekodeus/tamil-top10-v2` (subcarpeta `tamil5/`). El repositorio ocupa 0,1 GB e incluye imagenes de muestra del propio conjunto de entrenamiento.

Es relevante para desarrolladores que necesitan generar imagenes coherentes de un personaje especifico (retratos, ilustracion, storyboards) sin reentrenar el modelo base completo, aprovechando la infraestructura de `diffusers` y ComfyUI. La licencia declarada es Apache 2.0, heredada en la practica del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image; arquitectura del adaptador `zimage` segun ai-toolkit |
| Parametros totales | No disponible (adaptador LoRA; dimension de red 16, alpha 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits; cuantizaciones del LoRA no especificadas |
| Idiomas soportados | No disponible (prompts en texto; el caption de entrenamiento esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explicitamente; libreria `diffusers`, compatible con ComfyUI (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (dimension de red 16, alpha 16) acoplado al modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion para generacion de imagenes a partir de texto. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `zimage`) sobre una GPU T4 en Kaggle, con precision fp16, gradient checkpointing y base cuantizado a 8 bits.

Los hiperparametros documentados son: 2000 pasos, resolucion en buckets de 512 y 768, learning rate 1e-4, optimizador AdamW8bit, batch size 1. El dataset consta de 79 imagenes del personaje Vikram, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil5 person`). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion text-to-image de retratos y escenas del personaje Vikram mediante el token disparador `tamil5`.
- Consistencia de identidad facial del personaje a traves de prompts en lenguaje natural.
- Integracion con pipelines `diffusers` y con ComfyUI.
- Composicion con el resto de capacidades del modelo base `Z-Image-Turbo` (estilos, iluminacion, encuadre) siempre que se incluya el trigger.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un adaptador de generacion de imagenes.
- Capacidades multilingues no documentadas; el caption de entrenamiento esta en ingles.

## Casos de uso

- Retratos de personaje consistentes: generar retratos de Vikram con distintas iluminaciones y encuadres usando `tamil5 Vikram, portrait photo, studio lighting`, aprovechando que el LoRA fija la identidad facial.
- Storyboards y comics: mantener el mismo personaje a lo largo de varias viñetas generando cada escena con el trigger `tamil5`, lo que evita la deriva de identidad entre imagenes.
- Prototipado de personajes para videojuegos o animacion: producir hojas de personaje (turnarounds, expresiones) antes de modelar en 3D.
- Generacion de avatares y material promocional: crear variaciones de retrato para perfiles o campanas con un coste de inferencia bajo, al ser un adaptador pequeno (0,1 GB) sobre el modelo base.
- Pruebas de concepto de LoRA de personaje: servir como referencia reproducible para quien quiera entrenar adaptadores similares con ai-toolkit sobre Z-Image-Turbo, dado que se documentan todos los hiperparametros.
- Datasets y evaluacion de consistencia facial: al publicarse el dataset `nekodeus/tamil-top10-v2` y las muestras del entrenamiento, es util para investigar tecnicas de verificacion facial (OpenCV) aplicadas a LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,1 GB; el requisito real lo marca el modelo base `Z-Image-Turbo`, cuyo consumo no se detalla en la informacion proporcionada.
- GPU de entrenamiento documentada: NVIDIA T4 (Kaggle), con fp16, gradient checkpointing y base cuantizado a 8 bits.
- GPU recomendadas para inferencia: no disponible. Por el entrenamiento en T4 con cuantizacion de 8 bits, es razonable esperar que el modelo base funcione en GPUs de gama media, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: pipelines `diffusers` y ComfyUI (mencionados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni de otros LoRA de personaje comparables sobre Z-Image-Turbo.

## Limitaciones y advertencias

- Es un LoRA de un unico personaje (Vikram); fuera del token `tamil5` no aporta capacidades nuevas respecto al modelo base.
- El dataset de entrenamiento es pequeno (79 imagenes) y con un caption uniforme, lo que puede limitar la variedad de poses, expresiones y estilos.
- Riesgo de sobreajuste a las condiciones de las imagenes de entrenamiento (iluminacion, fondo, encuadre).
- Riesgo de alucinacion visual y de deriva de identidad si el prompt no incluye el trigger o si se combina con otros LoRA incompatibles.
- No hay informacion sobre sesgos demograficos ni sobre el rendimiento fuera del dominio de retratos.
- La licencia Apache 2.0 se declara para el adaptador, pero el uso comercial depende tambien de los terminos del modelo base `Tongyi-MAI/Z-Image-Turbo`, que no se detallan aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Las imagenes de muestra incluidas en `samples/` provienen del conjunto de entrenamiento, por lo que no constituyen una evaluacion independiente de generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil5-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2 (subcarpeta `tamil5/`)
- Muestras del entrenamiento: https://huggingface.co/Nekodeus/neko-tamil5-zimage-turbo-v1/tree/main/samples
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`), repositorio no enlazado en la informacion disponible
