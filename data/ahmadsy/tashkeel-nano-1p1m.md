# ahmadsy/tashkeel-nano-1p1m

## Resumen

Tashkeel Nano 1.1M es un modelo de diacritización (tashkeel) del árabe desarrollado por el usuario ahmadsy. Se trata de un modelo de etiquetado por carácter (token-classification) de 1.083.328 parámetros que recibe texto árabe sin vocalizar o parcialmente vocalizado y devuelve el mismo texto con fatha, damma, kasra, sukun, shadda y tanwin sobre cada letra. Su interés radica en que alcanza 3,78 % DER con terminaciones de caso en el benchmark público SadeedDiac-25, una puntuación que, según la model card, supera a Sadeed (Kuwain 1,5B) y a los modelos abiertos de 7B–13B de ese leaderboard.

Con un tamaño de repositorio de 4,15 MiB y una variante ONNX de 4,8 MB (fp32) o 1,9 MB (int8 dinámico), el modelo puede ejecutarse en CPU o en una pestaña de navegador mediante ONNX Runtime Web, con latencias de unos 10–20 ms por frase corta en la demo. Está etiquetado con los idiomas árabe e inglés (el texto no árabe atraviesa sin cambios) y su licencia es `other` con nombre `research-only`.

El modelo se publica con pesos en safetensors y ONNX, e incluye un paquete propio (`tashkeel_nano`) dentro del repositorio, además de scripts de línea de comandos (`diacritize.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-classification a nivel de caracter (transformer; detalles internos no disponibles) |
| Parametros totales | 1.083.328 |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | Hasta 256 caracteres por entrada (`[batch, ≤256]` en ONNX) |
| Tipos de cuantizacion | fp32 y int8 dinámico (ONNX); no se detallan cuantizaciones GGUF/4-bit |
| Idiomas soportados | Árabe (ar) e inglés (en); el texto no árabe pasa sin modificar |
| Licencia | `other` — `research-only` (ver fichero LICENSE en el repo) |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_int8.onnx`) |
| Clases de salida | 15 clases por carácter (signos diacríticos) |
| Entrada/salida | Texto árabe sin vocalizar o parcialmente vocalizado → mismo texto con diacríticos |
| Repositorio HF | ahmadsy/tashkeel-nano-1p1m (tamaño ~0,0 GB; 4,15 MiB de modelo) |
| Descargas / likes | 98 descargas, 0 likes (a fecha de actualización 2026-12-24) |

## Arquitectura y entrenamiento

La model card describe el modelo como un token classifier a nivel de carácter: el tokenizador mapea caracteres a identificadores y el modelo devuelve logits sobre 15 clases para cada carácter. No se detalla en la información disponible si se trata de un transformer estándar, un encoder compacto o una arquitectura híbrida, ni el número de capas, dimensiones o cabezas. El paquete incluye el tokenizador de caracteres del propio repositorio, necesario para las entradas ONNX `input_ids [batch, ≤256]`.

El entrenamiento se realizó sobre las particiones de entrenamiento de cuatro corpus públicos de árabe diacritizado: Sadeed Tashkeela (Misraj/Sadeed_Tashkeela), Abdou Arabic Tashkeel (Abdou/arabic-tashkeel-dataset), Fadel en su split de Tashkeela (AliOsm/arabic-text-diacritization) y QCRI WikiNews 2024 (qcri/advancing-arabic-diacritization). Los splits de test empleados para evaluar se mantuvieron fuera del entrenamiento según el autor. SadeedDiac-25 y WikiNews 2014 son de evaluación exclusiva. No se mencionan RLHF, DPO ni técnicas de alineación. Tampoco se detalla el número total de tokens de entrenamiento ni la proporción exacta de cada corpus, salvo que Sadeed Tashkeela es la fuente más grande. Existe un solapamiento declarado entre Sadeed_Tashkeela y SadeedDiac-25, marcado como superposición (overlap) en las limitaciones del modelo.

## Capacidades

- Diacritización completa de texto árabe: coloca fatha, damma, kasra, sukun, shadda y tanwin sobre cada letra árabe.
- Acepta texto sin vocalizar o parcialmente vocalizado y devuelve el mismo texto con los diacríticos añadidos.
- Salida normalizada en Unicode NFC; la model card indica que la normalización del orden de marcas afecta a la puntuación (ver benchmarks).
- Deja intacto el texto no árabe: dígitos, latino y emoji pasan sin modificar.
- Clasificación por carácter con 15 clases, apta para procesamiento secuencial de líneas cortas de hasta 256 caracteres.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web (demo interactiva).
- Ejecución sin PyTorch vía ONNX; también con PyTorch y safetensors vía el paquete `tashkeel_nano`.
- Herramientas de línea de comandos: `diacritize.py` con `--text`, `--file` y entrada por stdin.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un modelo de etiquetado especializado.

