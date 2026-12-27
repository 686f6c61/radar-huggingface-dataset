# asymmetricOps/personal-exposure-detector

## Resumen

El modelo `asymmetricOps/personal-exposure-detector` es un clasificador de tokens (token-classification) desarrollado por el usuario asymmetricOps, disponible en Hugging Face. Su función es detectar datos personales sensibles en documentos en inglés, como direcciones, teléfonos, fechas de nacimiento, números de identificación, correos electrónicos y nombres, con el objetivo de facilitar su retirada o censura en procesos de gestión de exposición personal y privacidad.

Técnicamente parte de `distilbert/distilroberta-base` y se ha ajustado fino para extraer entidades con límites exactos de inicio y fin. Los pesos publicados suman 81.542.419 parámetros y el repositorio ocupa 0,3 GB. La licencia es Apache-2.0, lo que permite uso comercial, y el autor indica que está orientado a flujos de trabajo de osint y "protective intelligence" en los que un analista revisa los resultados antes de actuar.

Su relevancia actual radica en que la detección de información personal mediante expresiones regulares falla especialmente en direcciones, nombres y matrículas, y este modelo mejora sustancialmente esas categorías frente a una línea base de patrones, según los datos publicados por el autor. No obstante, las cifras proceden de un conjunto de pruebas completamente sintético, por lo que el rendimiento en documentos reales o redes sociales está por confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en distilbert/distilroberta-base (encoder, token-classification) |
| Parametros totales | 81.542.419 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximo por ventana (entrenado con segmentos de hasta 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo RoBERTa destilado (`distilbert/distilroberta-base`) al que se le ha añadido una cabeza de clasificación de tokens para etiquetado de entidades personales. Se ha entrenado mediante ajuste fino supervisado (fine-tuning) sobre 25.000 documentos del conjunto `gretelai/gretel-pii-masking-en-v1`, publicado bajo Apache 2.0. Los documentos de entrenamiento se truncaron a un máximo de 256 tokens, lo que condiciona el uso recomendado en textos largos (segmentación previa). No se mencionan fases de RLHF, DPO ni otras técnicas de alineación.

La innovación práctica del modelo no reside en la arquitectura sino en la definición de la métrica: un acierto solo cuenta si coinciden el tipo de entidad y los índices exactos de inicio y fin en el texto. El autor compara este ajuste fino frente a un sistema basado en patrones (expresiones regulares), señalando que el modelo supera ampliamente al baseline en categorías donde las reglas fallan, como direcciones (F1 0,928 frente a 0,009) y nombres (0,819 frente a 0,044). El propio autor advierte que una herramienta comercial ajustada sería una prueba más exigente.

## Capacidades

- Detección y extracción de entidades personales en inglés: correo electrónico, número de identificación, teléfono, identificador en línea, información financiera, fecha de nacimiento, vehículo (matrícula), dirección y nombre.
- Etiquetado con límites exactos de inicio y fin (agregación simple mediante `pipeline` de transformers).
- Integración directa con la librería `transformers` (`token-classification`) y con `endpoints_compatible` del Hub.
- Salida de puntuaciones por entidad y por tipo, útil para aplicar umbrales en pipelines de redacción.
- No incluye tool calling, razonamiento multi-paso, visión ni capacidades multimodales.
- El modelo está limitado a inglés y a segmentos de hasta 256 tokens en entrenamiento; el autor recomienda segmentar documentos largos.

## Casos de uso

- **Redacción de documentos antes de compartirlos**: el modelo localiza correos, teléfonos, direcciones y nombres en contratos o informes, y el sistema sustituto reemplaza los fragmentos por marcadores. La métrica exacta de inicio y fin facilita la sustitución automática sin errores de corte.
- **Auditoría de exposición personal (osint defensivo)**: para revisar qué datos de un cliente aparecen publicados y preparar listas de retirada o solicitudes de borrado en buscadores y redes. Es especialmente útil porque supera a las expresiones regulares en direcciones y nombres.
- **Línea base en flujos de cumplimiento y privacidad**: como componente de primer filtro en sistemas de redacción de PII en inglés, combinado con expresiones regulares para teléfonos y correos, según recomienda el autor.
- **Anonimización de conjuntos de datos de texto**: aplicar el detector a corpus en inglés antes de compartirlos con terceros o de usarlos en entrenamiento, con revisión humana posterior de falsos positivos.
- **Procesamiento de formularios y documentos etiquetados**: el modelo funciona mejor con documentos estructurados y campos etiquetados; sirve para extraer valores de formularios escaneados previamente pasados por OCR.
- **Cribado previo en plataformas de atención al cliente**: detectar cuándo un documento entrante contiene datos personales para enrutarlo a un proceso seguro de tratamiento.
- **Evaluación como componente en herramientas internas de seguridad**: permite construir un servicio de "exposure check" con un pipeline de transformers y una API sencilla, con revisión obligatoria por un analista antes de cualquier acción.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto de pruebas de 5.000 documentos sintéticos. Un acierto requiere que coincidan el tipo y los límites exactos de inicio y fin.

| Tipo | Este modelo (F1) | Baseline de patrones (F1) | Encontrado por este modelo |
|---|---|---|---|
| Email | 0,996 | 0,990 | 99,8% |
| Numero de ID | 0,987 | 0,716 | 99,2% |
| Telefono | 0,973 | 0,700 | 97,3% |
| ID en linea | 0,973 | 0,754 | 98,4% |
| Financiero | 0,957 | 0,643 | 96,9% |
| Fecha de nacimiento | 0,955 | 0,825 | 98,3% |
| Vehiculo | 0,948 | 0,251 | 96,8% |
| Direccion | 0,928 | 0,009 | 93,0% |
| Nombre | 0,819 | 0,044 | 83,8% |
| **Todos los tipos** | **0,931** (rango del 95%: 0,927-0,936) | 0,404 (0,395-0,411) | 94,4% |

No se han publicado resultados en benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Un modelo de 81,5 millones de parámetros se puede ejecutar en CPU en inferencia por lotes moderados; en GPU, la memoria necesaria es muy baja.
- VRAM estimada en FP32: en torno a 0,3 GB de pesos; en FP16 aproximadamente 0,16 GB; en cuantización de 8 bits, menos de 0,1 GB. Las cifras exactas de cuantización no están publicadas por el autor.
- Cabe en cualquier GPU de consumo, incluso integradas: RTX 3060, RTX 4090, T4, L4 y superiores están sobradamente dimensionadas.
- Opciones de despliegue: `pipeline` de transformers (recomendado por el autor), `endpoints_compatible` del Hub, y exportación a ONNX o cuantización con herramientas estándar (no documentadas por el autor). vLLM, TGI y llama.cpp no están oficialmente soportados ni documentados para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para inferencia en CPU o GPU, un encoder de este tamaño suele procesar cientos de segmentos cortos por segundo en una GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de la misma categoría en la información disponible. Las referencias más cercanas serían modelos de detección de PII de tipo token-classification (por ejemplo, variantes ajustadas sobre RoBERTa o BERT para NER de PII), pero no hay datos de parámetros, contexto ni licencia comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| asymmetricOps/personal-exposure-detector | 81,5 M | 512 tokens (entrenado a 256) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Datos sintéticos**: todos los documentos de entrenamiento y test son sintéticos; el rendimiento en documentos reales, mensajes casuales y redes sociales es desconocido.
- **Posible sobreestimación métrica**: aproximadamente el 15% de los datos del test también aparece en entrenamiento, lo que puede inflar las puntuaciones publicadas.
- **Mensajes informales**: en una prueba manual con 15 líneas inventadas se perdieron teléfonos en frases como "call 555-010-4477 or write to", fechas escritas como "dob 04/12/1981", matrículas en formato "plate is ABC 1234" y nombres parcialmente.
- **Categorías no cubiertas**: no busca contraseñas, números de historia clínica, números de empleado ni nombres de empresa.
- **Idioma y longitud**: solo inglés; segmentos efectivos de 256 tokens, por lo que hay que trocear documentos largos y combinar con búsqueda por patrones para teléfonos y correos.
- **Riesgo de alucinación / falsos positivos**: es un modelo de clasificación de tokens, no generativo; el riesgo principal es de falsos positivos y negativos, no de invención de texto.
- **Sesgos**: no hay evaluación de sesgos publicada; al estar entrenado con datos sintéticos, puede reflejar los sesgos del generador de esos datos.
- **Uso previsto y restricciones**: el autor indica que la salida debe revisarla un analista entrenado y que el modelo no está destinado a perfilado de personas, predicción de violencia ni decisiones de empleo, vivienda, crédito o fuerzas de seguridad. La licencia Apache-2.0 permite uso comercial, pero los términos del conjunto de datos de entrenamiento (`gretelai/gretel-pii-masking-en-v1`) se mantienen vigentes aparte.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; el modelo acaba de publicarse y no tiene validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asymmetricOps/personal-exposure-detector
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Paper, blog, repositorio de código o demostraciones: no disponible en la información proporcionada.
