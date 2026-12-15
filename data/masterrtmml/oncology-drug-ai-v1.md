# MasterrTmml/oncology-drug-ai-v1

## Resumen

`oncology-drug-ai-v1` es un modelo de clasificación de texto basado en RoBERTa, publicado por el usuario MasterrTmml en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo quimiolingüístico DeepChem/ChemBERTa-100M-MLM, orientado según su nombre a tareas relacionadas con fármacos oncológicos. El modelo cuenta con 92.128.514 parámetros y se distribuye en formato safetensors bajo licencia MIT.

El modelo resuelve una tarea de clasificación binaria o multiclase sobre representaciones textuales de compuestos químicos o información farmacológica, aunque la model card no detalla la naturaleza exacta de las etiquetas ni del conjunto de datos de entrenamiento. Su relevancia radica en que aplica un modelo de lenguaje químico preentrenado (ChemBERTa) a un dominio sanitario especializado, lo que puede interesar a equipos de quimioinformática y descubrimiento de fármacos que necesiten clasificadores ligeros y desplegables.

El rendimiento declarado es modesto: un ROC AUC de 0,6738 en el conjunto de evaluación, con una pérdida de validación de 0,7860 tras 5 épocas. La documentación es mínima (la model card está generada automáticamente y contiene múltiples secciones "More information needed"), por lo que muchos detalles técnicos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, base de ChemBERTa-100M-MLM) |
| Parametros totales | 92.128.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DeepChem/ChemBERTa-100M-MLM, un transformer encoder de tipo RoBERTa preentrenado con enmascaramiento de tokens (MLM) sobre representaciones SMILES de compuestos químicos. La arquitectura subyacente es, por tanto, un encoder RoBERTa de aproximadamente 92 millones de parámetros, adecuado para tareas de clasificación y extracción de representaciones, no para generación autoregresiva.

El entrenamiento se realizó con el Trainer de Hugging Face durante 5 épocas, con learning rate de 5e-05, batch size de entrenamiento de 32, batch size de evaluación de 8, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, y scheduler lineal. No se especifica el conjunto de datos utilizado ("unknown dataset" según la model card), ni el número de tokens de entrenamiento, ni si hubo técnicas de regularización adicionales. La evolución del entrenamiento muestra sobreajuste a partir de la época 3: la pérdida de entrenamiento baja de 0,6936 a 0,4301 mientras la pérdida de validación sube de 0,6718 a 0,7860.

## Capacidades

- Clasificación de texto sobre representaciones de compuestos químicos o información farmacológica (tarea principal declarada en el pipeline `text-classification`).
- Extracción de embeddings de moléculas en formato SMILES mediante el encoder subyacente.
- Ajuste fino adicional sobre el modelo base ChemBERTa-100M-MLM.
- No se declara soporte de tool calling, function calling ni agentes.
- No se declara soporte multilingüe ni capacidades de visión, audio o modo de razonamiento.
- No se declara generación de texto (el modelo es un encoder de clasificación, no un modelo generativo).

## Casos de uso

- Cribado de compuestos oncológicos: el modelo puede clasificar representaciones SMILES o descripciones textuales de moléculas para priorizar candidatos en fases tempranas de descubrimiento de fármacos, aprovechando el preentrenamiento químico de ChemBERTa.
- Clasificación de literatura farmacológica: etiquetado automático de resúmenes o fichas técnicas de fármacos oncológicos en categorías predefinidas, si el conjunto de entrenamiento así lo contempla.
- Filtrado de candidatos en pipelines de quimioinformática: integración como paso de clasificación en un flujo que descarte compuestos con baja probabilidad de actividad oncológica antes de simulaciones más costosas.
- Análisis de toxicidad o propiedades ADMET (si el fine-tuning se orientó a ello): clasificación binaria de compuestos según propiedades farmacocinéticas, aunque la model card no confirma esta aplicación.
- Extracción de características para modelos downstream: uso del encoder para generar embeddings de moléculas que alimenten clasificadores o modelos de regresión adicionales.
- Prototipado académico en oncología computacional: base ligera (92 M de parámetros) para experimentos de clasificación con datasets pequeños, dado su bajo coste de inferencia.
- Análisis de patentes o bases de datos químicas: clasificación masiva de entradas textuales de compuestos para segmentación temática.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (no se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,7860 |
| ROC AUC | 0,6738 |

Evolución durante el entrenamiento:

| Epoca | Training Loss | Validation Loss | ROC AUC |
|---|---|---|---|
| 1 | 0,6936 | 0,6718 | 0,6162 |
| 2 | 0,6570 | 0,6683 | 0,6452 |
| 3 | 0,5999 | 0,6844 | 0,6724 |
| 4 | 0,5173 | 0,7156 | 0,6758 |
| 5 | 0,4301 | 0,7860 | 0,6738 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 370 MB para los pesos (92 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: aproximadamente 185 MB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer sin problemas, incluidas GPUs de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), ONNX Runtime, TorchScript; no se declara compatibilidad con vLLM, llama.cpp u Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncology-drug-ai-v1 | 92,1 M | no disponible | Clasificacion de texto (quimica/farmacos) | MIT | Hugging Face |
| DeepChem/ChemBERTa-100M-MLM | ~92 M | 512 tokens (tipico en RoBERTa base) | MLM sobre SMILES | MIT (segun repositorio DeepChem) | Hugging Face |
| ChemBERTa-2 (DeepChem) | 77 M / 46 M (segun variante) | 512 tokens | MLM / propiedades moleculares | MIT | Hugging Face |
| MolBERT | ~110 M | 512 tokens | MLM sobre SMILES | MIT | GitHub / Hugging Face |

La comparativa se basa en el modelo base declarado; no se dispone de datos de rendimiento comparativo del fine-tuning frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- ROC AUC de 0,6738: el rendimiento es modesto y probablemente insuficiente para uso clínico o regulatorio sin validación adicional.
- Sobreajuste evidente: la pérdida de validación aumenta a partir de la época 3 mientras la de entrenamiento sigue bajando; el modelo final (época 5) no es el mejor checkpoint en términos de generalización.
- Conjunto de datos de entrenamiento desconocido: la model card indica "unknown dataset", lo que impide evaluar sesgos, cobertura y representatividad.
- Documentación mínima: secciones de uso previsto, limitaciones y datos de entrenamiento marcadas como "More information needed".
- Sin información sobre idiomas soportados ni longitud de contexto efectiva.
- Riesgo de alucinación no aplica directamente (es un clasificador, no generativo), pero sí riesgo de clasificaciones erróneas en compuestos fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos.
- No apto para decisiones clínicas sin validación externa y sin conocer las etiquetas ni el dominio exacto de aplicación.
- El repositorio ocupa 2,9 GB, lo que sugiere la presencia de checkpoints intermedios u otros artefactos además de los pesos finales; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MasterrTmml/oncology-drug-ai-v1
- Modelo base ChemBERTa-100M-MLM: https://huggingface.co/DeepChem/ChemBERTa-100M-MLM
