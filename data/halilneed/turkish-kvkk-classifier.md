# halilneed/turkish-kvkk-classifier

## Resumen

turkish-kvkk-classifier es un clasificador de texto multilabel en turco desarrollado por el usuario halilneed, cuyo objetivo es detectar qué categorías de datos personales aparecen en un texto, siguiendo el marco regulatorio turco KVKK (equivalente al RGPD europeo) y la taxonomía VERBİS. El modelo distingue entre 14 categorías generales de datos personales y 10 categorías especiales del artículo 6 de la KVKK (datos sensibles como salud, biometría, genética, origen étnico o convicciones religiosas). Se construye mediante fine-tuning del checkpoint dbmdz/bert-base-turkish-cased, un BERT base en turco con 110,6 millones de parámetros.

El problema que resuelve es concreto: antes de enmascarar o procesar texto con información personal, es necesario saber qué tipo de datos contiene para aplicar la política de privacidad adecuada. El modelo se posiciona como la primera etapa de una cadena "clasificar, seleccionar política, enmascarar", y se complementa con el modelo de detección de PII del mismo autor. Su relevancia práctica radica en que opera en CPU con una latencia de aproximadamente 22 ms por texto, lo que lo hace viable en pipelines de preprocesado a gran escala sin necesidad de GPU.

La arquitectura es un transformer encoder BERT estándar adaptado a clasificación multilabel, con licencia MIT y pesos en safetensors. El modelo está pensado fundamentalmente para turco, aunque los metadatos declaran también inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, dbmdz/bert-base-turkish-cased) |
| Parámetros totales | 110.635.800 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base, típicamente 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | turco (tr); metadatos declaran también inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/bert-base-turkish-cased, un BERT base entrenado específicamente para turco, y se ajusta mediante fine-tuning supervisado para una tarea de clasificación multilabel sobre 24 etiquetas: 14 categorías VERBİS (`kimlik`, `iletisim`, `lokasyon`, `ozluk`, `hukuki_islem`, `musteri_islem`, `fiziksel_mekan_guvenligi`, `islem_guvenligi`, `risk_yonetimi`, `finans`, `mesleki_deneyim`, `pazarlama`, `gorsel_isitsel`, `arac`) y 10 categorías especiales del artículo 6 de la KVKK (`saglik`, `biyometrik`, `genetik`, `cinsel_hayat`, `ceza_mahkumiyeti`, `din_felsefi_inanc`, `siyasi_dusunce`, `irk_etnik`, `dernek_vakif_sendika`, `kilik_kiyafet`).

El entrenamiento se realizó sobre el dataset halilneed/turkish-kvkk-classification-train, con un conjunto de test disjunto por plantilla de 771 textos. La evaluación principal se hizo sobre un conjunto held-out de 987 textos escrito por un autor distinto al del entrenamiento y reetiquetado a ciegas por un segundo anotador, con una concordancia entre anotadores del 87,7 % y un kappa de Cohen por etiqueta entre 0,84 y 1,00. La versión v1.1 (15 de octubre de 2026) mantiene los mismos pesos y solo modifica los umbrales de decisión de las etiquetas especiales; los umbrales de v1 se conservan accesibles mediante la revisión `v1`. La regla de anotación es semántica: se marca una categoría si el texto contiene información de ese tipo atribuible a una persona concreta, aunque no se nombre, y no se marca en textos genéricos, estadísticas o anuncios.

## Capacidades

- Clasificación multilabel de texto en turco sobre 24 categorías de datos personales (14 VERBİS y 10 especiales de la KVKK).
- Detección de datos sensibles de categoría especial, útil para activar políticas de tratamiento reforzado.
- Distinción semántica entre información personal y contenido genérico: descarta menciones de enfermedades en contextos de divulgación o estadística.
- Inferencia en CPU con latencia aproximada de 22 ms por texto, adecuada para procesamiento por lotes.
- Integración con la librería transformers y compatibilidad con text-embeddings-inference y endpoints.
- Capacidad de servir como etapa previa a un enmascarador de PII, en combinación con halilneed/turkish-pii-detection.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio; es un clasificador puro.

## Casos de uso

