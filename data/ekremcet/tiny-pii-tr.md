# ekremcet/tiny-pii-tr

## Resumen

Tiny PII TR es un modelo de clasificación de tokens (token classification) especializado en la detección y el enmascarado de datos personales identificables (PII) en turco, con especial énfasis en el cumplimiento de la normativa turca KVKK (Kisisel Verilerin Korunmasi Kanunu). Lo desarrolla el autor independiente ekremcet y se distribuye en Hugging Face bajo la licencia bilge-community-1.0. Su propuesta central es la eficiencia extrema: con solo 13,68 millones de parámetros y una versión cuantizada QInt8 de 13,56 MB, está diseñado para ejecutarse íntegramente en el navegador del usuario mediante transformers.js sobre WASM, de modo que el texto sensible nunca abandona el dispositivo.

El modelo se obtuvo mediante destilación de conocimiento con doble profesor (dual-teacher knowledge distillation): por un lado, el modelo turco de 1.270 millones de parámetros BILGEM-AI/Bilge-embedding-1B de TÜBİTAK (destilación entre tokenizadores con marginales de entidad de 13 clases) y, por otro, el modelo de 110 millones dbmdz/bert-base-turkish-cased (destilación BIO de 25 clases). El alumno es dbmdz/electra-small-turkish-cased-discriminator. Reconoce 12 clases de entidad KVKK mapeadas a 25 etiquetas BIO.

La relevancia actual del modelo radica en su orientación a despliegues de privacidad por diseño en el borde (edge): permite redactar PII en aplicaciones web, extensiones de navegador o formularios sin enviar datos a un servidor, con latencias de milisegundos en CPU. La versión v2 (diciembre de 2026) mejora la v1 reduciendo a la mitad los falsos positivos en dominios externos y aumentando la exhaustividad en entidades críticas como TCKN y SECRET.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA small (discriminador), destilado de dos profesores |
| Parametros totales | 13.678.617 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QInt8 (ONNX cuantizado, 13.56 MB); FP32 (ONNX 52.38 MB y safetensors) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, ONNX (FP32 y cuantizado QInt8), compatible con transformers.js/WASM |

## Arquitectura y entrenamiento

El modelo es un discriminador ELECTRA small adaptado a clasificación de tokens, con 13,68 millones de parámetros. Se entrenó mediante destilación de conocimiento con dos profesores de forma simultánea: BILGEM-AI/Bilge-embedding-1B, un modelo de 1.270 millones de parámetros preentrenado en turco, aportó señales de destilación entre tokenizadores distintos mediante marginales de entidad de 13 clases; y dbmdz/bert-base-turkish-cased, de 110 millones de parámetros, aportó señales de destilación BIO de 25 clases. Esta combinación busca transferir tanto el conocimiento léxico amplio del modelo grande como la estructura de etiquetado fino del modelo mediano.

La innovación técnica principal es la compresión agresiva hasta un modelo ejecutable en navegador: la versión cuantizada QInt8 conserva la cabeza en FP32 y ocupa 13,56 MB, con una diferencia absoluta máxima de 1,31e-5 frente a la inferencia en PyTorch. El modelo se exportó a ONNX y se integró con transformers.js para su ejecución sobre WASM en el cliente. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que los benchmarks de evaluación no comparten enunciados con los datos de entrenamiento.

## Capacidades

- Detección de entidades PII en turco con 12 clases: PERSON, TCKN, VKN, PHONE, EMAIL, IBAN, CREDIT_CARD, ADDRESS, DATE_OF_BIRTH, PLATE, ACCOUNT_NO y SECRET.
- Clasificación de tokens a nivel de subtoken con 25 etiquetas BIO y agregación de entidades.
- Reconocimiento de formatos variados de TCKN (11 dígitos, con espacios, con guiones, parcialmente enmascarados) y de IBAN turco con prefijo TR.
- Detección de números de teléfono móvil (05xx, +90 5xx) y fijos, correos electrónicos, matrículas y números de tarjeta de crédito.
- Identificación de secretos y códigos de verificación (SECRET) y números de cuenta (ACCOUNT_NO).
- Capacidad de enmascarado/redacción: sustituye las entidades detectadas por etiquetas como `[PERSON]` o `[TCKN]`.
- Ejecución en navegador vía transformers.js sobre WASM, sin envío de datos al servidor.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento; es un modelo exclusivamente de etiquetado.

## Casos de uso

- Redacción de PII en formularios web: el modelo se ejecuta en el propio navegador mediante transformers.js y WASM, de modo que los datos personales introducidos por el usuario se enmascaran antes de cualquier envío al servidor, cumpliendo el principio de minimización de datos de la KVKK.
- Extensiones de navegador para privacidad: una extensión puede interceptar el texto de un campo antes de enviarlo y aplicar la redacción en el cliente con una latencia de aproximadamente 2,5 ms por párrafo en CPU.
- Preprocesado de corpus para entrenamiento de modelos: permite anonimizar grandes volúmenes de texto turco (documentos, correos, transcripciones) antes de almacenarlos o compartirlos con terceros, detectando TCKN, IBAN, teléfonos y direcciones.
- Cumplimiento normativo en atención al cliente: en sistemas de ticketing o chat, el modelo puede redactar datos personales en los registros de conversaciones antes de persistirlos en bases de datos o herramientas de analítica.
- Anonimización de registros médicos o financieros: detección de números de cuenta, tarjetas, IBAN y fechas de nacimiento para generar versiones desidentificadas de documentos antes de su uso en investigación o auditoría.
- Filtrado de datos en pipelines de CI/CD y logs: integración como paso de preprocesado que elimina PII de los logs de aplicación y de los artefactos de depuración antes de su almacenamiento.
- Procesamiento en dispositivos de borde sin conectividad: al caber en 13,56 MB y ejecutarse en CPU/WASM, puede desplegarse en entornos con recursos limitados o sin acceso a la nube.

