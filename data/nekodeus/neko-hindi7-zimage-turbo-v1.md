# Nekodeus/neko-hindi7-zimage-turbo-v1

## Resumen

`neko-hindi7-zimage-turbo-v1` es un LoRA de personaje (character LoRA) publicado por el usuario Nekodeus sobre el modelo base de generacion de imagen `Tongyi-MAI/Z-Image-Turbo`. Su funcion es fijar la identidad de un actor hindi concreto mediante el token disparador `hindi7`, de modo que el modelo base pueda generar retratos y escenas coherentes de esa persona sin necesidad de reentrenar el modelo completo. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

El LoRA se entreno con 49 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi7 person`), durante 2000 pasos con dimension y alpha de red de 16, learning rate de 1e-4 y precision fp16 con cuantizacion de 8 bits sobre una GPU T4 en Kaggle, usando la herramienta ostris ai-toolkit con arquitectura `zimage`.

Es relevante porque ilustra el flujo habitual de personalizacion ligera de modelos texto-a-imagen: un adaptador de bajo rango que se integra en pipelines de diffusers o ComfyUI y que anade un concepto nuevo (una cara concreta) sin tocar los pesos del modelo base. La ficha se redacta a partir de la informacion disponible en la model card y en los metadatos de Hugging Face; muchos detalles tecnicos del modelo base no se detallan en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Tongyi-MAI/Z-Image-Turbo |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; dimension de red 16 y alpha 16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | Base entrenado en fp16 con cuantizacion de 8 bits y gradient checkpointing; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para diffusers (formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 16, alpha 16) aplicado sobre el modelo base `Tongyi-MAI/Z-Image-Turbo`, un modelo de difusion texto-a-imagen cuyos detalles arquitectonicos no se describen en el repositorio. El entrenamiento se realizo con la herramienta ostris ai-toolkit (arquitectura `zimage`) sobre una GPU T4 en Kaggle, con resoluciones en buckets de 512 y 768, 2000 pasos, learning rate de 1e-4, optimizador AdamW8bit con batch 1, precision fp16, gradient checkpointing y base cuantizado a 8 bits.

El dataset de entrenamiento esta formado por 49 imagenes curadas del actor, verificadas con OpenCV para asegurar la consistencia facial y etiquetadas con un caption uniforme (`a photo of hindi7 person`). Forma parte del conjunto Hindi Top-10, y el dataset publico asociado es `nekodeus/hindi-top10-v2`, en la subcarpeta `hindi7/`. No se documentan tecnicas de regularizacion, aumentos de datos, decodificacion especulativa ni otros metodos avanzados.

## Capacidades

- Generacion de imagenes fotorrealistas de un actor hindi concreto mediante el token disparador `hindi7`.
- Control de identidad facial consistente entre generaciones, al estar entrenado sobre imagenes verificadas con OpenCV.
- Integracion con pipelines de diffusers y ComfyUI sobre el modelo base Z-Image-Turbo.
- Personalizacion de retratos y escenas con prompts en ingles (el unico ejemplo documentado es `hindi7 Hindi actor, portrait photo, studio lighting`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; se trata de un modelo texto-a-imagen.

## Casos de uso

- Generacion de retratos de estudio consistentes: usar el token `hindi7` junto a indicaciones de iluminacion y encuadre para producir retratos del actor con identidad estable entre imagenes.
- Creacion de material de casting o book fotografico sintetico: generar variaciones de vestuario, fondo y expresion manteniendo la misma cara para previsualizar un personaje antes de un rodaje.
- Prototipado de storyboards con personaje recurrente: mantener la coherencia visual del actor a lo largo de varias escenas usando el mismo LoRA y prompt base.
- Pruebas de concepto en pipelines de ComfyUI: cargar el LoRA en un flujo de trabajo con Z-Image-Turbo para validar rapidamente la generacion de imagenes de personaje.
- Investigacion sobre personalizacion de modelos de difusion: reproducir el entrenamiento (49 imagenes, 2000 pasos, dim 16) como referencia para comparar tecnicas de LoRA de personaje.
- Generacion de imagenes para demostraciones o datasets sinteticos de investigacion, siempre que se respete la licencia Apache 2.0 y las consideraciones sobre derechos de imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA ocupa 0,1 GB, por lo que el requisito real de VRAM lo determina el modelo base Z-Image-Turbo, cuyos requisitos no se detallan en el repositorio.
- El entrenamiento se realizo en una GPU T4 (16 GB) con base cuantizado a 8 bits y gradient checkpointing, lo que indica que el ajuste es viable en GPUs de gama media con cuantizacion.
- No se especifican GPU recomendadas para inferencia (A100, H100, RTX 4090, etc.); no disponible.
- No se documenta si cabe en GPU de consumo ni en cuales; no disponible.
- Opciones de despliegue: pipelines de diffusers y ComfyUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables de otros LoRA de personaje sobre Z-Image-Turbo en la informacion proporcionada. La comparativa se limita a datos estructurales:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-hindi7-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | No disponible (repo 0,1 GB) | No aplica | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo base texto-a-imagen | No disponible | No aplica | No disponible en esta ficha | Hugging Face |
| Otros LoRA de personaje | LoRA | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA entrenado con 49 imagenes de una persona real, puede heredar sesgos del dataset y del modelo base.
- Riesgo de alucinacion: en generacion de imagen se traduce en artefactos faciales o deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento (resoluciones 512/768, retratos).
- Limitaciones de contexto o idioma: el caption de entrenamiento y el ejemplo de prompt estan en ingles; no hay datos sobre calidad con prompts en otros idiomas.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero la licencia del modelo base Z-Image-Turbo no se detalla en el repositorio y debe verificarse antes de uso comercial.
- Caveat importante: representa a una persona real; el uso comercial, difamatorio o de suplantacion puede vulnerar derechos de imagen y normativa aplicable, con independencia de la licencia del software.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por la comunidad.
- No se documentan metodos de cuantizacion para inferencia ni requisitos de VRAM del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi7-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi7/`)
- Muestras de entrenamiento: https://huggingface.co/Nekodeus/neko-hindi7-zimage-turbo-v1/tree/main/samples
