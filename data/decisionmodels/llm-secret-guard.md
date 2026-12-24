# decisionmodels/llm-secret-guard

## Resumen

`llm-secret-guard` es el clasificador de decision del proxy local Secret Guard, desarrollado por Decision Models. Su funcion es determinar si una cadena candidata detectada por la capa de patrones del proxy es un secreto real (claves de API, contrasenas, tokens) o simplemente algo que lo parece. De este modo evita que dichos secretos salgan de la maquina dentro de las peticiones que un agente de codigo envia a una API de LLM.

El modelo deriva de `jhu-clsp/mmBERT-small`, un transformer con 140 millones de parametros, y se distribuye en formato ONNX con la tabla de embeddings cuantizada a int8 (268 MB, alrededor de 300 MB con tokenizador y pre-filtro). Trabaja en CPU, sobre ventanas de maximo 128 tokens, y devuelve dos logits cuya clase 1 indica que el candidato es un secreto.

Su relevancia actual radica en que se integra como capa de scoring dentro de un proxy local para agentes de programacion, un escenario donde filtración accidental de credenciales en prompts es un riesgo creciente. La version publicada es la v0.2, entrenada exclusivamente con datos sinteticos y licenciada bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tune de jhu-clsp/mmBERT-small) |
| Parametros totales | 140 millones (modelo base) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 128 tokens (ventana de entrada: 160 caracteres de contexto izquierdo, candidato entre `[[ ]]`, 80 caracteres de contexto derecho) |
| Tipos de cuantizacion | Tabla de embeddings en int8; multiplicaciones de matrices en fp32 (cuantizacion int8 completa degradaba el modelo) |
| Idiomas soportados | Contextos de entrenamiento en ingles, aleman, espanol, frances, polaco y japones; idiomas oficialmente declarados no disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 268 MB; SHA-256 `261b43c7b2c32095f96e36721f1c4c952d60c69c112fb4210421a1b47f13faa2`) |

## Arquitectura y entrenamiento

El clasificador parte de `jhu-clsp/mmBERT-small` (140 M parametros, tokenizador sin cambios) y fue refinado en tres iteraciones. La m2 se entreno 3 epocas con batch 64, learning rate 5e-5 y longitud maxima 128 tokens sobre 37.072 ventanas candidatas (10.809 positivas), en una sola GPU. La v0.1 (m2b) anadio 1 epoca sobre 46.104 ventanas, incluidas 3.000 documentos de identificadores generados, con distilacion propia desde m2 (alfa 0,5), batch 32 y learning rate 2e-5. La v0.2 (m2d, version publicada) anadio 1 epoca sobre 76.439 ventanas: las 46.104 originales con objetivos suaves de v0.1 (alfa 0,5) mas 30.335 ventanas sinteticas de trafico de agente con etiquetas duras (rutas de archivo, URL, ids de modelo, hashes y pins, firmas, direcciones publicas, ids, flotantes de CSV, logs de test, prosa), con lr 2e-5 y batch 32, entrenada en CPU.

Los datos son exclusivamente sinteticos, sin secretos reales ni datos de clientes. Se cubren 38 clases de secretos generadas con un generador aleatorio con semilla en el formato publico de cada proveedor, y el 30 % de las ranuras positivas se sustituye por "look-alikes" de la misma clase (placeholders, valores enmascarados, hashes, UUIDs, claves publicas, contrasenas de prueba, etc.) para que un mismo contexto aparezca con y sin secreto real. El texto de contexto proviene de 500 plantillas escritas por un LLM (archivos, terminal, diffs, logs, chat) mas unos 3 MB de codigo y documentacion publicos sin secretos. El test retenido usa 220 plantillas de otro autor con tipos de archivo distintos (Helm, Nix, systemd, .npmrc, .netrc, Postman, HAR, Jupyter, Arduino y otros): 1.760 documentos, 1.269 secretos, 2.477 look-alikes y 778 documentos sin secretos.

## Capacidades

- Clasificacion binaria de cadenas candidatas: devuelve dos logits (clase 1 = secreto) y el proxy compara la probabilidad con un umbral configurable (por defecto 0,5) para registrar, bloquear, redactar o preguntar.
- Evalua el candidato junto con su contexto inmediato: 160 caracteres a la izquierda y 80 a la derecha, con candidatos largos recortados a 96 caracteres (dos tercios iniciales, ` ... `, un tercio final).
- Deteccion de secretos en 38 clases: claves de proveedores de nube y LLM, tokens de VCS, paquetes y SaaS, JWT, claves privadas, cadenas de conexion, contrasenas en configuracion, codigo y prosa, claves genericas, autenticacion bearer/basic, secretos base64 de Kubernetes, frases semilla BIP39 y cookies.
- Discriminacion frente a falsos positivos frecuentes: placeholders, valores enmascarados, claves de ejemplo documentadas, hashes git/sha256/md5, UUIDs, ids de peticion, claves publicas, base64 de imagenes, hashes de contrasenas, claves publicables de Stripe, digests de Docker, cadenas de version y referencias a variables de entorno.
- Manejo de ventanas de trafico sintetico de agente: rutas de archivo, URL, ids de modelo, pins, firmas, direcciones publicas, ids, flotantes de CSV, logs de test y prosa.
- Soporte multilingue a nivel de contexto: plantillas en ingles, aleman, espanol, frances, polaco y japones.
- No realiza tool calling, razonamiento multi-paso ni generacion de texto: es un clasificador de un solo paso.

## Casos de uso

