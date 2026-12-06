# chloehlee/delight-fm-stromal-age

## Resumen

DELIGHT-FM Stromal Age es un modelo de regresión de edad cronológica a partir de expresión génica de célula única en tejido estromal humano. Lo publica chloehlee como parte de la familia DELIGHT-FM, un conjunto de modelos de fundación para biología computacional construidos sobre una arquitectura Mamba adaptada a datos de scRNA-seq. El modelo predice log2(PCW), es decir, el logaritmo en base 2 de las semanas postconcepción, a partir de perfiles de expresión génica normalizados y tokenizados.

El modelo parte del backbone de fundación chloehlee/delight-fm-stromal, que fue preentrenado con modelado enmascarado de genes, supervisión auxiliar de clústeres celulares y escala de edad, y cabezas adversarias de lote y dominio. Sobre ese backbone se ha ajustado una cabeza de regresión de salida única. El paquete incluye pesos, código de inferencia, recursos de preprocesamiento y cuadernos de tutorial para predicción de edad y perturbaciones génicas o de regulones SCENIC+.

Con 20.852.225 parámetros y una longitud de contexto de 2048 tokens (uno por gen), es un modelo compacto orientado a feature extraction y análisis biológico más que a generación de texto. Su relevancia actual radica en la creciente línea de modelos de fundación para célula única y en la posibilidad de simular perturbaciones in silico sobre la edad del tejido estromal con un modelo reproducible y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (Mamba adaptada a tokens de gen, con cabeza de regresión) |
| Parametros totales | 20.852.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (un token por gen) |
| Tipos de cuantizacion | no disponible (inferencia en float32 con autocast/TF32 desactivado) |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es geneformer_mamba, una variante de Mamba (modelo de espacio de estados selectivo) adaptada al dominio de expresión génica de célula única. Cada gen se representa como un token y se le asocia un valor float32 de expresión log-normalizada y z-scored, recortado a ±5, junto con una máscara de genes altamente variables (HVG). El vocabulario de referencia cubre 18.253 features génicas y la longitud de contexto es de 2048 tokens.

El backbone de fundación se preentrenó combinando modelado enmascarado de genes con supervisión auxiliar de clúster celular, tipo celular amplio y escala de edad aprendida, además de cabezas adversarias de lote y dominio para mitigar el efecto de batch. El subconjunto de entrenamiento empleado para esta variante estromal comprende 206.814 células, con 60.323 células de validación y test. Sobre ese backbone se ajustó una cabeza de regresión lineal de salida única que predice log2(PCW). La época de fundación seleccionada es la 6.5. La selección de modelo maximizó la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson con la edad, excluyendo tareas de clase única.

## Capacidades

- Predicción de edad cronológica en tejido estromal humano a partir de perfiles de expresión de célula única, en escala log2(PCW).
- Extracción de representaciones (feature extraction) de células individuales mediante el backbone de fundación.
- Simulación de perturbaciones génicas in silico: eliminación de tokens de genes concretos y recálculo de la edad predicha.
- Simulación de perturbaciones de regulones SCENIC+: eliminación conjunta de los genes diana mapeados de un eRegulón y, opcionalmente, del factor de transcripción asociado.
- Análisis de dirección del efecto: deltas positivos implican mayor edad predicha y deltas negativos, menor edad predicha.
- Integración con el ecosistema transformers mediante AutoModelForSequenceClassification con trust_remote_code.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; su ámbito es exclusivamente biológico.

## Casos de uso

