# jasonwei1002/TALE

## Resumen

TALE (Two-stage Alignment Learning for ECG) es un modelo multimodal de representacion de electrocardiogramas desarrollado por Guodao Zhang, Cunnan Wei y colaboradores, publicado en IEEE Transactions on Multimedia. El modelo combina un codificador ViT-S de 12 derivaciones con el codificador de texto MedCPT-Query-Encoder, y se entrena en dos fases: un preentrenamiento autosupervisado tipo JEPA sobre MIMIC-IV-ECG y una alineacion contrastiva ECG-texto con los informes clinicos asociados.

El objetivo es construir representaciones generalizables de ECG que permitan clasificacion zero-shot de diagnosticos cardiacos y transferencia eficiente a tareas downstream mediante linear probing. A diferencia de los modelos de lenguaje generalistas, TALE es un modelo especializado en senal biomedica: recibe una senal de 12 derivaciones a 500 Hz durante 10 segundos (tensor de 12 x 5000) y produce embeddings alineados con el espacio semantico de los informes medicos.

Es relevante para investigacion en representacion de senales medicas y modelos ECG-lenguaje, no como dispositivo medico. El repositorio ocupa 0.7 GB y distribuye tres checkpoints con licencia MIT, lo que facilita su reutilizacion en experimentos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S (codificador ECG) + MedCPT-Query-Encoder (texto), alineacion contrastiva multimodal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 12 x 5000 muestras (10 s a 500 Hz) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en punto flotante .pth/.pt) |
| Idiomas soportados | no disponible (el componente de texto procesa informes en ingles de MIMIC-IV-ECG) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (.pth para el modelo completo y el codificador ECG; .pt para el checkpoint JEPA de etapa 1) |

## Arquitectura y entrenamiento

TALE se estructura en dos etapas. La etapa 1 entrena un codificador ViT-S sobre ECG de 12 derivaciones con un esquema Joint Embedding Predictive Architecture (JEPA): se enmascaran parches de la senal y se predice su representacion en espacio latente, con un predictor y un codificador objetivo con media movil exponencial (EMA). El checkpoint de esta etapa (`jepa_vit_small_stage1.pt`, 129 MB) incluye encoder, predictor, target encoder, configuracion y el AUC de la sonda de evaluacion.

La etapa 2 alinea el codificador ECG con el codificador de texto MedCPT-Query-Encoder usando los informes de MIMIC-IV-ECG. La perdida contrastiva emplea el solapamiento de Jaccard entre etiquetas diagnosticas para dividir los pares del batch en positivos, negativos suaves con peso reducido y negativos duros. Se anaden una perdida de autoconsistencia unimodal y una perdida a nivel de token que alinea palabras del informe con parches temporales del ECG, lo que aporta granularidad fina entre hallazgos textuales y segmentos de la senal. El modelo completo se serializa como `ECGCLIP` (encoder ECG, encoder de texto y cabezas de proyeccion).

El preprocesado es estricto: normalizacion min-max por registro a [0, 1] y orden de derivaciones de MIMIC-IV-ECG (I, II, III, aVR, aVF, aVL, V1-V6), con intercambio aVL/aVF para conjuntos en orden estandar. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Extraccion de representaciones de ECG de 12 derivaciones a 500 Hz y 10 segundos de duracion.
- Clasificacion zero-shot de diagnosticos cardiacos mediante similitud entre embeddings de ECG y texto.
- Linear probing sobre el codificador ECG congelado para tareas downstream.
- Alineacion ECG-texto a nivel de token, que permite relacionar palabras de informes con parches temporales de la senal.
- Procesamiento de informes clinicos en ingles a traves del codificador MedCPT.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion, no un LLM generativo.
- No dispone de modo thinking, vision general ni audio; su modalidad es exclusivamente ECG y texto asociado.

## Casos de uso

