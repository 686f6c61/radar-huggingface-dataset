# jmclean/tiny-email-name-tagger

## Resumen

tiny-email-name-tagger es un modelo experimental de etiquetado de tokens (token classification) desarrollado por jmclean, diseñado específicamente para detectar nombres de personas en texto de correo electrónico antes de que este sea procesado por un modelo de lenguaje de gran tamaño. Se trata de un encoder transformer bidireccional de dimensiones muy reducidas: 5 capas, anchura 96 y 4 cabezas de atención, con 559.683 parámetros en el núcleo y 1.370.691 incluyendo embeddings. El objetivo es permitir una redacción local y privada de datos personales (PII) antes de enviar el correo a un servicio LLM alojado.

La relevancia del modelo reside en su planteamiento de privacidad por diseño: en lugar de confiar la redacción a un modelo remoto (que ya vería el texto original), este tagger se ejecuta íntegramente en local con solo NumPy, en milisegundos por mensaje, y con un peso de 5,5 MB. Etiqueta cada token como fuera de un nombre (O), inicio de nombre (B) o interior de nombre (I), y decodifica a nivel de palabra promediando probabilidades para devolver nombres completos, nombres sueltos, nombres compuestos y con guiones, handles y nombres en escrituras china, japonesa o coreana.

El modelo no genera texto: solo puede señalar cadenas presentes en su entrada. Está entrenado sobre 13.639 correos reales de 22 listas de correo públicas de Apache y 7.250 ventanas sintéticas, con etiquetas generadas por reglas (no manualmente) y aumentación mediante sustitución de nombres en cada época. Su licencia es Apache 2.0 y está pensado únicamente para inglés, aunque detecta nombres en otras escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional con cabeza de token-classification |
| Parametros totales | 559.683 (núcleo); 1.370.691 incluyendo embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens; textos más largos se leen en ventanas solapadas de unos 600 caracteres |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (etiqueta `en`); detecta nombres en escrituras china, japonesa y coreana |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.npz` (NumPy, float32, nombres de tensor estilo PyTorch: `tok.weight`, `blocks.N.*`, `head.*`); tokenizador en `tokenizer.json` (formato Hugging Face `tokenizers`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer bidireccional de 5 capas, anchura 96 y 4 cabezas de atención, rematado por una cabeza de clasificación de tokens con tres etiquetas (O/B/I). El tokenizador es un BPE a nivel de byte con 8.000 tokens. La inferencia se realiza por ventanas de aproximadamente 600 caracteres (256 tokens), con solapamiento, y la decodificación a nivel de palabra promedia las probabilidades de nombre de cada token; una palabra se considera nombre cuando su probabilidad media de nombre supera `1 - threshold` (0,9 por defecto; 0,8 más preciso; 0,97 recupera más nombres). El modelo se ejecuta solo con NumPy más la librería `tokenizers` (o un tokenizador de biblioteca estándar incluido en `names.py`).

El entrenamiento usó 13.639 mensajes reales de 22 listas públicas de Apache (mayoritariamente de 2026), con etiquetas producidas por reglas a partir de nombres de remitente y sus partes, cabeceras de respuesta, saludos, despedidas, recuentos de votos, `@mentions`, formatos "Nombre (handle)" e identificadores de apache.org, filtrando anotaciones de código, identificadores CamelCase, palabras de diccionario y nombres de proyectos. Se añadieron 7.250 ventanas sintéticas de correos de informes de seguridad con nombres conocidos. En cada época, el 85% de las ventanas de entrenamiento sustituyen sus nombres por otros (incluidos nombres en escritura china y handles inventados), de modo que el modelo aprende del contexto y no memoriza una lista de nombres. El total es de 23.318 ventanas de entrenamiento y 1.227 de validación, 12 épocas, con los tokens de nombre ponderados 3x en la pérdida. Las listas usadas en test se excluyeron por completo del entrenamiento.

## Capacidades

- Etiquetado de tokens O/B/I para detectar nombres de personas en texto de correo.
- Decodificación a nivel de palabra que devuelve palabras completas, nombres de varias palabras y nombres con guiones.
- Detección de nombres completos, nombres de pila sueltos, despedidas, nombres en saludos y cabeceras de respuesta, `@handles` y nombres en escritura china, japonesa o coreana.
- Paso de limpieza (`expand`) que recorta puntuación de despedida y palabras funcionales en los bordes de un nombre, descarta nombres de proyectos de código abierto y palabras que nunca son nombres, y añade partes sueltas de nombres encontrados y handles de direcciones presentes en el texto.
- Ejecución local con solo NumPy, en milisegundos por mensaje.
- No genera texto: únicamente puede marcar cadenas que aparecen en su entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- Capacidad multilingüe limitada: orientado a inglés, con detección de nombres en otras escrituras.

## Casos de uso

- Redacción de PII antes de enviar correo a un LLM alojado: se ejecuta localmente sobre el mensaje, se sustituyen los nombres detectados y solo después se envía el texto redactado a un servicio remoto, evitando exponer datos personales.
- Preprocesado en pipelines de atención al cliente: integrado como paso previo a un modelo generativo que resume o clasifica correos, permite anonimizar nombres de clientes y empleados antes del procesamiento.
- Cumplimiento y auditoría de privacidad: como capa de detección de nombres en flujos de correo corporativo, con umbral ajustable (0,8 para mayor precisión, 0,97 para mayor recall) según la política de redacción.
- Anonimización de datasets de correo para investigación: procesar archivos mbox o exportaciones de listas de correo en lote para eliminar nombres antes de publicar o compartir los datos.
- Enmascarado en herramientas de soporte y ticketing: detectar nombres en el cuerpo de tickets o correos entrantes para redactarlos en registros, paneles o exportaciones.
- Filtro previo de privacidad en asistentes de correo locales: combinado con la redacción explícita de direcciones de correo y nombres conocidos, reduce la exposición de PII en asistentes que resumen o responden correo.
- Detección de handles y menciones en hilos de listas de correo: útil para anonimizar conversaciones técnicas antes de su análisis o publicación.

## Benchmarks y rendimiento

Evaluación sobre 200 mensajes reservados de otras cuatro listas públicas de Apache, con 538 ocurrencias de nombres y etiquetas verificadas a mano. "Found" es la proporción de ocurrencias de nombre completamente redactadas; "Precision" es la proporción de cadenas redactadas que son nombres; "Clean" es el número de mensajes sin ningún nombre residual (de 200).

| Modelo | Found | Precision | Clean (de 200) | Ejecución |
|---|---|---|---|---|
| Este modelo, umbral 0,9 | 93,1% | 76,8% | 180 | local, ms por mensaje |
| Este modelo, umbral 0,8 | 91,4% | 82,3% | 175 | local |
| Este modelo, umbral 0,97 | 95,5% | 65,2% | no disponible | local |
| Qwen 3.5 9B vía Ollama | 93,5% | 94,9% | 165 | local, unos 4 s por mensaje |
| spaCy `en_core_web_sm` / `md` (por ventana, sin paso de limpieza) | 50% / 61% | 70% / 76% | no disponible | local |
| Claude Haiku | 97,4% | 96,4% | 197 | alojado |
| Claude Opus | 97,8% | 96,8% | 198 | alojado |
| Claude Sonnet | 99,6% | 96,4% | 198 | alojado |

Los modelos alojados representan un techo de comparación, no una alternativa: el propósito del modelo es redactar el correo privado antes de que un modelo alojado lo vea. El conjunto de test es pequeño, por lo que cada cifra puede variar uno o dos puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo pesa 5,5 MB en float32 y se ejecuta en CPU con NumPy.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU. Cualquier GPU (incluidas RTX 4090, A100 o H100) es innecesaria para este modelo.
- Cabe en cualquier equipo de consumo: portátiles, Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: ejecución directa con NumPy y la librería `tokenizers`, o con el tokenizador de biblioteca estándar incluido en `names.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo no generativo de este tamaño).
- Latencia y throughput: milisegundos por mensaje en local según la model card; no se publican cifras exactas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Found / Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-email-name-tagger | 559.683 (núcleo); 1.370.691 con embeddings | 256 tokens (ventanas de ~600 caracteres) | 93,1% / 76,8% (umbral 0,9) | Apache 2.0 | Hugging Face, local |
| spaCy `en_core_web_sm` / `md` | No disponible | No disponible | 50% / 70% (sm); 61% / 76% (md) | No disponible | Local |
| Qwen 3.5 9B (vía Ollama) | 9B (aproximado, según nombre) | No disponible | 93,5% / 94,9% | No disponible | Local, ~4 s por mensaje |
| Claude Haiku / Opus / Sonnet | No disponible | No disponible | 97,4%–99,6% / 96,4%–96,8% | Propietaria | Alojado |

