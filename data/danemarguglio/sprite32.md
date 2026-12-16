# danemarguglio/sprite32

## Resumen

sprite32 es un modelo de difusion text-to-image especializado en generar sprites de 32x32 pixeles en formato RGBA premultiplicado: pixel art, iconos, imagenes estilo emoji y texto corto renderizado. Lo desarrolla danemarguglio y se entrena desde cero, sin partir de un modelo base de difusion preentrenado. El repositorio de Hugging Face contiene tres variantes: sprite32 1.1 (la actual), sprite32 1.0 (primera release) y sprite32 1.0 fast (destilada de 1.0).

La arquitectura es un `UNet2DConditionModel` de diffusers con tres niveles (128/256/512 canales, dos bloques por nivel, self-attention y cross-attention en todos los niveles, atencion con QK-norm), con precondicionamiento EDM y ponderacion de incertidumbre aprendida. El lado de texto usa estados de tokens de Qwen3-4B (hasta 63 tokens) que pasan por un adaptador de dos bloques hacia la cross-attention, mas el estado pooled de CLIP ViT-B/32. El UNet con adaptador de texto tiene 160,4M parametros en 1.1 y 143,5M en 1.0.

Es relevante porque resuelve un nicho muy concreto (sprites de baja resolucion con canal alfa y texto legible) con un coste de inferencia muy bajo: 1,0 s por sprite en una RTX 5090 en la version 1.1 y 0,16 s en la version fast, con un pico de memoria de 2,6 GiB en fast y unos 8,7-9,1 GiB en 1.0/1.1. La version 1.1 incorpora tokens por caracter para mejorar el deletreo de cadenas cortas y datos sinteticos generados por IA (1.391.483 sprites, el 11,5% de los sorteos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DConditionModel (diffusers) con 3 niveles (128/256/512 canales), 2 bloques por nivel, self- y cross-attention con QK-norm; precondicionamiento EDM y learned uncertainty weighting |
| Parametros totales | 160,4M (UNet + adaptador de texto en 1.1); 143,5M (UNet + adaptador en 1.0 y 1.0 fast) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (hasta 63 tokens de texto de Qwen3-4B, mas hasta 16 tokens de caracter en 1.1) |
| Tipos de cuantizacion | no disponible (pesos en fp32 en el repo) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos; texto renderizado en cadenas cortas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `unet_ema0.9999/`, fp32, 612 MB en 1.1 y 548 MB en 1.0) |

## Arquitectura y entrenamiento

El modelo de imagen es un UNet de diffusers que opera sobre 32x32 RGBA premultiplicado. Los estados de tokens de Qwen3-4B (hasta 63 tokens) pasan por un adaptador de dos bloques hacia la cross-attention; el estado pooled de `openai/clip-vit-base-patch32` se suma al flujo de embeddings. Ambos encoders de texto estan congelados y se descargan de sus propios repositorios bajo sus propias licencias (en 1.1 y 1.0 no se incluyen en el repo). La version 1.0 usa la penultima capa de Qwen3-4B; la 1.1 usa la media de todas sus capas, escalada a RMS unitaria por token. Se usaron etiquetas de calidad y categoria en entrenamiento; en muestreo se usa calidad 5 y sin categoria.

En 1.1 el UNet es el mismo que en 1.0 y los cambios estan en el lado de texto y en los datos. Se anaden tokens por caracter: la cadena que el prompt pide escribir se extrae del prompt (primera cadena entre comillas, o las palabras tras "says", "that reads", "labelled", "the word", etc., en `hf_chars.py`) y se entrega al adaptador como hasta 16 tokens extra, uno por caracter; la misma regla se aplico a las captions de entrenamiento y el 10% de las captions se entrenaron sin caracteres. Tambien se corrige el caso de prompts de un solo token ("sword"), que 1.1 ignoraba: se transforman en "a sword" o "an apple" antes de codificar (`llm_short_fix`), pasando de 0,438 a 0,967 en el benchmark de prompts de una a tres palabras sin estilo. El conjunto de entrenamiento de 1.1 tiene 2.603.774 imagenes: 594.449 de las fuentes hechas a mano de 1.0 (57,5% de los sorteos), 86.169 de 27 fuentes nuevas hechas a mano (9,5%), 1.391.483 sprites 16x16 generados por IA del dataset `Angais/pixel-art-atlas-1.4m` (11,5%), 148.445 composiciones generadas por script (9,5%) y 343.639 imagenes de texto renderizado con fuentes bitmap (9,1%). 1.0 se entreno con 660k imagenes, ninguna generada por otro modelo de imagen. 1.0 fast se destila de 1.0 con un text encoder mucho mas pequeno (Qwen3-0.6B afinado, incluido) y 12 pasos de UNet por imagen en lugar de 70.

