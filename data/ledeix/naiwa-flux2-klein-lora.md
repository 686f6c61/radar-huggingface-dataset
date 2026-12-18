# ledeix/naiwa-flux2-klein-lora

## Resumen

`ledeix/naiwa-flux2-klein-lora` es un adaptador LoRA entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B` para edicion de imagenes por instruccion en lenguaje natural, orientado especificamente a editar las expresiones y poses de una mascota concreta (la rana "Naiwa", 奶蛙). El usuario introduce una imagen del personaje y una instruccion textual, y el modelo devuelve una version editada que modifica expresion y accion manteniendo, en la medida de lo posible, personaje, ropa, props y escenario.

El repositorio contiene unicamente los pesos LoRA (unos 193 MB por checkpoint, 0,4 GB en total), no el modelo completo: requiere cargar primero el base de 4B parametros (~16 GB en bfloat16) y aplicar el adaptador encima mediante `diffusers` (>=0,43.0), `transformers` (>=4.57) y `peft` (>=0.17). Se publica con pipeline `image-to-image`, sin licencia ni idiomas declarados en la ficha de Hugging Face.

Su relevancia practica es acotada pero clara: demuestra un flujo completo de fine-tuning LoRA sobre FLUX.2 Klein para edicion por instruccion con un dominio cerrado y seis plantillas de prompt validadas, con scripts de inferencia y demo Gradio listos para desplegar en una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion FLUX.2 Klein (base `black-forest-labs/FLUX.2-klein-base-4B`) |
| Parametros totales | No disponible (el LoRA pesa ~193 MB por checkpoint; el base tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de imagen; ventana de texto del encoder no especificada) |
| Tipos de cuantizacion | No disponible (el autor usa bfloat16 en el base; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (prompts de ejemplo en chino) |
| Licencia | No disponible en el repo del LoRA; el base se declara Apache-2.0 en la model card |
| Formato de pesos | `safetensors` (`pytorch_lora_weights.safetensors`, checkpoints 1500 y 2000) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre el transformer de FLUX.2 Klein, un modelo de difusion texto-a-imagen / imagen-a-imagen de 4B parametros de Black Forest Labs. El pipeline de inferencia es `Flux2KleinPipeline` de `diffusers`, con `guidance_scale=4.0` (CFG activo, por lo que cada paso ejecuta dos veces el transformer) y 50 pasos de muestreo por defecto (28 pasos como alternativa mas rapida).

El entrenamiento se realizo sobre un dataset propio de imagenes de la rana Naiwa en formato cuadrado 768x768 con fondo blanco, con seis instrucciones estandar de edicion (risa, risa con lagrimas, llanto, pensativo, sin palabras y sorpresa). El autor indica que el checkpoint-2000 es el recomendado por tener el loss mas bajo en validacion y test, seguido del checkpoint-1500. No se documentan el numero de tokens, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje ni si hubo etapas de refinamiento adicionales. Tampoco se especifican innovaciones tecnicas mas alla del propio flujo LoRA + CFG.

## Capacidades

- Edicion de imagenes por instruccion en lenguaje natural (pipeline `image-to-image`).
- Edicion localizada de expresiones faciales y poses manteniendo identidad del personaje, ropa, props y escenario.
- Seis plantillas de prompt validadas para las expresiones: risa, risa con lagrimas, llanto, pensativo, sin palabras y sorpresa.
- Acepta instrucciones personalizadas en texto libre, aunque el autor advierte que el rendimiento optimo se obtiene con las seis instrucciones de entrenamiento o parafrasis cercanas.
- Control de la intensidad del adaptador mediante `lora_scale` (rango recomendado 0,5-1,0).
- Posibilidad de fusionar el LoRA en el base (`fuse_lora`) para eliminar la sobrecarga de inferencia y distribuir un modelo unico.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision adicional, audio ni modo thinking.

## Casos de uso

- Generacion de stickers y packs de expresiones: a partir de una ilustracion base del personaje se generan las seis variantes de expresion en una sola ejecucion del script, produciendo un set coherente de stickers para mensajeria.
- Edicion interactiva en una demo web: el script Gradio incluido expone un desplegable con las seis expresiones, campo de prompt libre, semilla y numero de pasos, lo que permite a un usuario no tecnico generar variantes desde el navegador.
- Prototipado de personajes para narrativa o videojuegos: se edita la expresion de un personaje 2D manteniendo diseno y vestuario, util para previsualizar estados de animo antes de encargar arte final.
- Automatizacion de contenido para redes: un pipeline por lotes puede generar variantes de una misma mascota para publicaciones o respuestas, con control de semilla para reproducibilidad.
- Prueba de concepto de fine-tuning LoRA sobre FLUX.2 Klein: el repositorio sirve como referencia reproducible de entrenamiento, carga de adaptador, ajuste de escala y fusion en el base para equipos que quieran replicar el flujo con otro personaje.
- Servicio interno de edicion de imagenes: el ejemplo con `queue()` y `server_name="0.0.0.0"` permite desplegar una cola serializada en una unica GPU de 24 GB para peticiones concurrentes moderadas.
- Evaluacion comparativa de checkpoints: los dos checkpoints publicados (1500 y 2000) permiten medir el efecto del sobreentrenamiento en la fidelidad al personaje y en la calidad de la edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es de inferencia: aproximadamente 30 segundos por imagen a 768x768 y 50 pasos en una RTX 6000D (Blackwell). Con 28 pasos la velocidad casi se duplica a costa de algo menos de detalle. No hay metricas objetivas de calidad (FID, CLIP, similitud de identidad, etc.).

## Requisitos de hardware

- VRAM en GPU completa: aproximadamente 18 GB medidos por el autor; cabe en tarjetas de 24 GB (RTX 3090, RTX 4090, A10).
- Modo de bajo consumo: `enable_model_cpu_offload()` reduce el requisito a unos 12 GB de VRAM, con penalizacion de latencia por el trasiego CPU-GPU.
- Base en bfloat16: el modelo base ocupa unos 16 GB; el LoRA anade ~193 MB.
- GPUs recomendadas: RTX 4090, RTX 3090, A10, RTX 6000D (Blackwell). Las GPU Blackwell (RTX 50, RTX 6000) requieren CUDA 12.8 o superior (cu128/cu130).
- Despliegue: `diffusers` >=0,43.0 con `Flux2KleinPipeline`, `transformers` >=4.57, `peft` >=0.17, `accelerate`, `safetensors` y `pillow`; Python 3.10 o superior. Demo opcional con Gradio y cola serializada (`queue(max_size=8)`).
- Latencia y throughput: ~30 s/imagen a 768x768 y 50 pasos en RTX 6000D; con 28 pasos, aproximadamente la mitad. CFG activo (guidance 4.0) implica dos pasadas del transformer por paso.
- No se documentan soporte en llama.cpp, Ollama, vLLM ni TGI, al ser un modelo de difusion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ledeix/naiwa-flux2-klein-lora` | LoRA de edicion por instruccion sobre FLUX.2 Klein | LoRA ~193 MB sobre base 4B | Entrenado a 768x768 | No disponible (base Apache-2.0) | Hugging Face, 0 descargas |
| `black-forest-labs/FLUX.2-klein-base-4B` | Modelo base de difusion texto/imagen-a-imagen | 4B | No especificada en la informacion | Apache-2.0 | Hugging Face |
| FLUX.1 Kontext (dev) | Edicion por instruccion | No disponible en la informacion | No disponible | No comercial (dev) | Hugging Face |
| OmniGen2 / Qwen-Image-Edit | Edicion por instruccion multimodal | No disponible en la informacion | No disponible | Variable segun variante | Hugging Face |

