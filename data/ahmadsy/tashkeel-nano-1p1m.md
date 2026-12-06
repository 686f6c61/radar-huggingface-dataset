# ahmadsy/tashkeel-nano-1p1m

## Resumen

Tashkeel Nano 1.1M es un modelo de diacritización del árabe (tashkeel o tashkil) desarrollado por el usuario ahmadsy. Su función es reconstruir las marcas vocálicas del árabe escrito (fatha, damma, kasra, sukun, shadda y tanwin) sobre cada letra árabe, partiendo de texto sin vocalizar o parcialmente vocalizado. Se trata de un modelo de clasificación de tokens a nivel de carácter con tan solo 1.083.328 parámetros, lo que permite ejecutarlo en CPU convencional o incluso dentro de una pestaña de navegador mediante ONNX Runtime Web.

El modelo resuelve un problema clásico de la NLP árabe: la escritura cotidiana omite las vocales cortas, lo que genera ambigüedad en la pronunciación y en la desambiguación léxica. Tashkeel Nano ofrece una alternativa de huella mínima (4,15 MiB) para tareas de vocalización offline o en el dispositivo. Según el autor, es el modelo de pesos abiertos con mejor puntuación en el benchmark público SadeedDiac-25 por debajo de 1.500 millones de parámetros, con un 3,78 % de DER con casos (CE) y un 2,25 % sin casos, superando al modelo dedicado Sadeed de 1,5B (7,29) y a modelos abiertos de 7B–13B.

