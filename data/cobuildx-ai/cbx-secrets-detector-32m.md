# CobuildX-AI/cbx-secrets-detector-32M

## Resumen

cbx-secrets-detector-32M es un modelo de clasificación de tokens (token-classification) especializado en la detección de secretos y credenciales en texto: contraseñas, claves de API, tokens de acceso, claves privadas, credenciales de bases de datos y de proveedores cloud, entre otros. Lo desarrolla CobuildX-AI y se presenta como el modelo por defecto recomendado de su familia, por delante de la variante de 17M, con una precisión superior a costa de un coste de inferencia ligeramente mayor.

El modelo parte de jhu-clsp/ettin-encoder-32m, un encoder de la familia ModernBERT, y se afina para una tarea de etiquetado de spans con 12 categorías. Cuenta con 31.892.761 parámetros y una ventana de contexto de 7.999 tokens leída en una sola pasada. Su propuesta diferencial frente a escáneres basados en reglas como Gitleaks, detect-secrets o TruffleHog es que interpreta el contexto: detecta secretos sin prefijo fijo y descarta marcadores de posición, referencias a variables, hashes y valores de ejemplo documentados.

Es relevante ahora porque el coste de una fuga de credenciales en repositorios, logs y tickets es alto, y los escáneres por expresiones regulares generan falsos positivos que erosionan la confianza del equipo. Un modelo de 32M que cabe en CPU y GPU de consumo, con licencia Apache 2.0 y latencia de milisegundos, permite integrar el filtrado en pipelines de CI/CD y en herramientas de desarrollo sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 31.892.761 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens en una sola pasada; textos mas largos se dividen en fragmentos solapados |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Token-classification (NER de secretos, 12 etiquetas) |
| Version | v0.2 (fijable con `--revision v0.2`) |
| Tamano del repositorio | 0,1 GB |
| Latencia declarada | ~8 ms por 1.000 tokens en GPU; ~81 ms por 1.000 tokens en CPU |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, derivado del checkpoint jhu-clsp/ettin-encoder-32m, con 31,9M de parámetros. Se presenta como un modelo de etiquetado de spans: para cada token predice una de 12 etiquetas (PASSWORD, DATABASE_CREDENTIAL, API_KEY, ACCESS_TOKEN, JWT_TOKEN, SESSION_SECRET, WEBHOOK_SECRET, CLOUD_CREDENTIAL, PRIVATE_KEY, CERTIFICATE_SECRET, ENCRYPTION_KEY y GENERIC_SECRET) y devuelve la posición exacta del valor detectado. La ventana de contexto es de 7.999 tokens en una sola pasada, con división automática en fragmentos solapados para textos más largos.

La model card no detalla el número de tokens de entrenamiento ni la composición completa del dataset. Sí indica que se evaluó sobre el conjunto de test de Samsung CredData, sobre el split de test del dataset de informes de incidencias de Ahmed et al. y sobre un conjunto de test propio de CobuildX, y que ningún repositorio de test de CredData se usó para entrenamiento ni para selección del modelo. No se documenta el uso de RLHF ni DPO, algo coherente con una tarea de etiquetado supervisado. La innovación principal no es arquitectónica sino de enfoque: el modelo aprende a distinguir secretos reales de marcadores, referencias, hashes e identificadores, algo que los escáneres por reglas no pueden hacer sin heurísticas frágiles.

## Capacidades

- Detección de secretos y credenciales con 12 etiquetas tipadas y devolución de posiciones exactas (start/end) en el texto.
- Reconocimiento de secretos sin prefijo fijo, como contraseñas y claves arbitrarias, apoyándose en el contexto.
- Clasificación de credenciales de bases de datos (URI completas con contraseña), claves de API, tokens OAuth y de acceso personal, JWT, secretos de sesión y de webhook, credenciales cloud, claves privadas PEM/OpenSSH, bundles PKCS#12/PFX y claves simétricas.
- Descarte explícito de no secretos: referencias a variables (`${API_KEY}`, `os.environ["X"]`), marcadores (`<your-api-key>`, `CHANGEME`), valores enmascarados, identificadores (AWS `AKIA…`, UUIDs, IDs de cuenta y petición, nombres de usuario), claves públicas, certificados, hashes y valores de ejemplo documentados.
- Redacción automática: el método `redact()` sustituye cada valor por su etiqueta o por una plantilla propia.
- Filtrado por etiquetas: `extract(text, labels=[...])` permite limitar la salida a un subconjunto de categorías.
- Procesamiento de textos largos mediante fragmentación con solapamiento.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo, no generativo.

## Casos de uso

- Escaneo de secretos en CI/CD: integrado como paso previo al merge o al despliegue, analiza diffs y ficheros de configuración con latencia de milisegundos y descarta marcadores y referencias, reduciendo los falsos positivos que bloquean pipelines.
- Pre-commit hooks en el entorno local: el modelo corre en CPU en torno a 81 ms por 1.000 tokens, lo que permite validar los cambios antes de que salgan del portátil del desarrollador.
- Auditoría de logs y trazas: detecta credenciales filtradas accidentalmente en logs de aplicación, ficheros de sistema o volcados de errores, donde los patrones de prefijo fijo no aparecen.
- Revisión de tickets y chats de soporte: identifica contraseñas y tokens que los usuarios pegan en incidencias o conversaciones, un escenario donde el contexto es la única señal fiable.
- Análisis de repositorios históricos: procesa grandes volúmenes de código y configuración con fragmentación automática para localizar secretos heredados en ramas antiguas.
- Redacción antes de compartir: `redact()` permite anonimizar logs, capturas de configuración o extractos de código antes de enviarlos a terceros o adjuntarlos a un informe.
- Filtrado en pipelines de datos: como paso previo al entrenamiento de modelos o a la indexación de documentos, elimina credenciales del corpus para cumplir políticas de privacidad.