La comparativa se limita a categoria y tipo de adaptador: no hay datos publicados de benchmarks que permitan contrastar calidad de edicion, fidelidad de identidad ni latencia frente a alternativas. El LoRA esta especializado en un unico personaje y seis expresiones, por lo que no es directamente comparable con modelos de edicion generalistas.

## Limitaciones y advertencias

- Dominio muy cerrado: entrenado solo con imagenes de la rana Naiwa, fondo blanco, un unico personaje centrado y 768x768. Con fondos complejos, multiples personajes u otras resoluciones el rendimiento no esta garantizado ni evaluado.
- Riesgo de deriva de identidad: aunque el objetivo es preservar personaje, ropa, props y escenario, no se aportan metricas objetivas de fidelidad; el autor solo reporta evaluacion cualitativa.
- Prompt sensible: el mejor resultado se obtiene con las seis instrucciones de entrenamiento o parafrasis muy cercanas; instrucciones libres pueden degradar la calidad.
- Idiomas: los prompts de ejemplo estan en chino y no se declaran idiomas soportados; el comportamiento con instrucciones en castellano no esta documentado.
- Licencia del LoRA no declarada en el repositorio; el base se indica como Apache-2.0, pero la ausencia de licencia explicita en el adaptador es un riesgo para uso comercial en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- CFG activo duplica el coste por paso; el modo de bajo VRAM con offload incrementa notablemente la latencia.
- La fusion del LoRA en el base elimina la posibilidad de ajustar la escala o desactivar el adaptador.
- No se documentan sesgos, comportamiento con contenido sensible ni politicas de seguridad del adaptador.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ledeix/naiwa-flux2-klein-lora
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- PyTorch (instalacion CUDA): https://pytorch.org
- Espejo de Hugging Face para descargas: https://hf-mirror.com
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
