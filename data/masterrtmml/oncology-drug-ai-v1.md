# MasterrTmml/oncology-drug-ai-v1

## Resumen

oncology-drug-ai-v1 es un modelo de clasificación de texto basado en RoBERTa, obtenido mediante ajuste fino (fine-tuning) de DeepChem/ChemBERTa-100M-MLM, un modelo de lenguaje especializado en química y moléculas. Lo publica el usuario MasterrTmml en Hugging Face bajo licencia MIT y está diseñado para tareas de clasificación en el ámbito de fármacos oncológicos, aunque la model card no detalla la tarea concreta ni el dataset de entrenamiento.

El modelo cuenta con aproximadamente 92,1 millones de parámetros y se distribuye en formato safetensors para la librería transformers. Su relevancia radica en ser un ejemplo de ajuste fino de un modelo de dominio químico para clasificación binaria o multiclase en oncología, con un ROC AUC de 0,6871 en el conjunto de evaluación, un valor moderado que sugiere margen de mejora. La información disponible es escasa: no se especifican idiomas, arquitectura detallada ni composición del dataset.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, base ChemBERTa-100M-MLM) |
| Parámetros totales | 92.128.514 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DeepChem/ChemBERTa-100M-MLM, un transformer encoder de tipo RoBERTa preentrenado con enmascaramiento de lenguaje (MLM) sobre datos químicos. La arquitectura subyacente es la de RoBERTa base, con 92,1 millones de parámetros, orientada a representaciones de moléculas y texto químico.

El entrenamiento se realizó con el Trainer de transformers durante 5 épocas, con learning rate 5e-05, batch de entrenamiento de 64, batch de evaluación de 16, semilla 42, optimizador AdamW fused y scheduler lineal. La pérdida de validación pasó de 1,3387 en la época 1 a 1,5574 en la época 5, mientras que el ROC AUC mejoró de 0,6394 a 0,6871, con un máximo de 0,6889 en la época 3. El dataset de entrenamiento no está especificado ("unknown dataset" según la model card). No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de texto en el dominio de fármacos oncológicos (tarea concreta no especificada).
- Codificación de representaciones químicas y texto relacionado con moléculas, heredada del preentrenamiento ChemBERTa.
- Inferencia mediante la pipeline text-classification de transformers.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación de compuestos candidatos en cribado oncológico: el modelo puede puntuar descripciones o representaciones de moléculas para priorizar candidatos en fases tempranas de descubrimiento de fármacos, aprovechando su preentrenamiento químico.
- Filtrado de literatura científica: clasificación automática de resúmenes o fragmentos de artículos sobre oncología para etiquetar relevancia o categoría terapéutica.
- Anotación de bases de datos de fármacos: etiquetado semiautomático de registros de medicamentos oncológicos según propiedades o clases, reduciendo el trabajo manual de curación.
- Priorización de ensayos clínicos: clasificación de descripciones de ensayos para agruparlos por tipo de fármaco o indicación oncológica.
- Análisis de patentes farmacéuticas: clasificación de documentos de patentes para detectar compuestos oncológicos relevantes en pipelines de vigilancia tecnológica.
- Integración en pipelines de investigación reproducibles: al ser un modelo pequeño (92M parámetros) y con licencia MIT, puede desplegarse en entornos de laboratorio con recursos limitados para tareas de clasificación por lotes.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor durante el entrenamiento (evaluación interna, no benchmarks estándar):

| Época | Pérdida de validación | ROC AUC |
|---|---|---|
| 1 | 1,3387 | 0,6394 |
| 2 | 1,3144 | 0,6614 |
| 3 | 1,3358 | 0,6889 |
| 4 | 1,4503 | 0,6859 |
| 5 | 1,5574 | 0,6871 |

Resultado final en el conjunto de evaluación: pérdida 1,5574 y ROC AUC 0,6871. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (92M parámetros × 4 bytes), alrededor de 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problemas.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (pipeline text-classification), TorchServe, ONNX Runtime; no hay versiones GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncology-drug-ai-v1 | 92,1M | no disponible | ROC AUC 0,6871 (eval. interna) | MIT | Hugging Face |
| DeepChem/ChemBERTa-100M-MLM | ~100M | no disponible | no disponible | no disponible | Hugging Face |
| ChemBERTa-2 (base) | ~77M–110M | no disponible | no disponible | no disponible | Hugging Face |
| RoBERTa-base | 125M | 512 tokens | benchmarks GLUE públicos | MIT | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoría; no se dispone de datos de benchmarks comparables para los modelos químicos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es desconocido y la model card está generada automáticamente con secciones "More information needed", lo que impide evaluar la validez y el sesgo de los datos.
- ROC AUC de 0,6871 es un rendimiento moderado; no es adecuado para decisiones clínicas ni para uso en producción sin validación adicional.
- Riesgo de alucinación y de clasificaciones erróneas en dominios fuera del entrenamiento; no se documentan límites de confianza.
- No se especifican idiomas soportados; el preentrenamiento de ChemBERTa se basa en texto químico en inglés, por lo que el rendimiento en castellano es incierto.
- La licencia MIT permite uso comercial, pero la ausencia de documentación sobre el dataset y la tarea impide garantizar el cumplimiento regulatorio en contextos sanitarios.
- El tamaño del repositorio (14,7 GB) es desproporcionado para un modelo de 92M parámetros, lo que sugiere la inclusión de artefactos de entrenamiento no documentados.
- No hay versiones cuantizadas ni soporte documentado para despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/MasterrTmml/oncology-drug-ai-v1
- Modelo base: https://huggingface.co/DeepChem/ChemBERTa-100M-MLM
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