- Predicción de edad de tejido estromal en cohortes de scRNA-seq: se cargan los perfiles normalizados, se aplica el preprocesador con las estadísticas de referencia de resources/ y se obtiene log2(PCW) por célula, útil para estudios de envejecimiento.
- Análisis de envejecimiento diferencial por donante o condición: comparar la edad predicha entre grupos experimentales permite detectar desplazamientos de edad asociados a enfermedad o tratamiento, siempre con particiones disjuntas por donante.
- Simulación de knockouts génicos in silico: eliminar el token de un gen de interés y medir el cambio en la edad predicha para priorizar candidatos en experimentos de validación.
- Priorización de regulones SCENIC+ relacionados con la edad: el paquete incluye resources/regulons.tsv con regulones reconstruidos de células estromales, lo que permite evaluar qué programas regulatorios desplazan la edad predicha al eliminarse.
- Generación de features para modelos downstream: usar el backbone como extractor de embeddings celulares para clasificación de subtipos estromales o integración de datos.
- Control de calidad y armonización de lotes: las cabezas adversarias del backbone permiten obtener representaciones menos sensibles al batch, útiles para comparar muestras procesadas en momentos distintos.
- Reproducción de análisis de envejecimiento en pipelines bioinformáticos: los cuadernos y el repositorio ChloeHJ/delight_fm_v1 documentan el flujo completo con pesos inmutables y baseline verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la selección se basó en la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson con la edad, y remite a metadata/selection.json para los valores por componente, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (20,85 M de parámetros, aproximadamente 83 MB en float32); el cuello de botella real es la compilación de las extensiones Mamba, no la memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA 11.8; el entorno probado usa PyTorch con CUDA 11.8 y extensiones Mamba compiladas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con CUDA; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: transformers con trust_remote_code=True y AutoModelForSequenceClassification; requiere Python 3.10 y las dependencias de requirements.txt; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia se ejecuta en float32 con autocast/TF32 desactivado por motivos de reproducibilidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Stromal Age (este) | 20,85 M | 2048 tokens | Regresión de edad en estroma | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum Age | no disponible | no disponible | Regresión de edad en íleon epitelial | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-colon Age | no disponible | no disponible | Regresión de edad en colon epitelial | Apache 2.0 | Hugging Face |
| DELIGHT-FM Immune Age | no disponible | no disponible | Regresión de edad en tejido inmune | Apache 2.0 | Hugging Face |

Las alternativas comparables más directas son las otras variantes de edad de la misma familia DELIGHT-FM, cada una especializada en un tejido distinto. No se dispone de datos de benchmarks ni de parámetros de las variantes companion en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo es válido para tejido estromal humano; usar perfiles de otros tejidos o especies no está soportado.
- Requiere el preprocesador y las estadísticas de referencia exactas de resources/; sustituir el backbone de fundación o reajustar la cabeza de edad invalida los resultados.
- La conversión de la predicción es 2**prediction sin restar uno; aplicar una transformación incorrecta produce edades erróneas.
- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente.
- El subconjunto de test original participó en la selección de modelo, por lo que las métricas reportadas están sesgadas hacia la validación; se recomienda usar particiones disjuntas por donante para nuevas tareas.
- Riesgo de alucinación en sentido biológico: el modelo puede producir predicciones plausibles pero incorrectas en células fuera de la distribución de entrenamiento.
- Sesgos potenciales derivados de la composición del dataset de entrenamiento (206.814 células) y de la supervisión auxiliar de clúster y localización; no se documenta análisis de sesgo por etnia, sexo o edad.
- La licencia Apache 2.0 cubre el código y los pesos, pero los recursos de referencia y dependencias conservan sus términos originales (ver docs/THIRD_PARTY_NOTICES.md).
- Requiere trust_remote_code=True, lo que implica ejecutar código Python personalizado; conviene revisarlo antes de habilitarlo.
- No soporta cuantización documentada ni despliegue en motores de inferencia estándar de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-stromal-age
- Modelo base estromal: https://huggingface.co/chloehlee/delight-fm-stromal
- DELIGHT-FM fundación: https://huggingface.co/chloehlee/delight-fm
- Variante Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- Variante Epi-ileum Age: https://huggingface.co/chloehlee/delight-fm-epi-ileum-age
- Variante Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Variante Epi-colon Age: https://huggingface.co/chloehlee/delight-fm-epi-colon-age
- Variante Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Variante Immune Age: https://huggingface.co/chloehlee/delight-fm-immune-age
- Repositorio de código y flujos de trabajo: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
