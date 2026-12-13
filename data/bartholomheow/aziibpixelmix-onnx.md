# Bartholomheow/aziibpixelmix-onnx

## Resumen

AziibPixelMix-ONNX es una exportación a formato ONNX del modelo de generación de imágenes AziibPixelMix Fast Mode, un fine-tuning de Stable Diffusion 1.5 especializado en pixel art y destilado con LCM (Latent Consistency Models). Lo desarrolla el usuario Bartholomheow a partir del modelo original de aziib (megaaziib), y su propósito no es otro que permitir la inferencia completa en el navegador mediante WebGPU y ONNX Runtime Web, sin servidor ni backend de Python.

El modelo resuelve el problema de desplegar generación de imágenes pixel art en el cliente: los pesos están divididos en tres grafos ONNX (UNet, text encoder CLIP y VAE decoder) con dimensiones dinámicas, de modo que cualquier resolución entre 512 y 1024 píxeles funciona sin reexportar. La primera carga descarga aproximadamente 2,4 GB, que quedan cacheados; a partir de ahí, una imagen se genera en 4 pasos con el sampler DPM++ SDE y CFG 2, siguiendo la receta de Fast Mode del autor original.

Es relevante ahora porque demuestra un patrón práctico de inferencia de difusión en el navegador con WebGPU, con scripts de conversión y de render incluidos y paridad numérica verificada en la exportación. El repositorio ocupa 6,4 GB e incluye los scripts de conversión y de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP ViT-L/14 + VAE), destilación LCM, exportada a ONNX |
| Parametros totales | no disponible (UNet 1,7 GB fp16; text encoder 207 MB; VAE 198 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image); prompt estándar de CLIP ViT-L/14 |
| Tipos de cuantizacion | fp16 (UNet y text encoder), fp32 (VAE decoder); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (prompts en inglés por el tokenizador CLIP estándar) |
| Licencia | other (términos de Civitai del modelo original, atribución obligatoria; scripts `sd_web.js`/`sd_web.ts` en Apache-2.0) |
| Formato de pesos | ONNX (`unet/model.onnx`, `text_encoder/model.onnx`, `vae_decoder/model.onnx`) |

## Arquitectura y entrenamiento

Se trata de una arquitectura de difusión latente clásica de Stable Diffusion 1.5: UNet denoiser, text encoder CLIP ViT-L/14 con clip skip 2 y VAE decoder. El modelo base es AziibPixelMix Fast Mode, un mix de pixel art construido sobre Realistic Vision V4.0 y destilado con LCM, lo que permite generar con 4 a 8 pasos y CFG entre 1 y 2 usando el sampler DPM++ SDE. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; los datos de la model card se centran en la conversión, no en el entrenamiento.

La innovación técnica está en la exportación: UNet con batch y altura/anchura dinámicos en fp16, text encoder convertido primero a fp32 y después a fp16 con comprobación de paridad (paridad 1.0 respecto al fp32 verificado), y VAE decoder en fp32 con exportación bit-exacta. Se incluye un `scheduler.json` con los timesteps, sigmas y alphas de DPM++ SDE para 4 pasos, y un `pipeline_config_sd.json` que los runtimes leen para conocer rutas, dimensiones y dtypes. Las sesiones ONNX se crean de forma secuencial para minimizar el pico de memoria.

## Capacidades

- Generación de imágenes text-to-image con estética pixel art, activada por las palabras clave `pixel art` y `pixel world`.
- Inferencia completa en el navegador mediante ONNX Runtime Web y WebGPU, sin backend de Python.
- Dimensiones dinámicas: cualquier resolución entre 512 y 1024 píxeles, con batch dinámico en el UNet.
- Generación rápida en 4 pasos con CFG 2, gracias a la destilación LCM.
- API JavaScript y TypeScript (`loadSD`, `generateSD`, `paintSD`) con callback de progreso por fase (`encode`, `denoise`, `decode`).
- Ejecución parcial en WASM: CLIP y VAE funcionan en CPU, aunque el UNet requiere WebGPU en la práctica.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un modelo de imagen.

## Casos de uso

