# abishek-aiml/ada-pii-34m

## Resumen

ada-pii-34m es un modelo compacto de etiquetado de tokens (token classification) especializado en detección y redacción de datos personales en texto, desarrollado por el usuario abishek-aiml dentro de la familia ADA de modelos de privacidad. Su tarea principal es localizar números de teléfono y números Aadhaar (el identificador nacional indio) para ocultarlos antes de almacenar o compartir el texto, y de forma secundaria también detecta cuentas bancarias, tarjetas, PAN, códigos de acceso y direcciones de correo electrónico.

El modelo deriva de google/muril-base-cased, recortado a 4 capas y a los fragmentos de vocabulario necesarios para 13 idiomas, con 33,7 millones de parámetros y un peso de descarga de 37 MB. Su propuesta de valor es la eficiencia: se ejecuta en CPU convencional con aproximadamente 7 ms por frase en 4 hilos, sin que el texto salga del equipo del usuario.

Su relevancia actual radica en cubrir la detección de PII en idiomas indios (inglés, hindi, bengalí, maratí, telugu, tamil, urdu, canná, odia, malabar, punyabí y asamés), un nicho poco atendido por los filtros de privacidad generalistas, con una tasa de números no detectados del 2,8% sobre el conjunto de test público IndicPIIDetX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MuRIL recortado a 4 capas), etiquetado de tokens (BIO/word-level) |
| Parametros totales | 33,7 millones (34M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo exportado a ONNX (ejecutado con onnxruntime); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 12 declarados: inglés, hindi, bengalí, maratí, telugu, tamil, urdu, canná, odia, malabar, punyabí y asamés (gujarati evaluado pero no soportado) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con tokenizers y script Python propio; el repo ocupa 0,0 GB según la ficha de HF) |

## Arquitectura y entrenamiento

El modelo es un etiquetador supervisado por palabra construido sobre MuRIL de Google (google/muril-base-cased), un encoder multilingüe preentrenado en 17 idiomas indios. Para este modelo concreto, el autor recortó el backbone a 4 capas y eliminó los fragmentos de vocabulario innecesarios para los 13 idiomas objetivo, reduciendo el peso a 37 MB. La salida es una etiqueta por token (PHONE, AADHAAR y otras categorías de PII), que se post-procesa con dos reglas deterministas: una que exige un número mínimo de dígitos (escritos o pronunciados) para aceptar un teléfono o Aadhaar, y otra que oculta de forma íntegra números con formatos reveladores como 4-4-4 con guiones.

El entrenamiento combinó mensajes sintéticos generados para el proyecto (con ayuda de un modelo de IA) y las respuestas del modelo mayor ada-pii-93m. Todo número privado del corpus de entrenamiento fue inventado. El autor indica que el conjunto de test IndicPIIDetX nunca se usó para entrenar; su partición de práctica sirvió para seleccionar el modelo y diseñar la regla de formato, y el test se puntuó una sola vez. No se informa del número de tokens de entrenamiento ni de si se aplicó RLHF/DPO.

## Capacidades

- Detección y redacción de números de teléfono y números Aadhaar en chats, correos y formularios.
- Detección secundaria de cuentas bancarias, tarjetas, PAN, códigos de acceso y direcciones de correo.
- Procesamiento multilingüe de 12 idiomas indios e inglés, en su alfabeto nativo, en letras latinas y en texto mixto.
- Modalidades `find` (devuelve las entidades con etiqueta, texto y offsets) y `hide` (sustituye por marcadores como `[PHONE]` o `[AADHAAR]`).
- Etiquetado de tokens mediante pipeline `token-classification`.
- Inferencia local en CPU con ONNX Runtime sin envío de texto a servicios externos.
- Capacidad limitada de reconocimiento de números expresados en palabras ("nine eight four double zero"), solo evaluada en tamil e inglés y con resultados por debajo del umbral propio del autor.

## Casos de uso

