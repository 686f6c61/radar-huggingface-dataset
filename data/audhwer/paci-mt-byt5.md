# Audhwer/paci-mt-byt5

## Resumen

PacìMT ByT5-D es un modelo de traducción automática neuronal especializado en el par de lenguas lombardo oriental (variedades bergamasca y bresciana) e italiano o inglés. Lo desarrolla Audhwer (Edoardo Signoroni) como parte del proyecto PacìMT v1.0, y se construye sobre `google/byt5-base`, un transformer byte-level de 582 millones de parámetros que opera directamente sobre bytes UTF-8 en lugar de tokens subword. El modelo resuelve un problema de bajos recursos: el lombardo oriental carece de corpus paralelos a gran escala, por lo que el autor recurrió a destilación de conocimiento desde un LLM (Kimi K3.1 Pro) para generar datos sintéticos.

La relevancia del modelo reside en su enfoque metodológico: combina preentrenamiento continuado con denoising sobre lenguas galo-itálicas y retorromances, seguido de un ajuste fino con LoRA sobre datos destilados (200k frases de Wikipedia italiana traducidas al lombardo oriental) más un pequeño conjunto de pares humanos. El resultado es un sistema que supera al propio LLM generador de datos en la dirección italiano → lombardo oriental (60,2 chrF++ frente a 57,3), según los datos publicados en la model card.

El modelo se distribuye como un repositorio que contiene tanto los pesos preentrenados de ByT5 continuado (`base/`, en bfloat16) como un adaptador LoRA (`adapter/`), y requiere cargar ambos y fusionarlos para funcionar. El adaptador no es compatible con el `google/byt5-base` público. La licencia es CC BY-SA 4.0 para los pesos, lo que impone share-alike a los modelos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5), con adaptador LoRA sobre las capas de atención |
| Parametros totales | 582M (modelo base ByT5-base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ByT5-base emplea atención densa; la model card no declara longitud máxima) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en GPU y float32 en CPU según la model card; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | lmo (lombardo oriental: bergamasco y bresciano), it (italiano), en (inglés) |
| Licencia | CC BY-SA 4.0 (pesos); Apache-2.0 (código `translate.py`); modelo base `google/byt5-base` bajo Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 1,2 GB con `base/` y `adapter/`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de tipo ByT5, que procesa texto a nivel de byte en lugar de tokens subword. Esto elimina el vocabulario y el tokenizador, lo que resulta adecuado para lenguas con ortografía no estandarizada como el lombardo oriental. El entrenamiento se realizó en dos fases. Primero, un preentrenamiento continuado desde `google/byt5-base` con una pasada de denoising (eliminación del 10% de las palabras y barajado local) sobre 490.860 líneas que incluían lombardo oriental (cada frase repetida 8 veces), lombardo occidental, véneto, ligur, ladino y friulano; se entrenaron todos los pesos.

La segunda fase consistió en destilación con LoRA (rango 16, alpha 32, dropout 0,05, aplicado a capas de atención), tasa de aprendizaje 3e-4, hasta 3 épocas, seleccionando el checkpoint por chrF++ en el split *dev* de FLORES+. Los datos de entrenamiento combinaron pares humanos (diccionarios, refranes, una traducción del Evangelio, repetidos 4 veces), 25.209 frases auténticas en lombardo oriental traducidas al italiano por Kimi (retrotraducción) y 199.888 frases de Wikipedia italiana traducidas al lombardo oriental por Kimi. El lado inglés de los pares sintéticos se generó con Opus-MT (`Helsinki-NLP/opus-mt-it-en`). El prompt de traducción es `Translate Italian to Eastern Lombard: <text>`, con beam 5 y nombres de lengua `Italian`, `English`, `Eastern Lombard`.

## Capacidades

- Traducción bidireccional entre italiano y lombardo oriental (bergamasco y bresciano) en ambas direcciones (`ita→lmo`, `lmo→ita`).
- Traducción entre inglés y lombardo oriental (`eng→lmo`, `lmo→eng`), aunque con calidad notablemente inferior según los propios datos del autor.
- Generación de texto a nivel de byte, sin tokenizador, lo que permite manejar grafías no normalizadas y variantes ortográficas del lombardo.
- No soporta tool calling ni function calling: es un modelo de traducción, no un modelo instructivo general.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a los tres idiomas declarados (lmo, it, en).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Traducción de documentación administrativa y local para administraciones públicas de Bérgamo y Brescia: el modelo puede traducir comunicados y avisos del italiano al lombardo oriental para señalización o materiales divulgativos, con revisión humana dado el carácter no normativo de la ortografía.
- Digitalización y traducción de patrimonio oral y escrito: traducción de refranes, canciones y textos dialectales al italiano para su catalogación en archivos etnográficos, aprovechando que el modelo se entrenó con pares de diccionarios y refranes.
- Subtitulado y localización de contenido audiovisual en lombardo oriental: traducción de guiones italianos a lombardo para producciones locales, usando beam 5 y el prompt documentado.
- Investigación en traducción automática de bajos recursos: el modelo sirve como línea base reproducible para experimentos de destilación de LLM a modelos pequeños en lenguas minorizadas, con datos sintéticos publicados en `Audhwer/paci-mt-data`.
- Preservación lingüística y herramientas educativas: generación de pares de ejemplo italiano-lombardo para materiales didácticos o aplicaciones de aprendizaje de la lengua, siempre con validación por hablantes nativos.
- Traducción inversa lombardo → italiano para comprensión de textos históricos o contemporáneos escritos en bergamasco o bresciano, dirección en la que el modelo obtiene sus mejores métricas (75,6 chrF++).
- Integración en pipelines de traducción asistida por ordenador: como motor de sugerencias en herramientas CAT para traductores que trabajan con variedades lombardas, dado que el modelo es pequeño (582M) y puede ejecutarse en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLORES+ lombardo oriental *devtest* (1.012 frases), beam 5:

| Direccion | chrF++ | BLEU | COMET (wmt22-da) |
|---|---:|---:|---:|
| Italiano → lombardo oriental | 60,2 | 31,9 | 0,678 |
| Lombardo oriental → italiano | 75,6 | 57,8 | 0,804 |
| Inglés → lombardo oriental | 37,1 | 11,2 | 0,574 |
| Lombardo oriental → inglés | 46,7 | 18,6 | 0,679 |

Comparación declarada por el autor: Kimi K3.1 Pro, con el prompt que generó los datos de entrenamiento, obtiene 57,3 chrF++ en italiano → lombardo oriental, frente a los 60,2 del modelo destilado. El autor advierte que las puntuaciones lombardo → italiano están infladas porque el lado lombardo del benchmark se tradujo desde el italiano, y que COMET no se entrenó con lombardo, por lo que debe interpretarse como una señal aproximada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base ByT5 de 582M en bfloat16 ocupa aproximadamente 1,2 GB de pesos; con el adaptador LoRA fusionado y activaciones para beam 5, se estima un uso de 3-6 GB de VRAM, aunque la model card no publica cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; la model card recomienda encarecidamente usar GPU.
- Opciones de despliegue: el repositorio incluye `translate.py` que carga `base/` y `adapter/` con `transformers` y `peft` y los fusiona (bfloat16 en GPU, float32 en CPU). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo encoder-decoder con adaptador LoRA, el despliegue estándar es mediante el script propio o una integración manual con `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PacìMT ByT5-D | 582M | no disponible | ByT5 + LoRA, destilación de LLM | CC BY-SA 4.0 | Hugging Face |
| `google/byt5-base` | 582M | no disponible | ByT5 base, multilingüe general | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-it-en` | no disponible | no disponible | Transformer seq2seq italiano-inglés | no disponible | Hugging Face |
| Kimi K3.1 Pro (LLM generador de datos) | no disponible | no disponible | LLM general usado para destilación | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros sistemas de traducción específicos para lombardo oriental en la información proporcionada. La comparación más directa es con el LLM que generó los datos (57,3 chrF++ frente a 60,2 del modelo destilado en italiano → lombardo oriental) y con el modelo base `google/byt5-base`, que no está ajustado para esta tarea.

## Limitaciones y advertencias

- El modelo escribe una única ortografía de una única variedad del lombardo oriental: las convenciones de las referencias FLORES+ y de la gramática usada para promptear a Kimi. Los hablantes escriben el lombardo de muchas formas; la salida no constituye un estándar.
- Las direcciones con inglés son débiles: todo el texto inglés de entrenamiento es traducción automática generada con Opus-MT.
- El texto de entrenamiento contiene algo de emiliano y otras variedades vecinas que los filtros lingüísticos no detectaron (aproximadamente el 5% de los pares de retrotraducción están marcados por el clasificador del autor).
- El modelo se entrenó una sola vez; las diferencias pequeñas de puntuación frente a otros sistemas pueden estar dentro de la variación entre ejecuciones.
- Como cualquier sistema de traducción automática, puede producir traducciones fluidas pero incorrectas; no debe usarse en contextos donde los errores importen sin revisión de un hablante nativo.
- La licencia CC BY-SA 4.0 impone share-alike: los modelos derivados deben compartirse bajo la misma licencia. El uso comercial es posible, pero con obligación de compartir las obras derivadas bajo CC BY-SA 4.0 y de atribuir.
- El adaptador LoRA no funciona sobre el `google/byt5-base` público; es necesario cargar el `base/` incluido en el repositorio y fusionarlo.
- Los pares de diccionario usados en el entrenamiento no se publican, lo que limita la reproducibilidad completa.
- No hay paper publicado todavía (citación pendiente según la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audhwer/paci-mt-byt5
- Dataset de entrenamiento: https://huggingface.co/datasets/Audhwer/paci-mt-data
- Modelo alternativo PacìMT char23m: https://huggingface.co/Audhwer/paci-mt-char23m
- Repositorio de código: https://github.com/edoardosignoroni/paci-mt
- Modelo base: https://huggingface.co/google/byt5-base
- Modelo Opus-MT usado para el lado inglés: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