## Capacidades

- Generacion text-to-image de sprites de 32x32 en RGBA premultiplicado: pixel art, iconos, imagenes estilo emoji.
- Renderizado de texto corto legible dentro de la imagen; en 1.1 se deletrean cadenas cortas con mucha mas frecuencia que en 1.0 y se ponen menos letras no deseadas en carteles y botones.
- Seguimiento de recuentos y posiciones ("three coins", "a key to the left of a chest") en 1.1.
- Prompts de una a tres palabras sin estilo: corregido en 1.1 con `llm_short_fix` (0,967 frente a 0,898 en 1.0 en el benchmark citado).
- Control de calidad y categoria mediante etiquetas durante el entrenamiento (en muestreo, calidad 5 y sin categoria).
- Generacion por lotes con semillas: los ejemplos usan 16 semillas por prompt y seleccion manual.
- No dispone de tool calling, function calling, agentes, vision de entrada ni modo thinking: es un modelo de difusion text-to-image puro.
- Capacidades multilingues: no disponibles (los ejemplos y el benchmark citados estan en ingles).

## Casos de uso

- Generacion de assets para videojuegos 2D: el modelo produce sprites de 32x32 con canal alfa listos para usar en motores como Godot o Unity, con prompts como "pixel art cow, side view" y 8 variantes por semilla para elegir.
- Creacion de iconos y emojis para interfaces: 32x32 RGBA es el tamano tipico de iconos de barra de herramientas y favicons; la version fast (0,16 s por sprite en RTX 5090) permite generar lotes grandes en diseno iterativo.
- Carteles y rotulos dentro de escenas pixel art: en 1.1 se puede pedir `a wooden sign that says "SHOP"` y el modelo lee la cadena entre comillas y la recibe caracter a caracter, lo que reduce errores de deletreo.
- Composicion de escenas con recuentos y posiciones: prompts como "three coins" o "a key to the left of a chest" permiten generar elementos colocados de forma relativa, util para prototipado de niveles y tilesets.
- Prototipado rapido de interfaces retro: con 12 pasos y 2,6 GiB de pico en la version fast, se puede ejecutar en una GPU consumer o incluso en CPU (0,70 s por sprite en un CPU de 16 nucleos) para generar variantes en un pipeline de diseno.
- Generacion de datasets sinteticos de pixel art: el modelo puede producir lotes controlados por semilla y prompt para aumentar conjuntos de entrenamiento de clasificadores o detectores de sprites.
- Demos web y herramientas interactivas: el autor ofrece una demo en sprite32.com; la version fast, con 2,3 GB de descarga incluyendo el text encoder, es la candidata para despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita dos cifras internas: FID contra el conjunto held-out (1.0 puntua mejor que 1.1, sin cifras concretas) y un benchmark de prompts de una a tres palabras sin estilo donde 1.0 obtiene 0,898, 1.1 sin la correccion 0,438 y 1.1 con `llm_short_fix` 0,967.

Datos de rendimiento medidos por el autor:

