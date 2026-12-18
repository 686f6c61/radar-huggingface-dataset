# debdut/qwen3-asr-1.7b-q8

## Resumen

`debdut/qwen3-asr-1.7b-q8` es una variante cuantizada en formato MLX del modelo de reconocimiento automático de voz `Qwen/Qwen3-ASR-1.7B`, publicada por el usuario `debdut` en Hugging Face. Se trata de un checkpoint de 664.024.704 parámetros en safetensors con cuantización de 8 bits (el autor indica `avg_bits=8.51`) y un tamaño de repositorio de 2,5 GB, pensado para ejecución local sobre Apple Silicon mediante el framework MLX.

El modelo resuelve transcripción de audio a texto multilingüe: la model card declara soporte para 30 idiomas y 22 dialectos del chino, con identificación automática de idioma o forzado mediante el parámetro `--lang`, prompt de contexto (`--context`), streaming de tokens (`--stream`) y control de longitud (`--max-tokens`). Su relevancia práctica radica en que es una de las pocas variantes cuantizadas de Qwen3-ASR publicadas para el stack MLX, lo que permite inferencia local en equipos con memoria unificada de gama alta sin depender de GPUs CUDA.

No obstante, conviene señalar que la ficha del Hub no incluye pipeline declarado, licencia explícita ni lista de idiomas en los metadatos, y que el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Toda la información técnica disponible procede de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el tag del Hub es `qwen3_asr`; no se detalla el tipo de backbone) |
| Parámetros totales | 664.024.704 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits en formato MLX (`q8`, `avg_bits=8.51`) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk) más 22 dialectos del chino |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |
| Tamaño en disco | 2500,5 MB |
| Memoria pico en Metal | 3044,2 MB |
| Tiempo de carga | 0,18 s |
| RTFx | 9,3x |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `Qwen/Qwen3-ASR-1.7B`: no se especifica si emplea un encoder de audio acoplado a un decoder autorregresivo, ni el número de capas, dimensión oculta o mecanismo de atención. El tag del Hub (`qwen3_asr`) y el nombre del checkpoint indican únicamente que pertenece a la familia Qwen3-ASR y que el tamaño nominal es de 1,7 mil millones de parámetros, coherente con los 664.024.704 parámetros almacenados tras la cuantización a 8 bits.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. La única innovación técnica explícitamente descrita es la cuantización MLX con `avg_bits=8.51`, que reduce el peso en disco a 2,5 GB y permite cargar el modelo en 0,18 s con un pico de memoria Metal de 3044,2 MB. El rendimiento declarado de 9,3x RTFx indica que el modelo procesa audio aproximadamente 9,3 veces más rápido que tiempo real en el hardware de referencia del autor (no especificado).

## Capacidades

- Transcripción de voz a texto en 30 idiomas, incluidos chino, inglés, cantonés, árabe, alemán, francés, español, portugués, indonesio, italiano, coreano, ruso, tailandés, vietnamita, japonés, turco, hindi, malayo, neerlandés, sueco, danés, finés, polaco, checo, filipino, persa, griego, rumano, húngaro y macedonio.
- Cobertura de 22 dialectos del chino, según la model card.
- Identificación automática del idioma del audio, con opción de forzado mediante el parámetro `--lang`.
- Prompt de contexto (`--context`) para condicionar la transcripción con vocabulario o dominio previo.
- Streaming de tokens (`--stream`) para transcripción incremental.
- Control de longitud de salida mediante `--max-tokens`.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, visión ni audio generativo; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y actas en local: el modelo procesa audio en 30 idiomas con streaming de tokens, lo que permite generar subtítulos o actas incrementales en un Mac con Apple Silicon sin enviar datos a la nube, gracias a su pico de memoria Metal de unos 3 GB.
- Subtitulado de vídeo multilingüe: con identificación automática de idioma y 9,3x RTFx, un vídeo de una hora se transcribiría en torno a seis o siete minutos en el hardware de referencia, y el parámetro `--context` permite inyectar nombres propios o jerga técnica del dominio.
- Atención al cliente con grabaciones: la cobertura de español (WER 3,4 % / CER 0,6 % según la tabla del autor) y de otros idiomas europeos lo hace apto para transcribir llamadas y volcarlas a un sistema de ticketing, siempre que se valide la licencia antes de un despliegue comercial.
- Investigación en lingüística computacional: la tabla de WER/CER por idioma publicada por el autor (desde 0,0 % en ruso hasta 86,7 % en tailandés) permite seleccionar qué idiomas son viables para estudios comparativos y cuáles requieren modelos alternativos.
- Prototipado de asistentes de voz en macOS: al ejecutarse sobre MLX con carga en 0,18 s, es adecuado para iterar rápidamente en aplicaciones de dictado o comandos por voz en entornos de desarrollo locales.
- Evaluación comparativa de cuantizaciones: al ser una variante `q8` de un modelo base conocido, sirve como referencia para medir la degradación de WER/CER frente al checkpoint original en FP16/BF16, aunque el autor no publica esa comparación.
- Transcripción de contenido en chino con dialectos: la cobertura declarada de 22 dialectos del chino es un diferenciador frente a modelos ASR genéricos, útil para archivos audiovisuales regionales, con la cautela de que el WER en `zh` es 74,1 % y el CER 17,5 % según la propia tabla del autor.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Métrica | Valor |
|---|---|
| Overall WER | 16,31 % |
| Overall CER | 5,66 % |
| RTFx | 9,3x |
| Tamaño en disco | 2500,5 MB |
| Memoria pico Metal | 3044,2 MB |
| Tiempo de carga | 0,18 s |

