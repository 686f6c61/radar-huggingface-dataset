# leeju122/sd15-lora-r16-s1600-joseon

## Resumen

SD1.5 Joseon Painting Style LoRA (Sketch2Style) es un adaptador LoRA de bajo rango (r=16) entrenado sobre Stable Diffusion 1.5 para transferir el estilo de la pintura coreana de la dinastía Joseon a bocetos de entrada. Lo desarrolla el usuario leeju122 y se publica bajo licencia CreativeML OpenRAIL-M. El modelo resuelve el problema de la traducción de bocetos a estilo pictórico histórico: combinado con ControlNet scribble, convierte trazos a mano (líneas blancas sobre fondo negro) en imágenes con la estética de la pintura Joseon.

El adaptador se entrena sobre el dataset propio `leeju122/sketch2style-joseon` con el script `train_text_to_image_lora.py` de diffusers v0.43.0, a resolución 512 px, precisión fp16, learning rate 1e-4 con schedule coseno y batch efectivo de 4, ejecutado en GPU de Colab. El checkpoint publicado corresponde a la configuración `lora_r16_s1600` (rango 16, 1600 pasos).

Es relevante para desarrolladores que necesiten pipelines de estilización controlada de bocetos con un modelo ligero (adaptador de pocos MB sobre SD 1.5) y con métricas de evaluación publicadas frente a alternativas como pix2pix o SD+ControlNet sin LoRA. La ficha refleja únicamente la información disponible en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (adaptador LoRA r=16; el repo ocupa 0.0 GB según metadatos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión text-to-image, sin ventana de contexto de tokens) |
| Tipos de cuantizacion | fp16 en entrenamiento e inferencia según la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles (el prompt de instancia es en inglés: "joseon painting style") |
| Licencia | creativeml-openrail-m |
| Formato de pesos | pesos diffusers (lora); safetensors no confirmado en la información disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 que se inyecta en las capas del UNet de Stable Diffusion 1.5, manteniendo congelados los pesos base. La inferencia se realiza con `StableDiffusionControlNetPipeline` de diffusers, cargando `lllyasviel/control_v11p_sd15_scribble` como ControlNet y el LoRA mediante `load_lora_weights`. El prompt de instancia definido por el autor es "joseon painting style".

El entrenamiento se realizó con el script oficial `train_text_to_image_lora.py` de diffusers v0.43.0 sobre el dataset `leeju122/sketch2style-joseon`, a 512 px, fp16, learning rate 1e-4 con schedule coseno, batch efectivo 4 y 1600 pasos, en una GPU de Colab. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO (no aplicable a un modelo de difusión). Tampoco se detalla ninguna innovación técnica adicional más allá del uso combinado de ControlNet scribble y LoRA.

## Capacidades

- Generación de imágenes text-to-image condicionada por prompt y por un mapa de control (boceto).
- Transferencia de estilo pictórico Joseon sobre bocetos de líneas blancas sobre fondo negro (formato esperado por ControlNet scribble).
- Control estructural mediante ControlNet scribble, que preserva la composición del boceto de entrada.
- Ajuste de intensidad del LoRA mediante escala de peso (se reportan resultados a 0.4 y 0.7 además de 1.0).
- Integración con el ecosistema diffusers (`load_lora_weights`, pipelines estándar).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.
- Capacidades multilingües no documentadas; el prompt de instancia está en inglés.

## Casos de uso

- Estilización de bocetos de artista: un ilustrador sube un boceto a mano y obtiene una versión con estética de pintura Joseon, usando ControlNet scribble para conservar la composición y el LoRA para el estilo.
- Prototipado rápido de ilustraciones históricas: generación de variantes estilizadas de escenas (por ejemplo, un tigre bajo un pino) para libros, material didáctico o ambientación de videojuegos con temática coreana.
- Herramienta educativa de historia del arte: mostrar a estudiantes cómo un mismo trazo se transforma bajo el lenguaje visual de la pintura Joseon, comparando con la salida de SD+ControlNet sin LoRA.
- Pipeline de contenido para editorial: producir ilustraciones de acompañamiento con un estilo coherente y controlado por boceto, integrable en flujos de diffusers con lotes de imágenes.
- Investigación en transferencia de estilo: servir como referencia reproducible (configuración, dataset y métricas publicadas) para comparar métodos de estilización boceto-a-imagen frente a pix2pix.
- Generación de assets para mods o juegos indie: crear ilustraciones con estética histórica coreana a partir de bocetos de diseño, con control de la estructura mediante el mapa de control.
- Experimentación con ajuste de fuerza del LoRA: evaluar el compromiso entre fidelidad al estilo y fidelidad al contenido usando escalas 0.4/0.7/1.0, según los datos de la model card.