- Clasificacion zero-shot de patologias en ECG: el modelo compara el embedding de una senal con descripciones textuales de diagnosticos, sin necesidad de reentrenar, gracias a la alineacion contrastiva de la etapa 2.
- Investigacion en representacion de senales medicas: el checkpoint JEPA de etapa 1 sirve como inicializacion para nuevos preentrenamientos o para estudiar el efecto del enmascaramiento latente en ECG.
- Linear probing y evaluacion de transferencia: el codificador ECG de 71 MB permite extraer caracteristicas y entrenar clasificadores lineales ligeros sobre seis conjuntos de test downstream.
- Recuperacion cruzada ECG-informe: los embeddings alineados posibilitan buscar informes compatibles con una senal o viceversa, util en sistemas de apoyo a la anotacion.
- Analisis de granularidad temporal: la perdida a nivel de token facilita estudiar que segmentos de la senal se asocian con terminos concretos del informe.
- Reproducibilidad academica: los scripts de `zeroshot_bootstrap.py` y `linear_probe.py` permiten replicar los experimentos del paper con los checkpoints publicados.
- Prototipado de pipelines de triaje no clinico: como componente de investigacion en sistemas que priorizan ECG para revision humana, nunca para decision medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion sobre seis conjuntos de test downstream y un `probe_auc` en el checkpoint de etapa 1, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni metricas equivalentes, que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo pesa 512 MB en punto flotante; en FP32 requiere aproximadamente 1-2 GB de VRAM incluyendo activaciones para un batch pequeno. El codificador ECG solo (71 MB) cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia del modelo completo; RTX 3060, RTX 4090, A100 o H100 para entrenamiento y linear probing a mayor escala.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con 4 GB o mas.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante los scripts PyTorch del repositorio oficial (`zeroshot_bootstrap.py`, `extract_features.py`, `linear_probe.py`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Modalidad | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TALE | ECG 12 derivaciones + texto | ViT-S + MedCPT, JEPA + contrastivo | 12 x 5000 (10 s a 500 Hz) | MIT | Hugging Face + GitHub |
| Modelos ECG-lenguaje tipo ECG-CLIP | ECG + texto | ViT + encoder de texto, contrastivo | variable segun implementacion | no disponible | no disponible |
| Codificadores ECG autosupervisados (p. ej. basados en enmascaramiento) | solo ECG | Transformer / CNN | variable | variable | no disponible |

No se dispone en la informacion proporcionada de resultados numericos comparativos con alternativas concretas, por lo que la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- No es un dispositivo medico: la model card prohibe explicitamente su uso para decisiones clinicas.
- Uso previsto exclusivamente de investigacion en representacion de ECG y modelos ECG-lenguaje.
- Entrada rigida: requiere 12 derivaciones a 500 Hz durante 10 segundos con normalizacion min-max y orden de derivaciones especifico; desviarse del preprocesado invalida las predicciones.
- Dependencia del dominio de MIMIC-IV-ECG: los sesgos de la poblacion y de los informes de ese corpus pueden trasladarse al modelo.
- Idioma del componente de texto limitado a ingles (informes de MIMIC-IV-ECG); no se documenta soporte multilingue.
- Riesgo de alucinacion en la recuperacion texto-ECG: la similitud entre embeddings no garantiza correspondencia clinica real.
- Sin datos publicados de benchmarks ni de calibracion, lo que dificulta evaluar su robustez en produccion.
- No soporta tareas generativas ni agenticas; no debe presentarse como LLM.
- Aunque la licencia es MIT, el uso comercial requeriria validacion adicional por tratarse de datos medicos y de un modelo no validado clinicamente.

## Enlaces

- Hugging Face: https://huggingface.co/jasonwei1002/TALE
- Repositorio de codigo: https://github.com/jasonwei1002/TALE
- Paper: "Predictive Pretraining and Multi-Granularity ECG-Language Alignment for Generalizable ECG Interpretation", IEEE Transactions on Multimedia, 2026 (aceptado)
- Codificador de texto MedCPT-Query-Encoder: no disponible enlace directo en la informacion proporcionada
- Dataset MIMIC-IV-ECG: no disponible enlace directo en la informacion proporcionada