- Cumplimiento normativo KVKK en pipelines de datos: clasificar lotes de documentos antes de almacenarlos o enviarlos a terceros, para decidir qué categorías requieren medidas de seguridad adicionales según la ley turca.
- Preenmascarado de PII: usar la salida del clasificador para seleccionar la política de enmascarado y aplicarla después con el modelo de detección de PII del mismo autor, reduciendo falsos positivos en textos sin datos personales.
- Atención al cliente y registros de soporte: analizar transcripciones o tickets en turco para detectar salud, finanzas o datos de contacto antes de reutilizarlos en analítica o entrenamiento.
- Gobierno del dato en entornos sanitarios: identificar textos clínicos que contienen categorías especiales (salud, genética, biometría) y derivarlos a un tratamiento restringido.
- Clasificación de correos y documentos internos: etiquetar automáticamente expedientes de RR. HH., financieros o jurídicos según las categorías VERBİS para alimentar un catálogo de datos.
- Filtrado previo a entrenamiento de modelos: descartar o anonimizar muestras con datos personales antes de incorporarlas a un corpus de entrenamiento, con coste de CPU bajo y sin GPU.
- Auditoría de bases de datos documentales: ejecutar el clasificador sobre repositorios existentes para inventariar qué tipos de datos personales contienen y priorizar revisiones.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Conjunto de evaluación | Textos | micro-F1 | macro-F1 |
|---|---|---|---|
| Held-out gold independiente (`default`) | 987 | 0,878 | 0,863 |
| Conjunto difícil (`hard`) | 317 | 0,902 | 0,853 |
| Test disjunto por plantilla (train) | 771 | 0,895 | 0,876 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 110,6 millones de parámetros; el repositorio completo ocupa 0,4 GB.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o superior, y también en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una RTX 4090 o incluso CPU.
- Despliegue: transformers, text-embeddings-inference, endpoints de Hugging Face y servidores de inferencia compatibles con modelos de clasificación de la librería transformers.
- Latencia declarada: aproximadamente 22 ms por texto en CPU; el throughput en GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-kvkk-classifier | 110,6 M | no disponible | Clasificación multilabel de categorías KVKK en turco | MIT | Hugging Face |
| halilneed/turkish-pii-detection | no disponible | no disponible | Detección y enmascarado de PII en turco | no disponible | Hugging Face |
| halilneed/turkish-bseby-classifier | no disponible | no disponible | Clasificación de datos bancarios sensibles (BSEBY) | no disponible | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M aprox. | 512 tokens (típico en BERT base) | Modelo base de lenguaje en turco | no disponible | Hugging Face |

La comparación con clasificadores genéricos de PII en otros idiomas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado para turco; el soporte de inglés declarado en los metadatos no está respaldado por benchmarks.
- Es un clasificador de categorías, no un extractor de entidades: no indica qué fragmento concreto del texto contiene el dato, solo qué categorías están presentes.
- Los resultados de los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinación de etiquetas en textos ambiguos o con ironía; la regla de anotación semántica puede producir falsos positivos en textos que mencionan categorías sin referirse a una persona concreta.
- La versión v1.1 solo cambia umbrales de decisión; los usuarios que necesiten reproducir resultados anteriores deben fijar `revision="v1"`.
- Licencia MIT, que permite uso comercial, pero la responsabilidad del cumplimiento normativo KVKK recae en el implementador.
- No se especifican sesgos demográficos ni lingüísticos conocidos; la evaluación se limita a los conjuntos publicados por el autor.
- La longitud máxima de contexto no está documentada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halilneed/turkish-kvkk-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/halilneed/turkish-kvkk-classification-train
- Dataset de evaluación: https://huggingface.co/datasets/halilneed/turkish-kvkk-classification-benchmark
- Modelo de detección de PII complementario: https://huggingface.co/halilneed/turkish-pii-detection
- Clasificador de datos bancarios BSEBY: https://huggingface.co/halilneed/turkish-bseby-classifier
- Página del modelo: https://halilneed.agency/models/turkish-kvkk-classifier/
- Guía sobre datos personales e IA: https://halilneed.agency/guides/personal-data/tr/
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
