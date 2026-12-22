# kickvn/SeedVR2-3B-ONNX

## Resumen

SeedVR2-3B-ONNX es una conversión a formato ONNX del modelo SeedVR2-3B de ByteDance Seed, un sistema de restauración y superresolución de imágenes basado en un VAE causal y un Diffusion Transformer (DiT). El autor de esta conversión es el usuario kickvn, que ha adaptado el modelo original para procesar imágenes estáticas de un solo fotograma, simplificando las convoluciones 3D del VAE a 2D y fijando el paso de difusión en t=1000 con las condiciones de modulación precalculadas.

El resultado son tres grafos ONNX (`vae_enc.onnx`, `vae_dec.onnx` y `dit.onnx`) que pueden ejecutarse con ONNX Runtime sobre DirectML, CUDA o CPU. El interés de esta versión radica en que permite desplegar el modelo en entornos Windows con DirectML sin necesidad de PyTorch, con un consumo de VRAM de aproximadamente 11,5 GB en una RTX 5070 de 12 GB y tiempos de inferencia de 27 segundos para 2K, 40 segundos para 3K y 66 segundos para 4K.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 7,0 GB. No se dispone de información sobre idiomas soportados ni sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE causal + Diffusion Transformer (DiT), adaptado a imagen estatica (conv 3D a conv 2D) |
| Parametros totales | no disponible (el nombre indica 3B, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 (VAE) y fp16 (DiT), segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vae_enc.onnx`, `vae_dec.onnx`, `dit.onnx` + `dit.onnx.data`) |

## Arquitectura y entrenamiento

La arquitectura original de SeedVR2-3B combina un VAE causal con un Diffusion Transformer (DiT). En esta conversión a ONNX para imagen estática, el VAE se ha simplificado: las convoluciones 3D se han convertido en convoluciones 2D porque solo se procesa un fotograma, y el primer fotograma se duplica para mantener la coherencia temporal. El DiT se ha reescrito con las constantes de modulación correspondientes a t=1000 precalculadas y el embedding de texto positivo original fusionado en el grafo.

El proceso de difusión se reduce a un único paso con t=1000. Los tensores de entrada y salida son: `vae_enc.onnx` recibe `[1,3,H,W]` en el rango [-1,1] y devuelve momentos `[1,32,H/8,W/8]` (media y logvar) en fp32; `vae_dec.onnx` recibe `z [1,16,h,w]` (latente dividido por 0,9152) y devuelve `y [1,3,8h,8w]` en fp32; `dit.onnx` recibe `vid [1,h,w,33]` (ruido, latente·0,9152 y máscara) junto con índices, máscara y RoPE de dos tipos de ventana, y devuelve `v [1,h,w,16]` en fp16 con normas calculadas en fp32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El código de la conversión está disponible en el repositorio de GitHub del autor (`sonbeat/kickscale`).

## Capacidades

- Superresolución de imágenes estáticas: ampliación de resolución con restauración de detalle.
- Restauración de imágenes: reducción de artefactos y mejora de calidad visual.
- Procesamiento de un único fotograma (no soporta vídeo en esta versión ONNX).
- Ejecución en ONNX Runtime con backend DirectML, CUDA o CPU.
- Entrada de imagen en rango [-1,1] con salida a escala 8x respecto al latente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no de texto).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Restauración de fotografías antiguas o dañadas: el modelo puede tomar una imagen de baja calidad y producir una versión ampliada y restaurada, aprovechando el VAE y el DiT para recuperar detalle fino en rostros, texturas y bordes.
- Ampliación de imágenes para impresión: con salidas de hasta 4K en 66 segundos en una RTX 5070, es adecuado para preparar imágenes de baja resolución para impresión o visualización en pantallas de alta densidad.
- Mejora de miniaturas y productos en comercio electrónico: permite escalar imágenes de producto de baja resolución a resoluciones comerciales sin depender de servicios en la nube, ejecutando el modelo localmente con DirectML en Windows.
- Integración en aplicaciones de escritorio con DirectML: al estar en formato ONNX, puede embeberse en aplicaciones Windows nativas (por ejemplo, la app KICK Scale del autor) sin requerir PyTorch ni dependencias de Python pesadas.
- Procesamiento por lotes en pipelines de imagen: el grafo ONNX permite automatizar la restauración de colecciones de imágenes en servidores con GPU CUDA o en equipos con DirectML.
- Restauración de capturas y material de archivo digital: útil para digitalizar y mejorar documentos fotográficos o capturas de baja resolución antes de su archivado o publicación.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad numérica frente a la implementación original en PyTorch (fp32), no benchmarks de calidad perceptual como PSNR/SSIM sobre datasets estándar:

| Metrica | Valor |
|---|---|
| DiT fp32 port vs referencia (PSNR imagen) | 119,86 dB |
| DiT fp16 port vs referencia (PSNR imagen) | 56,45 dB |
| DiT ONNX fp16 DirectML vs referencia (PSNR imagen) | 50,13 dB |
| DiT ONNX tamaño 2 vs PyTorch (PSNR imagen) | 48,71 dB |
| VAE 2D moments rel | 6,10e-06 |
| VAE 2D PSNR | 123,47 dB |
| VAE ONNX 512x512 foto (PSNR) | 127,77 dB |
| VAE ONNX 512x512 blanco (PSNR) | 130,99 dB |
| VAE ONNX 512x512 negro (PSNR) | 130,20 dB |
| VAE ONNX 384x640 foto (PSNR) | 128,38 dB |
| Tiempo de exportacion DiT | 216 s |

Tiempos de inferencia en RTX 5070 12 GB con DirectML: 2K en 27 s, 3K en 40 s, 4K en 66 s, con VRAM pico de ~11,5 GB. No se han publicado resultados de benchmarks de calidad perceptual (como PSNR/SSIM sobre DIV2K o similar) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~11,5 GB en pico para resolución 4K con el DiT en fp16 y el VAE en fp32 (dato medido en RTX 5070 12 GB con DirectML).
- GPU recomendadas: RTX 5070 12 GB (medida de referencia), GPUs con al menos 12 GB de VRAM para 4K; para resoluciones menores (2K) el consumo es inferior pero no se especifica.
- Cabe en GPU consumer: sí, en RTX 5070 12 GB y presumiblemente en RTX 4070 Ti, RTX 4080, RTX 4090 y similares con 12 GB o más. No se dispone de datos para GPUs con menos VRAM.
- Opciones de despliegue: ONNX Runtime con DirectML (Windows), CUDA o CPU. El autor lo usa en la app KICK Scale. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión ONNX).
- Latencia y throughput: 27 s para 2K, 40 s para 3K y 66 s para 4K en RTX 5070 12 GB con DirectML. No se dispone de datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SeedVR2-3B-ONNX (este) | ~3B (segun nombre) | no aplica | Apache-2.0 | ONNX | Version para imagen estatica, DirectML/CUDA/CPU |
| SeedVR2-3B (ByteDance-Seed) | ~3B (segun nombre) | no aplica | Apache-2.0 | PyTorch/safetensors (no confirmado) | Modelo original, soporta video y usa flash-attn |
| Otros modelos de superresolucion (p. ej. Real-ESRGAN, SwinIR) | no disponible | no aplica | variable | PyTorch/ONNX | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Esta versión ONNX solo procesa imágenes estáticas de un único fotograma; no soporta vídeo, a diferencia del modelo base.
- El proceso de difusión se reduce a un único paso con t=1000, lo que puede limitar la calidad frente a la inferencia multi-paso del modelo original.
- La fidelidad numérica frente a la referencia en fp32 cae a ~50 dB de PSNR en la salida ONNX fp16 con DirectML, frente a ~120 dB en la versión fp32 portada; esto implica diferencias numéricas apreciables respecto al original.
- No se dispone de información sobre sesgos, idiomas ni evaluación perceptual de calidad.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base de ByteDance Seed.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El autor indica que el modelo base fuerza atención en bf16 para flash-attn, lo que introduce una desviación de ~52 dB respecto a fp32; la conversión ONNX no corrige esa diferencia del original.
- No se dispone de información sobre requisitos de memoria para resoluciones superiores a 4K ni para GPUs con menos de 12 GB de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kickvn/SeedVR2-3B-ONNX
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Código de conversión: https://github.com/sonbeat/kickscale/blob/main/tools/port_seedvr2.py
- Aplicación KICK Scale: https://sonbeat.github.io/kickscale/
