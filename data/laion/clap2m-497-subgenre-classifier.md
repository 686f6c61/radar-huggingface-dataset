# laion/clap2m-497-subgenre-classifier

## Resumen

`laion/clap2m-497-subgenre-classifier` es un clasificador de subgeneros musicales con 497 clases, publicado por LAION y construido sobre el codificador de audio `laion/clap2-medium-audioxl-s1B` (CLAP2-M), que produce embeddings de audio de 640 dimensiones a partir de espectrogramas NaFlexMel de 32 kHz. El repositorio libera dos variantes entrenables: un MLP congelado de 1,44 M de parametros (2,8 MB en bf16) que opera sobre embeddings CLAP2-M congelados, y una variante con LoRA de rango 64 sobre los 12 bloques de atencion del ViT de CLAP2-M mas el MLP (4,39 M de parametros, 8,4 MB en bf16).

El modelo resuelve etiquetado fino de subgeneros y verificacion de pureza de genero en catalogos musicales, con una taxonomia de 497 clases que cubre metal, electronica, hip-hop, rock, jazz, clasica, folk, pop, world y bandas sonoras. Es relevante porque comparte el backbone con el resto de la suite de comprension musical de LAION (estetica condicional por subgenero y emocion-40 con arousal/valence), de modo que una sola pasada del codificador congelado puede alimentar varias cabezas.

Los resultados held-out a nivel de cancion son Top-1 del 46,37 %, Top-5 del 74,45 % y Top-10 del 80,92 % para la variante LoRA r=64, frente al 0,20 % de azar en 497 clases. La licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP2-M (ViT de audio con embeddings de 640 dimensiones, NaFlexMel a 32 kHz) + cabeza MLP 640 -> 1024 -> 512 -> 497; variante LoRA r=64 (alpha=64) en `attn.qkv` y `attn.proj` de los 12 bloques ViT |
| Parametros totales | 1,44 M entrenables (MLP congelado); 4,39 M entrenables (LoRA r=64 + MLP, de los cuales 2,95 M son parametros LoRA). El backbone CLAP2-M se carga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; la inferencia usa ventanas de audio de 20 s con hasta 4 ventanas por pista (`window_sec=20.0`, `max_windows=4`) |
| Tipos de cuantizacion | Pesos publicados en bf16 (2,8 MB y 8,4 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch), cargados via `open_clip` |

## Arquitectura y entrenamiento

El modelo es un clasificador discriminativo sobre el backbone CLAP2-M: el codificador de audio genera un embedding de 640 dimensiones y una cabeza MLP de tres capas (640 -> 1024 -> 512 -> 497) produce logits y probabilidades sobre 497 subgeneros. La variante LoRA anade adaptadores de rango 64 con alpha=64 en las proyecciones `attn.qkv` y `attn.proj` de los 12 bloques de atencion del ViT, lo que aporta 2,95 M de parametros adicionales y mejora el Top-1 a nivel de cancion en +2,04 puntos y el MRR en +1,82 puntos respecto al MLP congelado.

El entrenamiento se realizo sobre un dataset musical interno de 69.803 clips de 23.282 canciones que cubren las 497 subgeneros, con 64.804 clips y 21.615 canciones de entrenamiento y una validacion estrictamente agrupada por cancion de 4.999 clips y 1.667 canciones no vistas que cubren las 497 clases. La funcion de perdida es Soft-Target Categorical Cross-Entropy con `label_smoothing=0.02`. La evaluacion a nivel de cancion promedia los logits de multiples segmentos de cada cancion no vista.

## Capacidades

