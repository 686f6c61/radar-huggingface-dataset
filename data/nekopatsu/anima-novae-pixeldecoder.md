# NekoPatsu/Anima-NoVAE-PixelDecoder

## Resumen

Anima NoVAE Pixel Decoder es una cabeza decodificadora de píxeles (pixel decoder head) de 88,8 MB diseñada para los modelos DiT Anima 2B de la familia `anima_baseV10`. Su función es decodificar las características del paso final del DiT directamente a píxeles RGB, eliminando la necesidad de cargar un VAE Wan/Qwen en flujos de texto a imagen. Esto reduce el consumo de VRAM asociado al VAE y permite una decodificación en torno a 10 ms.

El componente principal es `anima_pid_basic.safetensors`, un peso V1 entrenado desde cero sobre 14.270 muestras diversas de `xhat0` multi-paso y aumentadas, que cubren entre 4 y 50 pasos de muestreo y dominios de anime y fotografía real. La arquitectura `PixelHead` tiene 23,29 millones de parámetros en FP32 (`width=1024, depth=3, up=1`).

Se distribuye junto con extensiones listas para usar en SD WebUI Forge-Neo (integración verificada) y ComfyUI (nodos en fase beta, no probados en un entorno real). Está inspirado en el proyecto `sorryhyun/anima-pixel-decoder` y se publica bajo licencia Apache 2.0. Es relevante porque propone un enfoque VAE-free para la generación de imagen con modelos de difusión DiT, un nicho con pocas alternativas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PixelHead (cabeza decodificadora para DiT), width=1024, depth=3, up=1 |
| Parametros totales | 23,29 M (peso FP32 de 88,83 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 en el peso publicado; el autor lo evalúa con FP16 + Dynamic V2 Quant |
| Idiomas soportados | No disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`anima_pid_basic.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una cabeza decodificadora de píxeles que se acopla a la salida del `final_layer` de los DiT Anima 2B. La arquitectura `PixelHead` definida por el autor tiene 23,29 millones de parámetros con `width=1024`, `depth=3` y factor de upsample `up=1`, en precisión FP32. Convierte las características del paso final del DiT (`xhat0`) directamente en píxeles RGB, sin pasar por un VAE Wan/Qwen.

El peso V1 se entrenó al 100 % desde cero sobre 14.270 muestras `xhat0` multi-paso y aumentadas, con un rango de `sigma` de 0,0577 a 0,5000, cubriendo entre 4 y 50 pasos de muestreo y tanto dominios de anime como fotografía real. Está optimizado para 20–50 pasos, con generalización amplia a 4–16 pasos y a fotografía real. La arquitectura V1 no incluye condicionamiento explícito de timestep (`Sigma-AdaLN`), algo que el autor plantea para una futura V2 denominada `WaifuPiD`.

## Capacidades

- Decodificación directa de características DiT a píxeles RGB sin VAE.
- Compatible con checkpoints de la serie Anima: `anima_baseV10`, `anima_aestheticV11` y modelos cuantizados Anima Dynamic V2 (`Quality / Fast / Compact`).
- Compatible con LoRAs que preservan el espacio de características del `final_layer` base (LoRAs estándar de estilo/personaje y `R_Tweaker`).
- Integración nativa en SD WebUI Forge-Neo mediante una extensión sin interfaz propia (selección desde el desplegable `VAE / Text Encoder`).
- Nodos personalizados para ComfyUI en fase beta: `Anima NoVAE Pixel Tap (Beta)` y `Anima NoVAE Pixel Decode (Beta)`, implementados en PyTorch puro sobre la API `MODEL` / `post_cfg_function`.
- Decodificación rápida (en torno a 10 ms según el autor) y sin sobrecarga de VRAM por VAE en texto a imagen.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Generación de imagen en SD WebUI Forge-Neo: seleccionar `anima_pid_basic.safetensors` en el desplegable `VAE / Text Encoder` en lugar del VAE Wan/Qwen y generar en `txt2img`, ahorrando la VRAM del VAE y una decodificación en torno a 10 ms.
- Flujos de ComfyUI con nodos beta: cablear `MODEL` → `Anima NoVAE Pixel Tap (Beta)` → `KSampler` → `Anima NoVAE Pixel Decode (Beta)` → `SaveImage` para prescindir de `VAELoader` y `VAEDecode`.
- Entornos con VRAM ajustada: al eliminar el VAE del pipeline de texto a imagen, el modelo es adecuado para GPUs con poca memoria que ejecutan Anima 2B con cuantización Dynamic V2.
- Generación de anime a 20–50 pasos: el peso V1 está optimizado para ese rango y ofrece PSNR de 33,93 dB y SSIM de 0,9615 frente a la decodificación con VAE Wan/Qwen en el conjunto Core de 12 muestras.
- Generación rápida con pocos pasos: el modelo generaliza a 4–16 pasos con PSNR de 31,39 dB y SSIM de 0,9486, útil para borradores o previsualizaciones.
- Fotografía real a resolución 2K: el modelo se entrenó también con fotografía real y alcanza PSNR de 31,05 dB y SSIM de 0,9090 en un conjunto no visto de fotografía 2K (dominio DIV2K/FFHQ).
- Evaluación de fidelidad de reconstrucción: útil como referencia para medir cuánto se pierde al sustituir el VAE por una cabeza de píxeles en un pipeline DiT concreto.

## Benchmarks y rendimiento

Métricas de reconstrucción sin fugas frente a la verdad de referencia del VAE Wan/Qwen, evaluadas con prompts estrictamente no vistos (`1024×1024`, `ER SDE + simple + CFG 4.0 + Shift 3.0`):

| Conjunto de evaluación | PSNR ↑ | SSIM ↑ |
|---|---:|---:|
| Core 12-set (20–32 pasos, FP16 + Dynamic V2 Quant) | 33,93 dB | 0,9615 |
| High-Step 4-set (35–50 pasos) | 31,30 dB | 0,9535 |
| ALL-16 combinado (20–50 pasos) | 33,27 dB | 0,9595 |
| Fotografía real 2K no vista (DIV2K/FFHQ) | 31,05 dB | 0,9090 |
| Respaldo de pocos pasos (4–16 pasos) | 31,39 dB | 0,9486 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, FID, CLIP score o comparativas con modelos de la competencia) en la información disponible.

## Requisitos de hardware

- VRAM adicional del decoder: el peso ocupa 88,83 MB en FP32 (23,29 M parámetros); en FP16 o cuantizado el consumo es menor, aunque el autor no publica cifras exactas de VRAM.
- VRAM total: la del modelo Anima 2B DiT más el texto codificador Qwen3, sin la VRAM del VAE Wan/Qwen, que es precisamente lo que se elimina.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser una cabeza pequeña, el requisito real lo marca el DiT Anima 2B que acompaña al decoder.
- GPU de consumo: no se especifica; el beneficio principal es reducir el consumo de VRAM del pipeline al prescindir del VAE.
- Opciones de despliegue: SD WebUI Forge-Neo (extensión verificada) y ComfyUI (nodos beta, no probados en un entorno real). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: decodificación en torno a 10 ms según el autor; no se publica throughput.
- Restricción importante: para `img2img` e `inpaint` (codificación) sigue siendo necesario un VAE Wan/Qwen estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Licencia | Notas |
|---|---|---:|---|---|
| Anima NoVAE Pixel Decoder (este) | Cabeza decodificadora de píxeles para DiT Anima 2B | 23,29 M (88,83 MB FP32) | Apache 2.0 | Entrenado desde cero; extensiones Forge-Neo y ComfyUI beta |
| sorryhyun/anima-pixel-decoder | Cabeza decodificadora de píxeles para DiT Anima | No disponible | No disponible | Proyecto que inspiró este trabajo y la arquitectura `PixelHead` V1 |
| VAE Wan/Qwen (decodificador estándar) | VAE de decodificación latente a píxeles | No disponible | No disponible | Referencia de verdad de base en las métricas; mayor consumo de VRAM |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento de alternativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo es compatible con checkpoints de la serie Anima que preservan el espacio de características del `final_layer` base; los fine-tunes completos que reentrenan o rotan los pesos de `final_layer` (por ejemplo, `real-dream-v5-anima`) sufren desalineación y pérdida de fidelidad.
- Los nodos de ComfyUI están en fase beta y no se han probado en una instalación real de ComfyUI; el autor pide retroalimentación.
- Para `img2img` e `inpaint` se sigue necesitando un VAE Wan/Qwen estándar, ya que la extensión solo intercepta la decodificación en texto a imagen.
- La arquitectura V1 no incluye condicionamiento explícito de timestep (`Sigma-AdaLN`), lo que limita su techo de calidad frente a una futura V2.
- No se publican datos de sesgos, idiomas ni riesgos de alucinación, al no ser un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los checkpoints Anima y LoRAs con los que se combine.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-NoVAE-PixelDecoder
- Proyecto inspirador: https://huggingface.co/sorryhyun/anima-pixel-decoder
- Modelos cuantizados Anima Dynamic V2: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Archivo de extensión Forge-Neo: `sd-forge-anima-pixel-decoder.zip` (incluido en el repositorio)
- Archivo de nodos ComfyUI beta: `ComfyUI-Anima-NoVAE-PixelDecoder-Beta.zip` (incluido en el repositorio)
- Peso V1: `anima_pid_basic.safetensors` (incluido en el repositorio)
