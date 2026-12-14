# andyP/gbert-base-contact-ner

## Resumen

gbert-base-contact-ner es un modelo de clasificación de tokens (NER) en alemán especializado en extraer datos de contacto de páginas web corporativas: calle, código postal, ciudad, país, teléfono, fax, correo electrónico, horario de apertura, etiqueta de ubicación, departamento y persona de contacto. Lo desarrolla el usuario andyP y se construye mediante fine-tuning de deepset/gbert-base, un BERT base en alemán, sobre páginas etiquetadas automáticamente por agentes LLM (Claude Opus).

El modelo resuelve un problema muy concreto del scraping estructurado: convertir el texto de páginas de aviso legal, imprint y contacto en campos estructurados sin reescribir ni normalizar los valores, devolviendo únicamente spans de caracteres del texto de entrada. Forma parte del paquete `company_research.contact` como extractor de la variante `gpu`.

Con 109,4 millones de parámetros y una ventana de 512 tokens por inferencia, es un modelo pequeño y desplegable en hardware modesto, orientado a pipelines de extracción de datos B2B en el mercado alemán, suizo y austríaco. Su relevancia radica en la especialización vertical: frente a un NER genérico, cubre campos propios del dominio (horarios, departamentos, etiquetas de sede) con etiquetado guiado por una guía escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (gbert-base) con cabeza de clasificación de tokens |
| Parametros totales | 109.354.775 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (510 útiles + [CLS] y [SEP]); solapamiento de 128 tokens entre ventanas |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización estándar de transformers no documentada) |
| Idiomas soportados | alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de deepset/gbert-base, un BERT base preentrenado en alemán, al que se le añade una cabeza de token classification con 23 etiquetas en formato BIO (la etiqueta `O` más `B-`/`I-` para cada uno de los 11 campos). Las páginas se fragmentan en ventanas de 512 tokens con solapamiento de 128; para el entrenamiento se usan las ventanas que contienen algún valor etiquetado más un número igual de ventanas sin etiquetas, muestreadas al azar.

Los datos de entrenamiento provienen de 3.449 webs corporativas en alemán (1.761 alemanas, 806 suizas y 882 austríacas), etiquetadas por agentes LLM contra una guía de etiquetado escrita, con la garantía de que cada valor aparece literalmente en su página. El split es 70/15/15 por hash de dominio: 2.391 sitios de entrenamiento (2.712 páginas etiquetadas), 528 de desarrollo y 530 de test, con los tres países presentes en cada partición. La entrada es el texto de la página en markdown, no HTML crudo. El ajuste usa AdamW con learning rate 3e-5, weight decay 0.01, batch size 4 con 4 pasos de acumulación de gradiente, hasta 8 épocas con early stopping (paciencia 2) sobre el F1 seqeval de desarrollo. No se documenta RLHF ni DPO; el etiquetado es supervisado a partir de anotaciones LLM.

## Capacidades

- Extracción de entidades de contacto en alemán: calle, código postal, ciudad, país, teléfono, fax, correo electrónico, horario de apertura, etiqueta de ubicación, departamento y persona de contacto.
- Salida de spans de caracteres sobre el texto de entrada, sin reescritura ni normalización de valores.
- Procesamiento de páginas largas mediante ventanas de 512 tokens con solapamiento y promediado de probabilidades en las zonas solapadas.
- Etiquetado en formato BIO con 23 etiquetas, compatible con el pipeline `token-classification` de transformers.
- Integración con el paquete `company_research.contact` para extracción completa desde una URL.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un extractor discriminativo, no generativo.
- Capacidad multilingüe limitada al alemán; otros idiomas no están probados.

## Casos de uso

- Enriquecimiento de CRM B2B: extraer dirección, teléfono y correo de las páginas de imprint de webs corporativas alemanas para completar fichas de empresa de forma automática.
- Verificación de datos de contacto: comparar los datos estructurados de un directorio con los publicados en la web oficial de la empresa y detectar discrepancias en teléfono, fax o código postal.
- Construcción de bases de datos de proveedores: procesar lotes de dominios `.de`, `.ch` y `.at` y poblar campos de contacto y sede con spans literales que se pueden auditar contra la fuente.
- Localización de sedes y departamentos: identificar etiquetas de ubicación y departamentos en páginas de contacto para enrutar consultas al equipo correcto, con la cautela de que estos campos son los más débiles del modelo.
- Extracción de horarios de atención: alimentar un sistema de atención al cliente con los horarios publicados en la web, usando el campo `opening_hours` como señal previa a una revisión humana.
- Pipelines de cumplimiento y due diligence: recopilar datos de contacto de personas y departamentos publicados en imprints para procesos de verificación documental, teniendo en cuenta que el modelo puede capturar datos de terceros como agencias web.
- Preprocesado para sistemas RAG: segmentar páginas corporativas y etiquetar sus entidades de contacto antes de indexarlas, de modo que las consultas sobre "teléfono de la empresa" recuperen spans fiables.