| Metrica | 1.1 | 1.0 | 1.0 fast |
|---|---:|---:|---:|
| Un sprite en RTX 5090 | 1,0 s | 0,88 s | 0,16 s |
| Un sprite en CPU de 16 nucleos | no medido | 4,0 s | 0,70 s |
| Pico de memoria GPU | ~8,7 GiB | 9,1 GiB | 2,6 GiB |
| Descarga con text encoders | ~8,8 GB | ~8,7 GB | ~2,3 GB |
| Pasos de muestreo | 35 (DPM-Solver++ 2M, guidance 3) | 35 (DPM-Solver++ 2M, guidance 3) | 12 (DPM-Solver++ 2M, guidance integrado) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,7 GiB en 1.1, 9,1 GiB en 1.0 y 2,6 GiB en 1.0 fast (pico medido por el autor).
- GPU recomendadas: RTX 5090 para los tiempos citados (1,0 s en 1.1, 0,88 s en 1.0, 0,16 s en fast). No se han publicado tiempos para A100, H100 ni otras GPU.
- Cabe en GPU consumer: la version fast (2,6 GiB) cabe en practicamente cualquier GPU consumer moderna; 1.0 y 1.1 (~9 GiB) caben en GPU con 12 GB o mas, como RTX 3060 12GB, RTX 4070 o RTX 4090.
- Opciones de despliegue: el repositorio oficial (github.com/danemarguglio/sprite32) con `hf_sample.py`; el pipeline es de diffusers (`UNet2DConditionModel`) y los pesos son safetensors, por lo que es compatible con el ecosistema diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: 1,0 s por sprite en RTX 5090 (1.1), 0,88 s (1.0) y 0,16 s (fast); en CPU de 16 nucleos, 4,0 s (1.0) y 0,70 s (fast). No se han publicado cifras de throughput por lotes.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La model card solo compara las tres variantes del propio modelo:

| | 1.1 | 1.0 | 1.0 fast |
|---|---:|---:|---:|
| Text encoder | Qwen3-4B congelado, no incluido | Qwen3-4B congelado, no incluido | Qwen3-0.6B afinado, incluido |
| Pasos de muestreo | 35 | 35 | 12 |
| Parametros (UNet + adaptador) | 160,4M | 143,5M | 143,5M |
| Imagenes generadas por IA en entrenamiento | 1.391.483 de 2.603.774 | ninguna | ninguna (destilada de 1.0) |
| Pico de VRAM | ~8,7 GiB | 9,1 GiB | 2,6 GiB |
| Descarga | ~8,8 GB | ~8,7 GB | ~2,3 GB |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos especificos.
- Riesgo de alucinacion: en texto renderizado, 1.0 escribia cadenas held-out con un caracter de error aproximadamente con la misma frecuencia con que acertaba; 1.1 mejora el deletreo pero sigue siendo un modelo de difusion de 32x32, por lo que las cadenas largas o complejas son propensas a errores.
- Limitaciones de contexto o idioma: el modelo trabaja con hasta 63 tokens de Qwen3-4B mas hasta 16 tokens de caracter en 1.1; los prompts de un solo token se ignoraban en 1.1 sin la correccion `llm_short_fix` (activada en la carpeta distribuida). No hay datos de soporte multilingue.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero los text encoders (Qwen3-4B y CLIP ViT-B/32) se descargan de sus propios repositorios bajo sus propias licencias; en 1.1 y 1.0 no se incluyen en el repo. Revisar ambas licencias antes de uso comercial.
- Caveats para produccion: 1.1 incluye 1.391.483 sprites generados por IA en su entrenamiento (11,5% de los sorteos), lo que puede tener implicaciones de licencia segun el dataset de origen (`Angais/pixel-art-atlas-1.4m`); 1.0 no tiene imagenes generadas por IA. 1.0 puntua mejor que 1.1 en FID contra el conjunto held-out. No existe version fast de 1.1. No se han publicado resultados de benchmarks externos ni comparativas con otros modelos.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica un proyecto de nicho con poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/danemarguglio/sprite32
- Codigo: https://github.com/danemarguglio/sprite32
- Demo online: https://sprite32.com
- Dataset citado en el entrenamiento de 1.1: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Text encoder 1.1 y 1.0: https://huggingface.co/Qwen/Qwen3-4B
- Text encoder 1.0 fast: https://huggingface.co/Qwen/Qwen3-0.6B
- Encoder de imagen pooled: https://huggingface.co/openai/clip-vit-base-patch32