## Benchmarks y rendimiento

Métrica principal: Span F1 agnóstico de etiqueta (un valor detectado cuenta si solapa con un secreto real). Entre paréntesis, precisión y recall.

| Modelo | CredData test | Falsos positivos | Issue reports test | Falsos positivos | CBX secrets test |
|---|---|---:|---|---:|---|
| cbx-secrets-detector-17M | 0,805 (0,80 / 0,81) | 0,9% | 0,836 (0,90 / 0,78) | 0,9% | 0,983 (0,99 / 0,98) |
| **cbx-secrets-detector-32M** | 0,820 (0,77 / 0,87) | 1,3% | 0,861 (0,86 / 0,86) | 1,4% | 0,998 (1,00 / 1,00) |
| Gitleaks 8.30.1 | 0,442 (0,90 / 0,29) | 0,6% | 0,678 (0,93 / 0,54) | 0,5% | 0,757 (0,99 / 0,61) |
| detect-secrets 1.5.0 | 0,460 (0,47 / 0,45) | 9,8% | 0,290 (0,40 / 0,23) | 4,0% | 0,626 (0,90 / 0,48) |
| TruffleHog 3.99.2 | 0,042 (0,38 / 0,02) | 0,8% | 0,228 (0,66 / 0,14) | 0,9% | 0,215 (1,00 / 0,12) |

Con coincidencia exacta de etiqueta, el modelo alcanza 0,991 en el conjunto CBX secrets test. Desglose por etiqueta: CERTIFICATE_SECRET 1,00, DATABASE_CREDENTIAL 1,00, JWT_TOKEN 1,00, PRIVATE_KEY 1,00, WEBHOOK_SECRET 1,00, ENCRYPTION_KEY 0,99, GENERIC_SECRET 0,99 y ACCESS_TOKEN (el resto del desglose no está disponible en la información proporcionada).

## Requisitos de hardware

- VRAM estimada: el modelo tiene 31,9M de parámetros y el repositorio ocupa 0,1 GB; en fp32 son aproximadamente 128 MB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo y en memoria unificada.
- GPU recomendadas: cualquier GPU moderna sirve; la model card reporta ~8 ms por 1.000 tokens en GPU sin especificar el modelo empleado. Para lotes grandes, A100 o H100 aportan margen, pero no son necesarias.
- CPU: funciona sin GPU a ~81 ms por 1.000 tokens, lo que lo hace apto para portátiles y runners de CI.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, con uso de memoria insignificante.
- Despliegue: el repositorio incluye `cbx_secrets.py` con la clase `SecretDetector` y un `requirements.txt`; la carga se hace vía `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder de clasificación de este tamaño.
- Latencia: ~8 ms/1.000 tokens en GPU y ~81 ms/1.000 tokens en CPU según la model card. No se publica throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CredData F1 | Issue reports F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cbx-secrets-detector-32M | 31,9M | 7.999 | 0,820 | 0,861 | Apache 2.0 | Hugging Face |
| cbx-secrets-detector-17M | No disponible | No disponible | 0,805 | 0,836 | Apache 2.0 (según repositorio) | Hugging Face |
| Gitleaks 8.30.1 | Basado en reglas | No aplica | 0,442 | 0,678 | No disponible en la información | Open source |
| detect-secrets 1.5.0 | Basado en reglas | No aplica | 0,460 | 0,290 | No disponible en la información | Open source |
| TruffleHog 3.99.2 | Basado en reglas | No aplica | 0,042 | 0,228 | No disponible en la información | Open source |

Frente a los escáneres por reglas, la ventaja es clara en recall y F1, con una tasa de falsos positivos comparable o inferior a Gitleaks y muy inferior a detect-secrets. Frente a la variante de 17M, el 32M mejora el F1 a costa de aproximadamente 1,25× el tiempo en GPU y 2,2× en CPU.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en textos en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Etiqueta valores realistas aunque su nombre diga "test" o "example": el modelo no puede saber si un secreto está activo, por lo que la decisión de rotación corresponde al operador.
- Tasa de falsos positivos del 1,3-1,4% en los conjuntos CredData e Issue reports; en volúmenes grandes implica revisión manual de una parte de las alertas.
- El contexto se limita a 7.999 tokens por pasada; los textos más largos se fragmentan con solapamiento, lo que puede duplicar detecciones en los bordes si no se deduplican.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos de código y configuración en inglés puede tener cobertura desigual entre ecosistemas y formatos menos representados.
- Riesgo de alucinación bajo en sentido generativo (es un modelo discriminativo), pero puede producir falsos positivos o negativos en formatos de secreto poco frecuentes.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las condiciones de los datasets de evaluación citados si se redistribuyen.
- La model card no detalla el dataset de entrenamiento ni el proceso de anotación más allá del conjunto de test propio, lo que limita la reproducibilidad.
- Para producción, conviene fijar la revisión `v0.2` y validar el umbral de decisión sobre datos propios antes de automatizar bloqueos en CI/CD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-secrets-detector-32M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-secrets-detector-17M
- Modelo base Ettin encoder 32M: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Samsung CredData: https://github.com/Samsung/CredData
- Paper de ModernBERT (arxiv:2410.23657): https://arxiv.org/abs/2410.23657
- Paper referenciado arxiv:2507.11412: https://arxiv.org/abs/2507.11412