## Casos de uso

- Normalización de textos para TTS en árabe: antes de sintetizar voz, el modelo añade los diacríticos necesarios para que el motor de voz pronuncie correctamente palabras ambiguas; funciona en CPU y en edge con ONNX.
- Mejora de lectores y accesibilidad: en aplicaciones de lectura de árabe para aprendices o personas con dificultades de lectura, el modelo puede vocalizar pasajes completos sin depender de servicios en la nube.
- Preprocesado para pipelines de NLP: textos legales, coránicos, literales o de prensa que llegan sin tashkeel pueden enriquecerse antes de análisis morfológico, búsqueda o indexación semántica.
- Aplicaciones educativas de árabe: mostrar textos escolares con la vocalización correcta, o comparar la salida del modelo con la vocalización del estudiante, siempre en un contexto de investigación (licencia research-only).
- Ejecución completamente offline en dispositivos: la variante int8 de 1,9 MB cabe en móviles, navegadores y dispositivos con poca memoria, permitiendo diacritización local sin subir datos.
- Herramientas de escritura y edición: extensiones o editores que añaden diacríticos a medida que el usuario escribe en árabe, con latencias de decenas de milisegundos.
- Procesamiento por lotes de bajo coste: al ser de ~1M de parámetros, se puede desplegar en hardware modesto para corpus masivos donde no sea viable usar un LLM grande.

## Benchmarks y rendimiento

Resultados declarados por el autor en SadeedDiac-25 (1.200 párrafos: mitad árabe estándar moderno, mitad árabe clásico), split de test, con el evaluador del propio benchmark. Menor es mejor.

| Sistema | Parametros | Pesos abiertos | DER (CE) | WER (CE) |
|---|---|---|---|---|
| Claude-3.7-Sonnet | — | no | 1,39 | 4,67 |
| Gemini-Flash-2.0 | — | no | 3,19 | 7,99 |
| tashkeel-nano-1p1m (este) | 1,08 M | sí | 3,78 | 12,73 |
| GPT-4 | — | no | 3,86 | 5,27 |
| Sadeed (Kuwain 1,5B) | ~1,5 B | sí | 7,29 | 13,74 |
| Aya-23-8B | 8 B | sí | 25,63 | 47,49 |

Métricas declaradas en el `model-index` del repositorio, evaluadas con el evaluador del benchmark y con normalización del orden de marcas:

| Metrica | Valor |
|---|---|
| DER (CE, %), benchmark evaluator, mark order normalized | 3,78 |
| WER (CE, %), benchmark evaluator, mark order normalized | 12,73 |
| DER (w/o CE, %), benchmark evaluator, mark order normalized | 2,25 |

Notas declaradas por el autor:

- La puntuación usa normalización del orden de marcas porque el gold del benchmark escribe la shadda antes de la vocal, mientras que este modelo emite Unicode NFC.
- La puntuación literal sin normalizar es 8,78 DER; ambas se explican en la sección de resultados completos de la model card.
- El autor reconoce que no es el modelo pequeño más exacto: CATT EO (abjadai/catt, ~18,9 M de parámetros, fuera del leaderboard) comete menos errores de palabra con el scorer propio del autor.
- SadeedDiac-25 está marcado como overlap-flagged por compartir texto upstream con Sadeed_Tashkeela (datos de entrenamiento).
- Las métricas están marcadas como `verified: false` en el `model-index`.
- En la variante ONNX `model_int8.onnx` (1,9 MB, int8 dinámico), el autor indica concordancia con fp32 en el 99,2 % de etiquetas sobre 300 líneas de `fadel_test`.
- Latencia declarada: unos 10–20 ms por frase corta en la demo de navegador, una vez cargado el modelo.

## Requisitos de hardware

