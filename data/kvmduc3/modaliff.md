# kvmduc3/modaliff

## Resumen
Modaliff (variante L) es un modelo de difusion de tokens unificado para generacion any-to-any entre texto, imagen y audio, desarrollado por Duc Kieu, Kien Do, Minh Khoa Le, Tung Kieu, Dang Nguyen y Thin Nguyen. Resuelve el problema de cubrir seis rutas de conversion (texto↔imagen, texto↔audio, imagen↔audio) con un unico denoiser transformer compartido, en lugar de mantener un modelo independiente por cada par de modalidades.

El nucleo es un DiT-L de 558,6M de parametros con pesos EMA y 500K pasos de entrenamiento, que concatena las condiciones en sus tokens nativos (texto 32×256, imagen 1×768, audio 1×512) junto al objetivo ruidoso en una sola secuencia y la denoisa de forma conjunta. Se acompana de un autoencoder de texto (Qwen3-Embedding-0.6B como encoder con resampler Perceiver y Qwen3-1.7B con LoRA como decoder) y de codecs de imagen y audio congelados (CLIP ViT-L/14 + Stable unCLIP-small; CLAP + AudioLDM-S v2).

Es relevante porque demuestra que un unico transformer de difusion puede cubrir generacion multimodal cruzada y, ademas, combinar varias condiciones en inferencia mediante composicion de scores, lo que reduce la huella de despliegue frente a pipelines multimodales separados. El repositorio ocupa 2,3 GB y la inferencia completa requiere entorno a 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT-L) con difusion de tokens; autoencoder de texto con encoder Qwen3-Embedding-0.6B + resampler Perceiver y decoder Qwen3-1.7B con LoRA |
| Parametros totales | 558,6M en el denoiser DiT-L (EMA); adicionalmente Qwen3-Embedding-0.6B, Qwen3-1.7B con LoRA y codecs congelados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en sentido clasico; latentes fijos por modalidad: texto 32×256, imagen 1×768, audio 1×512 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes declaradas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (denoiser.safetensors + config.json); decodificadores Qwen3 en subcarpetas text_autoencoder/ |

## Arquitectura y entrenamiento
Modaliff es un modelo de difusion sobre tokens discretos/continuos representados en latentes por modalidad. Cada condicion conserva sus tokens nativos: texto con forma 32×256, imagen con forma 1×768 y audio con forma 1×512. Las condiciones y el objetivo ruidoso se concatenan en una unica secuencia de tokens que un mismo transformer DiT-L comparte para todas las rutas. En inferencia se usa muestreo DDIM de 50 pasos con classifier-free guidance (cond_scale por defecto 6) y, cuando hay varias condiciones, se combinan por composicion de scores con pesos configurables (por ejemplo text: 2.0, audio: 2.0).

Los codecs de imagen y audio estan congelados y se descargan de sus propios repositorios en el primer uso: imagen con encoder CLIP ViT-L/14 y decoder Stable unCLIP-small; audio con encoder CLAP y decoder AudioLDM-S full v2. El autoencoder de texto usa Qwen3-Embedding-0.6B con un Perceiver resampler para producir el latente 32×256 y un decoder Qwen3-1.7B con LoRA que dispone de dos estilos de caption: estilo COCO ("Caption:") y estilo AudioCaps ("Audio caption:"), este ultimo empleado cuando se aporta una condicion de audio. Los datos de entrenamiento combinan pares imagen-texto de LAION-Aesthetics, audio-texto de AudioCaps, imagen-audio de VGGSound e imagenes sintetizadas a partir de captions de AudioCaps para la ruta texto→imagen. El denoiser esta entrenado durante 500K pasos.

## Capacidades
- Generacion texto→imagen: sintetiza imagenes PIL a partir de prompts textuales.
- Generacion texto→audio: sintetiza audio a 16 kHz con forma [B, 1, T].
- Generacion imagen→texto: produce captions o descripciones de imagenes.
- Generacion audio→texto: transcribe o describe audio mediante captions de estilo AudioCaps.
- Generacion imagen→audio y audio→imagen: rutas cruzadas no textuales cubiertas por el mismo modelo.
- Composicion de condiciones: combinacion de varias condiciones (texto, imagen, audio) en una misma generacion con pesos por condicion.
- Doble estilo de caption en el decoder de texto (COCO-like y AudioCaps-like) segun el tipo de condicion.
- Sin soporte documentado de tool calling, function calling, modo razonamiento ni agentes.
- Capacidad multilingue: no disponible.

