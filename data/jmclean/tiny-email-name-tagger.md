# jmclean/tiny-email-name-tagger

## Resumen

tiny-email-name-tagger es un modelo experimental de reconocimiento de entidades nombradas (NER) especializado en detectar nombres de personas en texto de correo electrónico, con el objetivo de permitir su redacción local antes de que un modelo de lenguaje alojado (hosted) procese el mensaje. Lo desarrolla jmclean y se publica bajo licencia Apache 2.0 en Hugging Face. Resuelve un problema concreto de privacidad: enviar correos con datos personales a APIs de terceros expone información sensible, y este modelo permite filtrar nombres en local en milisegundos.

Técnicamente es un encoder transformer bidireccional muy pequeño (5 capas, anchura 96, 4 cabezas de atención) con una cabeza de clasificación de tokens en formato O/B/I. Tiene 559.683 parámetros en el núcleo y 1.370.691 incluyendo embeddings, con un tokenizador BPE a nivel de byte de 8.000 tokens. Su ventana de contexto es de 256 tokens y procesa textos más largos en ventanas solapadas de unos 600 caracteres.

Es relevante por su planteamiento de eficiencia extrema: los pesos ocupan 5,5 MB y la inferencia se ejecuta solo con NumPy, sin necesidad de GPU ni de frameworks de deep learning. No genera texto; únicamente etiqueta cadenas presentes en la entrada, lo que lo convierte en una herramienta de redacción, no en un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con cabeza de clasificación de tokens (O/B/I) |
| Parametros totales | 1.370.691 (incluyendo embeddings); 559.683 en el núcleo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens; textos largos en ventanas solapadas de ~600 caracteres |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (entrenado en correo de listas Apache); detección parcial de nombres en escrituras china, japonesa y coreana |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.npz` (NumPy, float32, nombres de tensor estilo PyTorch); tokenizador en `tokenizer.json` (formato Hugging Face `tokenizers`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de 5 capas, anchura 96 y 4 cabezas de atención, con una cabeza de token classification que produce tres etiquetas (O, B, I) para cada token. La decodificación es a nivel de palabra: se promedia la probabilidad de nombre de los tokens de cada palabra, de modo que se devuelven palabras completas, nombres compuestos y nombres con guion. El tokenizador es un BPE a nivel de byte con vocabulario de 8.000 tokens.

El entrenamiento usó 13.639 mensajes reales de 22 listas de correo públicas de Apache (mayoritariamente de 2026), con etiquetas generadas por reglas a partir de nombres de remitente, cabeceras de respuesta, saludos, despedidas, recuentos de votos, menciones `@` e identificadores de apache.org. Se filtraron anotaciones de código, identificadores CamelCase, palabras de diccionario y nombres de proyectos. Se añadieron 7.250 ventanas sintéticas de correos de informes de seguridad con nombres conocidos y se aplicó sustitución de nombres en el 85% de las ventanas de cada época (incluyendo nombres en escritura china y handles inventados) para forzar el aprendizaje por contexto en lugar de memorización. En total: 23.318 ventanas de entrenamiento y 1.227 de validación, 12 épocas y peso 3x para los tokens de nombre en la pérdida. Las listas usadas en test se excluyeron por completo del entrenamiento.

## Capacidades

- Detección de nombres de personas en texto de correo: nombres completos, nombres de pila sueltos, nombres en saludos, despedidas y cabeceras de respuesta.
- Reconocimiento de `@handles` y del patrón "Nombre (handle)".
- Detección parcial de nombres en escrituras china, japonesa y coreana.
- Decodificación a nivel de palabra que devuelve palabras completas y nombres con guion.
- Umbral de decisión ajustable: 0,9 por defecto, 0,8 más preciso, 0,97 encuentra más nombres.
- Inferencia solo con NumPy, sin GPU ni frameworks de deep learning.
- No genera texto: solo etiqueta cadenas presentes en la entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Redacción local previa a APIs externas: el modelo marca nombres en el correo antes de enviarlo a un LLM alojado, de modo que los datos personales no salgan de la infraestructura propia. Su naturaleza de solo etiquetado y su ejecución en milisegundos lo hacen adecuado para este filtro previo.
- Cumplimiento de privacidad en pipelines de correo: integrado como paso de preprocesado en un servidor de correo o en un ETL, permite anonimizar nombres antes de almacenar o analizar mensajes, apoyándose en su licencia Apache 2.0 para uso comercial.
- Procesamiento de archivos de listas de correo: con ventanas de ~600 caracteres y contexto de 256 tokens, puede recorrer hilos completos de listas públicas y señalar nombres de remitentes y participantes para su seudonimización.
- Filtro de bajo coste en entornos sin GPU: al ejecutarse solo con NumPy y ocupar 5,5 MB de pesos, puede desplegarse en contenedores ligeros, funciones serverless o dispositivos con recursos mínimos.
- Preanotación para revisión humana: en flujos de anonimización supervisada, el modelo propone candidatos a nombre con umbral ajustable (0,8 para mayor precisión, 0,97 para mayor exhaustividad) que un revisor confirma o descarta.
- Detección de handles y menciones en texto técnico: útil para localizar `@handles` y nombres en cabeceras de respuesta y recuentos de votos en correos de proyectos open source.

## Benchmarks y rendimiento

Evaluación sobre 200 mensajes reservados de cuatro listas Apache adicionales, con 538 ocurrencias de nombre etiquetadas a mano. "Found" es la proporción de ocurrencias de nombre totalmente redactadas; "Precision" es la proporción de cadenas redactadas que son nombres; "Clean" es el número de mensajes sin ningún nombre residual.

| Modelo | Found | Precision | Clean (de 200) | Ejecución |
|---|---|---|---|---|
| Este modelo, umbral 0,9 | 93,1% | 76,8% | 180 | local, ms por mensaje |
| Este modelo, umbral 0,8 | 91,4% | 82,3% | 175 | local |
| Este modelo, umbral 0,97 | 95,5% | 65,2% | no disponible | local |
| Qwen 3.5 9B vía Ollama | 93,5% | 94,9% | 165 | local, ~4 s por mensaje |
| spaCy `en_core_web_sm` / `md` | 50% / 61% | 70% / 76% | no disponible | local |
| Claude Haiku | 97,4% | 96,4% | 197 | alojado |
| Claude Opus | 97,8% | 96,8% | 198 | alojado |
| Claude Sonnet | 99,6% | 96,4% | 198 | alojado |

Los modelos alojados representan un techo de calidad, no una alternativa: el propósito del modelo es redactar el correo privado antes de que un modelo alojado lo vea. El conjunto de test es pequeño, por lo que cada cifra puede variar uno o dos puntos.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU solo con NumPy.
- Pesos: 5,5 MB (`weights.npz`, float32) más 0,5 MB de tokenizador.
- GPU recomendadas: ninguna necesaria; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, aunque no la aprovecha.
- Despliegue: script propio con NumPy y la librería `tokenizers`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia: milisegundos por mensaje en local (frente a ~4 s por mensaje de un modelo de 9B vía Ollama).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Found / Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-email-name-tagger | Encoder NER, NumPy | 1,37 M | 256 tokens | 93,1% / 76,8% (umbral 0,9) | Apache 2.0 | Hugging Face |
| spaCy `en_core_web_sm` | Pipeline NER | no disponible | no disponible | 50% / 70% | MIT | pip |
| spaCy `en_core_web_md` | Pipeline NER | no disponible | no disponible | 61% / 76% | MIT | pip |
| Qwen 3.5 9B (vía Ollama) | LLM generativo | 9B | no disponible | 93,5% / 94,9% | según modelo | local |

El modelo se distingue por su tamaño mínimo (1,37 M de parámetros frente a 9B del LLM) y por ejecutarse sin framework de deep learning, a costa de menor precisión que los modelos generativos y de un ámbito de aplicación restringido al correo en inglés.

## Limitaciones y advertencias

- Es una ayuda a la cobertura (recall), no una garantía: aproximadamente 1 de cada 10 mensajes conserva al menos un nombre. Debe combinarse con redacción explícita de nombres conocidos, direcciones de correo y otros identificadores.
- Los handles son el principal fallo: handles en minúscula en texto libre, listas de `@handle` en changelogs y nombres que también son palabras inglesas.
- Los nombres en escrituras china, japonesa o coreana se detectan con menos fiabilidad y el conjunto de test contiene pocos casos.
- Sobremarcado: nombres de productos, topónimos y palabras mayúsculas en otros idiomas se marcan a veces como nombres; afecta a la legibilidad, no a la privacidad.
- Entrenamiento estrecho: solo correo en inglés de listas open source de Apache; no se ha probado con otros tipos de texto.
- El vocabulario del tokenizador se aprendió de correo de listas públicas y contiene fragmentos de nombres presentes en esos archivos.
- El código de inferencia no está publicado, lo que dificulta la reproducibilidad y la integración directa.
- Modelo experimental: no hay garantías de calidad para producción sin validación propia.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmclean/tiny-email-name-tagger
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web disponible.
