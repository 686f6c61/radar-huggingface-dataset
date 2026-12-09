# CobuildX-AI/cbx-secrets-detector-17M

## Resumen

cbx-secrets-detector-17M es un modelo de clasificación de tokens (token classification, tipo NER) especializado en detectar secretos y credenciales en texto: contraseñas, claves de API, tokens, claves privadas y credenciales de bases de datos y de nube. Lo desarrolla CobuildX-AI y se presenta como un detector ligero que lee el contexto en lugar de aplicar reglas fijas, de modo que encuentra valores sin prefijo reconocible y descarta marcadores de posición, referencias a variables, hashes y valores de ejemplo documentados.

El modelo parte de jhu-clsp/ettin-encoder-17m, un encoder de la familia ModernBERT, y se afina para devolver la posición exacta de cada secreto con una de 12 etiquetas (PASSWORD, API_KEY, PRIVATE_KEY, JWT_TOKEN, etc.). Con 16.803.865 parámetros y un repositorio de 0,1 GB, está pensado para ejecutarse en CPU con latencia baja, según el autor unos 6 ms por cada 1.000 tokens en GPU y 37 ms en CPU.

Su relevancia práctica está en el escaneo de secretos en código, ficheros de configuración, logs, tickets y chats, donde los escáneres basados en expresiones regulares generan falsos positivos o pasan por alto credenciales sin formato predecible. La versión publicada es la v0.2 y existe una variante mayor de 32M parámetros. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (fine-tune de jhu-clsp/ettin-encoder-17m) |
| Parámetros totales | 16.803.865 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 7.999 tokens, en una sola pasada; los textos más largos se dividen automáticamente en fragmentos con solapamiento |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Token classification (NER de secretos) |
| Etiquetas de salida | 12: PASSWORD, DATABASE_CREDENTIAL, API_KEY, ACCESS_TOKEN, JWT_TOKEN, SESSION_SECRET, WEBHOOK_SECRET, CLOUD_CREDENTIAL, PRIVATE_KEY, CERTIFICATE_SECRET, ENCRYPTION_KEY, GENERIC_SECRET |
| Versión | v0.2 (fijable con `--revision v0.2`) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, obtenido por fine-tuning del checkpoint jhu-clsp/ettin-encoder-17m para una tarea de etiquetado a nivel de token. La salida son spans con etiqueta y posición (inicio y fin), lo que permite extraer el valor exacto del secreto y, opcionalmente, redactarlo sustituyéndolo por su etiqueta. El contexto de 7.999 tokens se procesa en una sola pasada y el propio envoltorio `SecretDetector` trocea textos más largos en fragmentos solapados.

La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset. Sí referencia los trabajos arXiv:2410.23657 y arXiv:2507.11412, e indica que los benchmarks de evaluación incluyen el conjunto de prueba de Samsung CredData (repositorios no usados en entrenamiento ni en la selección del modelo) y el split de test de un dataset de informes de incidencias de Ahmed et al. No se especifica si hubo RLHF, DPO u otra fase de alineación; en un modelo de clasificación de tokens de este tamaño lo habitual es un entrenamiento supervisado directo sobre datos anotados.

La innovación destacable es de enfoque, no de arquitectura: el modelo aprende a distinguir valores reales de marcadores (`<your-api-key>`, `CHANGEME`), referencias (`${API_KEY}`, `os.environ["X"]`), identificadores (UUIDs, `AKIA…` de AWS), hashes, claves públicas y valores de ejemplo documentados, y etiqueta un valor realista aunque su nombre diga "test" o "example".

## Capacidades

- Detección de secretos y credenciales con posición exacta (offset de inicio y fin) y una de 12 etiquetas tipadas.
- Extracción filtrable por etiqueta: `extract(text, labels=["PASSWORD", "PRIVATE_KEY"])` devuelve solo las categorías solicitadas.
- Redacción automática: `redact()` sustituye cada valor por su etiqueta o por una plantilla propia.
- Discriminación contextual de falsos positivos: ignora referencias a variables, marcadores de posición, valores enmascarados, identificadores, hashes, claves públicas y certificados sin clave privada.
- Procesamiento de textos largos mediante troceado con solapamiento por encima de los 7.999 tokens.
- Ejecución en GPU o CPU con el mismo código; el autor reporta unos 6 ms por 1.000 tokens en GPU y 37 ms en CPU.
- No es un modelo generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso, y no tiene modo thinking ni capacidades de visión o audio.