- Proxy local para agentes de programacion: el modelo puntua cada candidato que la capa de patrones detecta en las peticiones del agente a la API del LLM y el proxy bloquea, redacta o pregunta segun el umbral, evitando que claves de API y contrasenas abandonen la maquina.
- Modo observacion inicial en equipos de desarrollo: el proxy registra los resultados del modelo sin bloquear, lo que permite revisar los hallazgos y calibrar el umbral antes de activar el bloqueo en produccion.
- Integracion en pipelines de CI/CD internos: usar el proxy delante de las llamadas del agente al modelo de codigo para impedir que credenciales presentes en el entorno o en logs se incluyan en prompts.
- Redaccion selectiva en asistentes de codigo propios: dado que el modelo devuelve una probabilidad, un cliente puede decidir el tratamiento (log, bloqueo, redaccion, confirmacion al usuario) sin generar falsos positivos masivos sobre trafico normal de agente.
- Auditoria de trafico de herramientas de terminal: los contextos de entrenamiento incluyen salida de terminal, diffs y logs, por lo que el modelo se aplica a peticiones originadas por herramientas de ejecucion de comandos que vuelcan salida al agente.
- Anonimizado de contextos con multiples formatos de archivo: el conjunto de test cubre Helm, Nix, systemd, .npmrc, .netrc, Postman, HAR, Jupyter y Arduino, lo que hace adecuado el modelo para entornos de desarrollo heterogeneos.
- Filtro previo en despliegues multilingues: al haberse entrenado con plantillas en seis idiomas, puede puntuar conversaciones y logs en espanol, ingles, aleman, frances, polaco y japones dentro del proxy.

## Benchmarks y rendimiento

Evaluacion sobre el test sintetico retenido, con scoring a nivel de linea. "Doc FPR" es la proporcion de los 778 documentos sin secretos que quedarian bloqueados; los falsos positivos en codigo limpio se miden sobre 4 MB de codigo publico (por MB).

| Sistema | Recall | Look-alikes marcados | Doc FPR | Codigo limpio: falsos positivos / MB |
|---|---|---|---|---|
| gitleaks 8.30 (reglas por defecto) | 0,581 | 0,022 | 0,050 | 0,0 |
| detect-secrets 1.5 (plugin por defecto...) | no disponible (tabla truncada en la informacion) | no disponible | no disponible | no disponible |
| llm-secret-guard v0.2 | no disponible en el fragmento proporcionado | no disponible | no disponible | no disponible |

Datos adicionales de calidad: acuerdo entre el modelo ONNX cuantizado y el fp32 al umbral 0,5 es del 100 % sobre 256 candidatos de test (diferencia maxima de probabilidad 0,002); para v0.1 fue del 99,6 %. El recall del sistema completo esta acotado por las reglas de la capa de patrones (0,996 en el test del autor, afinado una vez sobre fallos del test, por lo que es ligeramente optimista).

## Requisitos de hardware

- Inferencia en CPU: disenado explicitamente para ejecutarse en CPU en la maquina del desarrollador.
- VRAM: no aplica; modelo ONNX de 268 MB (unos 300 MB con tokenizador y pre-filtro), sin requisito de GPU.
- GPU recomendadas: no requerida; cualquier GPU sera innecesaria para un encoder de 140 M parametros con ventanas de 128 tokens.
- Cabe sobradamente en cualquier equipo consumer; no hay restriccion de memoria grafica.
- Opciones de despliegue: runtime ONNX (libreria `onnx` de Hugging Face) dentro del proxy `llm-secret-guard`, que descarga los ficheros con `llm-secret-guard fetch-model` y los verifica contra el manifiesto SHA-256 incluido en el paquete. No hay informacion de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| llm-secret-guard v0.2 | Clasificador ONNX | 140 M | 128 tokens | Deteccion de secretos en contexto de agente | MIT | Hugging Face + GitHub |
| gitleaks 8.30 | Escaner por reglas | No aplica | No aplica | Deteccion de secretos por patrones | no disponible en la informacion | Herramienta CLI |
| detect-secrets 1.5 | Escaner por plugins | No aplica | No aplica | Deteccion de secretos por patrones | no disponible en la informacion | Herramienta CLI |
| jhu-clsp/mmBERT-small | Encoder base | 140 M | no disponible en la informacion | Modelo de lenguaje base | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un escaner autonomo: solo puntua candidatos que le entrega la capa de patrones, por lo que el recall queda limitado por las reglas de candidatos (0,996 en el test del autor, afinado sobre fallos del test y ligeramente optimista).
- No escanea repositorios ni historial de git, y no es un sistema de prevencion de fuga de datos: no detecta datos personales, codigo fuente ni documentos de negocio.
- No protege frente a un atacante adaptativo: el autor no realizo ataques al modelo; un agente manipulado por prompt injection puede codificar un secreto para evitar la deteccion. Debe tratarse como proteccion contra accidentes.
- No decide si un secreto sigue siendo valido: nunca contacta con el proveedor.
- Sin el modelo, el proxy funciona solo con patrones, lo que sobrebloquea trafico normal de agente y no es adecuado para modo bloqueo.
- Entrenado solo con datos sinteticos: la distribucion real de secretos y formatos puede diferir de la sintetica.
- Riesgo de falsos positivos y negativos en contextos no vistos; el autor recomienda arrancar en modo observacion (solo registro) y revisar los hallazgos antes de bloquear.
- Cuantizacion int8 limitada a la tabla de embeddings: la cuantizacion int8 completa degradaba el modelo, por lo que no debe convertirse sin validacion.
- El umbral por defecto (0,5) es configurable; un umbral distinto cambia el equilibrio entre recall y FPR sin datos publicados para otros valores.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion segun los terminos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/llm-secret-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del proxy Secret Guard: https://github.com/decisionmodels/llm-secret-guard
- Sitio del producto: https://decisionmodels.io/secret-guard
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
