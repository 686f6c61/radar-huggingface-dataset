# JCMODEL/Moss-Frame

## Resumen

Moss-Frame 1.0 es un checkpoint de generacion de imagenes texto-a-imagen en formato INT8 de 5,41 GB, desarrollado por el usuario JCMODEL como un ajuste fino (finetune) del modelo base OpenMOSS-Team/MOSS-Image-SFT. Su propuesta principal es ofrecer generacion en solo 4 pasos de muestreo con un unico checkpoint capaz de cubrir estilos muy dispares: fotografia natural, retrato cinematografico, anime 2D, ilustracion fantastica y paisaje en tinta aguada.

El modelo esta empaquetado especificamente para ComfyUI y se distribuye junto con un workflow JSON listo para arrastrar en la interfaz. El repositorio incluye tres componentes: el modelo de difusion en INT8, un codificador de texto Qwen 3.5 de 9B tambien cuantizado en INT8 y un VAE derivado de Flux 2. La relevancia actual radica en que reduce el coste computacional de la inferencia (4 pasos, CFG 1.0) manteniendo una amplia versatilidad estilistica en un unico archivo de pesos.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; no hay datos disponibles sobre arquitectura interna detallada, composicion del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (checkpoint principal y codificador de texto) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del checkpoint de difusion | 5,41 GB (INT8) |
| Tamano del repositorio | 15,4 GB |
| Modelo base | OpenMOSS-Team/MOSS-Image-SFT |
| Pasos de muestreo recomendados | 4 |
| CFG recomendado | 1.0 |
| Sampler / scheduler | Euler / simple |
| Codificador de texto | Qwen 3.5 9B INT8 (`qwen3.5_9b_int8_convrot.safetensors`) |
| VAE | `flux2-vae_small.safetensors` |

## Arquitectura y entrenamiento

Moss-Frame 1.0 es un ajuste fino del modelo OpenMOSS-Team/MOSS-Image-SFT, un modelo de difusion para generacion texto-a-imagen. El autor no publica detalles sobre la arquitectura interna (tipo de UNet o DiT, numero de bloques, dimensiones de atencion) ni sobre el proceso de entrenamiento (numero de tokens, dataset, uso de RLHF o DPO). Lo que si se documenta es el pipeline de inferencia: el modelo funciona con 4 pasos de muestreo, CFG 1.0, sampler Euler y scheduler simple, lo que indica un modelo destilado o entrenado especificamente para pocos pasos.

La innovacion practica mas destacable es el empaquetado: el checkpoint de difusion, el codificador de texto y el VAE estan cuantizados a INT8 y preparados para cargarse directamente en ComfyUI. El control de estilo se realiza mediante prefijos en el prompt (por ejemplo, "Anime-style illustration, flat 2D animation look..." o "An ink-wash painting on textured paper..."), lo que sugiere que el finetune se ha orientado a la adherencia a descriptores de estilo al inicio del prompt. No hay informacion sobre tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de imagenes texto-a-imagen en 4 pasos de muestreo con CFG 1.0.
- Cobertura de multiples estilos en un unico checkpoint: fotografia natural, retrato cinematografico, paisaje fotografico, anime 2D plano, anime 2.5D, anime simple, CG 3D estilizado, ilustracion pictorica y tinta aguada.
- Control de estilo mediante prefijos en el prompt (frases de apertura que dirigen el medio, la iluminacion o el acabado).
- Generacion de medios mixtos: permite especificar que elementos del prompt sean dibujados y cuales fotograficos (por ejemplo, personaje anime 2D sobre fondo fotografico).
- Renderizado de texto dentro de la imagen (el ejemplo de la model card incluye un cartel de neon con la palabra "OPEN").
- Integracion nativa con ComfyUI mediante workflow JSON incluido en el repositorio.
- No hay informacion disponible sobre soporte de tool calling, agentes, vision de entrada, audio ni modo de razonamiento (no aplica a un modelo de difusion).

## Casos de uso

