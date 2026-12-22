# aretaic/Sprite-Forge-75M-DiT

## Resumen

Sprite Forge 75M DiT es un modelo de difusion text-to-image de 74,65 millones de parametros desarrollado por aretaic, disenado especificamente para generar sprites en pixel art de 32x32 con canal alfa nativo (RGBA). A diferencia de los pipelines de difusion convencionales, opera directamente en espacio de pixeles puro: no emplea VAE ni capas Conv2d, lo que elimina la perdida de definicion que estos componentes introducen al comprimir y reconstruir imagenes de baja resolucion.

El modelo es un Diffusion Transformer (DiT) de 12 capas con `d_model=512`, 8 cabezas de atencion, SwiGLU, RMSNorm con QK-Norm, RoPE 2D y condicionamiento AdaLN-Zero mas cross-attention sobre embeddings de CLIP-L/14 congelado. Se entreno desde cero con objetivo de Rectified Flow sobre el dataset `azygod/pixelart-172k`, completando 58.000 pasos en 14,2 horas sobre una unica AMD Radeon 8060S (Strix Halo iGPU) con ROCm.

Su relevancia radica en que demuestra que un modelo de generacion de sprites con transparencia nativa puede entrenarse y ejecutarse en hardware de consumo, con pesos de 149 MB en BF16, y que el espacio de pixeles puro es viable para resoluciones muy bajas donde los VAEs resultan contraproducentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), 12 capas, `d_model=512`, 8 cabezas, SwiGLU (`d_ff=1536`), RMSNorm + QK-Norm, RoPE 2D, AdaLN-Zero + cross-attention |
| Parametros totales | 74.648.592 (74,65 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento de texto con 24 tokens CLIP + pooled de 768 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | No disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, EMA, 149 MB) |

## Arquitectura y entrenamiento

Sprite Forge es un Diffusion Transformer puro que procesa imagenes de 32x32x4 (RGBA) mediante patchification lineal con `patch_size=2`, lo que produce una secuencia de 256 tokens de 16x16. No hay VAE ni convoluciones: el unpatchify reconstruye directamente los pixeles RGBA, preservando el canal alfa de forma nativa. El condicionamiento textual proviene de un CLIP ViT-L/14 congelado, que aporta 24 tokens de secuencia mas un vector pooled de 768 dimensiones inyectado via AdaLN-Zero y cross-attention.