## Casos de uso

- Escaneo de repositorios en CI/CD: integrar `SecretDetector` como paso previo al merge para bloquear commits que introduzcan claves de API o claves privadas, con la ventaja de que el modelo lee el contexto y no depende de prefijos fijos como hacen las reglas de Gitleaks o detect-secrets.
- Prevención de fugas en logs y trazas: pasar los logs por `extract()` antes de enviarlos a un sistema de observabilidad o a un almacén externo, y redactar con `redact()` los tokens de sesión y credenciales de base de datos que aparezcan en líneas de error.
- Saneado de tickets y chats de soporte: detectar contraseñas y tokens que los usuarios pegan en incidencias, con la ventana de 7.999 tokens y el troceado automático para hilos largos.
- Revisión de ficheros de configuración y despliegue: localizar credenciales de nube y secretos de webhook en YAML, `.env`, Terraform o manifiestos de Kubernetes, distinguiendo el valor real del marcador de posición.
- Cumplimiento y auditoría de secretos: inventariar por etiqueta los tipos de credencial presentes en un corpus (por ejemplo, contar PRIVATE_KEY frente a API_KEY) para priorizar la rotación y la migración a un gestor de secretos.
- Filtro previo en pipelines de datos: aplicar el modelo como primera etapa sobre corpus que se van a usar para entrenar otros modelos, para eliminar credenciales reales antes del preprocesado.
- Despliegue en entornos sin GPU: al ser un modelo de 17M con inferencia en CPU de unos 37 ms por 1.000 tokens, encaja en hooks de pre-commit, contenedores ligeros o funciones serverless donde un modelo mayor no sería viable.

## Benchmarks y rendimiento

Resultados reportados por el autor. La métrica es span F1 sin exigir coincidencia de etiqueta (un valor encontrado cuenta si solapa con un secreto real); entre paréntesis, precisión y recall. "Falsas alarmas" es la proporción de líneas o candidatos no secretos sobre los que se marca algo.

| Modelo | CredData test | Falsas alarmas | Issue reports test | Falsas alarmas | CBX secrets test |
|---|---|---:|---|---:|---|
| cbx-secrets-detector-17M | 0,805 (0,80 / 0,81) | 0,9 % | 0,836 (0,90 / 0,78) | 0,9 % | 0,983 (0,99 / 0,98) |
| cbx-secrets-detector-32M | 0,820 (0,77 / 0,87) | 1,3 % | 0,861 (0,86 / 0,86) | 1,4 % | 0,998 (1,00 / 1,00) |
| Gitleaks 8.30.1 | 0,442 (0,90 / 0,29) | 0,6 % | 0,678 (0,93 / 0,54) | 0,5 % | 0,757 (0,99 / 0,61) |
| detect-secrets 1.5.0 | 0,460 (0,47 / 0,45) | 9,8 % | 0,290 (0,40 / 0,23) | 4,0 % | 0,626 (0,90 / 0,48) |
| TruffleHog 3.99.2 | 0,042 (0,38 / 0,02) | 0,8 % | 0,228 (0,66 / 0,14) | 0,9 % | 0,215 (1,00 / 0,12) |

En el conjunto propio CBX secrets test, exigiendo además coincidencia exacta de etiqueta, el modelo obtiene 0,961. Por etiqueta: CERTIFICATE_SECRET 1,00, ENCRYPTION_KEY 1,00, JWT_TOKEN 1,00, PRIVATE_KEY 1,00, API_KEY 1,00, WEBHOOK_SECRET 0,99, CLOUD_CREDENTIAL 0,99, ACCESS_TOKEN 0,99, SESSION_SECRET 0,97 y GENERIC_SECRET 0,94. El desglose de DATABASE_CREDENTIAL queda truncado en la información disponible.

