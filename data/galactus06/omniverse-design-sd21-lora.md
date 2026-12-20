# GALACTUS06/omniverse-design-sd21-lora

## Resumen

Omniverse Design Studio SD 2.1 LoRA es un adaptador de bajo rango (LoRA) de estilo compartido para Stable Diffusion 2.1 Base a 512 × 512, desarrollado por GALACTUS06 (OMNIVERSE Labs). No es un modelo generativo completo, sino un conjunto de pesos LoRA que se carga sobre el checkpoint base `sd2-community/stable-diffusion-2-1-base` para inducir un estilo visual concreto de diseno (fachadas arquitectonicas, fotografia de producto, estudios geometricos) activado mediante la palabra clave `omnilab`.

El adaptador se entrena con 116 imagenes, rango 8 y 320 pasos sobre una RTX 4090 Laptop usando ComfyUI 0.46.0 (TrainLoraNode). Se distribuye en dos variantes: una exportacion nativa de ComfyUI (`-comfy.safetensors`) y una conversion para Diffusers (`-diffusers.safetensors`) que conserva unicamente los modulos de atencion, proyeccion y feed-forward Linear, omitiendo los diffs de sesgo y adaptadores convolucionales para que `load_lora_weights` funcione.

Su relevancia es acotada: es un recurso pequeno, de nicho y con muy poca traccion (533 descargas, 1 like), pensado para investigacion, docencia y prototipado de estilo dentro del ecosistema SD 2.1, no para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 2.1 Base (UNet + VAE + text encoder CLIP, difusion latente) |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el checkpoint base SD 2.1 tiene ~865M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; limite de prompt de 77 tokens por seccion en SD 2.1 (el notebook del autor divide descripciones largas en bloques de 75 tokens de contenido) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | no disponible (prompts en texto; la model card solo muestra ejemplos en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (dos variantes: Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un LoRA de rango 8 aplicado sobre los modulos de atencion, proyeccion y feed-forward Linear del UNet de Stable Diffusion 2.1 Base. El entrenamiento se realizo con ComfyUI 0.46.0 mediante el nodo TrainLoraNode sobre una RTX 4090 Laptop, con 116 imagenes de entrenamiento a 512 × 512, 320 pasos y un checkpoint base que coincide con `v2-1_512-ema-pruned.safetensors`. No se documenta el dataset (composicion, origen ni si hubo filtrado), ni el uso de tecnicas como RLHF, DPO o regularizacion por clase.

La innovacion tecnica relevante es la doble exportacion: el archivo `-comfy.safetensors` conserva el resultado original del entrenador (incluyendo diffs de sesgo y adaptadores convolucionales), mientras que el archivo `-diffusers.safetensors` elimina esos componentes para garantizar compatibilidad con `load_lora_weights` de Diffusers. Esto implica que la salida no es identica entre ambas variantes: para reproducir el aspecto exacto de ComfyUI hay que usar el archivo `-comfy`. El autor publica el SHA-256 del archivo ComfyUI original (`2e246cd207fc9d64a83af20cd328bc366261d965efc4129cdeaee86e3a66791c`) para verificacion de integridad.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 × 512 sobre SD 2.1 Base con el estilo inducido por el trigger `omnilab`.
- Estilo orientado a diseno: fachadas arquitectonicas, estudios geometricos, fotografia de producto (el ejemplo de la model card es un anillo escultorico de oro rosa).
- Compatibilidad con pipelines Diffusers (`StableDiffusionPipeline` + `load_lora_weights`) y con ComfyUI.
- Ajuste de fuerza del adaptador (recomendado 0.85) y parametros de muestreo (24 pasos, CFG 6.5, DPM++ 2M Karras o Euler Ancestral).
- Soporte de prompts largos mediante troceado en secciones de 75 tokens de contenido en el notebook del autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de difusion puramente generativo de imagen.
- Capacidades multilingues: no disponibles; los ejemplos documentados estan en ingles.

## Casos de uso

- Prototipado de estilo arquitectonico: generar variaciones de fachadas y estudios geometricos con la palabra `omnilab` para explorar direcciones visuales antes de producir renders finales, aprovechando el sesgo del LoRA hacia paneles plegados y luz lateral calida.
- Fotografia de producto conceptual: crear imagenes de joyeria o articulos escultoricos (el ejemplo documentado es un anillo de oro rosa) para moodboards y presentaciones internas, con 24 pasos y CFG 6.5 como ajuste base.
- Docencia de difusion y LoRA: usar el notebook de Colab/Kaggle del autor para explicar como se entrena un LoRA de rango 8 con 116 imagenes y 320 pasos, y como se convierte una exportacion de ComfyUI a Diffusers.
- Integracion en Spaces de Hugging Face: cargar el archivo `-diffusers.safetensors` en un Space con `StableDiffusionPipeline` para demos publicas de estilo, dado que el adaptador es ligero y el repo ocupa 0.0 GB.
- Flujos locales en ComfyUI: emplear `-comfy.safetensors` dentro de un Design Studio local (Windows, macOS o Linux) para reproducir el aspecto exacto del entrenamiento, incluyendo los adaptadores convolucionales omitidos en la version Diffusers.
- Generacion por lotes con prompts largos: dividir descripciones extensas en bloques de 75 tokens de contenido y pasarlos todos al modelo, segun el flujo documentado en el notebook, para descripciones arquitectonicas detalladas.
- Investigacion comparativa de estilos: contrastar el LoRA de SD 2.1 con los companeros de SD 1.5 y SD3 del mismo autor para estudiar como cambia la fidelidad del estilo entre versiones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SD 2.1 Base a 512 × 512 en float16, el requisito practico viene determinado por el checkpoint base (tipicamente 4-8 GB en GPU consumer, aunque el autor no publica cifras).
- GPU recomendadas: no disponible; el entrenamiento se realizo en una RTX 4090 Laptop, lo que indica que el flujo de entrenamiento cabe en GPU consumer de gama alta.
- Cabe en GPU consumer: si, siempre que el checkpoint base SD 2.1 quepa; el adaptador en si es de tamano despreciable (repo de 0.0 GB).
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI (archivo `-comfy`), notebook de Colab/Kaggle del autor, y el paquete local `omniverse-design-studio-local`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omniverse Design SD 2.1 LoRA | LoRA de estilo | SD 2.1 Base | 512 × 512, prompt 77 tokens por seccion | OpenRAIL++-M | Hugging Face (533 descargas) |
| Omniverse Design SD 1.5 LoRA | LoRA de estilo | SD 1.5 | no disponible | no disponible | Hugging Face (mismo autor) |
| Omniverse Design SD3 LoRA | LoRA de estilo | SD3 | no disponible | no disponible | Hugging Face (mismo autor) |
| SD 2.1 Base (sin LoRA) | Modelo completo | — | 512 × 512 | OpenRAIL++-M | Hugging Face (`sd2-community`) |

Los dos companeros del mismo autor son las alternativas mas directas para comparar fidelidad de estilo entre versiones del modelo base; no se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado con solo 116 imagenes y 320 pasos: riesgo alto de sobreajuste al conjunto de entrenamiento y de escasa generalizacion fuera de los motivos documentados (fachadas, producto).
- Las imagenes de entrenamiento no se redistribuyen, por lo que no es posible auditar el dataset ni detectar sesgos de composicion.
- La version Diffusers omite diffs de sesgo y adaptadores convolucionales: la salida difiere de la version ComfyUI, lo que puede generar inconsistencias entre entornos.
- Licencia OpenRAIL++-M con restricciones de uso de Attachment A: aunque el autor la etiqueta como "non-commercial / research and teaching release", la licencia permite uso comercial sujeto a esas restricciones; hay que conservar Attachment A al redistribuir o alojar.
- Limite de prompt de 77 tokens por seccion en SD 2.1: los prompts largos requieren troceado manual, con posible perdida de coherencia entre secciones.
- Riesgo de alucinacion visual y artefactos propio de SD 2.1 a 512 × 512, sin datos publicados de evaluacion que lo cuantifiquen.
- Modelo de nicho con 1 like y 533 descargas: sin mantenimiento garantizado ni soporte de la comunidad.
- No hay informacion sobre idiomas soportados en los prompts; los ejemplos solo estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Guia para principiantes (ingles): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Guia en Windows: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE.md#one-word-at-token-97
- Paquete local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRAs companeros SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA companero SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Licencia: licenses/Stable-Diffusion-2-OpenRAIL-plus-plus-M.txt (en el repositorio del modelo)
