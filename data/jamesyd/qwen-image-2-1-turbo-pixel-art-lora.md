# Jamesyd/qwen-image-2.1-turbo-pixel-art-lora

## Resumen

`Jamesyd/qwen-image-2.1-turbo-pixel-art-lora` (nombre interno: pxlart) es un adaptador LoRA de estilo para generación de imagen, orientado a producir pixel art auténtico sobre el modelo base Comfy-Org/Qwen-Image-2.1 (variante Turbo, destilada en pasos). Lo desarrolla el usuario Jamesyd y se publica en Hugging Face con licencia "other" y sin datos de idiomas declarados. El repositorio ocupa 0,5 GB e incluye el checkpoint final más seis checkpoints intermedios y muestras de ejemplo.

El problema que resuelve es concreto: el modelo base, cuando se le pide pixel art, tiende a pintar "una imagen de" pixel art a alta resolución, con antialiasing sintético y rejillas irregulares. Este LoRA fuerza un artefacto real: celdas de píxel duras, sombreado plano con dithering y paletas limitadas. Además, se entrenó con canales alfa reales (RGBA), de modo que los sprites aislados salen con transparencia genuina y no con un fondo simulado.

Es relevante porque demuestra una técnica poco habitual en la comunidad: entrenar el LoRA directamente sobre el modelo Turbo destilado, usando un adaptador de entrenamiento que se activa durante los pasos de gradiente y se desactiva en muestreo, en lugar de entrenar sobre el modelo base no destilado y esperar que el resultado transfiera. Todo el entrenamiento cabe en una única RTX 3060 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión transformer; rango 16, alfa 16, solo capas lineales, float16 |
| Parametros totales | 79.743.896 bytes por checkpoint (76,0 MiB); el número de parámetros del adaptador no se detalla, solo el tamaño en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | El LoRA es float16 y se adapta al dtype del host; el modelo base admite int8, fp8 y bf16 según la model card |
| Idiomas soportados | No disponible (modelo texto-a-imagen; el codificador de texto es Qwen3-VL 8B) |
| Licencia | other |
| Formato de pesos | safetensors en formato ComfyUI (claves `diffusion_model.*`); cargable también vía Diffusers (`QwenImagePipeline.load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alfa 16, aplicado únicamente a capas lineales del transformer del modelo base, en precisión float16. Se entrenó sobre Qwen-Image-2.1-Turbo, un modelo de difusión destilado en pasos (muestreo nativo de 8 pasos, CFG 1.0). La innovación técnica destacada es el uso del adaptador de entrenamiento `ostris/qwen_image_2_turbo_training_adapter`, cargado durante los pasos de gradiente y desactivado durante el muestreo: el adaptador absorbe la presión de "desdestilación" y el LoRA exportado funciona de forma nativa con el calendario de 8 pasos del modelo Turbo.

El entrenamiento duró 1.500 pasos (2,86 s/paso, 1 h 11 min 34 s más unos 35 min de caché de latentes y embeddings) en una RTX 3060 de 12 GB con ai-toolkit. Hiperparámetros: optimizador adamw8bit, LR constante 1e-4, batch 1 sin acumulación, precisión bf16 con gradient checkpointing, scheduler flowmatch con `timestep_type: shift`, buckets de resolución a 512 y 768 (109 buckets), dropout de caption de 0,05, sin token shuffle, y solo el transformer como objetivo de entrenamiento (codificador de texto congelado). El conjunto de datos son 6.967 obras de pixel art y sprites curados, todos con caption generado por un modelo de visión-lenguaje, y con RGBA activado (`model_kwargs.rgba: true`) sobre sprites con alfa real. Se guardó un checkpoint cada 250 pasos.

## Capacidades

- Generación de texto a imagen en estilo pixel art con rejilla de celdas dura, color plano y paletas limitadas.
- Palabra de activación `pxlart`; con 5 % de dropout de caption durante el entrenamiento, también responde a "pixel art of ..." aunque con menor consistencia de estilo.
- Generación de sprites con fondo transparente real (canal alfa RGBA), usando la indicación `isolated on transparent background` y guardado con alfa.
- Integración con ComfyUI mediante nodo LoRA Loader a fuerza 0,8–1,0, y con Diffusers mediante `QwenImagePipeline.load_lora_weights`.
- Compatibilidad con el calendario nativo del modelo base: 8 pasos, CFG 1.0, sin prompt negativo.
- Seis checkpoints intermedios (250 a 1.250) que permiten ajustar la intensidad del estilo: los primeros dan un toque más ligero y los finales una adherencia máxima.
- No dispone de capacidades de tool calling, agentes, visión ni audio: es un adaptador de generación de imagen.

## Casos de uso

- Producción de sprites para videojuegos 2D: el LoRA genera sprites aislados con alfa real, listos para importar en motores como Godot, Unity o GameMaker sin recorte manual de fondo. La rejilla dura evita el escalado borroso típico de sprites generados con modelos generales.
- Creación de assets para prototipado rápido: un equipo de diseño puede generar iconos, coronas, pociones o personajes con una sola indicación y el calendario de 8 pasos, lo que reduce el coste de iteración frente a un pipeline de difusión estándar de 20–50 pasos.
- Generación de mapas de mundo y fondos de escena pixelados: las muestras del repositorio incluyen un overworld map y una calle cyberpunk; el estilo consistente permite construir bibliotecas de fondos coherentes entre sí.
- Aplicaciones de avatares y stickers para comunidades: los sprites con transparencia se pueden exportar directamente a formatos de mensajería o web sin postprocesado de máscara.
- Ajuste fino de estética por lotes: al incluir checkpoints intermedios, un estudio puede fijar el paso 750–1.250 como "zona equilibrada" para un estilo menos extremo y el final para máxima fidelidad, según el proyecto.
- Integración en flujos de ComfyUI existentes: cualquier pipeline que ya use Qwen-Image-2.1-Turbo puede añadir el LoRA con un nodo y cambiar de estilo sin reinstalar el modelo base ni cambiar la cuantización (int8, fp8 o bf16).
- Generación de ilustraciones retro para material editorial o merchandising: la paleta limitada y el dithering plano producen imágenes con aspecto de hardware antiguo que no requieren retoque de antialiasing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales cualitativas (modelo base frente a LoRA, demostración de transparencia y progresión por checkpoints) y no reporta métricas numéricas como FID, CLIP score ni evaluaciones humanas.

## Requisitos de hardware

- El LoRA en sí ocupa 76,0 MiB por checkpoint en float16; el requisito real lo marca el modelo base Qwen-Image-2.1-Turbo.
- Según la model card, el entrenamiento completo cupo en una RTX 3060 de 12 GB, con un conjunto de trabajo de aproximadamente 12–13 GB de RAM del sistema y menos de 12 GB de VRAM.
- Para inferencia, la model card indica que funciona con cualquier cuantización del modelo base (int8, fp8, bf16); no se especifica VRAM exacta por cuantización.
- GPU recomendadas: no se detallan más allá de la RTX 3060 de 12 GB usada para entrenar; no hay datos para A100, H100 ni otras.
- Opciones de despliegue: ComfyUI (formato nativo del LoRA) y Diffusers (`QwenImagePipeline.load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles; la model card solo indica el calendario de muestreo nativo de 8 pasos y el tiempo de entrenamiento (2,86 s/paso).

## Comparativa con modelos similares

No se han proporcionado datos de otros LoRA de pixel art ni de modelos comparables en la información disponible. La única referencia interna es el propio modelo base sin adaptador, del que la model card afirma que produce "una imagen de" pixel art a alta resolución en lugar de un artefacto de rejilla dura, sin cifras que permitan una comparación cuantitativa.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pxlart (este LoRA) | LoRA sobre Qwen-Image-2.1-Turbo | 76,0 MiB por checkpoint | No aplica | other | Hugging Face, 0 descargas |
| Qwen-Image-2.1-Turbo (base) | Modelo de difusión texto-a-imagen | No disponible | No aplica | No disponible | Comfy-Org en Hugging Face |
| Otros LoRA de pixel art | No disponible | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos concretos en la información disponible; antes de uso comercial hay que consultar el texto completo de la licencia en el repositorio.
- El LoRA está entrenado específicamente para el modelo Turbo destilado; usarlo sobre Qwen-Image-2.1 no Turbo o con otros calendarios de muestreo puede degradar el resultado, ya que la model card advierte de que el adaptador habla el "dialecto" de 8 pasos y CFG 1.0.
- El estilo es muy marcado en el checkpoint final; para resultados más suaves hay que elegir checkpoints intermedios (la propia model card señala el 750–1.250 como zona equilibrada).
- La transparencia real requiere guardar con un VAEDecode/SaveImage compatible con RGBA y añadir la indicación correspondiente; sin ello, el alfa puede perderse.
- El conjunto de entrenamiento son 6.967 obras curadas con caption de un modelo de visión-lenguaje; no se documenta la procedencia ni los derechos de esas imágenes, lo que es un riesgo a evaluar para uso comercial.
- No hay datos de sesgos, tasas de alucinación visual ni evaluación de calidad objetiva; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- El repositorio ocupa 0,5 GB por incluir todos los checkpoints y muestras; para producción basta con un único archivo safetensors.
- No se declaran idiomas soportados; el comportamiento multilingüe de las indicaciones depende del codificador de texto Qwen3-VL 8B del modelo base y no está verificado en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jamesyd/qwen-image-2.1-turbo-pixel-art-lora
- Modelo base: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Adaptador de entrenamiento Turbo: https://huggingface.co/ostris/qwen_image_2_turbo_training_adapter
- ai-toolkit (herramienta de entrenamiento): https://github.com/ostris/ai-toolkit
