# jmclean/tiny-email-name-tagger

## Resumen

`tiny-email-name-tagger` es un modelo de clasificación de tokens (token-classification) extremadamente pequeño, desarrollado por el usuario de Hugging Face jmclean, cuyo único propósito es detectar nombres de personas en texto de correo electrónico para poder redactarlos localmente antes de que un modelo de lenguaje grande (LLM) los procese. No genera texto: se limita a etiquetar fragmentos de la entrada como parte o no de un nombre, lo que lo convierte en una pieza de preprocesamiento orientada a privacidad (PII redaction).

La arquitectura es un encoder transformer bidireccional de 5 capas, anchura 96 y 4 cabezas de atención, con 559.683 parámetros en el núcleo y 1.370.691 contando los embeddings. El contexto es de 256 tokens y el texto más largo se procesa en ventanas solapadas de unos 600 caracteres. Los pesos se distribuyen en formato `weights.npz` (float32) y la inferencia se ejecuta únicamente con NumPy, sin necesidad de PyTorch ni de GPU, en pocos milisegundos por mensaje.

Su relevancia actual radica en que ofrece una capa de anonimización ligera y desplegable en local (5,5 MB de pesos más 0,5 MB de tokenizador) que puede insertarse en pipelines de correo antes de enviar contenido a servicios de terceros. Es un modelo experimental, entrenado sobre correo real de listas públicas de Apache y datos sintéticos, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional con cabeza de clasificación de tokens |
| Parametros totales | 559.683 en el núcleo; 1.370.691 incluyendo embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens; textos más largos en ventanas solapadas de ~600 caracteres |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (etiqueta `en`); detecta además nombres en escrituras china, japonesa y coreana |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.npz` (NumPy, float32, nombres de tensor estilo PyTorch); tokenizador en `tokenizer.json` (BPE byte-level, 8.000 tokens) |
| Capas / anchura / cabezas | 5 / 96 / 4 |
| Tamano en disco | 5,5 MB de pesos + 0,5 MB de tokenizador |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de 5 capas con anchura 96 y 4 cabezas de atención, rematado por una cabeza de clasificación de tokens con esquema O/B/I (fuera de nombre, inicio de nombre, interior de nombre). La decodificación opera a nivel de palabra: promedia las probabilidades de los tokens de cada palabra, de modo que devuelve palabras completas y captura nombres compuestos y con guiones. La inferencia se implementa en NumPy puro y utiliza un tokenizador BPE byte-level de 8.000 tokens.

El entrenamiento se realizó sobre 13.639 mensajes reales de 22 listas públicas de Apache (mayoritariamente de 2026), con etiquetas generadas por reglas a partir de nombres de remitentes, cabeceras de respuesta, saludos, despedidas, recuentos de votos, menciones `@` e identificadores de apache.org, y filtradas para descartar anotaciones de código, identificadores CamelCase, palabras de diccionario y nombres de proyectos. Se añadieron 332 ventanas de correo real etiquetadas manualmente, 7.250 ventanas sintéticas de informes de seguridad, 988 mensajes cortos escritos por un LLM en torno a nombres inventados y 800 firmas y cabeceras ficticias. En cada época, el 85 % de las ventanas de entrenamiento intercambian sus nombres por otros (incluidos nombres en escritura china y handles inventados) para forzar el aprendizaje por contexto en lugar de la memorización. El total asciende a 25.988 ventanas de entrenamiento y 1.227 de validación, 12 épocas y un peso 3x en la pérdida para los tokens de nombre. La versión de diciembre de 2026 corrigió errores de etiquetado repetidos, completó nombres marcados a medias y repitió 550 ventanas donde el modelo original señalaba palabras que no eran nombres.

## Capacidades

- Detección de nombres de persona en texto de correo: nombres completos, nombres de pila sueltos, nombres en despedidas, saludos y cabeceras de respuesta.
- Reconocimiento de handles `@` y del patrón "Nombre (handle)".
- Detección de nombres escritos en escrituras china, japonesa y coreana.
- Decodificación a nivel de palabra con umbral configurable: 0,9 por defecto, 0,8 más preciso, 0,97 recupera más nombres.
- Etiquetado O/B/I por token con probabilidad de nombre por token vía softmax.
- No genera texto: solo puede señalar cadenas presentes en su entrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés como idioma de trabajo, con detección de nombres en otras escrituras.

## Casos de uso

- Redacción de PII antes de enviar correo a un LLM: el modelo se ejecuta localmente sobre el mensaje, sustituye los nombres detectados por marcadores y solo el texto anonimizado viaja al servicio externo, reduciendo la exposición de datos personales.
- Preprocesamiento en pipelines de correo corporativo: integrado como paso previo en un servidor de correo o en un gateway, filtra nombres de remitentes y destinatarios antes de que el contenido llegue a herramientas de resumen o clasificación automática.
- Cumplimiento de normativa de protección de datos: sirve como capa técnica de minimización de datos en flujos donde se procesan buzones con datos de clientes y se necesita justificar que los nombres no salen del perímetro.
- Anonimización de datasets de correo para investigación: permite construir corpus de listas de distribución con nombres redactados de forma automática y revisable, útil para entrenar o evaluar otros sistemas sin filtrar identidades.
- Moderación y revisión de buzones de soporte: detecta nombres en correos de atención al cliente para enmascararlos en paneles de revisión o en exportaciones a analítica.
- Filtrado previo en herramientas de búsqueda sobre correo: al etiquetar nombres, permite construir índices o vistas redactadas donde el personal sin permisos ve el contenido sin identidades.
- Despliegue en entornos sin GPU: al ejecutarse solo con NumPy en milisegundos por mensaje, encaja en contenedores ligeros, funciones serverless o dispositivos de borde donde no hay acelerador disponible.

## Benchmarks y rendimiento

Evaluación sobre 200 mensajes reservados de cuatro listas públicas de Apache distintas, con 538 ocurrencias de nombres y etiquetas verificadas a mano. "Found" es la proporción de ocurrencias de nombre totalmente redactadas; "Precision" es la proporción de cadenas redactadas que son realmente nombres; "Clean" es el número de mensajes sin ningún nombre residual.

| Modelo | Found | Precision | Clean (de 200) | Runs |
|---|---|---|---|---|
| (datos no disponibles en la información proporcionada) | | | | |

La model card indica que la versión de diciembre de 2026 falla un tercio menos de nombres que la versión original (25 frente a 37) y señala menos palabras por error, con el mismo tamaño y velocidad. Excluyendo todos los nombres que aparecen en entrenamiento, el modelo encuentra el 95,0 % de los restantes. No se han publicado en la información disponible los valores completos de la tabla de evaluación ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; los pesos ocupan 5,5 MB en float32 y la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo y en entornos sin GPU (contenedores, serverless, dispositivos de borde).
- Opciones de despliegue: inferencia directa con NumPy y la librería `tokenizers`; el código de referencia (`names.py`) está en el Space de demostración. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica "unos pocos milisegundos por mensaje"; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-email-name-tagger | 559.683 (núcleo) / 1.370.691 con embeddings | 256 tokens (ventanas de ~600 caracteres) | NER de nombres en correo | Apache 2.0 | Hugging Face, inferencia NumPy |
| Modelos NER transformer estándar (p. ej. BERT-base NER) | ~110 M | 512 tokens | NER general | Variable | Hugging Face |
| Reglas/heurísticas de redacción | No aplica | No aplica | Redacción por patrones | No aplica | Cualquiera |

No se dispone en la información proporcionada de comparativas numéricas con alternativas concretas; los modelos citados son referencias de categoría, no resultados medidos frente a este modelo.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explícitamente como tal; no debe asumirse robustez de producción sin validación propia.
- No genera texto: solo puede señalar cadenas presentes en la entrada, por lo que no infiere nombres ausentes ni reformula contenido.
- Riesgo de falsos negativos y falsos positivos: la evaluación reporta 25 nombres no detectados en 200 mensajes y palabras señaladas por error; el umbral (0,8 / 0,9 / 0,97) ajusta el equilibrio entre precisión y exhaustividad.
- Fuga de datos en entrenamiento: 25 de los 301 nombres del conjunto de prueba aparecen en entrenamiento (22 de ellos nombres sueltos o handles), lo que puede inflar ligeramente las métricas.
- Sesgo de dominio: entrenado sobre listas de correo de Apache, mayoritariamente en inglés y con jerga técnica; el rendimiento en otros dominios (correo comercial, otros idiomas) no está evaluado.
- Idioma: el idioma de trabajo es el inglés; la detección de nombres en escrituras china, japonesa y coreana está soportada, pero no se documenta cobertura de otras lenguas europeas.
- Contexto limitado a 256 tokens con ventanas solapadas: los nombres que cruzan los límites de ventana pueden perderse.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de aviso de licencia.
- Para producción, la redacción debe complementarse con revisión humana o capas adicionales, dado que el propio autor la presenta como una primera barrera de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/tiny-email-name-tagger
- Demo Space: https://huggingface.co/spaces/jmclean/tiny-email-name-tagger
- Código de inferencia en el Space: https://huggingface.co/spaces/jmclean/tiny-email-name-tagger/tree/main
- Artículo del autor: https://dev.to/justinmclean/a-55-mb-model-that-finds-names-in-email-before-an-llm-sees-them-1c5i