- Generacion rapida de bocetos en ComfyUI: con 4 pasos y CFG 1.0, el modelo permite iterar prompts en segundos en una GPU de consumo, lo que lo hace adecuado para exploracion creativa y prototipado visual.
- Ilustracion de personajes de anime para proyectos indie: el checkpoint cubre anime 2D plano, 2.5D y simple con un mismo archivo, evitando cambiar de modelo segun el acabado deseado.
- Retratos cinematograficos y fotografia editorial: los ejemplos de la model card muestran retratos con iluminacion de interior y luz de ventana, utiles para moodboards y referencias de direccion de arte.
- Paisajes y escenarios para videojuegos o narrativa visual: la capacidad de tinta aguada y pintura pictorica permite generar fondos estilizados para juegos o libros.
- Composicion de medios mixtos: al poder mezclar un personaje dibujado con un fondo fotografico en el mismo prompt, sirve para portadas, carteles y material promocional con estetica collage.
- Generacion de imagenes con texto integrado: el ejemplo del cartel de neon "OPEN" sugiere utilidad para mockups de rotulos, carteles y escenas con letreria sencilla.
- Despliegue en entornos con VRAM limitada: al estar cuantizado en INT8 y ocupar 5,41 GB el checkpoint de difusion, puede ejecutarse en GPUs de consumo con 12-16 GB de VRAM junto con el codificador de texto y el VAE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de difusion INT8 ocupa 5,41 GB; sumando el codificador de texto Qwen 3.5 9B INT8 y el VAE, se estima un requisito total en torno a 12-16 GB de VRAM, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la documentacion; por tamano de los pesos, encajan GPUs de consumo de gama alta (RTX 4090, RTX 3090) y GPUs profesionales (A100, H100) con margen amplio.
- Cabe en GPU de consumo: previsiblemente si en modelos con 16 GB o mas de VRAM; no hay confirmacion oficial.
- Opciones de despliegue: ComfyUI (soporte nativo con workflow JSON incluido). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponibles; el autor solo indica que la generacion se completa en 4 pasos, sin cifras de tiempo por imagen.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Moss-Frame 1.0 que permitan una comparativa cuantitativa fiable con alternativas como Flux, SDXL o los modelos de la familia MOSS-Image. La unica referencia documentada es el modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moss-Frame 1.0 (JCMODEL) | no disponible | no disponible | no disponible | no disponible | Hugging Face, INT8, ComfyUI |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- El modelo es un finetune comunitario con 0 descargas y 17 likes en el momento de la consulta; no hay evidencia publica de validacion extensa ni de estabilidad en produccion.
- No se documentan sesgos conocidos, pero al ser un modelo de difusion entrenado sobre datos no descritos, son previsibles sesgos de representacion y de estilo.
- Riesgo de alucinacion visual: como cualquier modelo texto-a-imagen, puede generar anatomias incorrectas, texto ilegible o incoherencias en escenas complejas; la model card solo muestra ejemplos seleccionados.
- El soporte multilingue no esta documentado; los ejemplos de prompt estan en ingles y no hay evidencia de buen rendimiento en castellano.
- El modelo esta orientado a ComfyUI; no se documentan integraciones con otras herramientas (Diffusers, Automatic1111, APIs).
- La cuantizacion INT8 puede degradar la calidad respecto al modelo base en FP16/BF16; no hay comparativas publicadas.
- No hay informacion sobre resolucion nativa de entrenamiento, relacion de aspecto soportada ni limites de longitud del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JCMODEL/Moss-Frame
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Checkpoint de difusion INT8: https://huggingface.co/JCMODEL/Moss-Frame/resolve/main/moss-frame-v1.0-int8-4step.safetensors
- Codificador de texto: https://huggingface.co/JCMODEL/Moss-Frame/resolve/main/text_encoders/qwen3.5_9b_int8_convrot.safetensors
- VAE: https://huggingface.co/JCMODEL/Moss-Frame/resolve/main/vae/flux2-vae_small.safetensors
- Workflow de ComfyUI: https://huggingface.co/JCMODEL/Moss-Frame/resolve/main/workflows/moss-frame-v1.0-t2i.json
- Demo online mencionada por el autor: https://duckgpu.com/
