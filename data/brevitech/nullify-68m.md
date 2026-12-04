# brevitech/nullify-68m

## Resumen

Nullify 68M es un modelo de clasificación de tokens (token classification) especializado en la detección y el enmascaramiento de información personal y sensible (PII/PHI) en texto en inglés. Lo desarrolla Null Velocity y se distribuye como espejo sin modificaciones por Brevitech bajo licencia Apache 2.0. Su propósito es identificar entidades como nombres, correos electrónicos, teléfonos, direcciones, credenciales o números de identificación, y devolver la posición exacta de cada fragmento para poder redactarlo.

El modelo se construye sobre `jhu-clsp/ettin-encoder-68m`, un encoder de la familia ModernBERT de 68,4 millones de parámetros, y se ajusta para reconocimiento de entidades nombradas orientado a privacidad. Su principal atractivo es la eficiencia: procesa un mensaje en aproximadamente 8,5 ms en la CPU de un portátil, sin necesidad de GPU, y ofrece backend ONNX además de PyTorch.

Es relevante ahora porque la redacción de datos personales en pipelines de registro, atención al cliente y cumplimiento normativo exige soluciones locales, rápidas y con offsets exactos. Nullify compite con modelos mucho mayores (de 0,3B a 1,5B parámetros) y, según sus resultados publicados, mantiene un F1 competitivo en Privacy-Bench (86,6) con una fracción del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin) |
| Parametros totales | 68.434.485 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (ventanas cortadas en saltos de línea para entradas mayores) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos float32 y exportación ONNX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 68,4 millones de parámetros, derivado de `jhu-clsp/ettin-encoder-68m`. Se emplea para clasificación de tokens con etiquetas propias orientadas a privacidad: `NAME_GIVEN`, `NAME_FAMILY`, `EMAIL`, `PHONE`, `ADDRESS`, `ID`, `USERNAME`, `URL`, `IP`, `SECRET`, `ORGANIZATION`, `DATE` y `LOCATION`, entre otras. La salida nativa separa el nombre de pila y el apellido en dos etiquetas, que una capa de post-procesado agrupa en un único span `PERSON` con las partes bajo el campo `parts`.

El ajuste se realizó sobre los conjuntos de datos `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1` y `mks-logic/SPY`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. La innovación técnica destacable es la ligereza del modelo y su doble backend (PyTorch y ONNX), junto con un post-procesado que mapea las etiquetas nativas a convenciones de benchmarks estándar y agrupa spans contiguos, lo que eleva el F1 de 66,4 en salida cruda a 93,4 con el mapeo compartido en PII-TRACE.

## Capacidades

- Detección de entidades PII/PHI con offsets exactos de inicio y fin en puntos de código Unicode (semántica de intervalo semiabierto).
- Enmascaramiento configurable mediante `mask(text, profile="default")` o `profile="all"`; el perfil por defecto oculta personas, correos, teléfonos, direcciones, identificadores, usuarios, URLs, IPs, secretos y organizaciones, y deja visibles fechas y lugares.
- Salida detallada por span con `start`, `end`, `label`, `score` y `text`, apta para redacción selectiva y auditoría.
- Agrupación de nombres de pila y apellidos contiguos en un único span `PERSON`.
- Procesamiento de entradas largas en ventanas de hasta 1.024 tokens cortadas en límites de línea.
- Ejecución local en CPU sin GPU, con backend ONNX (sin PyTorch) o PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio; es un modelo puramente extractivo de clasificación de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redacción de registros y logs: integrar `detect` o `mask` en un pipeline de logging para eliminar correos, teléfonos y credenciales antes de almacenar o enviar los registros a un sistema externo, aprovechando los offsets exactos y el bajo coste de CPU.
- Cumplimiento de protección de datos en atención al cliente: enmascarar conversaciones multi-turno antes de su análisis o archivado; el modelo procesa entradas largas en ventanas y distingue personas de fechas y lugares según el perfil elegido.
- Saneamiento de datasets para entrenamiento: aplicar el modelo sobre corpus en inglés para eliminar PII antes de reutilizar los datos, con un F1 exacto por clase de 98,8 en EMAIL y 98,6 en NAME_GIVEN según el conjunto de prueba del autor.
- Preprocesado para LLM en producción: redactar prompts y respuestas antes de enviarlos a modelos de terceros, reduciendo la exposición de datos personales sin añadir latencia significativa (8,5 ms por mensaje en CPU de portátil).
- Detección de secretos y credenciales en repositorios y tickets: la clase `SECRET` alcanza una precisión de 96,8 y permite localizar claves y tokens en texto libre para su rotación o bloqueo.
- Enmascaramiento de documentos en flujos de back office: sobre 101 documentos reales del benchmark RedactionBench, el modelo oculta el 68,7 % del contenido que debía ocultarse en el perfil por defecto y el 77,9 % con todas las clases activas.
- Filtrado previo en herramientas de seguridad y DLP: ejecución local en CPU que permite desplegar la detección en el extremo (endpoint) sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (batch size 1, float32, sin umbral, una pasada):