- Redacción previa al almacenamiento en bases de datos de atención al cliente: el modelo procesa mensajes antes de persistirlos y sustituye teléfonos y Aadhaar por marcadores, reduciendo la exposición de PII en logs y copias de seguridad.
- Anonimización de correos corporativos y tickets de soporte: para cada frase, `find` devuelve offsets exactos que permiten reconstruir la redacción sin alterar el resto del texto, gestión útil en auditorías de privacidad.
- Cumplimiento normativo en mercados indios (por ejemplo, protección de datos y directrices de identidad digital de UIDAI): detecta identificadores Aadhaar independientemente del formato (con o sin separadores) antes de que abandonen la organización.
- Procesamiento de formularios y documentos escaneados de forma local: al ejecutarse en CPU en 7 ms por frase, puede integrarse en un servicio on-premise sin GPU ni conexión externa, manteniendo el dato dentro del perímetro del usuario.
- Moderación de contenido en foros y redes sociales multilingües: el modelo cubre mezclas de alfabeto latino y scripts índicos, lo que permite detectar el teléfono publicado en un comentario en hindi o bengalí.
- Saneamiento de conjuntos de datos antes de publicarlos o usarlos para entrenamiento: al ser un modelo de 37 MB y licencia CC BY 4.0, puede embeberse en pipelines de preparación de datasets para filtrar PII en corpus indios.
- Redacción en transcripciones mecanografiadas de chat y soporte: para texto escrito (no hablado) el autor reporta un 0,1% de números no detectados y un 0,4% de frases limpias alteradas en una prueba de 694 frases con números y 800 frases limpias.

## Benchmarks y rendimiento

El conjunto de evaluación es la partición de test de IndicPIIDetX (CobuildX-AI, CC BY 4.0), con 8.028 documentos sintéticos en 13 idiomas. Las métricas son "números no detectados" (cualquier dígito visible) y "documentos limpios alterados incorrectamente"; para el modelo propio cuentan todos los tipos de etiqueta, mientras que para los modelos comparados solo se penalizan los cambios erróneos en etiquetas de teléfono y Aadhaar.

| Modelo | Parámetros | Números no detectados | Documentos limpios alterados |
|---|---|---|---|
| ada-pii-34m | 34M | 2,8% | 2,9% |
| Modelo abierto 17M | 17M | 8,0% | 3,7% |
| Modelo abierto 32M | 32M | 10,3% | 1,9% |
| Modelo abierto 36M | 36M | 6,2% | 4,5% |
| Modelo abierto 58M | 58M | 4,8% | 4,3% |

Desglose por idioma (números no detectados / documentos limpios alterados):

| Idioma | No detectados | Limpios alterados |
|---|---|---|
| Inglés | 2,4% | 4,6% |
| Hindi | 3,1% | 2,8% |
| Bengalí | 4,1% | 2,3% |
| Maratí | 1,2% | 5,0% |
| Telugu | 3,6% | 0,8% |
| Tamil | 2,4% | 0,0% |
| Urdu | 1,9% | 1,3% |
| Canná | 1,7% | 4,7% |
| Odia | 2,5% | 4,2% |
| Malabar | 3,7% | 4,9% |
| Punyabí | 2,9% | 4,3% |
| Asamés | 1,0% | 0,0% |
| Gujarati (no soportado) | 5,6% | 1,8% |

Comparativa interna de la familia ADA:

| Modelo | Descarga | Por frase | Test público | Números hablados (tamil e inglés) | Idiomas dentro de límites |
|---|---|---|---|---|---|
| ada-pii-20m | 22 MB | 4 ms | 5,7% | 11,7% | 7 de 13 |
| ada-pii-34m | 37 MB | 7 ms | 2,8% | 8,7% | 12 de 13 |
| ada-pii-55m | 60 MB | 13 ms | 3,4% | 8,1% | 11 de 13 |
| ada-pii-93m | 99 MB | 18 ms | 2,1% | 6,3% | 13 de 13 |

Prueba específica de texto mecanografiado frente a hablado: en el conjunto de 694 frases escritas con números y 800 frases limpias, ada-pii-34m no detecta el 0,1% de los números y altera incorrectamente el 0,4% de las frases limpias. En el conjunto de 554 frases leídas en voz alta (tamil e inglés) el porcentaje de números no detectados asciende al 8,7%.

## Requisitos de hardware

