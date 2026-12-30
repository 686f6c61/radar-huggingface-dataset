# cstr/CrispTashkeel-GGUF

## Resumen
CrispTashkeel-GGUF es un modelo experimental de etiquetado de tokens (token classification) desarrollado por el usuario cstr, orientado a la diacritización del árabe: predice signos vocálicos (tashkeel) sobre una copia de texto plano. El paquete publicado en Hugging Face se distribuye en formato GGUF cuantizado (Q8_0 de 3,08 MB, F16 y F32) y se ejecuta en el motor C++ CrispEmbed, con 1.229.967 parámetros totales.

El modelo es una red de carácter pequeña entrenada desde inicialización aleatoria sobre 96.390 palabras de dos fuentes clásicas árabes (Adab al-dunyā wa-l-dīn de al-Māwardī y al-Kāfī de al-Kulaynī), a partir de ClArTTS y de Stichting Thaqalayn. Su relevancia es acotada: el propio autor indica que es un piloto para comparar un modelo pequeño reproducibly sourced con la tipografía Crisp Tashkeel Prose, y recomienda de forma explícita Ichkil Q8 para uso general.

La licencia es CC BY 4.0 y el idioma declarado es únicamente árabe (código ar). No hay soporte multilingüe, ni capacidades de generación de texto, código o razonamiento conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red bidireccional de dos capas LSTM de ancho 192, con suma de direcciones y cabeza de clasificación de 15 clases |
| Parametros totales | 1.229.967 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 caracteres (ventanas de entrenamiento) |
| Tipos de cuantizacion | Q8_0, F16 y F32 en GGUF; en los archivos de precisión reducida solo cambian las matrices input-to-gate y densa, mientras que las matrices recurrentes, embeddings, sesgos y cabezas de salida permanecen en F32 |
| Idiomas soportados | Arabe (ar) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es una red neuronal de nivel de carácter formada por dos LSTM bidireccionales de ancho 192. Las salidas de ambas direcciones se suman y alimentan una cabeza que predice 15 clases, incluyendo combinaciones con shadda. El entrenamiento utilizó ventanas de 128 caracteres, un peso de 1,5 para las posiciones de final de palabra y 24 épocas; la selección de época se hizo únicamente con resultados de desarrollo sobre el volumen 1, libro 3 de al-Kāfī.

Los datos de entrenamiento son 96.390 palabras procedentes de Adab al-dunyā wa-l-dīn de al-Māwardī y de al-Kāfī de al-Kulaynī (volumen 8 y volumen 1, libros 1 y 2), con entradas derivadas de ClArTTS y de Stichting Thaqalayn a través de CrispFolio. La normalización elimina puntuación, colapsa espacios y separa las letras de las clases vocálicas. Se excluyeron filas dispersas y filas que compartieran una fila normalizada completa o una secuencia de ocho palabras con las particiones reservadas; el autor advierte de que este filtro no elimina paráfrasis ni fórmulas compartidas más cortas. No se documenta RLHF ni DPO: se trata de aprendizaje supervisado token a token. Las palabras completamente sin marcar se usan solo como contexto.

## Capacidades
- Predicción de signos vocálicos árabes (tashkeel) sobre texto plano, incluyendo combinaciones con shadda (15 clases).
- Etiquetado a nivel de carácter con salida de clase por posición, apta para reconstruir palabras vocalizadas.
- Conservación opcional de los signos vocálicos ya presentes mediante la opción `--skip-marked-words` de la CLI.
- Salida JSON con lecturas por palabra y puntuación de confianza del modelo (el autor advierte de que la confianza no está calibrada).
- Procesamiento offline completo en el motor C++ CrispEmbed, sin dependencias de GPU.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso
- Comparación con tipografías OpenType: el modelo se publica como piloto para contrastar las lecturas de la red neuronal con las reglas de la Crisp Tashkeel Prose font, que pueden dar lecturas distintas sobre el mismo texto.
- Vocalización asistida de ediciones parcialmente vocalizadas: permite completar o revisar los signos vocálicos en corpus árabes clásicos de dominio público, integrando la salida JSON para un control humano posterior.
- Evaluación reproducible de diacritizadores pequeños: sirve como referencia de bajo coste para medir diferencias frente a modelos mayores como Ichkil Q8 en un mismo conjunto muestreado (uno de cada veinte informes).
- Integración en pipelines de texto en árabe: al ser un GGUF de 3,08 MB ejecutable con `crispembed --diacritize`, encaja como paso previo de canalizaciones locales de procesamiento lingüístico sin acceso a red.
- Investigación sobre arquitecturas LSTM de nivel de carácter: el repositorio incluye código de entrenamiento y validación en CrispEmbed, lo que facilita reproducir el entrenamiento con otras fuentes y medir el efecto del filtrado de filas.
- Análisis métrico de verso con Crisp Arud: el escáner de métrica árabe necesita texto vocalizado; el modelo puede alimentar ese paso, aunque el propio autor aclara que las reglas de Arud no predicen vocales de prosa y que las lecturas deben revisarse contra una edición autorizada.

## Benchmarks y rendimiento
Evaluación sobre los dos volúmenes de Ibn Bābawayh, ʿUyūn aḫbār al-Riḍā (Thaqalayn), reservados: 146.206 palabras con al menos una marca y ninguna clase no soportada. La métrica de palabra completa exige que todas las clases normalizadas coincidan, incluidas las posiciones sin marca; los finales solo cuentan letras finales marcadas.