## Benchmarks y rendimiento

Resultados de extracción sobre las 530 webs de test retenidas (522 con datos de contacto), medidos como acuerdo con las etiquetas generadas por LLM y con F1 por conjuntos tras normalización:

| Metrica | micro | street | plz | city | country | phone | fax | email | opening hours | location label | department | person |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 79.0 | 82.1 | 93.7 | 81.5 | 70.1 | 89.3 | 85.8 | 86.7 | 54.3 | 28.5 | 60.0 | 80.0 |

Desglose por país: micro F1 de 77.8 en Austria y 79.6 en Alemania + Suiza. El informe del proyecto indica que las diferencias inferiores a unos 3 puntos entre filas son ruido dado el tamaño del test.

Resultados end-to-end del pipeline completo `company_research.contact` en variante `gpu` (detección de página de contacto, extracción híbrida con este modelo para todos los campos salvo calle, que va a un CRF, y correo, que va a una regex, agrupación en ubicaciones y departamentos, parsing de datos estructurados y enlaces sociales): micro F1 de 72.6 global, 73.8 en Alemania + Suiza y 70.0 en Austria. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para los 109 millones de parámetros, más el overhead de activaciones de ventanas de 512 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El paquete ejecuta en CUDA cuando está disponible y cae a CPU en caso contrario, con rendimiento mucho menor.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 2 GB o más; también es viable en CPU para volúmenes bajos.
- Opciones de despliegue: transformers con `AutoModelForTokenClassification` y `AutoTokenizer`; integración directa con el paquete `company_research.contact` (no publicado en PyPI, requiere el extra `gpu` con torch y transformers). El uso con vLLM, llama.cpp, Ollama o TGI no está documentado para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andyP/gbert-base-contact-ner | 109,4 M | 512 tokens por ventana | NER de contacto en alemán | MIT | Hugging Face |
| deepset/gbert-base | 109,4 M | 512 tokens | Modelo base BERT alemán (MLM) | MIT | Hugging Face |
| Modelos NER alemanes genéricos (p. ej. variantes de germans-ner) | variable | 512 tokens | NER general (PER, ORG, LOC) | variable | Hugging Face |

La comparación directa con alternativas especializadas en extracción de contacto no está disponible en la información proporcionada. Frente a gbert-base, este modelo añade la cabeza de 23 etiquetas y el ajuste de dominio; frente a NER genéricos, cubre campos que estos no contemplan (fax, horarios, departamentos, etiquetas de sede) a costa de perder generalidad.

## Limitaciones y advertencias

- Solo está probado en páginas corporativas alemanas (imprint, contacto y similares); otros idiomas y tipos de página no se han evaluado.
- Las etiquetas de entrenamiento provienen de un LLM y no fueron verificadas por humanos, por lo que las métricas miden acuerdo con esas etiquetas, no con juicio humano.
- Campos débiles: etiqueta de ubicación (28.5), horario de apertura (54.3) y departamento (60.0); los errores típicos incluyen valores omitidos, datos de terceros (como la agencia web del imprint), spans cortados dentro de palabras y texto de navegación.
- El modelo no agrupa valores en ubicaciones o departamentos ni distingue páginas de contacto de otras; esa lógica reside en el pipeline.
- La entrada debe ser el texto de la página en markdown, como en el entrenamiento; el HTML crudo degrada el rendimiento.
- Riesgo de alucinación bajo por ser un modelo extractivo, pero puede devolver spans incorrectos o parciales; conviene validar contra la fuente.
- Sesgos no documentados explícitamente; al entrenar sobre webs corporativas reales puede heredar sesgos de representación geográfica y sectorial.
- La licencia MIT permite uso comercial, pero los datos de entrenamiento contienen datos personales de personas de contacto publicados en webs públicas; el tratamiento debe cumplir el RGPD.
- El paquete `company_research.contact` no está en PyPI, lo que complica la reproducibilidad del pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andyP/gbert-base-contact-ner
- Modelo base: https://huggingface.co/deepset/gbert-base