| Métrica | Nullify 68M | PII-Tracer 0.6B | OpenAI Privacy Filter 1.5B | GLiNER2 PII 307M |
|---|---:|---:|---:|---:|
| Privacy-Bench, F1 oficial | 86,6 | 77,8 | 73,3 | 84,6 |
| PII-TRACE, F1 exact-span, mismo post-procesado | 93,4 | 97,0 | 89,4 | 68,7 |
| PII-TRACE, F1 exact-span, salida por defecto | 92,7 | no disponible | no disponible | no disponible |
| PII-TRACE, F1 exact-span, salida cruda | 66,4 | 96,8 | 89,4 | 60,9 |
| PII-TRACE, conversaciones limpias marcadas (de 50, menor es mejor) | 21 | 5 | 9 | 21 |
| RedactionBench, R-Score, ajuste por defecto | 0,539 | 0,601 | 0,536 | 0,445 |
| RedactionBench, R-Score, todas las clases | 0,446 | no disponible | no disponible | no disponible |
| RedactionBench, 101 documentos reales, contenido oculto (por defecto / todas) | 68,7 % / 77,9 % | no disponible | 69,3 % | no disponible |

Resultados publicados de Privacy-Bench con el mismo evaluador: Tonic Identity Synthesis 92,5; Tonic Textual 92,1; Claude Opus 5 88,3; Claude Sonnet 5 87,0; GPT-6 astra 86,8; GPT-5.6 sol 86,1; GPT-5.6 terra 84,8; Presidio 82,8; GLiNER2 75,1 en la configuración de sus autores.

Precisión, exhaustividad y F1 exactos por clase en el conjunto de prueba del autor (239 documentos):

| Clase | Precisión | Exhaustividad | F1 |
|---|---:|---:|---:|
| EMAIL | 97,6 | 100 | 98,8 |
| NAME_GIVEN | 98,3 | 98,8 | 98,6 |
| NAME_FAMILY | 97,6 | 98,2 | 97,9 |
| DATE | 100 | 95,5 | 97,7 |
| URL | 88,9 | 100 | 94,1 |
| ADDRESS | 94,7 | 90,0 | 92,3 |
| PHONE | 89,7 | 87,5 | 88,6 |
| IP | 84,6 | 88,0 | 86,3 |
| SECRET | 96,8 | 75,0 | 84,5 |
| USERNAME | 100 | 73,1 | 84,4 |
| LOCATION | 88,2 | 78,9 | 83,3 |
| ID | 59,3 | 95,2 | 73,1 |
| ORGANIZATION | 55,8 | 92,8 | 69,7 |

## Requisitos de hardware

- Inferencia en CPU: 8,5 ms por mensaje en la CPU de un portátil según el autor; no requiere GPU.
- VRAM estimada: no disponible de forma explícita; con 68,4 M de parámetros en float32 los pesos ocupan aproximadamente 274 MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo y en CPU sin aceleración; el despliegue principal es local.
- Opciones de despliegue: ONNX Runtime (backend sin PyTorch) o PyTorch con `transformers` y `tokenizers`, mediante la clase `Nullify` del archivo `nullify.py` incluido en el repositorio. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: latencia de 8,5 ms por mensaje en CPU de portátil (batch size 1, float32); el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Privacy-Bench F1 | PII-TRACE F1 (mapeo compartido) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Nullify 68M | 68,4 M | 1.024 tokens | 86,6 | 93,4 | Apache 2.0 | Hugging Face (espejo de Brevitech) |
| PII-Tracer | 0,6 B | no disponible | 77,8 | 97,0 | no disponible | no disponible |
| OpenAI Privacy Filter | 1,5 B | no disponible | 73,3 | 89,4 | no disponible | no disponible |
| GLiNER2 PII | 307 M | no disponible | 84,6 | 68,7 | no disponible | no disponible |

Nullify destaca por su relación tamaño-rendimiento: con 68,4 M de parámetros supera a modelos de 0,3B y 1,5B en Privacy-Bench, aunque PII-Tracer obtiene mejor F1 exact-span en PII-TRACE y menos falsos positivos en conversaciones limpias (5 frente a 21 de 50).

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Ventana de contexto de 1.024 tokens; las entradas más largas se procesan en ventanas cortadas en saltos de línea, lo que puede fragmentar entidades que crucen esos límites.
- Riesgo de falsos positivos: marca 21 de 50 conversaciones limpias en PII-TRACE, frente a 5 de PII-Tracer y 9 del OpenAI Privacy Filter.
- Rendimiento desigual por clase: ORGANIZATION (F1 69,7, precisión 55,8) e ID (F1 73,1, precisión 59,3) son las clases más débiles; SECRET y USERNAME tienen exhaustividad baja (75,0 y 73,1).
- La salida cruda obtiene un F1 de 66,4 en PII-TRACE frente a 93,4 con el mapeo compartido, por lo que el rendimiento depende críticamente del post-procesado por defecto de `nullify.py`.
- En RedactionBench, el R-Score por defecto (0,539) queda por debajo de PII-Tracer (0,601) y en documentos reales oculta el 68,7 % del contenido que debía ocultarse, por debajo del 77,9 % con todas las clases activas.
- Riesgo de alucinación de spans: al ser un modelo extractivo, puede etiquetar como PII fragmentos que no lo son; conviene calibrar umbrales y validar en el dominio de producción.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; deben conservarse el `LICENSE`, el `NOTICE` y los avisos de copyright originales (Null Velocity 2026) al redistribuir.
- Es un espejo sin modificaciones de `rbsriram/nullify-68m`; la responsabilidad de mantenimiento y soporte recae en el repositorio upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brevitech/nullify-68m
- Repositorio upstream: https://huggingface.co/rbsriram/nullify-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Adaptador de evaluación PII-TRACE: https://huggingface.co/rbsriram/nullify-68m/blob/main/eval/piitrace_adapter.py
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset SPY: https://huggingface.co/datasets/mks-logic/SPY
