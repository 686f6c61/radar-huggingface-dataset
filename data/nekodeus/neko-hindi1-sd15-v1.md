# Nekodeus/neko-hindi1-sd15-v1

## Resumen

`Nekodeus/neko-hindi1-sd15-v1` es un LoRA de personaje (adaptador de bajo rango) entrenado sobre el modelo base Stable Diffusion 1.5 para generar imagenes del actor indio Shah Rukh Khan. Lo publica el usuario Nekodeus dentro de un conjunto denominado "Hindi Top-10", en el que cada adaptador cubre una celebridad concreta mediante un token disparador (`hindi1`). El modelo resuelve el problema de reproducir de forma consistente el rostro y la apariencia de un personaje concreto en un pipeline text-to-image sin necesidad de reentrenar el modelo base completo.

Tecnicamente es un adaptador LoRA de dimension de red 8 y alpha 8, entrenado durante 1500 pasos a 512 px sobre 52 imagenes verificadas facialmente con OpenCV, con un pie de foto uniforme ("a photo of hindi1 person"). El repositorio no contiene pesos del modelo base, solo el adaptador en formato safetensors, y se distribuye bajo licencia Apache 2.0. Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para integrarse en flujos de diffusers o ComfyUI sobre SD 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet transformer de difusion) |
| Parametros totales | No disponible (adaptador LoRA; dimension de red 8, alpha 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolucion de entrenamiento 512 px) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite fp16 y cuantizaciones habituales de SD 1.5) |
| Idiomas soportados | No disponible (el prompt se interpreta en ingles en la practica; el token disparador es `hindi1`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi1.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusion latente con UNet y encoder de texto CLIP, a resolucion de 512 px. El LoRA emplea dimension de red 8 y alpha 8, lo que implica una inyeccion de bajo rango muy ligera en las capas del UNet. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline y sin tokens, con el script `train_network.py` de kohya-ss.

Los hiperparametros documentados son: 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precision fp16, gradient checkpointing y atencion sdpa. El dataset consta de 52 imagenes curadas del actor, verificadas con OpenCV para asegurar la presencia del rostro y etiquetadas con un pie de foto uniforme ("a photo of hindi1 person"). El conjunto publico de entrenamiento se referencia como `nekodeus/hindi-top10-v2`, subcarpeta `hindi1/`. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad de Shah Rukh Khan al invocar el token `hindi1`.
- Control de estilo y composicion mediante el prompt de texto (por ejemplo, "portrait photo, studio lighting").
- Integracion como adaptador sobre cualquier pipeline de Stable Diffusion 1.5 (diffusers, ComfyUI, Automatic1111 y similares).
- Aplicacion combinable con otros LoRA de SD 1.5 cargados simultaneamente, sujeto a los limites de la dimension de red.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.
- No dispone de capacidades de vision, audio ni modo "thinking".
- Capacidad multilingue no documentada; el prompt efectivo se redacta en ingles.

## Casos de uso

- Ilustracion de articulos y piezas editoriales sobre cine de Bollywood: el adaptador permite generar retratos estilizados del actor con coherencia facial usando el token `hindi1` y un prompt de estilo, sin depender de bancos de imagenes.
- Creacion de avatares y material promocional para proyectos de fans: con 512 px de resolucion de entrenamiento, el LoRA produce retratos adecuados para cabeceras, avatares y piezas de redes sociales.
- Prototipado rapido de conceptos visuales en estudios de diseno: al ser un LoRA ligero, se puede cargar y descargar en un pipeline SD 1.5 para explorar variaciones de vestuario, iluminacion y encuadre.
- Composicion de escenas con multiples LoRA: el adaptador se puede combinar con LoRA de estilo o de escenario en ComfyUI para generar escenas tematicas manteniendo la identidad del personaje.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio documenta hiperparametros completos (dim/alpha, lr, pasos, dataset) y publica el dataset, lo que lo convierte en un caso reproducible para estudiar el ajuste fino de LoRA de personajes.
- Generacion de variaciones para storyboards o previsualizacion cinematografica: util para equipos que necesiten bocetos rapidos de escenas con un actor concreto antes de producir material final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa unos pocos megabytes; el consumo real lo determina el modelo base SD 1.5. En fp16, SD 1.5 requiere aproximadamente 4 GB de VRAM para generar a 512x512; con cuantizacion (por ejemplo, fp16 con atencion eficiente o modelos en 8 bits) puede bajar a 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente. Una RTX 3060, RTX 4060, RTX 4090 o una A100/H100 funcionan sin problema; las GPU de datacenter solo aportan ventaja en throughput por lotes.
- Cabe en GPU de consumo: si, en tarjetas desde 4 GB de VRAM (GTX 1650 Super, RTX 3050, RTX 3060, RTX 4060, etc.) usando fp16 y resolucion 512x512.
- Opciones de despliegue: diffusers (StableDiffusionPipeline con `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge, InvokeAI y cualquier frontend compatible con LoRA de SD 1.5. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, del scheduler y del numero de pasos de muestreo (tipicamente 20-30 pasos para SD 1.5).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi1-sd15-v1 | LoRA de personaje sobre SD 1.5 | Adaptador dim 8 / alpha 8 | 512 px | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros LoRA de personajes SD 1.5 (p. ej. adaptadores de celebridades en Civitai/HF) | LoRA de personaje | Variable (dim 4-128) | 512 px | Variable, a menudo sin licencia explicita | Amplia disponibilidad |
| Stable Diffusion 1.5 base | Modelo text-to-image completo | ~860 M (UNet) + CLIP + VAE | 512 px | CreativeML OpenRAIL-M | Hugging Face, ampliamente disponible |
| SDXL + LoRA de personaje | Modelo base + adaptador | ~2,6 B (UNet) | 1024 px | CreativeML OpenRAIL++-M | Hugging Face |

El adaptador de Nekodeus es comparable en categoria a otros LoRA de personaje para SD 1.5, pero se distingue por documentar de forma completa los hiperparametros y publicar el dataset de entrenamiento. Frente a SDXL, ofrece menor resolucion nativa (512 px frente a 1024 px) y menor calidad de detalle, a cambio de requisitos de VRAM mucho menores. No se dispone de datos comparativos de rendimiento cuantitativo.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 52 imagenes de una unica persona, el adaptador puede reproducir sesgos de iluminacion, encuadre y expresion presentes en el dataset; la diversidad de poses y edades es limitada.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes o artefactos, especialmente fuera del dominio de retrato y a resoluciones distintas de 512 px.
- Limitaciones de contexto e idioma: el prompt efectivo se redacta en ingles; el token `hindi1` es el unico disparador documentado. No hay soporte multilingue verificado.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el modelo base SD 1.5 usa CreativeML OpenRAIL-M, con restricciones de uso; el uso comercial debe evaluarse contra ambas licencias. Ademas, la generacion de imagenes de personas reales puede tener implicaciones de derechos de imagen y publicidad que deben revisarse legalmente.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y no se ha validado de forma independiente; el tamano del repo es de 0.0 GB (solo el adaptador y muestras), por lo que es necesario descargar el modelo base por separado. La resolucion de 512 px limita la calidad para impresion o produccion de alta resolucion sin upscaling posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi1-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento (referenciado en la model card): `nekodeus/hindi-top10-v2`, subcarpeta `hindi1/` (no se proporciona URL directa en la informacion disponible)
- Repositorio de muestras: carpeta `samples/` dentro del repositorio de Hugging Face
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