La relevancia actual del modelo radica en su relación calidad/tamaño: demuestra que una arquitectura minúscula, entrenada sobre corpus diacritizados públicos y evaluada con el evaluador oficial del benchmark, puede competir en eficiencia con LLM alojados mucho mayores para una tarea acotada. Su licencia es research-only, lo que limita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de clasificación de tokens a nivel de carácter (transformer minúsculo, detalles no disponibles) |
| Parámetros totales | 1.083.328 (1,08 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada (input_ids `[batch, ≤256]` en ONNX) |
| Tipos de cuantización | FP32 (ONNX 4,8 MB) e INT8 dinámico (ONNX 1,9 MB) |
| Idiomas soportados | Árabe (ar) e inglés (en); el texto no árabe pasa sin cambios |
| Licencia | Research-only (other, license_name: research-only) |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens a nivel de carácter que emite, para cada carácter de entrada, logits sobre 15 clases correspondientes a las combinaciones de marcas diacríticas árabes. El tokenizador es propio del repositorio y opera sobre caracteres; la entrada máxima es de 256 tokens. El modelo se distribuye en safetensors para PyTorch y en ONNX (fp32 e int8) para ejecución sin PyTorch en navegador, móvil y dispositivos edge. No se detalla en la información disponible el número de capas, dimensión oculta ni mecanismo de atención exacto.

El entrenamiento utilizó las particiones de train de cuatro corpus públicos diacritizados: Sadeed Tashkeela (Misraj/Sadeed_Tashkeela, la fuente más grande), Abdou Arabic Tashkeel (Abdou/arabic-tashkeel-dataset, train + valid), Fadel en su split Tashkeela (AliOsm/arabic-text-diacritization, train + val) y QCRI WikiNews 2024 (qcri/advancing-arabic-diacritization, train). SadeedDiac-25 y WikiNews 2014 se reservaron exclusivamente para evaluación. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de etiquetado secuencial, es probable que el entrenamiento sea supervisado, pero este dato no se confirma.

## Capacidades

- Diacritización completa de texto árabe: inserta fatha, damma, kasra, sukun, shadda y tanwin sobre cada letra árabe.
- Acepta entrada desnuda o parcialmente diacritizada y devuelve el texto con vocalización completa.
- Preserva el texto no árabe (dígitos, latín, emoji) sin modificarlo.
- Clasificación por carácter con 15 clases de salida, lo que permite un control fino de las marcas.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web, sin subir datos a servidores.
- Interfaz de línea de comandos (`diacritize.py`) con opciones `--text`, `--file` o entrada por stdin.
- Paquete Python `tashkeel_nano` con método `diacritize()`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio; el modelo está especializado exclusivamente en diacritización.

## Casos de uso

- Vocalización de textos religiosos y literarios: el modelo puede diacritizar pasajes coránicos, poesía o hadices para facilitar la lectura correcta a lectores no nativos, aprovechando su entrenamiento sobre corpus clásicos como Tashkeela.
- Preprocesamiento para TTS en árabe: insertar las vocales cortas antes de la síntesis permite a un motor de texto a voz pronunciar correctamente palabras ambiguas sin vocalizar, con latencia de 10–20 ms por frase corta en el navegador.
- Aplicaciones móviles y de escritorio offline: al pesar 4,15 MiB y ejecutarse en CPU, puede integrarse en apps de aprendizaje del árabe o de lectura asistida sin conexión ni servidores externos.
- Educación y materiales didácticos: generación automática de textos vocalizados para libros de texto o ejercicios de lectura, reduciendo el trabajo manual de anotación.
- Búsqueda y recuperación de información en árabe: la diacritización puede normalizar y desambiguar términos homógrafos antes de indexar, mejorando la coincidencia léxica en motores de búsqueda.
- Procesamiento por lotes de corpus: mediante la CLI (`--file`), puede diacritizar documentos completos de forma local y a bajo coste computacional, útil para investigadores que preparan datasets.
- Demos interactivas en navegador: el espacio tashkeel-compare permite probar el modelo sin instalar nada ni subir texto, adecuado para validación rápida por parte de lingüistas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre SadeedDiac-25 (1.200 párrafos, mitad árabe estándar moderno y mitad árabe clásico), con el evaluador oficial del benchmark y normalización del orden de las marcas. Menor es mejor.

| Sistema | Parámetros | Pesos abiertos | DER (CE) | WER (CE) |
|---|---|---|---|---|
| Claude-3.7-Sonnet | no disponible | no | 1,39 | 4,67 |
| Gemini-Flash-2.0 | no disponible | no | 3,19 | 7,99 |
| tashkeel-nano-1p1m (este) | 1,08 M | sí | 3,78 | 12,73 |
| GPT-4 | no disponible | no | 3,86 | 5,27 |
| Sadeed (Kuwain 1,5B) | ~1,5 B | sí | 7,29 | 13,74 |
| Aya-23-8B | 8 B | sí | 25,63 | 47,49 |

El modelo reporta además un DER sin casos (w/o CE) del 2,25 % y, con la puntuación literal sin normalización del orden de marcas, un DER de 8,78. El autor señala que los LLM alojados grandes siguen siendo más precisos a nivel de palabra completa.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32; el modelo en safetensors ocupa unos pocos MiB y el ONNX fp32 pesa 4,8 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU convencional. Cualquier GPU consumer (RTX 4090, RTX 3060, etc.) es sobredimensionada para esta carga.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU, incluidos móviles y navegadores.
- Opciones de despliegue: PyTorch con el paquete `tashkeel_nano`, ONNX Runtime (incluido ONNX Runtime Web para navegador), línea de comandos `diacritize.py`, y el espacio de Hugging Face tashkeel-compare.
- Latencia y throughput: aproximadamente 10–20 ms por frase corta en la demo de navegador una vez cargado el modelo (dato del autor). No se dispone de cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DER (CE) en SadeedDiac-25 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tashkeel-nano-1p1m | 1,08 M | 256 caracteres | 3,78 | Research-only | Pesos abiertos en HF |
| Sadeed (Kuwain 1,5B) | ~1,5 B | no disponible | 7,29 | no disponible | Pesos abiertos |
| Aya-23-8B | 8 B | no disponible | 25,63 | no disponible | Pesos abiertos |
| GPT-4 | no disponible | no disponible | 3,86 | Propietaria | API |
| Claude-3.7-Sonnet | no disponible | no disponible | 1,39 | Propietaria | API |

Frente a los LLM propietarios, el modelo pierde en precisión a nivel de palabra (WER 12,73 frente a 4,67 de Claude-3.7-Sonnet), pero ofrece inferencia local, offline y de coste casi nulo. Frente a modelos abiertos de mayor tamaño como Sadeed 1,5B o Aya-23-8B, obtiene mejor DER con tres órdenes de magnitud menos parámetros.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorización expresa; los pesos derivan en gran parte de datos Tashkeela con nota GPL-2.
- Solapamiento con el benchmark: Sadeed_Tashkeela comparte texto con SadeedDiac-25, por lo que la puntuación de ese benchmark está marcada como posiblemente contaminada por solapamiento, según admite el propio autor.
- Precisión a nivel de palabra inferior a los LLM alojados grandes (WER 12,73 frente a 4,67 de Claude-3.7-Sonnet).
- La puntuación reportada depende de la normalización del orden de las marcas; sin normalizar, el DER sube a 8,78, lo que dificulta comparaciones directas con otros sistemas.
- Contexto limitado a 256 caracteres de entrada, insuficiente para documentos largos sin fragmentación.
- Especializado exclusivamente en diacritización: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de errores en palabras raras, nombres propios o variantes dialectales no representadas en los corpus de entrenamiento.
- No se han publicado análisis de sesgos ni evaluaciones independientes de los resultados; las métricas son declaradas por el autor y figuran como no verificadas.
- El texto no árabe pasa sin cambios, pero la mezcla de árabe y latín dentro de una misma palabra puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- README en árabe: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m/blob/main/README.ar.md
- Demo en navegador: https://huggingface.co/spaces/ahmadsy/tashkeel-compare
- Código fuente: https://github.com/ahmadmhmdsy/tashkeel-nano
- Benchmark Sadeed (repositorio): https://github.com/misraj-ai/Sadeed
- Dataset SadeedDiac-25: https://huggingface.co/datasets/Misraj/SadeedDiac-25
- Dataset Sadeed Tashkeela: https://huggingface.co/datasets/Misraj/Sadeed_Tashkeela
- Dataset Abdou Arabic Tashkeel: https://huggingface.co/datasets/Abdou/arabic-tashkeel-dataset
- Fadel / arabic-text-diacritization: https://github.com/AliOsm/arabic-text-diacritization
- QCRI advancing-arabic-diacritization: https://github.com/qcri/advancing-arabic-diacritization