- Inferencia con PyTorch/safetensors: peso de ~4,15 MiB más el framework; cabe en CPU y, con PyTorch, en cualquier GPU con al menos ~1 GB de memoria libre (estimación por tamaño del modelo, no declarada por el autor).
- Inferencia ONNX fp32: `onnx/model.onnx` de 4,8 MB; funciona en CPU, navegador y dispositivos móviles con ONNX Runtime o ONNX Runtime Web.
- Inferencia ONNX int8: `onnx/model_int8.onnx` de 1,9 MB, int8 dinámico; usar solo cuando el tamaño importe más que la última fracción de precisión (concordancia del 99,2 % de etiquetas con fp32 en 300 líneas de `fadel_test`).
- GPU recomendadas: no aplica en sentido estricto; el autor apunta a CPU y navegador. Las GPU consumer (por ejemplo, RTX de gama media o superior) son innecesarias. No se especifican A100, H100 ni VRAM recomendada.
- Despliegue: ONNX Runtime (nativo y Web), PyTorch, y el paquete propio `tashkeel_nano`. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo estándar.
- Latencia: ~10–20 ms por frase corta en la demo de navegador con ONNX Runtime Web, una vez cargado el modelo.
- Throughput: no disponible en la información proporcionada.
- Dependencias declaradas: `torch`, `huggingface_hub` y `safetensors` para PyTorch; el paquete `tashkeel_nano` también se instala con `pip install "tashkeel-nano[hub] @ git+https://github.com/ahmadmhmdsy/tashkeel-nano"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DER (CE) en SadeedDiac-25 | WER (CE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tashkeel-nano-1p1m | 1,08 M | ≤256 caracteres | 3,78 | 12,73 | research-only | HF + ONNX, ejecución en CPU/navegador |
| Sadeed (Kuwain 1,5B) | ~1,5 B | no disponible | 7,29 | 13,74 | no disponible | Pesos abiertos en HF |
| Aya-23-8B | 8 B | no disponible | 25,63 | 47,49 | no disponible | Pesos abiertos en HF |
| CATT EO (abjadai/catt) | ~18,9 M | no disponible | No evaluado en el leaderboard; menos errores de palabra según el scorer del autor | no disponible | no disponible | GitHub abjadai/catt |
| Claude-3.7-Sonnet | — | no disponible | 1,39 | 4,67 | propietaria | API |
| Gemini-Flash-2.0 | — | no disponible | 3,19 | 7,99 | propietaria | API |
| GPT-4 | — | no disponible | 3,86 | 5,27 | propietaria | API |

La principal diferencia frente a los modelos hosted es la latencia y el coste: los LLM grandes mantienen mejor precisión a nivel de palabra, mientras que tashkeel-nano-1p1m ofrece diacritización offline, en dispositivo y a coste prácticamente nulo.

## Limitaciones y advertencias

- Licencia `other` con nombre `research-only`: el uso comercial no está permitido según la información del repo; conviene revisar el fichero LICENSE antes de cualquier uso en producción.
- Solapamiento de datos: SadeedDiac-25 comparte texto upstream con Sadeed_Tashkeela, que se usó en entrenamiento; el propio autor marca el benchmark como overlap-flagged, por lo que la puntuación de 3,78 DER puede estar optimista.
- Las métricas del `model-index` figuran como `verified: false`; son resultados declarados por el autor.
- La puntuación literal sin normalización del orden de marcas es 8,78 DER frente a los 3,78 DER normalizados; los evaluadores que no normalicen verán una cifra peor.
- No es el modelo pequeño más exacto: CATT EO (~18,9 M) comete menos errores de palabra con el scorer del autor.
- Los LLM grandes (Claude-3.7-Sonnet, Gemini-Flash-2.0, GPT-4) logran mejor DER y, en algún caso, mejor WER en el mismo benchmark.
- Riesgo de alucinación de diacríticos en palabras ambiguas o poco frecuentes: al tratarse de un clasificador por carácter, no dispone de contexto más allá de 256 caracteres, lo que limita la desambiguación en frases largas.
- Entradas de más de 256 caracteres deben dividirse en fragmentos, con el riesgo de errores en las fronteras de fragmento; no se documenta una estrategia de segmentación.
- Cobertura limitada a árabe; el texto no árabe atraviesa sin modificar, pero no se garantiza el comportamiento en texto mixto con cambios frecuentes de escritura.
- Gran parte de los datos de entrenamiento procede de Tashkeela, con notas GPL-2; esto puede afectar a la reutilización comercial de los datos y, por extensión, al uso del modelo entrenado con ellos.
- No se especifican sesgos concretos más allá de los derivados del corpus; el texto de evaluación cubre tanto árabe estándar moderno como clásico al 50 %, por lo que al menos hay constancia de ambos dominios.
- No se documenta cuantización GGUF, ni casos de despliegue vía vLLM/llama.cpp/TGI/Ollama; quien necesite esos formatos deberá convertirlos por su cuenta.
- La ausencia de datos sobre arquitectura interna y tokens de entrenamiento complica auditar el modelo con criterios independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- Model card en árabe: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m/blob/main/README.ar.md
- Demo de comparación en el navegador: https://huggingface.co/spaces/ahmadsy/tashkeel-compare
- Código: https://github.com/ahmadmhmdsy/tashkeel-nano
- Dataset SadeedDiac-25: https://huggingface.co/datasets/Misraj/SadeedDiac-25
- Dataset Sadeed Tashkeela: https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela
- Dataset Abdou Arabic Tashkeel: https://huggingface.co/datasets/Abdou/arabic-tashkeel-dataset
- Dataset Fadel (AliOsm): https://github.com/AliOsm/arabic-text-diacritization
- Dataset QCRI WikiNews 2024: https://github.com/qcri/advancing-arabic-diacritization
- Leaderboard Sadeed: https://github.com/misraj-ai/Sadeed
- CATT EO (modelo comparable): https://github.com/abjadai/catt
