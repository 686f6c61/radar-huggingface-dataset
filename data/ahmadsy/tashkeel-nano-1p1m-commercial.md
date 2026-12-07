# ahmadsy/tashkeel-nano-1p1m-commercial

## Resumen

Tashkeel Nano 1.1M (commercial) es un modelo de diacritización árabe (tashkeel o harakat) desarrollado por el usuario ahmadsy. Se trata de un modelo de etiquetado de tokens (token classification) de nivel carácter que asigna una de 15 clases a cada letra árabe: fatha, damma, kasra, sukun, shadda, tanwin o ausencia de marca. Con 1.083.328 parámetros y un peso de 4,1 MiB en fp32, está diseñado para ejecutarse en CPU, en navegador mediante ONNX o en dispositivos móviles.

La relevancia del modelo radica en su licencia Apache-2.0 y en que se ha entrenado exclusivamente con datos que permiten uso comercial (corpus Tashkeela y Wikipedia árabe diacritizada con el modelo CATT). Existe un hermano de investigación (`ahmadsy/tashkeel-nano-1p1m`) con la misma arquitectura y mayor precisión, pero entrenado con datos de uso exclusivamente investigador, por lo que no es apto para producción comercial. Este modelo comercial cubre ese hueco.

El modelo procesa cualquier texto árabe, con o sin diacríticos parciales, y devuelve texto en formato Unicode NFC. El texto no árabe se devuelve sin modificar. La ventana de inferencia recomendada es de 64 caracteres con un paso (stride) de 32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de etiquetado de tokens a nivel carácter (token classification), 15 clases por letra árabe |
| Parámetros totales | 1.083.328 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana recomendada de 64 caracteres con stride 32 (no se especifica un límite máximo de contexto) |
| Tipos de cuantización | fp32 (safetensors), ONNX fp32; no se documentan otros formatos cuantizados |
| Idiomas soportados | Árabe (ar); el texto no árabe se devuelve sin cambios |
| Licencia | Apache-2.0 (pesos y código); uso comercial permitido |
| Formato de pesos | safetensors (fp32, 4,1 MiB) y ONNX (4,6 MiB) |

## Arquitectura y entrenamiento

El modelo es una red de etiquetado de tokens a nivel de carácter que clasifica cada letra árabe en una de 15 clases de diacríticos. Con 1,08 millones de parámetros, es un modelo extremadamente compacto orientado a inferencia en el borde (edge). La tokenización, el conjunto de etiquetas y el códec de paso directo (passthrough) son de biblioteca estándar y se incluyen en el repositorio. El modelo se distribuye tanto en safetensors (fp32) como en ONNX, con entradas `input_ids` (int64, `[batch, seq]`) y salidas `logits` (fp32, `[batch, seq, 15]`).

El entrenamiento se realizó exclusivamente con datos que permiten uso comercial: el corpus Tashkeela y la Wikipedia árabe diacritizada mediante el modelo CATT (que actúa como profesor). No se documenta el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la combinación de un tamaño mínimo (4 MiB) con una licencia permisiva y un rendimiento que, en el conjunto WikiNews 2014, supera al propio modelo profesor CATT.

## Capacidades

- Diacritización automática de texto árabe: asigna fatha, damma, kasra, sukun, shadda y tanwin a cada letra.
- Procesamiento de texto sin diacríticos o parcialmente diacritizado.
- Paso directo (passthrough) de texto no árabe sin modificaciones.
- Salida en formato Unicode NFC.
- Inferencia en CPU, CUDA o ONNX Runtime (Python, web y móvil).
- Procesamiento por lotes de múltiples textos (`diacritize_batch`), con ventanas de la misma longitud agrupadas en el dispositivo.
- Interfaz de línea de comandos (`diacritize.py`) para texto o archivo de entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo especializado de etiquetado de tokens.

## Casos de uso

- Preprocesamiento de corpus árabes para TTS (text-to-speech): la diacritización correcta es necesaria para una pronunciación adecuada en sistemas de síntesis de voz; el modelo añade las marcas vocálicas letra a letra.
- Mejora de motores de búsqueda en árabe: la diacritización puede normalizar consultas y documentos para mejorar la coincidencia semántica en recuperación de información.
- Enseñanza de árabe como lengua extranjera: generación automática de textos vocalizados para materiales didácticos y ejercicios de lectura.
- Publicación editorial y maquetación: diacritización de textos coránicos, poesía o literatura infantil donde la vocalización es obligatoria, con la ventaja de la licencia Apache-2.0 para uso comercial.
- Aplicaciones móviles y web sin conexión: al ocupar 4 MiB y ejecutarse en ONNX Runtime, puede integrarse en apps de navegador o móvil que funcionen sin servidor ni conexión a internet.
- Normalización de datos para pipelines de NLP: preparar texto árabe diacritizado como entrada para modelos de análisis morfológico o de traducción automática que se beneficien de las marcas vocálicas.
- Herramientas de accesibilidad: generación de texto vocalizado para lectores de pantalla en árabe, donde la ausencia de diacríticos dificulta la pronunciación automática.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo. Métrica: DER a nivel de palabra (%), porcentaje de palabras árabes con al menos una marca incorrecta. Menor es mejor. Evaluado sobre la mitad par (desarrollo) de cada conjunto, hasta 2.000 líneas por conjunto.

