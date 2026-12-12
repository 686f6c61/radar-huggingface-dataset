# huchukato/garage

## Resumen

`huchukato/garage` no es un modelo de lenguaje ni un modelo generativo individual, sino un repositorio de almacenamiento que agrupa pesos, componentes y utilidades empleados por los workers Docker del proyecto ComfyUI-Garage. Lo mantiene el usuario huchukato y su funcion es servir como origen de descargas para el aprovisionamiento automatico de entornos ComfyUI, tanto en local como en instancias de Vast.ai. El repositorio esta etiquetado como biblioteca `wan2.2` por el peso de sus componentes de difusion de video, aunque su contenido es heterogeneo.

El contenido abarca checkpoints SDXL de las familias Pony, Illustrious y PimpMyPony, modelos de difusion Wan2.2 y LTX-2.5 (incluido un modelo destilado de 22B en int8), text encoders Gemma3 12B en int8 con proyeccion para LTX-2.5, VAE de Wan2.1, SDXL y LTX-2.5 (audio y video), ControlNet SDXL, LoRAs de varias familias (incluida una carpeta NSFW con 14 archivos), upscalers ESRGAN en formato `.pth` y ONNX, y modelos RIFE de interpolacion de fotogramas en ONNX.

Su relevancia es operativa mas que de investigacion: el repositorio tiene 315 GB y 0 descargas publicas en el momento de la consulta, esta bajo licencia MIT y declarado en ingles e italiano. No incluye model card tecnica de ningun modelo individual, ni resultados de evaluacion, ni instrucciones de inferencia mas alla del comando `hf download` usado por los Dockerfiles del proyecto. Cualquier evaluacion de calidad de los modelos subyacentes debe hacerse consultando las fuentes originales de cada familia (Stability AI, Wan, LTX, Pony, Illustrious, Real-ESRGAN, RIFE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregado; incluye difusion (SDXL, Wan2.2, LTX-2.5), text encoders (Gemma3 12B int8), VAE, ControlNet, LoRAs, upscalers ESRGAN y redes RIFE. No es una arquitectura unica |
| Parametros totales | No disponible como cifra unica; el mayor componente declarado es LTX-2.5 destilado de 22B en int8 |
| Parametros activos | No disponible (no se declara ningun componente MoE) |
| Longitud de contexto | No disponible (no aplica a modelos de difusion; el text encoder Gemma3 12B tiene su propia ventana, no especificada en la model card) |
| Tipos de cuantizacion | int8 en el modelo LTX-2.5 destilado y en el text encoder Gemma3 12B; pesos `.pth` sin cuantizar en ESRGAN; ONNX con dimensiones dinamicas en RIFE y upscalers |
| Idiomas soportados | en, it (declarados en la model card) |
| Licencia | MIT |
| Formato de pesos | `.safetensors` y `.pth` (checkpoints, LoRAs, VAE, ESRGAN), `.onnx` (RIFE y upscalers), componentes de difusion en formato ComfyUI |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas ni procesos de entrenamiento propios: es un espejo de artefactos de terceros organizado por funcion. La estructura incluye `checkpoints/` con subcarpetas `illustrious`, `pmp` y `pony` (4, 4 y 11 archivos respectivamente), `controlnet/` con un ControlNet SDXL ProMax, `diffusion_models/` con 5 archivos que combinan Wan2.2 y LTX-2.5 22B destilado int8, `text_encoders/` con un Gemma3 12B int8 con proyeccion para LTX-2.5, `vae/` con 4 archivos (Wan2.1, SDXL y LTX-2.5 audio/video) y `latent_upscale_models/` con 2 upscalers espaciales y temporales de LTX-2.5.

La unica decision tecnica documentada por el autor es la estandarizacion de los artefactos ONNX: todos los modelos en `onnx/rife/` (RIFE 4.25, 4.7, 4.8 y 4.9) y `onnx/upscale/` (16 archivos ESRGAN/RealESRGAN) usan dimensiones de entrada dinamicas para `batch`, `height` y `width`, y se han eliminado las builds estaticas y los duplicados. Los upscalers ESRGAN en `esrgan/` se mantienen exclusivamente en `.pth` (7 archivos), mientras que sus equivalentes ONNX viven en `onnx/upscale/`. El repositorio se reconstruyo desde cero para evitar objetos LFS huerfanos en el historico.

## Capacidades

- Generacion de imagenes mediante checkpoints SDXL de las familias Pony, Illustrious y PimpMyPony, con soporte de LoRAs especificos por familia (1 en illustrious, 8 en pony, 14 en nsfw).
- Generacion y edicion de video con modelos de difusion Wan2.2 y LTX-2.5, incluido un destilado de 22B en int8 y upscalers latentes espaciales y temporales especificos de LTX-2.5.
- Codificacion de texto para el pipeline LTX-2.5 mediante Gemma3 12B int8 con proyeccion adaptada.
- Control estructural de generacion de imagen con ControlNet SDXL ProMax.
- Interpolacion de fotogramas con RIFE en cuatro versiones (4.25, 4.7, 4.8, 4.9) exportadas a ONNX con entrada dinamica.
- Reescalado de imagen con ESRGAN/RealESRGAN en `.pth` y en ONNX dinamico.
- Decodificacion VAE para SDXL, Wan2.1 y LTX-2.5, incluyendo VAE de audio y video de este ultimo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; no aplica a este tipo de artefactos.

## Casos de uso

- Aprovisionamiento reproducible de workers ComfyUI: descarga masiva con `hf download huchukato/garage --local-dir <model_path>` desde Dockerfiles y scripts de Vast.ai, garantizando que todos los nodos arrancan con el mismo conjunto de pesos y evita divergencias entre entornos.
- Pipeline de generacion de imagen SDXL: uso de los checkpoints Pony e Illustrious junto con sus LoRAs correspondientes y el ControlNet SDXL ProMax para tareas de img2img y control de pose o profundidad en produccion grafica.
- Generacion de video con LTX-2.5: el modelo destilado de 22B en int8 reduce requisitos de VRAM frente al modelo completo, y los upscalers latentes espaciales y temporales permiten escalar resolucion y tasa de fotogramas en una segunda pasada.
- Postproduccion de video con interpolacion RIFE: los modelos ONNX de RIFE 4.25 a 4.9 con entrada dinamica permiten duplicar la tasa de fotogramas de material generado o grabado sin recompilar el grafo para cada resolucion.
- Restauracion y reescalado de imagenes: los 16 upscalers ESRGAN/RealESRGAN en ONNX dinamico se pueden integrar en servicios de mejora de imagen con lotes y resoluciones variables sin builds especificas.
- Prototipado de video con audio: los VAE de audio y video de LTX-2.5 habilitan pipelines que generan y decodifican ambas modalidades en el mismo flujo de ComfyUI.
- Entorno de experimentacion con LoRAs: la separacion por familia (illustrious, pony, nsfw) permite cargar y comparar adaptadores sin reestructurar el arbol de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de FID, CLIP score, VBench, psnr/ssim de upscaling ni latencias de inferencia para ningun componente.

## Requisitos de hardware

- El repositorio completo ocupa 315 GB en disco; el aprovisionamiento requiere espacio libre equivalente mas margen para el cache de Hugging Face y para los objetos LFS durante la descarga.
- El componente de mayor demanda es el modelo de difusion LTX-2.5 destilado de 22B en int8: se recomienda GPU con al menos 24 GB de VRAM para inferencia en int8, y 40-80 GB (A100 40GB, A100 80GB, H100) para lotes mayores o resoluciones altas.
- El text encoder Gemma3 12B en int8 anade aproximadamente 12 GB adicionales de VRAM si se mantiene residente junto al modelo de difusion; conviene descargarlo a CPU entre pasos o usar offloading.
- Los checkpoints SDXL (Pony, Illustrious, PimpMyPony) caben en GPUs de consumo con 8-12 GB de VRAM en fp16, y en 6-8 GB con cuantizacion; una RTX 3060 de 12 GB o una RTX 4090 de 24 GB son suficientes.
- Los upscalers ESRGAN y los modelos RIFE en ONNX son ligeros (tipicamente por debajo de 1 GB) y pueden ejecutarse en GPU de consumo o incluso en CPU para lotes pequenos.
- Opciones de despliegue: ComfyUI (entorno nativo del repositorio), ejecucion via contenedores Docker del proyecto ComfyUI-Garage, y ejecucion directa de los grafos ONNX con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos artefactos.
- No se publican latencias ni throughput estimados.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable de forma directa con un modelo individual; una comparacion util exigiria contrastar cada componente con su fuente original (por ejemplo, LTX-2.5 con Wan2.2, o Pony con Illustrious), y la informacion proporcionada no incluye datos de rendimiento de ninguno de ellos.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un espejo de artefactos de terceros. La licencia MIT declarada en el repositorio no sustituye a las licencias de cada peso original, que pueden imponer restricciones adicionales (por ejemplo, las familias Pony e Illustrious tienen condiciones propias de uso comercial que deben verificarse en sus fuentes).
- La carpeta `loras/nsfw` contiene 14 archivos de contenido para adultos; su uso en productos comerciales o accesibles al publico requiere evaluacion legal y de moderacion independiente.
- El repositorio se describe como privado y sincronizado localmente antes de publicarse; su disponibilidad publica puede cambiar sin aviso y no hay garantia de versionado estable de los archivos.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero los modelos de difusion subyacentes pueden reproducir sesgos de sus datasets de entrenamiento y generar contenido no fiel a la instruccion; no se documentan mitigaciones.
- Los idiomas declarados (en, it) se refieren a la documentacion y al proyecto, no a una capacidad multilingue verificada de los modelos de generacion.
- No hay benchmarks ni validacion de calidad publicada; el rendimiento real depende enteramente de los modelos originales y de la configuracion de ComfyUI.
- El tamano de 315 GB y el uso de LFS implican tiempos de descarga prolongados y riesgo de fallos parciales; conviene verificar integridad tras el `hf download`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huchukato/garage
- Proyecto ComfyUI-Garage: https://github.com/huchukato/ComfyUI-Garage
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios adicionales de los modelos subyacentes.