- Clasificacion de audio musical en 497 subgeneros con probabilidades y logits por clase.
- Salida de vectores de 497 dimensiones (`probs` y `logits`) utilizables como embeddings de estilo para clustering, recuperacion por similitud y analisis de taxonomias jerarquicas.
- Agregacion a nivel de pista mediante pooling de logits sobre varias ventanas de audio de 20 s.
- Verificacion de pureza de genero y filtrado de datos combinada con el modelo de estetica condicional por subgenero de la misma suite.
- Inferencia por CLI (`inference.py`) y por API Python (`CLAP2MSubgenreClassifier`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de clasificacion de audio.

## Casos de uso

- Etiquetado automatico de catalogos musicales: clasificar cada pista en uno de los 497 subgeneros para poblar metadatos y motores de recomendacion, con Top-5 del 74,45 % a nivel de cancion en datos no vistos.
- Filtrado de datos de entrenamiento para modelos musicales: verificar la autenticidad de genero de un pool de audio antes de usarlo en entrenamiento, combinando el rango/probabilidad predichos con el modelo de estetica de la suite.
- Enrutamiento de contenido en plataformas de streaming: decidir a que subgenero o playlist pertenece una pista nueva usando las probabilidades Top-K y la confianza de la prediccion.
- Analisis de taxonomias y estudios de distribucion de subgeneros: usar los vectores de 497 dimensiones (`probs`/`logits`) para clustering de estilos y deteccion de subgeneros infrarepresentados en un catalogo.
- Recuperacion por similitud de estilo: indexar los logits de 497 dimensiones como firma de estilo y recuperar pistas cercanas en el espacio de subgeneros.
- Control de calidad en pipelines de generacion musical: puntuar la adherencia al subgenero solicitado de una pista generada y descartar o reetiquetar las que caen en clases no deseadas.
- Despliegue con coste minimo de encoder: en escenarios donde ya se calcula una pasada de CLAP2-M congelado (por ejemplo, junto a las cabezas de emocion y estetica), la variante MLP de 2,8 MB anade clasificacion de subgenero sin coste adicional de encoder.

## Benchmarks y rendimiento

Resultados held-out de la model card (validacion agrupada por cancion, 497 clases, azar Top-1 = 0,20 %):

| Variante | Parametros entrenables | Tamano (bf16) | Nivel | CCE Loss | Top-1 | Top-3 | Top-5 | Top-10 | Recall@5 | Macro-R@5 | MRR |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen MLP | 1,44 M | 2,8 MB | Clip (N=4.999) | 3,804 | 38,59 % | 59,15 % | 67,79 % | 76,68 % | 46,99 % | 20,62 % | 0,5155 |
| Frozen MLP | 1,44 M | 2,8 MB | Cancion (N=1.667) | 3,515 | 44,33 % | 65,63 % | 73,49 % | 80,38 % | 52,33 % | 22,25 % | 0,5709 |
| LoRA r=64 + MLP | 4,39 M | 8,4 MB | Clip (N=4.999) | 3,772 | 40,89 % | 61,41 % | 69,31 % | 77,26 % | 48,93 % | 22,41 % | 0,5360 |
| LoRA r=64 + MLP | 4,39 M | 8,4 MB | Cancion (N=1.667) | 3,468 | 46,37 % | 67,61 % | 74,45 % | 80,92 % | 53,84 % | 23,86 % | 0,5891 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: las cabezas son minimas (2,8 MB y 8,4 MB en bf16); el consumo dominante es el backbone CLAP2-M que se carga via `open_clip`, no cuantificado en la informacion disponible.
- GPU recomendadas: no se especifican en la model card; al ser un ViT de audio de tamano medio, cualquier GPU con suficiente memoria para el backbone CLAP2-M es apta.
- GPU de consumo: el modelo cabe con holgura en GPUs de consumo (RTX 4090 y similares); el cuello de botella es el backbone, no las cabezas.
- Opciones de despliegue: inferencia via `open_clip` y el script `inference.py` incluido en el repositorio (`--variant lora64` o `--variant frozen`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laion/clap2m-497-subgenre-classifier` (este) | 1,44 M / 4,39 M entrenables + backbone CLAP2-M | Ventanas de audio de 20 s, hasta 4 por pista | Top-1 46,37 %, Top-5 74,45 % (497 clases, nivel cancion) | CC-BY-4.0 | Hugging Face |
| `laion/clap2m-497-subgenre-aesthetics` | MLP apilado de 497 cabezas (375 MB bf16) + LoRA r=64/128 | Mismo backbone CLAP2-M | Median Val rho = 0,700; ROC-AUC 0,842 | CC-BY-4.0 | Hugging Face |
| `laion/clap2m-music-emotion40-arousal-valence` | MLP de 42 cabezas (7,36 MB) + cabezas individuales | Mismo backbone CLAP2-M | Arousal rho = 0,852; Valence rho = 0,770; 40 emociones median rho = 0,547 | CC-BY-4.0 | Hugging Face |
| `laion/clap2-medium-audioxl-s1B` | Backbone CLAP2-M | Embeddings de audio de 640 dimensiones | No disponible | CC-BY-4.0 | Hugging Face |

Los tres modelos de la suite comparten backbone y licencia, pero resuelven tareas distintas (clasificacion de subgenero, estetica condicional y emocion); no se dispone de comparativas con clasificadores de subgenero externos en la informacion proporcionada.

## Limitaciones y advertencias

- La taxonomia de 497 subgeneros procede de un dataset interno de LAION; clases ausentes o mal representadas en ese dataset limitaran la precision en catalogos con otra definicion de subgenero.
- El Macro-R@5 es bajo (23,86 % en la mejor variante), lo que indica rendimiento desigual entre clases: las clases raras o con pocos ejemplos sufren mas errores que la media.
- El Top-1 a nivel de cancion es del 46,37 %; para uso en produccion conviene trabajar con Top-K y umbrales de confianza, no con la etiqueta argmax aislada.
- No se documentan sesgos especificos ni riesgos de alucinacion (es un clasificador, no un generador), pero la evaluacion se limita a un unico conjunto de validacion interno agrupado por cancion.
- El backbone CLAP2-M debe cargarse aparte via `open_clip`; el repositorio solo contiene las cabezas y los adaptadores LoRA, con un tamano de repo de 0,0 GB.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas.
- No se documentan cuantizaciones alternativas ni requisitos de hardware medidos; el rendimiento en produccion depende del backbone y del hardware de audio, no de las cabezas.

## Enlaces

- Hugging Face: https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Backbone CLAP2-M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Modelo de estetica condicional por subgenero: https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Modelo de emocion-40 con arousal y valence: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
