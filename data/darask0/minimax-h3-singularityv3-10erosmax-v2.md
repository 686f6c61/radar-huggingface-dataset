# darask0/MiniMax-H3-SingularityV3-10ErosMax-v2

## Resumen

MiniMax-H3-SingularityV3-10ErosMax-v2 es un modelo derivado por fusión (merge) de MiniMax H3, publicado por el usuario darask0, que combina en un único conjunto de pesos la generación de vídeo (text-to-video, image-to-video y referencia a vídeo) y la generación y edición de imagen del transformer H3-Image. Se construye a partir de tres modelos: DataifyResearch/Minimax-h3_Singularity_V3, TenStrip/10Eros-Max y Lakonik/pi-H3, tomando como base oficial los transformers FL2VA y ref2va de MiniMax H3.

El objetivo de la fusión es resolver un problema concreto: en la versión anterior de la mezcla (RawV1), el transformer alteraba demasiado la imagen de entrada cuando se usaba para editar en H3-Image. Esta v2 incorpora solo la diferencia propia de Singularity V3 respecto a su base (sin el token refiner de Singularity, que causaba fallos en edición), toma únicamente el MLP de 10Eros-Max tras eliminar por regresión de mínimos cuadrados el componente turbo con tres LoRAs públicos, y añade adaptadores pi-H3 1.5 reajustados a esta mezcla concreta.

Es relevante porque demuestra una técnica de composición quirúrgica de pesos (aplicación selectiva por bloques, atenuación de la atención en bloques tardíos y eliminación de destilación turbo) que permite obtener un modelo multitarea de generación audiovisual sin sumar capacidades con efectos colaterales graves. El repositorio ocupa 64,5 GB y se distribuye en un maestro BF16 (40,3 GB) y una versión INT8 (23,0 GB) con bloques 0, 1, 47, 48 y 49 en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (derivado de MiniMax H3, tipos FL2VA y ref2va) con ramas de vídeo y audio; fusión por bloques de pesos de proyección |
| Parametros totales | no disponible (peso del maestro BF16: 40,3 GB; INT8: 23,0 GB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de vídeo probada: hasta 124 frames a 1280x720) |
| Tipos de cuantizacion | BF16 (maestro) e INT8 ConvRot con bloques 0, 1, 47, 48 y 49 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other), con límites territoriales y Acceptable Use Policy |
| Formato de pesos | safetensors; incluye adaptadores LoRA pi-H3 1.5 en safetensors; requiere text encoder y VAE de Comfy-Org/MiniMax-H3 |

## Arquitectura y entrenamiento

No es un modelo entrenado desde cero, sino una fusión aritmética de pesos. Cada bloque de proyección (attn.qkv_proj, attn.out_proj, mlp.fc1, mlp.fc2) se calcula como: pesos oficiales FL2VA más S veces la diferencia entre Singularity V3 y su base (con S = 0,5 en la atención de los bloques 25-49 y S = 1 en el resto), más la diferencia entre el MLP de 10Eros-Max raw v1.0 y los pesos oficiales FL2VA una vez eliminado el componente turbo. Todo lo demás (normas, adaLN, token refiner, capas de entrada y salida) procede del FL2VA oficial.

Del componente turbo de 10Eros-Max se elimina la destilación en dos etapas: primero se resta el ajuste de mínimos cuadrados sobre tres LoRAs turbo públicos por matriz, y luego se resta el residuo dentro del subespacio generado por esos tres LoRAs. Las sustituciones completas de tensor de los adaptadores (adaLN y capa final) se calculan como el modelo actual más la diferencia entre pi-H3 y FL2VA oficial. No se han incrustado pesos de H3-Image, porque hacerlo rompía la generación de vídeo en todos los modos. El archivo `merge.json` lista las fuentes exactas.

## Capacidades

- Generación de vídeo texto a vídeo (t2v), imagen a vídeo (i2v) y vídeo con referencia de 1, 2 y 4 imágenes.
- Generación de vídeo con pista de audio: todos los archivos probados contienen flujo de vídeo y flujo de audio.
- Generación de imagen texto a imagen (H3-Image), en carga directa como transformer alternativo de H3-Image.
- Edición de imagen manteniendo la fidelidad respecto a la imagen de entrada y respecto al transformer original de H3-Image.
- Generación con referencia de imagen: una imagen, dos imágenes y hoja de personaje (character sheet).
- Aceleración por destilación pi-H3 1.5: 2 y 4 pasos mediante adaptadores ajustados a esta mezcla concreta.
- Compatibilidad con LoRAs de estilo (se probaron 4 trabajos con LoRA de estilo).
- No se ha entrenado ni verificado RLHF, tool calling, razonamiento multilingüe ni capacidades de agentes; esos campos no aplican a este tipo de modelo.

## Casos de uso

