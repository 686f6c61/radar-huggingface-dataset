# cstr/CrispTashkeel-GGUF

## Resumen

CrispTashkeel-GGUF es un modelo experimental de etiquetado de tokens para diacritizacion del arabe, desarrollado por el usuario cstr y entrenado por CrispStrobe. Su tarea es predecir signos vocálicos (tashkeel) sobre una copia de texto árabe sin marcar, es decir, reconstruir vocales breves y shadda a partir de caracteres arabes basicos. No es un modelo generativo de propósito general, sino un segmentador de secuencias de carácter muy pequeno: 1.229.967 parámetros totales segun los metadatos del Hub, con un fichero Q8_0 de 3,08 MB.

El modelo se distribuye en formato GGUF y se ejecuta mediante el motor nativo C++ CrispEmbed, con la librería `crispembed`. La model card indica que sus pesos y textos fuente están bajo licencia CC BY 4.0 y que el modelo se entrenó desde cero con inicialización aleatoria sobre 96.390 palabras extraidas de obras de al-Mawardi y al-Kulayni. Es relevante ahora porque ofrece un punto de referencia reproducible y muy ligero para comparar diacritización neuronal frente a reglas OpenType de fuentes tipográficas, aunque el propio autor recomienda Ichkil para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos LSTM bidireccionales de anchura 192; suma de las dos direcciones y predicción de 15 clases (incluidas combinaciones de shadda) |
| Parametros totales | 1.229.967 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de entrenamiento de 128 caracteres; longitud maxima de contexto en inferencia no disponible |
| Tipos de cuantizacion | GGUF Q8_0, F16 y F32 (solo las matrices input-to-gate y densas cambian de precisión; matrices recurrentes ocultas, embeddings, sesgos y cabezas de salida permanecen en F32) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |
| Pipeline | Token classification |
| Tamano del repositorio | 0.0 GB (fichero Q8_0 de 3,08 MB) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una red recurrente de clasificación por carácter. Segun la model card, utiliza dos LSTM bidireccionales de anchura 192 que suman las dos direcciones y emiten una predicción entre 15 clases, que incluyen combinaciones de shadda. El entrenamiento partió de inicialización aleatoria y se centró en 96.390 palabras procedentes de *Adab al-dunya wa al-din* de al-Mawardi y de *al-Kafi* de al-Kulayni (volumen 8 y volumen 1, libros 1 y 2). Las fuentes de texto son ClArTTS y Stichting Thaqalayn a través de CrispFolio, con creditos, revisiones, roles y digests recogidos en `arabic_sources.json`.

La normalización elimina puntuación, colapsa espacios y separa letras de clases vocálicas. Se usaron ventanas de 128 caracteres, peso 1,5 en final de palabra y 24 epocas, seleccionando la epoca únicamente con resultados de desarrollo sobre el volumen 1, libro 3. Las palabras completamente sin marcar aportan solo contexto. El conjunto de entrenamiento excluye filas dispersas y filas que comparten una fila normalizada completa o una secuencia de ocho palabras con las particiones reservadas; el autor advierte de que este filtro no elimina paráfrasis ni fórmulas compartidas más cortas. No se reporta RLHF ni DPO.

## Capacidades

- Diacritización de texto árabe sin marcar mediante predicción de clases por carácter, con 15 clases que incluyen combinaciones de shadda.
- Predicción por palabra con salida detallada al activar `--json` en la CLI, incluyendo lecturas por palabra y confianza del modelo (la confianza no está calibrada).
- Opción de conservar vocales ya presentes en el texto mediante `--skip-marked-words`.
- Procesamiento offline en el motor C++ CrispEmbed, sin dependencias de GPU.
- Uso de palabras completamente sin marcar como contexto durante la inferencia.
- No dispone de generación de texto libre, razonamiento general, codigo, vision, audio, tool calling ni soporte multilingue: solo arabe.

## Casos de uso

- Reconstrucción de vocales breves en corpus arabes digitales sin tashkeel: el modelo predice signos vocálicos sobre una copia del texto con ventanas de 128 caracteres, útil para preparar material de lectura o análisis morfológico preliminar.
- Comparación reproducible de diacritización neuronal frente a reglas tipográficas: el modelo se diseñó explicitamente para contrastarse con la fuente Crisp Tashkeel Prose y con Ichkil Q8 en un muestreo controlado de informes.
- Prototipado de pipelines de NLP árabe en entornos sin GPU: al ser un GGUF de 3,08 MB ejecutado por un motor C++ offline, puede integrarse en scripts locales de normalización y etiquetado.
- Evaluación académica de modelos pequenos con fuentes reproducibles: los pesos, los textos fuente y los digests permiten repetir el experimento y auditar el origen de los datos.
- Herramientas de edición y corrección asistida de textos arabes: con `--skip-marked-words` se respetan las vocales ya presentes y solo se completan las ausentes, reduciendo el riesgo de sobrescribir marcas correctas.
- Investigación sobre calibración de confianza: la salida JSON expone confianza por palabra, aunque no calibrada, lo que sirve como entrada para estudios de calibración y umbrales de revisión humana.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre los dos volumenes de *ʿUyun aḫbar al-Riḍa* de Ibn Babawayh, reservados como conjunto de prueba, con 146.206 palabras que tienen al menos una marca y ninguna clase no soportada. La coincidencia exige que todas las clases normalizadas coincidan, incluidas las posiciones sin marca; los finales solo cuentan letras finales marcadas. Los tres ficheros GGUF se ejecutaron con el motor nativo.