El entrenamiento utiliza Rectified Flow con trayectoria lineal `x_t = (1-t)x_0 + t·eps` y objetivo de velocidad `eps - x_0`. Se ejecutaron 58.000 pasos sobre el dataset `azygod/pixelart-172k`, con una reduccion de perdida de 1,49 a 0,069 en 14,2 horas sobre una AMD Radeon 8060S (ROCm). El muestreo recomendado es un solver ODE de Heun a 24 pasos con CFG 3,5 y umbral duro de alfa `A > 0.5`. El repositorio incluye utilidades de postprocesado como `snap_palette_oklab` para ajustar la paleta a espacios perceptuales OKLab (PICO-8, ENDESGA-32, Game Boy 4 colores) y `make_grid_image` para montar hojas de sprites.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32x32 en RGBA con transparencia nativa.
- Salida directa en espacio de pixeles sin VAE, lo que preserva bordes nitidos y alfa limpio.
- Generacion por lotes: el ejemplo de la model card produce una hoja 4x4 (16 sprites) por prompt con una sola pasada.
- Modo interpolacion de prompts (`--mode interp`) que fija el ruido inicial y morphing suave entre dos descripciones (por ejemplo, "fire sword" a "ice sword").
- Ajuste opcional de paleta retro en OKLab: `raw`, `pico8`, `endesga32`, `gameboy`.
- Control de reproducibilidad mediante semilla (`torch.Generator.manual_seed`).
- CLI independiente (`sample.py`) y API Python (`load_model_from_checkpoint`, `encode_prompts_clip`, `sample_ode`, `postprocess_rgba`).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de assets para videojuegos indie: el modelo produce sprites 32x32 con alfa listo para importar en motores como Godot, Unity o GameMaker, eliminando el paso de recorte manual de fondos.
- Prototipado rapido de personajes y objetos: con una hoja 4x4 por prompt en una sola pasada, un disenador puede explorar 16 variantes de "glowing fire sword" en segundos antes de refinar la elegida.
- Creacion de hojas de sprites para animacion por morphing: el modo `interp` entre dos prompts con ruido bloqueado genera transiciones coherentes que sirven como base para animaciones frame a frame.
- Restriccion a paletas de consolas retro: `snap_palette_oklab` con `pico8`, `endesga32` o `gameboy` permite generar assets conformes a las limitaciones cromaticas de plataformas historicas sin postprocesado manual.
- Generacion de iconos y objetos de inventario: la resolucion 32x32 con transparencia encaja con slots de inventario y HUD en juegos 2D.
- Iteracion en pipelines de arte procedural: al ser un modelo de 149 MB en BF16 y licencia MIT, puede integrarse en scripts de generacion masiva de assets bajo control de versiones sin dependencias de servicios en la nube.
- Educacion e investigacion: el codigo (`model.py`, `sample.py`) y el checkpoint permiten estudiar DiT en espacio de pixeles puro con un coste computacional bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la curva de perdida del entrenamiento (1,49 a 0,069 en 58.000 pasos) y una rejilla cualitativa de evaluacion de 16 prompts en el paso 58.000, sin metricas cuantitativas como FID, CLIP score o comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa 149 MB; con el codificador CLIP ViT-L/14 congelado (aproximadamente 1,7 GB en FP16) y buffers de activacion, la inferencia cabe holgadamente en menos de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo se entreno en una AMD Radeon 8060S (iGPU Strix Halo) con ROCm, lo que indica que hardware integrado es suficiente. Tambien funciona en CPU (el ejemplo de la model card selecciona `cuda` si esta disponible y cae a `cpu` en caso contrario).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB, incluidas GTX 1650, RTX 3060, RTX 4090 y equivalentes AMD.
- Opciones de despliegue: el repositorio incluye `model.py` y `sample.py` standalone con dependencias `torch`, `safetensors`, `transformers`, `huggingface_hub`, `pillow` y `numpy`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento de 58.000 pasos en 14,2 horas sobre una iGPU sugiere inferencia de 24 pasos ODE en el orden de segundos por lote de 16 sprites, pero no se proporciona una medicion publicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia cualitativa de categoria, los modelos de difusion text-to-image generalistas (Stable Diffusion, SDXL, Flux) operan a resoluciones mucho mayores con VAE y no estan especializados en pixel art RGBA de 32x32; los generadores de sprites dedicados suelen ser modelos privados o servicios cerrados. No se han encontrado en la informacion disponible alternativas open source directamente comparables con las mismas caracteristicas (DiT en espacio de pixeles puro, alfa nativo, 74,65 M de parametros, licencia MIT).

## Limitaciones y advertencias

- Resolucion fija de 32x32: el modelo no genera sprites de mayor tamano ni escalables; para otros tamanos seria necesario reentrenar o redimensionar.
- Entrenamiento desde cero con 58.000 pasos y un unico dataset (`azygod/pixelart-172k`): es probable que el modelo herede sesgos de estilo y composicion de ese corpus, y que su diversidad sea inferior a la de modelos entrenados con datasets mas amplios.
- Riesgo de alucinacion visual y prompts fuera de distribucion: al ser un modelo pequeno entrenado en un dominio estrecho, prompts complejos o no relacionados con sprites pueden producir resultados incoherentes.
- Idioma: no hay informacion sobre soporte multilingue; todos los ejemplos usan prompts en ingles y el condicionamiento depende de CLIP ViT-L/14, cuyo comportamiento con otros idiomas es limitado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (FID, CLIP score) ni comparaciones controladas con alternativas, por lo que la evaluacion en produccion requiere pruebas propias.
- Restricciones de licencia: MIT permite uso comercial sin restricciones significativas, pero el codificador CLIP ViT-L/14 congelado tiene su propia licencia (MIT en el repositorio de OpenAI) que conviene verificar si se redistribuye.
- Caveat de produccion: el modelo se publico en diciembre de 2026 con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Dependencia de postprocesado: el umbral duro de alfa (`A > 0.5`) y el snapping de paleta son pasos externos al modelo; omitirlos puede degradar la calidad percibida de los sprites.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aretaic/Sprite-Forge-75M-DiT
- Writeup interactivo y workbench: https://makoserve.com/research/sprite-forge
- Dataset de entrenamiento: https://huggingface.co/datasets/azygod/pixelart-172k
- Codificador de texto (CLIP ViT-L/14): https://huggingface.co/openai/clip-vit-large-patch14