- Editor de sprites en el navegador: el usuario escribe un prompt y obtiene un sprite o escena pixel art en 4 pasos, sin enviar datos a un servidor, lo que encaja con el requisito de privacidad y con la latencia baja del modo LCM.
- Herramienta de prototipado para videojuegos indie: generación de tilesets, fondos y assets de pixel art a 512x512 o 768x768 que el artista retoca después, aprovechando que los pesos se cachean tras la primera carga.
- Demo web de generación de imágenes sin backend: un sitio estático puede ofrecer text-to-image con solo HTML y JavaScript, útil para portafolios, workshops o pruebas de concepto de WebGPU.
- Aplicación de escritorio Electron o Tauri: reutilizar `sd_web.js` dentro de un contenedor de escritorio para generar assets offline una vez descargados los 2,4 GB iniciales.
- Generación de avatares y elementos decorativos para comunidades: iconos pixel art a partir de descripciones textuales, con control de semilla para reproducibilidad.
- Investigación sobre inferencia de difusión en el cliente: el repositorio incluye `tools/convert_sd.py` y `tools/render_sd_onnx.py`, lo que permite reproducir la conversión y comparar la paridad numérica entre fp32 y fp16 en distintos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas FID, CLIP score ni comparaciones cuantitativas; solo menciona la paridad 1.0 de la conversión fp32 a fp16 del text encoder y la exportación bit-exacta del VAE.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,1 GB de pesos en memoria (1,7 GB UNet fp16 + 207 MB CLIP + 198 MB VAE), más los buffers de activaciones; en la práctica se necesita memoria de clase WebGPU, no un heap WASM pequeño.
- GPU recomendadas: cualquier GPU de escritorio con WebGPU y aceleración por hardware (RTX 3060 o superior, Apple Silicon reciente, AMD RDNA2 o superior). En iGPU débiles funciona, pero más lento.
- Cabe en GPU de consumo: sí, siempre que el navegador tenga WebGPU con aceleración por hardware (Chrome o Edge 113+). En navegadores solo CPU el UNet no inicializa y falla con `std::bad_alloc` al crear la sesión.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WASM), con `onnxruntime-web@1.30.0`; también es posible usar los grafos ONNX en `onnxruntime` de Python mediante `tools/render_sd_onnx.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica. Se sabe que la primera carga descarga unos 2,4 GB y después queda en caché, y que la inferencia por imagen es de 4 pasos.
- Requisito de servido: la página debe servirse por `http(s)`; `file://` no funciona.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Formato | Licencia | Ejecución en navegador |
|---|---|---|---|---|---|
| AziibPixelMix-ONNX | SD1.5 + LCM, pixel art | no disponible (UNet 1,7 GB fp16) | ONNX | other (atribución) | Sí, WebGPU |
| AziibPixelMix original (megaaziib) | SD1.5 + LCM, pixel art | no disponible | safetensors (checkpoint) | términos de Civitai | No directamente |
| Stable Diffusion 1.5 base | SD1.5 | ~860 M en UNet | safetensors, ONNX | CreativeML OpenRAIL-M | Posible con exportación propia |

La comparación cuantitativa de calidad no está disponible; la ventaja diferencial de esta versión es el empaquetado ONNX con dimensiones dinámicas y los runtimes listos para WebGPU, frente al checkpoint original, que requiere un stack de Python.

## Limitaciones y advertencias

- Es un modelo especializado en pixel art: fuera de ese estilo los resultados serán pobres, y las palabras clave `pixel art` y `pixel world` son necesarias para activar el estilo.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta, texto ilegible y composiciones incoherentes, especialmente con prompts complejos.
- Sesgos conocidos: no se documentan, pero hereda los del dataset de Stable Diffusion 1.5 y Realistic Vision V4.0, con posibles sesgos de representación.
- Limitaciones de idioma: el tokenizador es el CLIP estándar, entrenado principalmente en inglés; los prompts en castellano probablemente funcionen peor.
- Licencia: los pesos siguen los términos de Civitai del creador original, con atribución obligatoria; el uso comercial requiere apoyar al creador vía ko-fi según sus términos. Los scripts de runtime son Apache-2.0.
- Requisito técnico duro: WebGPU con aceleración por hardware. En máquinas virtuales, escritorios remotos o drivers antiguos suele fallar con `No available backend found`.
- Fallo silencioso en caso de NaN: los runtimes lanzan error explícito (`text encoder returned NaN…`) en lugar de renderizar una imagen negra, pero conviene gestionar esa excepción en producción.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de robustez en distintos hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartholomheow/aziibpixelmix-onnx
- Modelo original en Civitai: https://civitai.com/models/195730/aziibpixelmix
- Modelo original en Hugging Face: https://huggingface.co/megaaziib/aziibpixelmix
- Realistic Vision V4.0 (linaje base): https://civitai.com/models/4201?modelVersionId=29227
- Apoyo al creador original: https://ko-fi.com/megaaziib
- ONNX Runtime Web (CDN usado en el ejemplo): https://cdn.jsdelivr.net/npm/onnxruntime-web@1.30.0/dist/ort.all.min.js
- Tokenizador CLIP ViT-L/14: https://huggingface.co/openai/clip-vit-large-patch14