- Edición de imágenes en flujo de producción: cargar el safetensors INT8 como transformer de H3-Image (8 pasos en las pruebas) para editar fotografías manteniendo la composición de entrada, con una desviación media de 6,11 respecto a la imagen original frente a 7,14 de la fusión anterior.
- Generación de vídeo con imagen de referencia: usar i2v a 50 pasos (640x384, 39 frames) o escalar a 1280x720 con 73 frames (50 pasos), aprovechando que el modelo conserva las capacidades de ref2va y FL2VA de MiniMax H3.
- Generación rápida en 2 o 4 pasos: aplicar los adaptadores pi-H3 1.5 con Euler, `max_raw_t=1.0`, `final_step_size_scale=0.5`, vídeo shift 12, audio shift 3 y CFG 1 para bajar el coste de inferencia sin turbo incrustado.
- Vídeo con audio integrado: generar clips de hasta 124 frames a 1280x720 en 4 pasos con pista de audio, útil para prototipos de publicidad o animación breve donde se necesita sincronía básica de audio.
- Hoja de personaje y consistencia entre tomas: usar la generación con referencia de dos imágenes y hoja de personaje que el autor validó en 40 trabajos de imagen con 3 semillas cada uno.
- Experimentación en motores propios: el autor lo valida en un motor C++/CUDA, por lo que encaja en pipelines de investigación que ya carguen transformers H3 personalizados y necesiten control fino de pasos y shifts.
- Edición con LoRA de estilo: combinar los pesos fusionados con LoRAs de estilo para reestilizar sin alterar la estructura de la imagen, ya que la mezcla está pensada para no sustituir el transformer de edición con efectos colaterales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica una medida de edición sobre 4 prompts y 3 semillas (diferencia absoluta media x100, menor es más fiel):

| Transformer | vs input | vs resultado stock |
|---|---|---|
| H3-Image stock | 5,23 | 0 |
| Fusión anterior (RawV1) | 7,14 | 4,75 |
| Base FL2VA + todo Singularity V3 | 6,68 | 4,03 |
| Igual, sin token refiner de Singularity | 6,43 | 3,16 |
| Este modelo | 6,11 | 2,86 |

Trabajos de validación: 40 trabajos de imagen (text-to-image, edición y referencia con 1 y 2 imágenes y hoja de personaje, 3 semillas, 4 con LoRA de estilo) y 21 trabajos de vídeo (t2v, referencia con 1, 2 y 4 imágenes, i2v 50 pasos 640x384 39 frames, pi-H3 a 4 y 2 pasos, 1280x720 a 73 frames y 124 frames). Error relativo de pesos: el BF16 difiere de la fórmula como máximo un 0,16 %, y el INT8 alrededor de un 1 %.

## Requisitos de hardware

- Fichero INT8: 23,0 GB en disco, más bloques seleccionados en BF16; requiere al menos 24 GB de VRAM para cargar en memoria completa y margen para activaciones de vídeo.
- Fichero BF16 maestro: 40,3 GB, pensado para GPUs de 80 GB (A100/H100) o para cargar por CPU/paged.
- GPU consumer: en RTX 4090 (24 GB) el INT8 es el único fichero con posibilidades reales de carga, pero la generación de vídeo a 1280x720 con 124 frames requiere probar y puede exceder la VRAM disponible.
- Text encoder y VAE adicionales de Comfy-Org/MiniMax-H3, no incluidos en el peso indicado.
- Despliegue: no se ha probado en ComfyUI ni en diffusers; el autor solo lo validó en su motor C++/CUDA. No hay integración confirmada con vLLM, llama.cpp, Ollama ni TGI (son motores de LLM, no de difusión).
- Latencia y throughput: no disponibles; el autor no publica tiempos por generación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-SingularityV3-10ErosMax-v2 | Merge de difusión (vídeo + imagen) | no disponible (40,3 GB BF16 / 23,0 GB INT8) | no disponible | MiniMax H3 Community License | Hugging Face |
| DataifyResearch/Minimax-h3_Singularity_V3 | Base de la fusión | no disponible | no disponible | no disponible | Hugging Face |
| TenStrip/10Eros-Max | Base de la fusión | no disponible | no disponible | no disponible | Hugging Face |
| Lakonik/pi-H3 | Adaptador de destilación | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No se han generado vídeos con el fichero BF16; solo se han comprobado sus pesos. Las pruebas de calidad se hicieron con el INT8.
- El contenido para adultos no se ha probado; al excluir el token refiner de Singularity y reducir a la mitad su atención tardía, lo que aporta Singularity V3 para ese contenido puede debilitarse y no se ha cuantificado.
- El audio solo se ha verificado en presencia y nivel, no en coherencia semántica o sincronía fina.
- La eliminación de turbo se valida contra tres LoRAs públicos; una destilación fuera del subespacio generado por ellos podría no eliminarse.
- La composición de imagen (text-to-image) difiere del transformer original de H3-Image: es más frontal y algo más oscura; los cambios de color ("cold blue light") salen más fuertes de lo esperado.
- Los adaptadores pi-H3 1.5 publicados solo encajan con esta mezcla y viceversa; no son intercambiables con la fusión anterior.
- La licencia es la MiniMax H3 Community License Agreement, con límites territoriales y Acceptable Use Policy que pueden restringir el uso comercial según el país o el caso de uso; las porciones de LTX 2.3, Wan 2.2 y Krea 2 heredadas vía 10Eros-Max tienen sus propias licencias.
- No hay evalúo de sesgos, alucinación ni fidelidad multilingüe; el repositorio indica 0 descargas y 0 likes en la fecha de consulta, lo que limita la validación independiente.
- No integrado en ComfyUI ni diffusers; cualquier despliegue requiere conocer la interfaz del transformer de MiniMax H3.

## Enlaces

- Hugging Face: https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosMax-v2
- Fusión anterior (referencia): https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va
- Modelo base 1: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base 2: https://huggingface.co/Lakonik/pi-H3
- Modelo base 3: https://huggingface.co/TenStrip/10Eros-Max
- Text encoder y VAE: https://huggingface.co/Comfy-Org/MiniMax-H3
