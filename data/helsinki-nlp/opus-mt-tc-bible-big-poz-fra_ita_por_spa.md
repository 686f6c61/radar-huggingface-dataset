# Helsinki-NLP/opus-mt-tc-bible-big-poz-fra_ita_por_spa

## Resumen

`opus-mt-tc-bible-big-poz-fra_ita_por_spa` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas malayo-polinesias (código `poz`, que agrupa más de 150 idiomas de Filipinas, Indonesia, Malasia, Oceanía y el Pacífico) hacia cuatro lenguas de destino: francés, italiano, portugués y español.

Forma parte de la familia `opus-mt-tc-bible` ("big"), la variante de mayor tamaño de los modelos Marian NMT entrenados con datos paralelos de OPUS, incluido el corpus bíblico masivamente paralelo. El modelo es multilingüe en ambos extremos: acepta más de 150 códigos de idioma de origen y selecciona el idioma de destino mediante un token inicial como `>>spa<<`.

Con aproximadamente 238,7 millones de parámetros y licencia Apache-2.0, es relevante para casos de traducción de bajo recurso hacia las principales lenguas romances europeas, donde los modelos comerciales suelen tener cobertura escasa o nula de idiomas malayo-polinesios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | 238.747.076 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los modelos Marian trabajan con secuencias limitadas; la model card no especifica la longitud máxima) |
| Tipos de cuantizacion | No disponible (pesos en precisión completa; sin versiones GGUF/cuantizadas publicadas en la ficha) |
| Idiomas soportados | Origen: más de 150 lenguas malayo-polinesias (aai, ace, ceb, fil, ind, jav, mri, msa, tgl, ton, etc.); destino: francés (fra), italiano (ita), portugués (por) y español (spa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian NMT, la implementación en C++ de traducción automática neuronal desarrollada por el proyecto Marian. Pertenece a la variante "big" dentro de la familia `opus-mt-tc`, lo que se traduce en un mayor número de capas y dimensiones de representación que los modelos `base` del proyecto. Los pesos originales se entrenaron con Marian NMT y posteriormente se convirtieron al formato PyTorch de la librería `transformers` bajo la clase `MarianMTModel`, con `MarianTokenizer` como tokenizador.

Los datos de entrenamiento provienen de OPUS (Open Parallel Corpus), con los procedimientos de la tubería OPUS-MT-train. El sufijo `tc-bible` indica que el modelo se entrenó con los datos del Tatoeba Translation Challenge y con el corpus bíblico masivamente paralelo, junto con datos bilingües de HPLT v1. El identificador interno del checkpoint original es `opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17`, donde `bt` indica entrenamiento con back-translation y `jhubc` hace referencia a una etapa de entrenamiento conjunto (joint training) en el Hub de la Universidad Johns Hopkins. La model card no proporciona el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Traducción automática neuronal de más de 150 lenguas malayo-polinesias hacia francés, italiano, portugués y español.
- Selección explícita del idioma de destino mediante tokens iniciales: `>>fra<<`, `>>ita<<`, `>>por<<`, `>>spa<<` y `>>xxx<<`.
- Generación de texto a texto condicionada en la tarea de traducción.
- Manejo de un único par de idiomas por inferencia (un idioma origen y un idioma destino por llamada).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de razonamiento (etiquetas think) ni de salida estructurada.

## Casos de uso

- Traducción de documentación técnica y manuales hacia español o portugués desde lenguas de Filipinas e Indonesia (filipino, indonesio, javanés, cebuano): el modelo cubre pares que los traductores comerciales rara vez tienen disponibles.
- Localización de contenido para plataformas en el Sudeste Asiático: permite traducir reseñas, descripciones de producto y mensajes de usuario en lenguas locales a las cuatro lenguas romances de destino en un único modelo, reduciendo el número de checkpoints a desplegar.
- Traducción de textos religiosos y literatura misionera: dado que el corpus bíblico masivamente paralelo es una de las fuentes de entrenamiento principales, el modelo mantiene una calidad relativamente alta en dominio bíblico para lenguas polinesias y melanesias.
- Subtitulado y traducción de contenido audiovisual en lenguas del Pacífico (samoano, tongano, maorí, hawaiano, fiyiano): estos idiomas están presentes en el conjunto de origen y se traducen hacia español/francés/italiano/portugués.
- Procesamiento por lotes de corpus multilingües para investigación en lingüística comparada: se pueden traducir decenas de idiomas al español como lengua pivote y analizar después con herramientas estándar.
- Atención al cliente en comunidades multilingües de Oceanía y Filipinas: se integra en un pipeline de `transformers` y puede servir como primer paso de normalización lingüística antes de un clasificador o un modelo generativo de mayor tamaño.
- Generación de datos sintéticos para entrenar otros modelos de menor tamaño: se pueden traducir grandes volúmenes de texto malayo-polinesio a español para construir corpus paralelos.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card son los siguientes (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Traducción multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 35,8 |
| Traducción multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,5604 |

La model card no desglosa métricas por par de idiomas ni compara con modelos alternativos.

## Requisitos de hardware

- El modelo tiene 238,7 millones de parámetros; en precisión FP32 ocupa aproximadamente 0,95 GB solo en pesos, y el repositorio completo pesa 1,9 GB.
- En FP16 o BF16, la VRAM necesaria para inferencia está en torno a 0,5-1,5 GB, dependiendo del tamaño de lote y de la longitud de secuencia.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070, RTX 4080 o RTX 4090.
- Funciona también en CPU con velocidades adecuadas para traducción por lotes no interactiva.
- Opciones de despliegue: `transformers` con las clases `MarianMTModel` y `MarianTokenizer`, `marian-decoder` del toolkit original de Marian, y APIs compatibles con `text2text-generation` de Hugging Face Inference Endpoints (el repositorio está marcado con la etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-tc-bible-big-poz-fra_ita_por_spa` | 238,7 M | No disponible | fra, ita, por, spa | Apache-2.0 | Hugging Face (transformers) |
| `opus-mt-tc-bible-big-poz-*` (otras variantes de destino del mismo proyecto) | No disponible | No disponible | Otras combinaciones de lenguas | Apache-2.0 | Hugging Face |
| `facebook/nllb-200-distilled-600M` | ~600 M | 512 tokens | 200 lenguas (incluidas varias malayo-polinesias) | CC-BY-NC-4.0 (uso comercial restringido) | Hugging Face |
| `facebook/m2m100_418M` | ~418 M | 1024 tokens | 100 lenguas (cobertura limitada de lenguas del Pacífico) | MIT | Hugging Face |

Se indica "no disponible" para otras filas porque la información suministrada no incluye benchmarks comparativos oficiales entre estos modelos.

## Limitaciones y advertencias

- El modelo ha sido entrenado con conjuntos de datos públicos que pueden contener contenido ofensivo, estereotipado o históricamente sesgado; la model card incluye una advertencia explícita sobre ello.
- Riesgo de alucinación y de traducciones inventadas en lenguas de muy bajo recurso con pocos datos paralelos de calidad.
- La selección correcta del idioma de destino depende de que el token inicial `>>fra<<`, `>>ita<<`, `>>por<<` o `>>spa<<` esté presente al comienzo de la frase; sin él el comportamiento no está garantizado (el token `>>xxx<<` existe como etiqueta válida, pero su función exacta no está documentada en la información disponible).
- La calidad puede degradarse en textos fuera del dominio religioso o bíblico, dado el peso del corpus bíblico en el entrenamiento.
- Las lenguas malayo-polinesias tienen una representación desigual: idiomas como filipino, indonesio, javanés, cebuano y samoano suelen estar mejor cubiertos que lenguas con muy pocos datos paralelos.
- Los resultados de benchmarks publicados (BLEU 35,8; chr-F 0,5604) son agregados sobre el conjunto multi-multi de Tatoeba y no verificados de forma independiente; no reflejan necesariamente el rendimiento par a par.
- La licencia Apache-2.0 permite uso comercial, pero el entrenamiento con datos de OPUS (incluidos HPLT y el corpus bíblico) puede implicar obligaciones o restricciones derivadas de los datasets originales que no se detallan.
- No se dispone de versiones cuantizadas oficiales ni del formato GGUF, por lo que el despliegue fuera de `transformers` o Marian requiere conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-poz-fra_ita_por_spa
- Modelo original (Marian): https://object.pouta.csc.fi/Tatoeba-MT-models/poz-fra+ita+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- OPUS-MT dashboard: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/poz-fra%2Bita%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- A massively parallel Bible corpus: https://aclanthology.org/L14-1215/