| Modelo | Licencia | Parámetros | fadel_test | SadeedDiac-25 | WikiNews 2014 | Media | abdou_test |
|---|---|---|---|---|---|---|---|
| tashkeel-nano-1p1m-commercial (este) | Apache-2.0 | 1,08 M | 5,85 | 13,73 | 18,35 | 12,64 | 14,05 |
| Compilación comercial anterior (F2) | - | 1,08 M | 6,26 | 14,03 | 18,99 | 13,09 | 14,43 |
| tashkeel-nano-1p1m (solo investigación) | solo investigación | 1,08 M | 5,18 | 11,42 | 17,58 | 11,40 | 10,66 |
| CATT EO (profesor) | Apache-2.0 | mayor | 5,06 | 10,30 | 20,28 | 11,88 | - |

Sin terminaciones de caso, el DER a nivel de palabra es de 3,44 en fadel_test, 8,87 en SadeedDiac-25, 9,44 en WikiNews 2014 y 10,78 en abdou_test. El autor advierte que estas cifras corresponden a la mitad de desarrollo, que fue observada durante el entrenamiento (aunque no se usó para seleccionar el checkpoint), por lo que son ligeramente optimistas. La métrica es a nivel de palabra y no es comparable con el "DER (CE)" a nivel de diacrítico del leaderboard de SadeedDiac-25.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el modelo pesa 4,1 MiB en safetensors y 4,6 MiB en ONNX.
- GPU recomendadas: no requiere GPU; funciona en CPU. Puede ejecutarse en cualquier GPU (CUDA) sin requisitos mínimos relevantes.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos sin GPU dedicada (CPU, móvil, navegador).
- Opciones de despliegue: PyTorch (CPU/CUDA), ONNX Runtime (Python, web, móvil), CLI incluida (`diacritize.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado datos concretos de latencia o throughput en la información disponible. El procesamiento por lotes agrupa ventanas de la misma longitud en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DER medio (mitad desarrollo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tashkeel-nano-1p1m-commercial | 1,08 M | Ventana 64/32 | 12,64 | Apache-2.0 | Hugging Face |
| tashkeel-nano-1p1m (solo investigación) | 1,08 M | Ventana 256/128 | 11,40 | Solo investigación | Hugging Face |
| CATT EO (profesor) | Mayor (no especificado) | No disponible | 11,88 | Apache-2.0 | No disponible en la información |

El modelo comercial queda 1,24 puntos por detrás de su gemelo de investigación en la media, principalmente en SadeedDiac-25 y abdou_test, dominios donde el modelo de investigación dispuso de texto de entrenamiento en dominio que no puede usarse comercialmente. Frente al profesor CATT, el modelo comercial es mejor en WikiNews 2014 (18,35 frente a 20,28) con una fracción del tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con Wikipedia y Tashkeela, puede reflejar la distribución de esos corpus.
- Riesgo de alucinación: como modelo de etiquetado de tokens, puede asignar diacríticos incorrectos en palabras ambiguas o poco frecuentes; el DER a nivel de palabra no es cero en ningún conjunto evaluado.
- Limitaciones de contexto o idioma: solo soporta árabe; el texto no árabe se devuelve sin cambios. La ventana recomendada es de 64 caracteres con stride 32, lo que puede afectar a palabras en los límites de ventana.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero los datos de entrenamiento (Tashkeela y Wikipedia diacritizada con CATT) tienen sus propias condiciones; el autor remite a la sección "Training data and licences" de la model card para conocer las obligaciones que imponen al usuario.
- Caveat para producción: las métricas publicadas son de la mitad de desarrollo y ligeramente optimistas; la mitad sellada no se abrió para este modelo (el predecesor F2 obtuvo 13,17 en la mitad sellada). No se han publicado datos de latencia o throughput.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; es exclusivamente un diacritizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m-commercial
- Modelo hermano de solo investigación: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- Demo en el navegador (Space): https://huggingface.co/spaces/ahmadsy/tashkeel-compare