- VRAM estimada: no requiere GPU. El ejecutable ONNX ocupa 37 MB y se ejecuta en CPU con onnxruntime.
- GPU recomendadas: ninguna; el modelo está orientado a CPU. No hay datos de rendimiento en GPU.
- Cabida en GPU de consumo: irrelevante por su diseño para CPU; podría ejecutarse en cualquier GPU, pero no se publican cifras.
- Opciones de despliegue: ONNX Runtime (documentado oficialmente con `onnxruntime`, `tokenizers<1`, `numpy` y `huggingface_hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 7 ms por frase en CPU con 4 hilos (modelo de 37 MB). El repo indica 0,0 GB de tamaño y 0 descargas.

## Comparativa con modelos similares

| Modelo | Parámetros | Números no detectados | Limpios alterados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ada-pii-34m | 34M | 2,8% | 2,9% | CC BY 4.0 | Hugging Face (0 descargas, creado el 28-12-2026) |
| ada-pii-20m | 20M | 5,7% | No disponible | No disponible | Hugging Face (misma familia) |
| ada-pii-55m | 55M | 3,4% | No disponible | No disponible | Hugging Face (misma familia) |
| ada-pii-93m | 93M | 2,1% | No disponible | No disponible | Hugging Face (misma familia) |
| Modelo abierto 17M | 17M | 8,0% | 3,7% | No disponible | No disponible |
| Modelo abierto 32M | 32M | 10,3% | 1,9% | No disponible | No disponible |
| Modelo abierto 36M | 36M | 6,2% | 4,5% | No disponible | No disponible |
| Modelo abierto 58M | 58M | 4,8% | 4,3% | No disponible | No disponible |

Los cuatro modelos abiertos comparados no se identifican por nombre en la model card; solo se indica que se ejecutaron con su código publicado. Los modelos de la familia ADA disponen de más datos de evaluación y de tamaño de descarga, pero el autor solo publica la tasa de falsos positivos y la licencia de ada-pii-34m.

## Limitaciones y advertencias

- Diseñado para texto mecanografiado: en números hablados (transcripciones de voz) no alcanza el umbral del 8% del propio autor (8,7% no detectados en tamil e inglés) y está explícitamente desaconsejado para transcripciones de llamadas; para ese caso se remite a ada-pii-93m (6,3%).
- El gujarati no está soportado (5,6% de números no detectados y 1,8% de documentos limpios alterados en la evaluación).
- El idioma se declara soportado solo si se cumplen límites del 5% en ambos ejes; las muestras por idioma son pequeñas (40 a 143 documentos limpios), por lo que las diferencias por idioma tienen alta incertidumbre.
- La detección de números en palabras solo se ha probado en tamil e inglés; no hay evidencia en los demás idiomas.
- El conjunto de entrenamiento es sintético y generado con ayuda de un modelo de IA, con números inventados; el comportamiento sobre distribuciones reales de PII puede diferir del reportado en IndicPIIDetX.
- El conjunto de evaluación es el mismo empleado por el autor para comparar con los modelos competidores; no hay evaluación independiente externa publicada.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni tasas de error por tipo de entidad distinta de teléfono/Aadhaar en la información disponible.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución al autor y al modelo base (google/muril-base-cased).
- El modelo tiene 0 descargas y fue publicado el 28-12-2026; no hay evidencia de uso en producción ni comunidad que lo respalde.
- La ficha de Hugging Face indica un tamaño de repo de 0,0 GB, incoherente con los 37 MB de descarga declarados en la model card; conviene verificar el contenido del repositorio antes de integrarlo.
- En comparación con los modelos competidores, las métricas no son homogéneas: para ada-pii-34m se penalizan todos los tipos de etiqueta, mientras que para los demás solo se penalizan los cambios erróneos en teléfono y Aadhaar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-pii-34m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de evaluación IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Dataset de benchmark del autor: https://huggingface.co/datasets/abishek-aiml/ada-pii-bench
- Dataset de entrenamiento (versión publicable): https://huggingface.co/datasets/abishek-aiml/ada-pii-tra (URL truncada en la información disponible)
- Modelo hermano recomendado para voz: https://huggingface.co/abishek-aiml/ada-pii-93m
- Modelos hermanos: https://huggingface.co/abishek-aiml/ada-pii-20m y https://huggingface.co/abishek-aiml/ada-pii-55m
- Modelo base: google/muril-base-cased (referenciado en los metadatos de Hugging Face)