## Casos de uso
- Generacion de imagenes a partir de descripciones en produccion editorial: el pipeline `generate("image", text=[...])` devuelve imagenes PIL directamente, util para ilustrar articulos o generar variantes de portada con DDIM de 50 pasos y CFG 6.
- Sincronizacion de audio para contenido visual: la ruta texto→audio y audio→imagen permiten generar paisajes sonoros (lluvia, ambiente) y acompanar visuales coherentes sin cambiar de modelo.
- Accesibilidad y descripcion automatica: las rutas imagen→texto y audio→texto generan captions para catalogos de imagenes y archivos de audio, con estilos separados COCO y AudioCaps que se adaptan al tipo de contenido.
- Etiquetado de datos multimodales: sobre pares VGGSound o AudioCaps se pueden producir captions y descripciones cruzadas para enriquecer datasets de entrenamiento a escala.
- Prototipado de interfaces any-to-any: un unico servicio expone seis conversiones, simplificando el despliegue y la gestion de versiones frente a seis pipelines independientes.
- Generacion condicionada multimodal: con `mode="composed"` y pesos (text 2.0, audio 2.0) se generan imagenes que integran una descripcion textual con un ambiente sonoro dado, util en videojuegos o diseno de escenas.
- Validacion de consistencia entre modalidades: producir texto, imagen y audio a partir de una misma semilla de condicion para comprobar coherencia semantica en estudios de representacion multimodal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: entorno a 24 GB de GPU para cargar conjuntamente el denoiser de 558,6M, el autoencoder de texto (Qwen3-0.6B + Qwen3-1.7B con LoRA) y los codecs CLIP/unCLIP/CLAP/AudioLDM-S.
- GPU recomendadas: A100 40/80 GB, H100 o similares de clase profesional; no se documentan opciones de menor memoria.
- Consumer GPU: no cabe en RTX 4080/4090 de 16/24 GB de forma estricta segun el requisito declarado (24 GB); no hay cuantizaciones publicadas para reducir huella.
- Opciones de despliegue: libreria `modaliff` con `Modaliff.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo autorregresivo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. No se aportan datos de modelos comparables de proposito general any-to-any con difusion de tokens en la informacion suministrada.

## Limitaciones y advertencias
- Licencia no declarada: el repositorio no indica licencia, por lo que no se puede asumir uso comercial sin confirmacion del autor.
- Idiomas no declarados: los datos de entrenamiento textual provienen de LAION-Aesthetics, AudioCaps y VGGSound, mayoritariamente en ingles, y no se documenta cobertura multilingue.
- Riesgo de alucinacion en las rutas →texto (imagen→texto y audio→texto), dado que los captions se generan por un decoder Qwen3-1.7B con LoRA sin verificacion.
- Resolucion y duracion fijas por arquitectura: latentes de texto 32×256, imagen 1×768 y audio 1×512; no se documentan variantes de mayor resolucion ni de audio mas alla de 16 kHz.
- Dependencia de codecs externos: los decoders de imagen (Stable unCLIP-small) y audio (AudioLDM-S v2) se descargan de terceros en el primer uso, con las restricciones de licencia propias de esos componentes.
- Repositorio recien creado, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion de la comunidad.
- Requisito de 24 GB de VRAM limita el despliegue en entornos consumer y en instancias pequenas de nube.
- Al ser difusion con 50 pasos DDIM, la latencia por generacion es mayor que la de modelos autorregresivos de tamano comparable; no se publican medidas.

## Enlaces
- Hugging Face: https://huggingface.co/kvmduc3/modaliff
- Paper (arXiv): https://arxiv.org/abs/2610.25533
- Project page: https://kvmduc.github.io/modaliff-website/
