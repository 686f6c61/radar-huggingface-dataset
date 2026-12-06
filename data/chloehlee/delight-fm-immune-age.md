# chloehlee/delight-fm-immune-age

## Resumen

DELIGHT-FM Immune Age es un modelo de regresión de edad biológica a partir de expresión génica de célula única, desarrollado por chloehlee como parte de la familia DELIGHT-FM. Se trata de un ajuste fino (fine-tuning) del modelo base DELIGHT-FM Immune, al que se le ha añadido una cabeza de regresión entrenada para predecir log2(PCW), una medida transformada de edad gestacional o cronológica según la convención del autor. El modelo resuelve el problema de estimar edad a partir de perfiles transcriptómicos de células inmunes y de simular perturbaciones génicas y de regulones para observar cómo cambia la edad predicha.

La arquitectura se etiqueta como `geneformer_mamba`, una combinación de tokenización tipo Geneformer con capas de espacio de estados Mamba, orientada a extraer representaciones de secuencias de genes. El modelo tiene 8.787.713 parámetros totales, una longitud de contexto de 2048 tokens génicos y utiliza 18.253 características génicas de referencia. Es relevante para investigadores en biología computacional que necesitan un modelo compacto, reproducible y con licencia permisiva para tareas de envejecimiento celular y análisis de perturbaciones in silico.

El paquete incluye la cabeza de regresión ya ajustada, los recursos de preprocesamiento y cuadernos de inferencia y perturbación. Está publicado bajo licencia Apache 2.0 y su uso requiere ejecutar código personalizado con `trust_remote_code=True`, así como un entorno con extensiones Mamba compiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (tokenizacion tipo Geneformer con capas Mamba) |
| Parametros totales | 8.787.713 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens génicos |
| Tipos de cuantizacion | no disponible (inferencia documentada en float32) |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Caracteristicas de entrada | 18.253 genes de referencia |
| Cabeza de salida | regresion de un unico valor: log2(PCW) |
| Epoca base seleccionada | 3.5 |
| Celdas de entrenamiento | 175.031 |
| Celdas de validacion/test | 36.586 |
| Modelo base | chloehlee/delight-fm-immune |

## Arquitectura y entrenamiento

El modelo parte de DELIGHT-FM Immune, un backbone de tipo geneformer_mamba que procesa secuencias de tokens génicos con identificadores de gen, valores de expresión log-normalizada con z-score por gen recortados a ±5 y máscaras de genes altamente variables (HVG) alineadas. El pretraining del modelo fundacional combina modelado enmascarado de genes con supervisión auxiliar de clúster celular, tipo celular amplio, escala de edad aprendida y cabezas adversarias de lote y dominio. Sobre ese backbone, este repositorio añade una cabeza de regresión ajustada de forma separada para predecir log2(PCW).

El entrenamiento del modelo de edad utiliza las 175.031 células del subconjunto de entrenamiento y se valida sobre 36.586 células. La selección del checkpoint maximizó la media de tres métricas: macro F1 de clúster, macro F1 de localización y correlación de Pearson de edad, excluyendo tareas de clase única. El autor advierte que los resultados son de selección sobre validación y que el subconjunto de test original participó en la selección del modelo. La inferencia se documenta en float32 con autocast y TF32 desactivados, y las perturbaciones eliminan tokens alineados, valores de expresión y máscaras HVG de forma consistente.

## Capacidades

- Predicción de edad biológica: genera un valor escalar log2(PCW) por célula, convertible a escala lineal mediante `2**prediccion`.
- Extracción de características: pipeline `feature-extraction` sobre secuencias de expresión génica de célula única.
- Perturbación génica in silico: eliminación de genes individuales para medir el delta de edad predicha.
- Perturbación de regulones: eliminación conjunta de genes diana mapeados de un eRegulon SCENIC+ y, opcionalmente, de su factor de transcripción.
- Análisis de programas reguladores: recursos de regulones inmunes reconstruidos con SCENIC+, con nombres específicos por signo y mapeo de cobertura de tokens.
- Reproducibilidad verificable: cuadernos que comprueban orden de células, entradas, código, recursos y pesos frente a una línea base inmutable.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo especializado en biología computacional.