Desglose por idioma (WER % / CER %):

| Idioma | WER / CER | Idioma | WER / CER | Idioma | WER / CER |
|---|---|---|---|---|---|
| ar | 20,7 / 5,4 | cs | 10,4 / 6,0 | da | 23,8 / 6,7 |
| de | 1,1 / 0,3 | el | 31,9 / 14,8 | en | 3,2 / 1,5 |
| es | 3,4 / 0,6 | fa | 34,4 / 12,6 | fi | 33,3 / 5,4 |
| fil | 21,1 / 7,9 | fr | 8,2 / 1,8 | hi | 13,5 / 7,4 |
| hu | 30,1 / 11,6 | id | 1,9 / 0,3 | it | 0,9 / 0,5 |
| ja | 66,7 / 6,6 | ko | 23,2 / 4,4 | mk | 21,8 / 4,6 |
| ms | 5,6 / 1,0 | nl | 8,1 / 1,6 | pl | 19,4 / 9,1 |
| pt | 7,6 / 3,3 | ro | 14,1 / 5,9 | ru | 0,0 / 0,0 |
| sv | 26,4 / 11,2 | th | 86,7 / 8,4 | tr | 7,0 / 2,6 |
| vi | 4,5 / 3,9 | yue | 44,4 / 7,5 | zh | 74,1 / 17,5 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo ASR. Tampoco se indica el dataset de evaluación empleado para calcular el WER/CER, ni el hardware de referencia para el RTFx.

## Requisitos de hardware

- Memoria: el autor reporta un pico de memoria Metal de 3044,2 MB (aproximadamente 3 GB) durante la inferencia con el checkpoint `q8`.
- Almacenamiento: 2,5 GB para el repositorio de pesos.
- GPU recomendadas: no se especifica hardware de referencia. El formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4); se requiere memoria unificada suficiente para alojar unos 3 GB de pico más el overhead del sistema.
- GPU consumer: no hay soporte documentado para GPUs NVIDIA o AMD en esta variante; para CUDA habría que recurrir al checkpoint original `Qwen/Qwen3-ASR-1.7B` en otro formato.
- Opciones de despliegue: el autor documenta un script propio `scripts/qwen3_asr_mlx_infer.py` con las banderas `--audio`, `--stream`, `--lang`, `--context` y `--max-tokens`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 9,3x según el autor; el tiempo de carga declarado es de 0,18 s. No se detalla la latencia por token ni el hardware exacto de medida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el único punto de comparación documentado es el checkpoint original `Qwen/Qwen3-ASR-1.7B` del que deriva esta cuantización:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/qwen3-asr-1.7b-q8 | 664.024.704 (q8, avg_bits=8.51) | No disponible | safetensors (MLX) | No disponible | Hub de Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-1.7B | 1,7B nominales (según nombre) | No disponible | No disponible | No disponible | Referenciado en la model card, no verificado en esta búsqueda |

## Limitaciones y advertencias

- Licencia no declarada: la ficha del Hub no especifica licencia, por lo que no puede asumirse uso comercial sin consultar la licencia del modelo base `Qwen/Qwen3-ASR-1.7B`.
- Metadatos incompletos: pipeline, idiomas y licencia aparecen como no disponibles en el Hub; la lista de idiomas procede únicamente de la model card.
- Calidad muy desigual por idioma: según la propia tabla del autor, el WER llega al 86,7 % en tailandés, 74,1 % en chino, 66,7 % en japonés y 44,4 % en cantonés, frente a 0,0 % en ruso o 0,9 % en italiano. El chino, pese a ser el idioma con más dialectos declarados, presenta el segundo peor WER.
- El WER global del 16,31 % está agregado sobre 30 idiomas con resultados muy dispares; no debe interpretarse como rendimiento homogéneo.
- Dataset de evaluación no especificado: no se indica qué corpus se usó para calcular WER/CER, lo que impide reproducir o comparar las cifras con otras publicaciones.
- Riesgo de alucinación en ASR: no se documentan mecanismos de mitigación ni tasas de inserción de texto espurio en segmentos de silencio o ruido.
- Dependencia de MLX: el checkpoint está cuantizado en formato MLX y el script de inferencia es propio del autor; no hay garantía de compatibilidad con otros runtimes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de mantenimiento ni de validación por terceros.
- Longitud de contexto no disponible: se desconoce la duración máxima de audio procesable en una sola pasada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/qwen3-asr-1.7b-q8
- Modelo base referenciado en la model card: `Qwen/Qwen3-ASR-1.7B` (no se proporciona URL directa en la información disponible)
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este checkpoint.
