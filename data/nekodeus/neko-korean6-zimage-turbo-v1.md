# Nekodeus/neko-korean6-zimage-turbo-v1

## Resumen

`Nekodeus/neko-korean6-zimage-turbo-v1` es un LoRA de personaje (character LoRA) entrenado sobre el modelo de difusion `Tongyi-MAI/Z-Image-Turbo`. Lo desarrolla el usuario Nekodeus y su funcion es fijar la identidad visual de la actriz surcoreana Song Hye-kyo en la generacion de imagenes texto-a-imagen, de modo que el modelo base reproduzca su rostro de forma consistente cuando se activa el token disparador `korean6`.

El adaptador se entrena con 43 imagenes curadas de la actriz, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of korean6 person`). Forma parte de un conjunto mayor denominado Korean Top-10, con el dataset publico `nekodeus/korean-top10-v2` en la subcarpeta `korean6/`.

Es relevante porque demuestra el flujo tipico de personalizacion de un modelo de difusion reciente (Z-Image-Turbo) mediante LoRA de bajo rango, con un coste de entrenamiento contenido: 2000 pasos sobre una unica GPU T4 en Kaggle. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen (Z-Image-Turbo) |
| Parametros totales | no disponible (solo se publica la dimension de red: dim 16, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; sin ventana de texto declarada) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se entreno con cuantizacion de 8 bits |
| Idiomas soportados | no disponible (los prompts de la model card estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (repositorio compatible con la libreria diffusers); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dim 16, alpha 16) inyectado en el modelo base `Tongyi-MAI/Z-Image-Turbo`, un generador texto-a-imagen. El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `zimage`) sobre buckets de 512 y 768 pixeles, durante 2000 pasos, con learning rate 1e-4, optimizador AdamW8bit, batch 1, precision fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. Todo el proceso se ejecuto en una GPU T4 en Kaggle.

El dataset consta de 43 imagenes de Song Hye-kyo verificadas con OpenCV y etiquetadas con un stub uniforme (`a photo of korean6 person`), sin descripciones ricas por imagen. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa; al tratarse de un adaptador de difusion, esas innovaciones no aplican.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada a la identidad de Song Hye-kyo mediante el token `korean6`.
- Reproduccion consistente de un rostro concreto en distintos prompts de retrato e iluminacion.
- Compatibilidad con pipelines de diffusers y ComfyUI para cargar el LoRA sobre Z-Image-Turbo.
- Control de estilo mediante prompt (por ejemplo, `portrait photo, studio lighting`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Retratos de personaje consistentes: usar `korean6 Song Hye-kyo, portrait photo` para generar variaciones de retrato manteniendo el mismo rostro entre imagenes.
- Pruebas de iluminacion y estilo: combinar el token con modificadores de luz (`studio lighting`, etc.) para explorar variantes esteticas sobre una identidad fija.
- Prototipado de personajes para narrativa visual: generar un elenco con identidad estable dentro de un proyecto de storyboard o comic, partiendo del conjunto Korean Top-10.
- Evaluacion de tecnicas LoRA: servir de referencia para estudiar como un adaptador de dim 16 y 2000 pasos captura una identidad con solo 43 imagenes.
- Integracion en ComfyUI: cargar el LoRA en un flujo de trabajo de ComfyUI para produccion de imagenes por lotes con el token activado.
- Dataset y reproducibilidad: reutilizar el dataset publico `nekodeus/korean-top10-v2` (subcarpeta `korean6/`) para reproducir o ampliar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del LoRA ocupa 0,1 GB; el requisito real de VRAM lo determina el modelo base Z-Image-Turbo, cuyo consumo no se especifica en la informacion disponible.
- Entrenamiento validado en una GPU T4 (Kaggle) con fp16, gradient checkpointing y base cuantizada a 8 bits.
- GPU recomendadas para inferencia: no disponibles de forma especifica; se puede asumir que requiere una GPU compatible con el modelo base Z-Image-Turbo (no confirmado).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: diffusers y ComfyUI (mencionados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean6-zimage-turbo-v1 | LoRA de personaje sobre Z-Image-Turbo | no disponible (dim 16/alpha 16) | no aplica | Apache 2.0 | Hugging Face |
| Otros LoRA de Korean Top-10 (mismo autor) | LoRA de personaje sobre Z-Image-Turbo | no disponible | no aplica | no disponible | dataset `nekodeus/korean-top10-v2` |
| Z-Image-Turbo (base) | Modelo de difusion texto-a-imagen | no disponible | no aplica | no disponible | `Tongyi-MAI/Z-Image-Turbo` |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero un LoRA entrenado con 43 imagenes de una unica persona puede sobrerrepresentar rasgos concretos y generalizar mal fuera de ese rostro.
- Riesgo de alucinacion visual: al ser un adaptador de difusion, puede generar rasgos faciales inconsistentes o artefactos cuando el token se combina con prompts alejados del dominio de entrenamiento.
- Limitacion de dataset: solo 43 imagenes y pies de foto uniformes, lo que reduce la variedad de poses y expresiones aprendidas.
- Limitaciones de idioma: no se declaran idiomas soportados; los ejemplos de prompt estan en ingles.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Z-Image-Turbo antes de desplegar en produccion.
- Caveat de produccion: el uso de la imagen de una persona real (Song Hye-kyo) puede implicar derechos de imagen y de publicidad no cubiertos por la licencia del software; es responsabilidad del usuario evaluar el uso legal.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean6-zimage-turbo-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Dataset de entrenamiento: `nekodeus/korean-top10-v2` (subcarpeta `korean6/`)
- Herramienta de entrenamiento: ostris ai-toolkit (arquitectura `zimage`)
- Muestras de entrenamiento: carpeta `samples/` del repositorio