## Casos de uso

- Predicción de edad en cohortes de células inmunes: dado un conjunto de perfiles scRNA-seq de células inmunes humanas, el modelo estima log2(PCW) por célula, útil para estudios de envejecimiento inmunitario y comparación entre donantes.
- Análisis de perturbaciones génicas in silico: eliminar un gen concreto y medir el cambio en la edad predicha permite priorizar genes candidatos con posible efecto sobre el envejecimiento celular antes de validación experimental.
- Estudio de regulones SCENIC+: el cuaderno incluido permite eliminar conjuntamente las dianas de un eRegulon y su factor de transcripción, evaluando el impacto de programas reguladores completos sobre la edad predicha.
- Selección de dianas terapéuticas: los deltas de edad predicha (positivos indican mayor edad, negativos menor edad) sirven como cribado computacional de dianas relacionadas con senescencia o rejuvenecimiento.
- Integración en pipelines de biología computacional: al ser un modelo compacto de 8,8 millones de parámetros y licencia Apache 2.0, puede desplegarse en entornos de investigación con GPU modesta y ejecutarse por lotes sobre miles de células.
- Reproducción de experimentos publicados: los cuadernos y metadatos de selección permiten replicar los resultados del autor con una línea base fija, útil para auditoría metodológica o docencia.
- Benchmarking de modelos de célula única: sirve como referencia de regresión de edad para comparar con otros modelos fundacionales de expresión génica en tareas de envejecimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de selección (macro F1 de clúster, macro F1 de localización y correlación de Pearson de edad) cuyos valores concretos se remiten a `metadata/selection.json`, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,8 millones de parámetros en float32 el peso de los pesos ronda los 35 MB, por lo que la VRAM vendrá dominada por activaciones y el contexto de 2048 tokens.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con soporte CUDA 11.8 y extensiones Mamba compiladas debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas consumer con suficiente VRAM para el lote y el contexto, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, junto con el stack PyTorch/CUDA 11.8 y extensiones Mamba compiladas descritas en `requirements.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: Python 3.10, PyTorch con CUDA 11.8, inferencia en float32 con autocast y TF32 desactivados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Immune Age | 8.787.713 | 2048 tokens génicos | Regresión de edad en células inmunes | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum Age | no disponible | 2048 tokens génicos (familia) | Regresión de edad en íleon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-colon Age | no disponible | 2048 tokens génicos (familia) | Regresión de edad en colon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal Age | no disponible | 2048 tokens génicos (familia) | Regresión de edad en estroma | Apache 2.0 | Hugging Face |

Las alternativas directas son los modelos de edad de la misma familia, especializados por tejido. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente.
- Los resultados son de selección sobre validación y el subconjunto de test original participó en la selección del modelo, por lo que las métricas pueden estar optimistas.
- Para nuevas tareas downstream se recomienda usar particiones disjuntas por donante y evaluar la generalización de forma independiente.
- Requiere datos de expresión scRNA-seq de tejido humano emparejado con las estadísticas de referencia y los ficheros de tokenización de `resources/`; usar otras estadísticas invalida las predicciones.
- No se debe sustituir el backbone fundacional ni reajustar la cabeza de edad entre trabajos de perturbación.
- La conversión a escala lineal debe hacerse con `2**prediccion` sin restar uno.
- El uso requiere `trust_remote_code=True` y revisar el código Python personalizado antes de habilitarlo.
- El sufijo de signo de los eRegulones SCENIC+ identifica programas reconstruidos y no se usa para invertir una eliminación en sobreexpresión.
- No hay información sobre sesgos de población, ya que la composición del dataset de entrenamiento no se detalla más allá del número de células.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de extrapolación fuera de la distribución de tejido y tipo celular de entrenamiento.
- Licencia Apache 2.0 para pesos y código de liberación; los recursos de referencia y dependencias mantienen sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-immune-age
- Modelo base DELIGHT-FM Immune: https://huggingface.co/chloehlee/delight-fm-immune
- DELIGHT-FM fundacional: https://huggingface.co/chloehlee/delight-fm
- DELIGHT-FM Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- DELIGHT-FM Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- DELIGHT-FM Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- Repositorio de código: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
