# lyle-mlengineer/kenyan-faces-sd15-lora

## Resumen

Kenyan faces SD15 LoRA es un adaptador LoRA para Stable Diffusion 1.5, entrenado con DreamBooth por el usuario lyle-mlengineer para generar retratos fotorrealistas de personas kenianas. El adaptador se aplica sobre el modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` y se activa mediante el token disparador `knyface`, que debe incluirse en el prompt para condicionar la generación hacia rasgos faciales kenianos.

El modelo resuelve un problema de representación: los modelos de difusión entrenados mayoritariamente con datos occidentales tienden a producir una diversidad limitada de fenotipos faciales. Este LoRA inyecta un sesgo hacia rostros kenianos a partir de un conjunto de 889 imágenes de entrenamiento (con 107 reservadas para validación), lo que permite a diseñadores e ilustradores generar retratos más representativos sin reentrenar el modelo base.

Técnicamente es un adaptador de bajo rango (rank 16) entrenado a 384 px durante 1500 pasos en una única GPU Tesla T4, con un tamaño de repositorio de 0,1 GB. Su relevancia es acotada: no es un modelo fundacional sino un ajuste fino de nicho, con licencia no especificada y sin benchmarks publicados, por lo que su evaluación debe hacerse de forma cualitativa sobre el conjunto de validación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (adaptador LoRA de rank 16; el modelo base SD 1.5 tiene ~860 M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen; limite practico de 77 tokens de prompt en SD 1.5) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp16; el modelo base admite fp16, fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (prompts en ingles en el ejemplo de la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos LoRA compatibles con `diffusers`; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con arquitectura UNet y codificador de texto CLIP. El entrenamiento se realizo con DreamBooth sobre el dataset `lyle-mlengineer/kenyan-celeb-faces`, compuesto por 889 imagenes de entrenamiento y 107 imagenes reservadas para validacion. Las imagenes se procesaron a 384 px de resolucion, lo que supone una resolucion de entrenamiento inferior a la nativa de SD 1.5 (512 px) y condiciona la nitidez de los detalles faciales finos.

La configuracion de entrenamiento incluye 1500 pasos, batch de 1 con acumulacion de gradientes de 4 (batch efectivo de 4), optimizador Adam de 8 bits, precision fp16, gradient checkpointing y una unica GPU Tesla T4. No se documentan en la informacion disponible el numero de tokens de texto, la composicion detallada del dataset, ni si se aplicaron tecnicas de regularizacion como prior preservation, RLHF o DPO. Tampoco se especifica la tasa de aprendizaje ni la semilla.

## Capacidades

- Generacion de imagenes fotorrealistas de rostros kenianos condicionada por el token `knyface`.
- Control mediante prompt de texto: iluminacion, distancia focal y encuadre (el ejemplo de la model card usa "soft window light, 50mm").
- Integracion con el ecosistema `diffusers` mediante `load_lora_weights` sobre el pipeline de Stable Diffusion 1.5.
- Compatibilidad con el resto de capacidades del modelo base: img2img, inpainting y control mediante adaptadores adicionales, aunque no se documenta su comportamiento combinado.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision ni audio: es un modelo de generacion de imagenes, no un modelo de lenguaje.
- Capacidad multilingue de prompts no documentada; el unico ejemplo disponible esta en ingles.
- No se documentan capacidades de personalizacion por identidad mas alla del token generico de etnia.

## Casos de uso

- Ilustracion editorial y diseño grafico: generar retratos de personas kenianas para articulos, portadas o material divulgativo donde se necesite representacion etnica coherente y no se disponga de banco de imagenes con licencia.
- Maquetas de casting y previsualizacion: producir bocetos de personajes kenianos para presentaciones de direccion de arte antes de contratar fotografia real, usando el token `knyface` junto con indicaciones de luz y optica.
- Prototipado de personajes en videojuegos o animacion: generar variaciones de rostros para explorar el diseño de personajes secundarios con rasgos kenianos, aprovechando la baja huella del adaptador (0,1 GB) para iterar rapido.
- Creacion de datasets sinteticos aumentados: usar el LoRA para ampliar conjuntos de imagenes de rostros kenianos con fines de aumento de datos, siempre que se etiquete explicitamente como contenido generado por IA.
- Pruebas de sesgo y representacion en pipelines de difusion: comparar la diversidad facial generada con y sin el adaptador para auditar el comportamiento del modelo base en distintos fenotipos.
- Docencia y talleres de fine-tuning: servir como ejemplo reproducible de DreamBooth con LoRA sobre SD 1.5 en hardware de gama media (una T4), dado que la configuracion completa esta documentada en la model card.
- Generacion de avatares ilustrados no identificables: crear retratos ficticios para perfiles o materiales de marca, respetando la restriccion de no representar personas reales identificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP score ni evaluaciones de similitud facial, y tampoco se aportan comparaciones con otros LoRA de retratos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa ~0,1 GB; el pipeline completo de Stable Diffusion 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM, con picos mayores si se usa fp32 o resoluciones superiores a 512 px.
- GPU recomendadas: Tesla T4 (la usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 y H100. Cualquier GPU con al menos 6 GB de VRAM puede ejecutar el pipeline en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060, RTX 2070, etc.). En GPUs con menos VRAM puede requerir `enable_attention_slicing` o `enable_model_cpu_offload`.
- Opciones de despliegue: `diffusers` (via `load_lora_weights`), Automatic1111 WebUI, ComfyUI, InvokeAI y Forge. No se documenta soporte nativo en vLLM ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En una T4, SD 1.5 a 512 px suele generar una imagen en el orden de pocos segundos por paso de muestreo, pero no se aportan mediciones del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kenyan-faces-sd15-lora | LoRA sobre SD 1.5 | rank 16 (~0,1 GB) | 512 px nativo, entrenado a 384 px | no disponible | Hugging Face, 20 descargas |
| Otros LoRA de retratos sobre SD 1.5 | LoRA sobre SD 1.5 | rank variable | 512 px | variable por autor | Amplia comunidad en Civitai y Hugging Face |
| Stable Diffusion 1.5 base | Difusion latente | ~860 M (UNet) | 512 px | CreativeML Open RAIL-M | Hugging Face, muy extendido |
| Stable Diffusion XL base | Difusion latente | ~3,5 B (UNet) | 1024 px | CreativeML Open RAIL++-M | Hugging Face, muy extendido |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoria, por lo que la comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador aprende los sesgos del dataset `kenyan-celeb-faces`, que no esta descrito en detalle; puede sobrerrepresentar ciertos fenotipos, edades o estilos de iluminacion presentes en las 889 imagenes de entrenamiento.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos inconsistentes, manos deformadas o artefactos en el rostro, especialmente a resoluciones superiores a la de entrenamiento (384 px).
- Limitacion de resolucion: el entrenamiento a 384 px puede producir perdida de detalle en primeros planos y texturas de piel si se genera a 512 px o mas.
- Limitacion de contexto: el prompt de SD 1.5 esta limitado a 77 tokens; descripciones largas se truncan.
- Restricciones de licencia: la licencia no esta especificada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido. Ademas, el modelo base SD 1.5 se distribuye bajo CreativeML Open RAIL-M, cuyas restricciones de uso se heredan.
- Uso prohibido por el autor: impersonar o representar a personas reales identificables, generar imagenes de individuos con nombre propio o cualquier uso que pueda confundirse con una fotografia real sin etiqueta de IA.
- Caveat para produccion: sin benchmarks ni evaluacion del conjunto de validacion, el rendimiento cualitativo debe validarse manualmente antes de integrarlo en un pipeline automatizado.
- Fecha de creacion futura (2026) en los metadatos del repositorio, lo que sugiere posibles inconsistencias en la informacion de la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyle-mlengineer/kenyan-faces-sd15-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/lyle-mlengineer/kenyan-celeb-faces
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Documentacion de `diffusers` para carga de LoRA: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
- Paper de LoRA (Low-Rank Adaptation): https://arxiv.org/abs/2106.09685
- Paper de DreamBooth: https://arxiv.org/abs/2208.12242
