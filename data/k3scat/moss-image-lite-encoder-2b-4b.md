# k3scat/MOSS-Image-Lite-Encoder-2B-4B

## Resumen

MOSS-Image Lite Encoder es un par de codificadores de texto (2B y 4B) desarrollados por k3scat que sustituyen al codificador de 9B parámetros del modelo de generación de imágenes MOSS-Image, manteniendo una calidad de imagen casi equivalente. El proyecto es no oficial y no está afiliado a OpenMOSS; se distribuye como complemento para el nodo ComfyUI-MOSS-Lite.

Ambos modelos parten de la familia Qwen3.5 (2B y 4B) y se han entrenado para reproducir la salida del codificador original de 9B, añadiendo un conector que adapta la representación al formato que espera MOSS-Image. La propuesta reduce el consumo pico de memoria de 10,2 GB (9B en 4 bits) a entre 8,0 GB (2B en int8) y 8,6 GB (4B en w4a8), lo que acerca su despliegue a GPU de consumo.

Su relevancia actual reside en que permite ejecutar el pipeline completo de MOSS-Image en hardware más modesto con pérdidas muy limitadas: según la evaluación del autor, los codificadores Lite se sitúan a unos 1 punto porcentual del 9B en fidelidad de detalles sobre 1.007 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (2B y 4B) con conector de proyección al espacio de MOSS-Image |
| Parametros totales | 2B y 4B (dos variantes) |
| Parametros activos | No aplica (modelos densos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (variante 2B) y w4a8 (variante 4B) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Ficheros disponibles:

| Fichero | Tamaño | Memoria pico GPU | Uso recomendado |
|---|---:|---:|---|
| `moss_lite_encoder_2b_int8.safetensors` | 2,6 GB | 8,0 GB | Mayoría de prompts y personajes con nombre |
| `moss_lite_encoder_4b_w4a8.safetensors` | 3,5 GB | 8,6 GB | Personas realistas |

## Arquitectura y entrenamiento

Cada codificador es un Qwen3.5 (2B o 4B) ajustado para emular la salida del codificador de 9B de MOSS-Image, acompañado de un conector que traduce las representaciones al formato esperado por el generador. No se indica el número total de tokens de entrenamiento ni la composición exacta por idioma.

El 4B se entrenó sobre 25.000 prompts; el 2B, sobre 50.000 adicionales centrados en personajes con nombre. Las fuentes incluyen `Goku-OpenLab/gpt-image-2-prompts-datasets` (CC BY 4.0), TextAtlas5M (MIT), 水仙的AI提示词 (Attribution Required License v1.0), el conjunto `cyberlangke/moss-image-mini-encoder-dataset` y prompts generados a partir de plantillas sobre nombres de personajes extraídos de Danbooru y del MOSS-Image Character Catalog. Los prompts de los benchmarks se reservaron únicamente para evaluación.

## Capacidades

- Codificación de prompts de texto para generación de imágenes con MOSS-Image en ComfyUI.
- Representación de idiomas: inglés y chino.
- Fidelidad de detalles finos en prompts complejos.
- Generación de personajes con nombre (anime y videojuegos) a partir del nombre propio, entrenado específicamente en la variante 2B sobre 5.000 personajes populares.
- Reproducción de texto renderizado en inglés y chino en la imagen generada.
- Compatibilidad con escenas nuevas combinando personaje y contexto.
- No soporta edición de imágenes (el flujo de edición envía imágenes a través del codificador y falla).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso: su función es exclusivamente como text encoder.

## Casos de uso

- Generación de imágenes en ComfyUI en GPU de 8-10 GB: sustituir el codificador de 9B por el Lite 2B int8 reduce el consumo pico a 8,0 GB, permitiendo ejecutar los flujos de MOSS-Image en tarjetas de 10 GB.
- Producción de ilustraciones con personajes conocidos: el 2B fue entrenado sobre 5.000 personajes populares y reproduce 92 % de los 177 personajes de evaluación, frente al 82 % del 4B y 94 % del 9B.
- Renderizado de prompts con texto en chino: ambos Lite rinden mejor que el 9B en texto chino correcto (50,4 % frente a 43,2 %), útil para packs de carteles y material gráfico con textos en chino.
- Retratos y escenas con personas realistas: el 4B w4a8 puntúa 83,5 % en prompts sobre personas, ligeramente por encima del 9B (83,0 %).
- Renderizado de texto en inglés en la escena: los Lite obtienen 87,4 % (2B) y 88,7 % (4B) frente a 90,8 % del 9B, brecha dentro del margen aleatorio según el autor.
- Flujos turbo de inferencia rápida: los resultados se han validado con turbo LoRA de 8 pasos y CFG 1, un ajuste adecuado para iteración rápida de prompts con una sola pasada.
- Despliegues con memoria limitada en entornos ComfyUI on-premise: permite mantener en memoria el pipeline completo en tarjetas de consumo con más margen que el 9B en 4 bits.

## Benchmarks y rendimiento

Evaluación sobre 1.007 prompts de OneIG-Bench y DPG-Bench (44 % en chino), una imagen por prompt con las mismas semillas, turbo LoRA de 8 pasos y CFG 1, evaluados con Qwen3-VL-4B:

| Codificador de texto | Detalles correctos | Texto inglés correcto | Texto chino correcto | Personajes correctos |
|---|---:|---:|---:|---:|
| 9B original, precisión completa | 84,7 % | 90,8 % | 43,2 % | 94 % |
| Lite 4B, 4 bits | 84,7 % | 88,7 % | 50,4 % | 82 % |
| Lite 2B, 8 bits | 84,4 % | 87,4 % | 50,4 % | 92 % |

Resultado adicional: en 40 prompts con los ajustes oficiales de MOSS-Image (50 pasos, CFG 3, sin LoRA), los detalles correctos fueron 87,0 % para el 2B y 85,4 % para el 9B (el 4B no se evaluó allí). En un subconjunto de 89 personajes excluidos del entrenamiento del 2B, este acertó el 40 % frente al 62 % del 9B.

## Requisitos de hardware

- VRAM pico del proceso completo de ComfyUI a 1024×1024 y 8 pasos: 8,0 GB con el 2B int8 y 8,6 GB con el 4B w4a8 (medido en una RTX 5090 limitada a 10 GB). El 9B en 4 bits llega a 10,2 GB.
- GPU recomendadas: RTX 5090 o superior para margen amplio; según el autor, todavía no se ha probado en una tarjeta real de 10 GB, por lo que el ajuste en modelos como RTX 3080 de 10 GB no está verificado.
- Peso en disco: 2,6 GB (2B int8) y 3,5 GB (4B w4a8); el repositorio completo ocupa 6,0 GB.
- Despliegue: nodo ComfyUI-MOSS-Lite dentro de ComfyUI, colocando el fichero en `ComfyUI/models/text_encoders/` y cargándolo con el nodo Load MOSS Lite Encoder. También requiere el modelo MOSS-Image instalado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria pico | Detalles correctos | Licencia |
|---|---|---:|---:|---:|---|
| MOSS-Image text encoder 9B (original) | 9B | 4 bits | 10,2 GB | 84,7 % | Apache-2.0 |
| MOSS-Image Lite Encoder 4B | 4B | w4a8 | 8,6 GB | 84,7 % | Apache-2.0 |
| MOSS-Image Lite Encoder 2B | 2B | int8 | 8,0 GB | 84,4 % | Apache-2.0 |

Otras alternativas de codificadores de texto para modelos de difusión (T5-XXL, Qwen2-VL basados) no se evalúan en la información disponible.

## Limitaciones y advertencias

- Los codificadores Lite a veces añaden o colocan mal detalles en la imagen, como muestra el conjunto de fallos publicado por el autor.
- Algunos personajes salen incorrectos, como Ichigo; los personajes desconocidos por MOSS-Image (por ejemplo, recientes) no funcionan con ningún codificador.
- El texto pequeño alrededor de un título suele aparecer mal escrito, igual que con el 9B.
- Solo acepta prompts de texto: la edición de imágenes no funciona porque envía imágenes a través del codificador.
- Ambos Lite y el 9B escriben a menudo otros idiomas cuando se pide chino; el 9B lo hace con más frecuencia.
- El entrenamiento del 2B cubre 5.000 personajes populares, lo que puede introducir un sesgo hacia personajes muy conocidos y perder precisión en personajes menos populares (40 % frente a 62 % del 9B en 89 personajes no vistos durante el entrenamiento).
- El proyecto es no oficial y no está afiliado a OpenMOSS: la compatibilidad con versiones futuras de MOSS-Image no está garantizada.
- El pico de memoria se midió en una GPU limitada a 10 GB, no en hardware de 10 GB real; el margen real en tarjetas de 8 GB no está documentado.
- Licencia Apache-2.0, coherente con Qwen3.5 y MOSS-Image; los datasets de entrenamiento tienen licencias propias (CC BY 4.0, MIT y Attribution Required License v1.0) que conviene revisar en despliegues comerciales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/k3scat/MOSS-Image-Lite-Encoder-2B-4B
- Nodo ComfyUI-MOSS-Lite: https://github.com/k3scat/ComfyUI-MOSS-Lite
- README en chino del nodo: https://github.com/k3scat/ComfyUI-MOSS-Lite/blob/main/README.zh-CN.md
- Modelo MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- OneIG-Bench: https://github.com/OneIG-Bench/OneIG-Benchmark
- DPG-Bench (ELLA): https://github.com/TencentQQGYLab/ELLA
- Dataset Goku-OpenLab/gpt-image-2-prompts-datasets: https://huggingface.co/datasets/Goku-OpenLab/gpt-image-2-prompts-datasets
- Dataset TextAtlas5M: https://huggingface.co/datasets/CSU-JPG/TextAtlas5M
- Prompts de 水仙的AI提示词: https://github.com/BaYue-SYJ/shuixian-prompts
- Dataset cyberlangke/moss-image-mini-encoder-dataset: https://huggingface.co/datasets/cyberlangke/moss-image-mini-encoder-dataset
- MOSS-Image Character Catalog: https://huggingface.co/datasets/hide1/MOSS-Image-Character-Catalog
- Tagger de anime wd-eva02-large-tagger-v3: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Danbooru: https://danbooru.donmai.us