Composición de los conjuntos: CredData test son 168 repositorios con 3.493 secretos y 17.961 líneas no secretas etiquetadas; Issue reports test son 949 secretos y 8.132 candidatos no secretos, puntuados por candidato y con eliminación de textos presentes en su split de entrenamiento; CBX secrets test son 3.000 textos con 3.136 secretos repartidos entre las 12 etiquetas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 16,8M parámetros en safetensors el peso en fp32 ronda los 67 MB, por lo que la huella es mínima y dominada por el tamaño de lote y la longitud de secuencia.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para el lote elegido sirve, incluidas tarjetas de gama baja. El modelo usa GPU si está disponible.
- CPU: es el escenario recomendado por el autor para esta variante; reporta unos 37 ms por 1.000 tokens.
- GPU de consumo: sí cabe con holgura en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), dado el tamaño del checkpoint.
- Opciones de despliegue: el repositorio incluye `cbx_secrets.py` con la clase `SecretDetector` y un `requirements.txt`; la carga se hace con `hf download` sobre la revisión v0.2. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un encoder de clasificación de este tipo.
- Latencia y throughput: 6 ms por 1.000 tokens en GPU y 37 ms por 1.000 tokens en CPU, según el autor.
- Detalle de implementación: en v0.2 el modelo se inicializa en `meta` y asigna los pesos del checkpoint en CPU antes de moverlo al dispositivo elegido.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | CredData test (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cbx-secrets-detector-17M | Encoder NER | 16,8M | 7.999 tokens | 0,805 | Apache 2.0 | Hugging Face |
| cbx-secrets-detector-32M | Encoder NER | No disponible | No disponible | 0,820 | No disponible en la información | Hugging Face |
| Gitleaks 8.30.1 | Escáner por reglas | No aplica | No aplica | 0,442 | No disponible en la información | Herramienta open source |
| detect-secrets 1.5.0 | Escáner por reglas y entropía | No aplica | No aplica | 0,460 | No disponible en la información | Herramienta open source |
| TruffleHog 3.99.2 | Escáner con verificación | No aplica | No aplica | 0,042 | No disponible en la información | Herramienta open source |

La comparación es directa solo contra los escáneres incluidos por el autor en su evaluación; no se dispone de datos de otros modelos neuronales de detección de secretos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma `en`, por lo que su rendimiento en textos en castellano u otros idiomas no está caracterizado.
- Ventana de 7.999 tokens: los textos más largos dependen del troceado con solapamiento del envoltorio, lo que puede partir un secreto en la frontera entre fragmentos.
- Etiquetado de valores realistas con nombres engañosos: un valor con pinta de real se marca aunque su nombre diga "test" o "example", porque el modelo no puede saber si está activo; esto puede generar ruido en repositorios con datos de prueba plausibles.
- Riesgo de falsos negativos en formatos poco representados: el rendimiento cae en CredData (F1 0,805) frente al conjunto propio (0,983), lo que sugiere menor robustez ante dominios y ofuscaciones distintas de las de entrenamiento.
- Riesgo de falsos positivos: el autor reporta un 0,9 % de falsas alarmas en CredData e Issue reports; en producción conviene combinarlo con verificación o revisión humana antes de acciones destructivas.
- El desglose de resultados por etiqueta está truncado en la información disponible (falta DATABASE_CREDENTIAL y el cierre de la tabla), por lo que no se puede evaluar el rendimiento de todas las categorías.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- No es un modelo generativo: no sirve para tareas de razonamiento, generación de código ni agentes; su uso está acotado a extracción y redacción de spans.
- Sin datos publicados sobre cuantizaciones, sesgos específicos ni evaluación de robustez frente a adversarios que ofusquen secretos deliberadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-secrets-detector-17M
- Variante de 32M: https://huggingface.co/CobuildX-AI/cbx-secrets-detector-32M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Samsung CredData: https://github.com/Samsung/CredData
- Paper arXiv:2410.23657: https://arxiv.org/abs/2410.23657
- Paper arXiv:2507.11412: https://arxiv.org/abs/2507.11412