## Benchmarks y rendimiento

Resultados de evaluación en el test set publicados en la model card (KID ×1000; FID de referencia por tamaño reducido del test):

| Metodo | KID↓ | KID_std | FID↓ (referencia) | CLIP-style↑ | CLIP-content↑ | Edge-IoU↑ |
|---|---|---|---|---|---|---|
| pix2pix | 116.283 | 8.967 | 236.378 | 26.336 | 27.857 | 0.407 |
| SD+CN (sin LoRA) | 41.187 | 6.905 | 215.493 | 31.797 | 31.512 | 0.427 |
| SD+CN+lora_r16_s1600 | 34.797 | 4.717 | 202.424 | 31.319 | 30.781 | 0.424 |
| SD+CN+lora_r16_s1600@0.4 | 35.117 | 6.061 | 210.416 | 31.929 | 31.156 | 0.425 |
| SD+CN+lora_r16_s1600@0.7 | 34.15 | 6.612 | 203.626 | 31.858 | 31.068 | 0.416 |

El LoRA mejora el KID frente a SD+CN sin adaptador (34.797 frente a 41.187) y frente a pix2pix (116.283), a costa de una ligera reducción en CLIP-content y Edge-IoU. La escala 0.7 obtiene el mejor KID (34.15) y la 0.4 el mejor CLIP-style (31.929).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SD 1.5 en fp16, el pipeline completo (UNet + VAE + text encoder + ControlNet) requiere típicamente varios GB de VRAM, pero no se confirma en la información.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una GPU de Colab, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: diffusers (`StableDiffusionControlNetPipeline` + `load_lora_weights`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables o no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd15-lora-r16-s1600-joseon | LoRA de estilo + ControlNet scribble | SD 1.5 | 512 px | creativeml-openrail-m | Hugging Face |
| SD+CN (sin LoRA) | ControlNet scribble sin adaptador de estilo | SD 1.5 | 512 px | según modelo base | Hugging Face |
| pix2pix | Modelo imagen-a-imagen supervisado | no aplica | no disponible | no disponible | no disponible |

La comparación cuantitativa disponible es la de la tabla de benchmarks (KID, FID, CLIP-style, CLIP-content, Edge-IoU). No se dispone de comparación con otros LoRA de estilo Joseon en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: el estilo está limitado a la pintura Joseon; no es un modelo generalista de generación de imágenes.
- Requiere ControlNet scribble y un boceto en el formato esperado (líneas blancas sobre fondo negro); un uso incorrecto del mapa de control degrada el resultado.
- El test set es reducido, por lo que el FID es solo de referencia y las métricas pueden no ser robustas.
- El LoRA reduce ligeramente CLIP-content y Edge-IoU respecto a SD+CN sin adaptador, lo que puede implicar menor fidelidad al contenido del boceto.
- Idiomas soportados no documentados; el prompt de instancia está en inglés.
- Riesgo de sesgos y de alucinación visual no evaluado en la información disponible.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibición de usos dañinos según los términos de la licencia); conviene revisar las cláusulas antes de producción.
- Sin descargas ni likes en el momento de la consulta y repo de 0.0 GB según metadatos; verificar la integridad de los pesos antes de desplegar.
- No se documentan requisitos de hardware, latencia ni throughput para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeju122/sd15-lora-r16-s1600-joseon
- Dataset de entrenamiento: https://huggingface.co/datasets/leeju122/sketch2style-joseon
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- ControlNet scribble: https://huggingface.co/lllyasviel/control_v11p_sd15_scribble
- Script de entrenamiento (diffusers v0.43.0): https://github.com/huggingface/diffusers/tree/v0.43.0/examples/text_to_image
- Código del proyecto: https://github.com/ljlj-111/sketch2style