## Benchmarks y rendimiento

Resultados de la versión v2 (QInt8 FP32-head ONNX, 13,56 MB) sobre benchmarks retenidos de PII en turco, sin solapamiento de enunciados con los datos de entrenamiento:

| Benchmark | Documentos | v1 (KD con BERTurk) | v2 (KD con Bilge-1B + BERTurk) | Delta |
|---|---:|---:|---:|---:|
| BTX24/turkish-privacy-pii-ner test (10 clases) | 10.393 | 99,95% F1 | 99,96% F1 | +0,01 |
| Multi-Entity KVKK Stress (12 clases + 1k trampas) | 2.600 | 99,89% F1 (0,00% FPR) | 99,96% F1 (0,00% FPR, 0/1.002) | +0,07 |
| cagrigungor/turkish-pii-masking-benchmark, recall tipado | 1.000 | 93,17% | 93,35% (94,06% FP32) | +0,18 |
| cagrigungor/turkish-pii-masking-benchmark, FPR en negativos | 200 | 3,00% (6/200) | 1,50% (3/200) | -1,50 |
| cagrigungor/turkish-pii-masking-benchmark, recall de redacción | 1.000 | 98,20% | 97,48% (97,84% FP32) | -0,72 |

Recall tipado por clase en dominio externo (zero-shot, 13,56 MB): ADDRESS 100,0%, EMAIL 100,0%, PHONE 100,0%, PLATE 100,0%, PERSON 97,58%, CREDIT_CARD 97,30%, IBAN 92,59%, ACCOUNT_NO 91,60%, TCKN 90,57% (+9,44 puntos frente a v1), DATE_OF_BIRTH 89,29%, SECRET 75,00% (+5,77 puntos frente a v1), con una tasa de acierto limpio del 98,50% sobre 200 casos trampa adversariales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la versión cuantizada QInt8 ocupa 13,56 MB y la FP32 52,38 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060) puede ejecutarlo sin problemas, pero no es necesario para su rendimiento objetivo.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde y navegadores mediante WASM.
- Opciones de despliegue: transformers.js (`@huggingface/transformers`) con dtype "q8" y device "wasm"; pipeline de transformers en Python; ONNX Runtime; también puede servirse con infraestructura estándar de Hugging Face.
- Latencia y throughput: aproximadamente 2,53 ms por párrafo en CPU con WASM (diferencia absoluta máxima de 1,31e-5 frente a PyTorch); el throughput no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ekremcet/tiny-pii-tr | 13,68 M | No disponible | Detección PII turca KVKK, destilado, ejecutable en navegador | bilge-community-1.0 | Hugging Face, ONNX, transformers.js |
| BILGEM-AI/Bilge-embedding-1B (profesor) | 1.270 M | No disponible | Modelo de embeddings turco preentrenado | No disponible | Hugging Face |
| dbmdz/bert-base-turkish-cased (profesor) | 110 M | No disponible | Modelo base turco BERT | No disponible | Hugging Face |
| dbmdz/electra-small-turkish-cased-discriminator (base) | ~13 M | No disponible | Discriminador ELECTRA small turco | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especializado exclusivamente en turco; no soporta otros idiomas.
- Modelo de clasificación de tokens: no genera texto, no razona y no admite tool calling ni agentes.
- El recall en la clase SECRET es del 75,00% en dominio externo, el más bajo del esquema; los códigos de verificación pueden pasar desapercibidos en una de cada cuatro apariciones.
- El recall tipado en TCKN es del 90,57% y en DATE_OF_BIRTH del 89,29% en dominio externo, lo que implica falsos negativos en entornos fuera de la distribución de entrenamiento.
- La tasa de falsos positivos en negativos adversariales es del 1,50% (3/200), por lo que puede enmascarar texto legítimo en casos límite.
- La licencia bilge-community-1.0 está etiquetada como "other"; es necesario revisar sus términos antes de un uso comercial, ya que la información disponible no detalla las restricciones.
- El modelo deriva de BILGEM-AI/Bilge-embedding-1B; conviene verificar las condiciones de la licencia del modelo base para usos derivados.
- No se detalla la longitud máxima de contexto soportada, lo que limita la planificación de documentos largos sin fragmentación previa.
- Como todo modelo de NER, puede presentar sesgos en la detección de nombres según su origen o formato; la información disponible no documenta sesgos específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/tiny-pii-tr
- Demo en navegador: https://ekrcet.com/redact/
- Modelo base/profesor Bilge: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Modelo base/profesor BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Modelo base ELECTRA small turco: https://huggingface.co/dbmdz/electra-small-turkish-cased-discriminator
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Benchmark externo de enmascarado PII turco: https://huggingface.co/datasets/cagrigungor/turkish-pii-masking-benchmark
- Benchmark de NER de privacidad turca: https://huggingface.co/datasets/BTX24/turkish-privacy-pii-ner