| Modelo | Palabra completa | Antes de la ultima letra | Finales aportados | Letras marcadas |
|---|---:|---:|---:|---:|
| Fuente Prose | 78.172 (53,47 %) | 97.976 (67,01 %) | 80.247 (72,75 %) | 373.935 (86,79 %) |
| F32 | 82.366 (56,34 %) | 99.215 (67,86 %) | 87.109 (78,97 %) | 377.188 (87,54 %) |
| F16 | 82.369 (56,34 %) | 99.214 (67,86 %) | 87.113 (78,98 %) | 377.190 (87,54 %) |
| Q8_0 | 82.382 (56,35 %) | 99.211 (67,86 %) | 87.126 (78,99 %) | 377.220 (87,55 %) |

En la muestra de cada veinte informes, el piloto coincidió en 2.227 de 4.155 palabras marcadas (53,60 %) frente a 2.461 (59,23 %) de Ichkil Q8, con la entrada normalizada a letras y espacios. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para el fichero Q8_0 de 3,08 MB, dado que las matrices recurrentes, embeddings, sesgos y cabezas de salida permanecen en F32.
- GPU recomendadas: no se requiere GPU; el motor nativo C++ CrispEmbed ejecuta el modelo en CPU.
- Cabe en cualquier GPU de consumo y tambien en CPU sin aceleracion, por el tamano reducido de los pesos.
- Opciones de despliegue: CLI de CrispEmbed con `crispembed --diacritize ./arabic-q8_0.gguf`; no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (palabra completa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrispTashkeel-GGUF (Q8_0) | 1.229.967 | Ventanas de 128 caracteres | 56,35 % (82.382 de 146.206) | CC BY 4.0 | Hugging Face, GGUF |
| Ichkil-GGUF (Q8) | no disponible | no disponible | 59,23 % (2.461 de 4.155 en la muestra) | no disponible | Hugging Face, GGUF |
| Crisp Tashkeel Prose (fuente OpenType) | no aplica (reglas tipograficas) | no aplica | 53,47 % (78.172 de 146.206) | no disponible en la informacion | Repositorio crisp-diacritics |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como piloto y recomienda preferir Ichkil para uso general.
- Las predicciones son acuerdos con ediciones parcialmente vocalizadas, no una verdad de referencia; deben revisarse desinencias, nombres propios y citas contra una edicion autoritativa.
- Advertencia explicita: nunca usar una prediccion para establecer el texto de las escrituras.
- La confianza por palabra que expone la salida JSON no está calibrada.
- El modelo solo cubre arabe; no hay soporte multilingue.
- El filtro de entrenamiento no excluye paráfrasis ni fórmulas compartidas de menos de ocho palabras, lo que puede inflar la coincidencia con las particiones reservadas.
- La diacritización puede diferir de la que produce la fuente Crisp Tashkeel Prose, que usa reglas OpenType separadas.
- Licencia CC BY 4.0: el uso comercial está permitido, pero exige mantener los creditos de los textos fuente y de los autores de ClArTTS y Thaqalayn, y describir los cambios en adaptaciones.
- Riesgo de alucinación de vocales en palabras fuera de dominio o con terminaciones pocos frecuentes; la evaluación muestra un 78,99 % en finales aportados y un 67,86 % antes de la última letra.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/CrispTashkeel-GGUF
- Ichkil-GGUF: https://huggingface.co/cstr/ichkil-GGUF
- Motor CrispEmbed, documentacion de diacriticos: https://github.com/CrispStrobe/CrispEmbed/blob/feature/crisp-arabic/docs/diacritics.md
- Fuente Crisp Tashkeel Prose: https://github.com/CrispStrobe/crisp-diacritics
- Codigo de entrenamiento: https://github.com/CrispStrobe/CrispEmbed/tree/feature/crisp-arabic/tools/diacritics/train
- Validacion: https://github.com/CrispStrobe/CrispEmbed/tree/feature/crisp-arabic/docs/validation/nlp/vowels
- Dataset CrispFolio: https://huggingface.co/datasets/cstr/crispfolio-sources
- ClArTTS (DOI): https://doi.org/10.21437/Interspeech.2023-2224
- Stichting Thaqalayn, libro 1: https://thaqalayn.com/book/1
- Stichting Thaqalayn, libro 11: https://thaqalayn.com/book/11
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