| Modelo | Palabra completa | Antes de la última letra | Finales aportados | Letras marcadas |
|---|---:|---:|---:|---:|
| Prose font | 78.172 (53,47 %) | 97.976 (67,01 %) | 80.247 (72,75 %) | 373.935 (86,79 %) |
| F32 | 82.366 (56,34 %) | 99.215 (67,86 %) | 87.109 (78,97 %) | 377.188 (87,54 %) |
| F16 | 82.369 (56,34 %) | 99.214 (67,86 %) | 87.113 (78,98 %) | 377.190 (87,54 %) |
| Q8_0 | 82.382 (56,35 %) | 99.211 (67,86 %) | 87.126 (78,99 %) | 377.220 (87,55 %) |

Comparación adicional publicada en la model card sobre una muestra de uno de cada veinte informes (entrada normalizada a letras y espacios, ediciones parcialmente vocalizadas): CrispTashkeel acertó 2.227 de 4.155 palabras marcadas (53,60 %) e Ichkil Q8 acertó 2.461 (59,23 %).

## Requisitos de hardware
- VRAM estimada: no disponible como requisito de GPU; el paquete Q8_0 ocupa 3,08 MB y el repo completo figura con un tamaño de 0,0 GB, por lo que la inferencia cabe en memoria de CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el modelo no necesita GPU y no se documenta soporte de aceleración por GPU.
- GPU consumer: no aplica, al ser ejecutable en CPU mediante el motor nativo CrispEmbed.
- Despliegue: CLI de CrispEmbed con `crispembed --diacritize ./arabic-q8_0.gguf --skip-marked-words '...'`, más la opción `--json` para lecturas y confianza. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los tres ficheros GGUF se ejecutaron en el motor nativo para la evaluación, pero no se publican cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Palabra completa (eval. del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrispTashkeel-GGUF (Q8_0) | 1.229.967 | 128 caracteres | 56,35 % | CC BY 4.0 | GGUF en cstr/CrispTashkeel-GGUF |
| Ichkil Q8 (cstr/ichkil-GGUF) | no disponible | no disponible | 59,23 % en la muestra de 4.155 palabras (no puntuada en la evaluación completa) | no disponible | GGUF en cstr/ichkil-GGUF |
| Crisp Tashkeel Prose font | no aplica (reglas OpenType) | no aplica | 53,47 % | no disponible | Tipografía en el repo crisp-diacritics |

## Limitaciones y advertencias
- El autor recomienda explícitamente usar Ichkil para uso general: este piloto es para comparar un modelo pequeño y reproducible con la tipografía.
- Las métricas son acuerdos con ediciones parcialmente vocalizadas; deben revisarse los finales, los nombres propios y las citas contra una edición autorizada.
- Advertencia textual del autor: no usar nunca una predicción para establecer el texto de escrituras.
- Confianza del modelo sin calibrar, según la propia model card.
- El filtro de fuga de datos no puede eliminar paráfrasis ni fórmulas compartidas de menos de ocho palabras, por lo que la evaluación puede estar sobreestimada.
- Solo árabe estándar clásico y solo prosa; el escáner Crisp Arud no predice vocales de prosa y no debe usarse como sustituto.
- La normalización elimina puntuación y separa las clases vocálicas, de modo que la salida no reproduce la puntuación original.
- La licencia CC BY 4.0 exige mantener los créditos (ClArTTS, Stichting Thaqalayn, CrispFolio) y describir los cambios en cualquier adaptación; el autor indica que pesos y textos fuente quedan bajo CC BY 4.0.
- Es un modelo experimental con 257 descargas y 0 likes en el momento de la consulta; no se documenta soporte de producción más allá del motor CrispEmbed.
- En los ficheros de precisión reducida solo cambian la matriz input-to-gate y la densa; las recurrentes, embeddings, sesgos y cabezas permanecen en F32, por lo que la ganancia de cuantización es limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cstr/CrispTashkeel-GGUF
- Modelo comparable Ichkil Q8: https://huggingface.co/cstr/ichkil-GGUF
- Dataset de fuentes CrispFolio: https://huggingface.co/datasets/cstr/crispfolio-sources
- Documentación del diacritizador CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/diacritics.md
- Guía de evaluación y configuración de CrispEmbed: https://github.com/CrispStrobe/CrispEmbed/blob/main/docs/validation/nlp/vowels/README.md
- Código de entrenamiento: https://github.com/CrispStrobe/CrispEmbed/tree/main/tools/diacritics/train
- Validación de experimentos: https://github.com/CrispStrobe/CrispEmbed/tree/main/docs/validation/nlp/vowels
- Tipografía Crisp Tashkeel Prose: https://github.com/CrispStrobe/crisp-diacritics
- Comparador web entre modelo neuronal y tipografías: https://crispstrobe.github.io/crisp-diacritics/arabic.html
- ClArTTS (paper): https://doi.org/10.21437/Interspeech.2023-2224
- Stichting Thaqalayn: https://thaqalayn.com/book/1
- Volumen evaluado (Thaqalayn): https://thaqalayn.com/book/11