La comparación con spaCy y con los modelos Claude procede de la evaluación del propio autor; las cifras de spaCy se puntuaron por ventana y sin el paso de limpieza, por lo que no son estrictamente equivalentes.

## Limitaciones y advertencias

- Es una ayuda para el recall, no una garantía: aproximadamente 1 de cada 10 mensajes conserva al menos un nombre. Debe usarse junto con la redacción explícita de nombres conocidos, direcciones de correo y otros identificadores.
- Riesgo de falsos positivos: con umbral 0,9 la precisión es del 76,8%, por lo que parte de las cadenas redactadas no son nombres; el paso de limpieza mitiga parcialmente este efecto.
- No genera texto ni razona: solo marca cadenas presentes en la entrada; no detecta PII que no sean nombres (direcciones, teléfonos, etc.).
- Limitación de contexto: ventana de 256 tokens; los textos largos se procesan por ventanas solapadas, lo que puede afectar a la coherencia en los bordes.
- Idioma: orientado a inglés; aunque detecta nombres en escrituras china, japonesa y coreana, no está evaluado en otros idiomas.
- Modelo experimental: el autor lo describe como tal; el conjunto de test es pequeño (200 mensajes, 538 ocurrencias) y las cifras pueden variar uno o dos puntos.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni soporte.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (listas de correo técnicas de Apache, mayoritariamente en inglés).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/tiny-email-name-tagger
- Demo Space: https://huggingface.co/spaces/jmclean/tiny-email-name-tagger
- Código de inferencia (`names.py`) en el Space: https://huggingface.co/spaces/jmclean/tiny-email-name-tagger/tree/main
- Artículo del autor: https://dev.to/justinmclean/a-55-mb-model-that-finds-names-in-email-before-an-llm-sees-them-1c5i
