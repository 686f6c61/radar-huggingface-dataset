# daescha/hashner-en-pii

## Resumen

hashner-en-pii es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en texto en inglés. Lo desarrolla el autor independiente daescha y se distribuye en el formato de exportación de la librería hashner, un runtime en Rust para modelos NER. El modelo parte de spaCy `en_core_web_lg` (MIT) y se ha ajustado (fine-tuning) para las clases PERSON, LOCATION y ORGANIZATION.

La relevancia del modelo radica en su enfoque de destilación: se ha entrenado con etiquetas generadas por GLiNER sobre texto de Gretel y Enron, complementadas con spans gold del dataset OpenPII 1.5M de Ai4Privacy. Según la model card, mejora de forma notable el recall y la precisión respecto al modelo base de spaCy en la mayoría de las categorías evaluadas, especialmente en LOCATION y PERSON sobre OpenPII.

El repositorio ocupa 0,4 GB y se publica bajo licencia CC-BY-4.0. No dispone de pipeline declarado en Hugging Face ni de descargas o likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en spaCy `en_core_web_lg` (transformer/CNN de spaCy con vectores estáticos), ajustada para NER |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | formato de exportación de la librería hashner (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `spacy/en_core_web_lg`, el pipeline de spaCy para inglés con vectores estáticos de 300 dimensiones. Sobre esa base se ha realizado un ajuste fino para la tarea de NER con tres clases objetivo: PERSON, LOCATION y ORGANIZATION. La exportación se realiza en el formato propio de hashner, una librería en Rust orientada a la inferencia de modelos NER.

El entrenamiento combina dos fuentes de supervisión: etiquetas generadas automáticamente por GLiNER sobre texto de Gretel y Enron, y spans gold procedentes del dataset OpenPII 1.5M de Ai4Privacy / Ai Suisse SA (CC-BY-4.0). El código de entrenamiento y la preparación de datos están publicados en el repositorio `daescha/pii-distill`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Detección de entidades nombradas en inglés para las clases PERSON, LOCATION y ORGANIZATION.
- Enfoque específico en PII (información personal identificable) para tareas de anonimización y enmascarado.
- Inferencia mediante la librería hashner en Rust, con carga local del modelo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anonimización de documentos antes de compartirlos con terceros: el modelo detecta nombres, ubicaciones y organizaciones para sustituirlos por marcadores o hashes, reduciendo la exposición de datos personales en textos en inglés.
- Cumplimiento de RGPD y normativas de privacidad: integrado en pipelines de preprocesado para localizar PII en correos, contratos o registros antes de almacenarlos o enviarlos a sistemas externos.
- Procesamiento de corpus de correo (estilo Enron): el modelo muestra mejoras específicas en el holdout de Enron, por lo que es adecuado para analizar archivos de correo con entidades de personas y organizaciones.
- Enmascarado previo a entrenamiento de modelos: permite limpiar datasets de texto en inglés antes de usarlos para entrenar o ajustar otros modelos, evitando fugas de datos personales.
- Integración en servicios backend en Rust: al usar la librería hashner, puede incrustarse en servicios de alto rendimiento con baja latencia para clasificar entidades en tiempo real.
- Enriquecimiento de registros estructurados: extracción de nombres de personas y organizaciones de campos de texto libre para poblar bases de datos o sistemas CRM.
- Filtrado de contenido sensible en plataformas: detección de entidades para moderar o etiquetar publicaciones que contengan datos personales.

## Benchmarks y rendimiento

La model card publica métricas de recall/precisión (formato recall/precisión) comparando el modelo base `en_core_web_lg` con el modelo ajustado. Las puntuaciones de Enron corresponden a la concordancia con etiquetas de GLiNER sobre un holdout; las de OpenPII provienen del split de validación, sin solapamiento con los textos de entrenamiento.

| Modelo | Gretel PER | Gretel LOC | Gretel ORG | OpenPII PER | OpenPII LOC | Enron PER | Enron ORG |
|---|---|---|---|---|---|---|---|
| en_core_web_lg | .769/.498 | .521/.435 | .747/.243 | .760/.788 | .473/.876 | .569/.684 | .323/.385 |
| this model | .802/.410 | .912/.645 | .767/.411 | .934/.928 | .776/.959 | .709/.787 | .445/.618 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y compatible con CPU.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del repositorio (0,4 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: librería hashner (Rust) mediante `hashner::Model::load`; descarga con `hf download daescha/hashner-en-pii --local-dir models/en`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (OpenPII PER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hashner-en-pii | no disponible | no disponible | .934/.928 (recall/precisión) | CC-BY-4.0 | Hugging Face (hashner) |
| spaCy en_core_web_lg | no disponible | no disponible | .760/.788 (recall/precisión) | MIT | spaCy / Hugging Face |
| GLiNER (referencia de etiquetado) | no disponible | no disponible | no disponible en la información | no disponible | no disponible |

La comparativa se limita al modelo base de spaCy y a GLiNER como referencia de etiquetado; no se dispone de datos de otros modelos NER de PII en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse sobre Gretel, Enron y OpenPII, puede heredar los sesgos de esos corpus.
- Riesgo de alucinación: al ser un modelo discriminativo de NER (no generativo), el riesgo de alucinación se traduce en falsos positivos y falsos negativos en la detección de entidades.
- Limitaciones de contexto o idioma: solo soporta inglés; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; el modelo base spaCy es MIT y el dataset OpenPII es CC-BY-4.0, por lo que deben respetarse las atribuciones correspondientes.
- Caveats para producción: el modelo cubre solo tres clases (PERSON, LOCATION, ORGANIZATION), por lo que no detecta otros tipos de PII (correos, teléfonos, identificadores). Las métricas de Enron miden concordancia con etiquetas de GLiNER, no con anotación humana gold. El repositorio no registra descargas ni likes, y la librería hashner es poco conocida, lo que implica menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/daescha/hashner-en-pii
- Librería hashner: https://github.com/daescha/hashner
- Código de entrenamiento y preparación de datos: https://github.com/daescha/pii-distill
- Dataset OpenPII 1.5M: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Modelo base spaCy en_core_web_lg: https://huggingface.co/spacy/en_core_web_lg
