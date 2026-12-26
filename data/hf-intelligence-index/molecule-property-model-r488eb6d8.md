# hf-intelligence-index/molecule-property-model-r488eb6d8

## Resumen
El modelo `molecule-property-model-r488eb6d8` es un ajuste fino de ChemBERTa-100M-MLM (arquitectura RoBERTa originalmente preentrenada sobre cadenas SMILES) orientado a regresión de una única propiedad molecular sobre moléculas tipo fármaco. Lo publica la organizacion `hf-intelligence-index` el 26 de diciembre de 2026 bajo licencia Apache-2.0, con 92,1 millones de parámetros y un tamaño de repositorio de 0,4 GB.

El objetivo declarado es ordenar moléculas por el valor predicho de una propiedad en series químicas nuevas, es decir, con scaffolds no vistos durante el entrenamiento, lo que lo sitúa en el ámbito de la extrapolación estructural y el descubrimiento temprano de fármacos. Su relevancia práctica es acotada: la model card no especifica qué propiedad concreta predice, no documenta el conjunto de entrenamiento, el proceso de ajuste ni métricas de rendimiento, y el repositorio tiene 0 descargas y 0 likes. Debe tratarse, por tanto, como un artefacto experimental pendiente de validación antes de cualquier uso en producción.

La interfaz es estándar: entrada de SMILES canónicos generados con RDKit, tokenización con `max_length=128`, y salida de un escalar en `logits` con forma `(batch, 1)`. Se carga con `transformers` en safetensors, sin código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), base DeepChem/ChemBERTa-100M-MLM |
| Parametros totales | 92.127.745 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible; la model card recomienda `max_length=128` tokens SMILES |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors, normalmente FP32/FP16) |
| Idiomas soportados | no disponible (entrada de caracteres SMILES, no lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `DeepChem/ChemBERTa-100M-MLM`, un transformer encoder de estilo RoBERTa con aproximadamente 100 millones de parámetros preentrenado con modelado de lenguaje enmascarado sobre cadenas SMILES de compuestos químicos. Sobre esa base se ha realizado un ajuste fino supervisado para regresión de una única propiedad: la cabeza de clasificación (`AutoModelForSequenceClassification`) emite un escalar por molécula en lugar de logits de clase. La model card describe explícitamente el objetivo de extrapolación de scaffold, indicando que la intención es generalizar a series químicas con scaffolds no presentes en los datos de entrenamiento.

No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, hiperparámetros del ajuste, uso de validación cruzada por scaffold, ni técnicas de optimización como RLHF o DPO (no aplicables en un problema de regresión). Tampoco se documentan innovaciones técnicas adicionales ni mecanismos de decodificación especiales.

## Capacidades
- Regresión de una propiedad molecular escalar a partir de SMILES canónicos de RDKit.
- Ranking de moléculas por el valor predicho de la propiedad dentro de una serie química.
- Generalización declarada a scaffolds no vistos en entrenamiento (extrapolación estructural).
- Procesamiento por lotes con tokenización y padding estándar de `transformers`.
- Carga sin código remoto, compatible con `text-embeddings-inference` y endpoints compatibles según las etiquetas del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso
- Filtrado temprano en cribado virtual: puntuar una librería de compuestos representados como SMILES canónicos y ordenar los candidatos por el valor predicho, para priorizar qué moléculas pasar a síntesis o a ensayos bioquímicos.
- Priorización en descubrimiento de fármacos sobre series nuevas: aprovechar la intención explícita de extrapolación de scaffold para ordenar compuestos de series químicas distintas de las empleadas en el entrenamiento.
- Puntuación por lotes en pipelines de quimioinformática: integrar el modelo en un flujo que convierte estructuras con RDKit a SMILES canónicos y llama al modelo con `padding=True` y `max_length=128`.
- Modelo base para reajuste específico del cliente: al estar bajo Apache-2.0, puede usarse como punto de partida para ajustar sobre datos propietarios de una propiedad concreta (ADMET, solubilidad, toxicidad) cuando la propiedad del modelo original no coincida con la del dominio propio.
- Selección de candidatos en estudios de relación estructura-actividad (SAR): usar los valores regresados como variable continua para agrupar y ordenar conos de analogía dentro de una familia química.
- Servicio de inferencia ligero: por su tamaño de 0,4 GB y la compatibilidad con endpoints estándar de Hugging Face, puede desplegarse como microservicio interno de puntuación de moléculas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de regresión (por ejemplo MAE, RMSE, R2, tau de Kendall) ni comparaciones con baseline, por lo que no es posible evaluar cuantitativamente su calidad predictiva.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 92,1 millones de parámetros, la estimación orientativa es de aproximadamente 0,4 GB en FP32 y alrededor de 0,2 GB en FP16/BF16, más el buffer de activaciones para lotes con `max_length=128`.
- GPU recomendadas: no disponible en la documentación. Por tamaño, cabe en cualquier GPU con 2 GB o más de VRAM, incluidas tarjetas de consumo como RTX 3060, RTX 4060 o superiores, y en GPU de datacenter (A100, H100, L40S).
- Cabe en GPU de consumo: sí, es presumible dado el tamaño reducido del peso, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification`; etiquetado como compatible con `text-embeddings-inference` y `endpoints_compatible` en el Hub. No hay confirmación de que existan pesos GGUF o de compatibilidad nativa con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
La model card no ofrece una comparativa de rendimiento, por lo que la tabla siguiente recoge únicamente características verificables y marca como no disponible cualquier dato de calidad.

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molecule-property-model-r488eb6d8 | 92.127.745 | no disponible (uso a 128 tokens SMILES) | Regresion de propiedad molecular | Apache-2.0 | Hugging Face, 0 descargas |
| DeepChem/ChemBERTa-100M-MLM | ~100 M | no disponible | MLM sobre SMILES (preentrenamiento) | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos de regresion molecular | no disponible | no disponible | Regresion de propiedades | no disponible | no disponible |

No se ha aportado información sobre otros modelos comparables de la misma categoría (por ejemplo, ajustes de ChemBERTa sobre conjuntos de datos concretos) ni sobre sus resultados.

## Limitaciones y advertencias
- Propiedad objetivo no especificada: la model card no indica qué propiedad molecular se predice, lo que impide saber si las salidas tienen sentido físico para un uso concreto.
- Sin métricas de validación: no se reportan MAE, RMSE, R2 ni correlaciones, de modo que no hay evidencia publicada de calidad predictiva.
- Riesgo de extrapolación no verificada: aunque el modelo se presenta como "scaffold-extrapolating", no hay evaluación publicada que lo demuestre.
- Riesgo de alucinación numérica: como regresor, puede producir rangos de valores arbitrarios o fuera de la escala física real de la propiedad; no incorpora mecanismos de confianza ni de rechazo.
- Dependencia del preprocesado: la entrada debe ser SMILES canónicos de RDKit; SMILES no canónicos o malformed pueden degradar la predicción sin aviso.
- Idioma y formato: no hay capacidades multilingües; la entrada se limita a cadenas SMILES, con la truncación a 128 tokens recomendada por el autor.
- Sesgos: no se documenta la composición del dataset de ajuste; posibles sesgos por sobreéster de clases químicas mayoritarias.
- Licencia: Apache-2.0 permite uso comercial y modificación con las obligaciones estándar de atribución y aviso de modificaciones; no se documenta patente ni cláusula adicional.
- Madurez del artefacto: 0 descargas, 0 likes y actualizado tres días después de su creación; no se recomienda su uso en producción sin validación independiente.
- Repositorio: ID de tipo índice automático (`hf-intelligence-index/...r488eb6d8`), lo que sugiere un artefacto generado por proceso automatizado sin revisión pública.

## Enlaces
- Hugging Face: https://huggingface.co/hf-intelligence-index/molecule-property-model-r488eb6d8
- Modelo base: https://huggingface.co/DeepChem/ChemBERTa-100M-MLM
- Paper de ChemBERTa (referencia del modelo base): https://arxiv.org/abs/2010.09885 (no enlazado en la información proporcionada; verificar disponibilidad)
- Repositorio DeepChem: https://github.com/deepchem/deepchem (no enlazado en la información proporcionada; verificar disponibilidad)
