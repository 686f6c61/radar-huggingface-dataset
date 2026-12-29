# multimolecule/esm2-15b

## Resumen
ESM-2-15B es la variante más grande del modelo de lenguaje de proteínas ESM-2, un encoder de tipo transformer entrenado con objetivo de modelado de lenguaje enmascarado (MLM) sobre secuencias de aminoácidos. El modelo original fue desarrollado por el equipo de Meta (Facebook Research) y publicado en el artículo *Evolutionary-scale prediction of atomic-level protein structure with a language model* (Science, 2022). Esta ficha corresponde a la implementación no oficial de la comunidad MultiMolecule, que ha portado los pesos al formato safetensors para su uso con la librería `multimolecule`. Según la model card, el equipo de MultiMolecule ha confirmado que las representaciones intermedias producidas coinciden con las de la implementación original.

Con 15.129.120.742 parámetros según los metadatos del Hub y un repositorio de 60,5 GB, ESM-2-15B es uno de los modelos de proteínas de mayor tamaño disponibles. Su propósito principal es aprender representaciones contextuales de secuencias proteicas que capturan información evolutiva y estructural: predicción de residuos enmascarados, extracción de embeddings para clasificación de proteínas, estimación de efectos de mutaciones y apoyo a tareas de anotación funcional. Es relevante para investigadores que necesitan representaciones de alta calidad en tareas de biología computacional donde modelos más pequeños (35M, 150M, 650M, 3B) no alcanzan el rendimiento deseado.

La longitud de contexto del modelo no está indicada en la información proporcionada. La licencia es AGPL-3.0, una licencia copyleft con obligaciones importantes para uso comercial y distribución, lo que condiciona su adopción en entornos de producción cerrados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only |
| Parametros totales | 15.129.120.742 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors; sin GGUF documentado) |
| Idiomas soportados | no aplica / no disponibles (secuencias de proteínas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch); repositorio de 60,5 GB |

## Arquitectura y entrenamiento
ESM-2 es un transformer encoder-only que procesa secuencias de aminoácidos como tokens, con un token de máscara especial (`<mask>`) para la tarea de fill-mask. El modelo aprende representaciones al predecir aminoácidos ocultos a partir del contexto restante, de manera autosupervisada. Esta variante de 15B corresponde a la especificación más grande de la familia ESM-2, que incluye también variantes de 3B, 650M, 150M, 35M y 8M.

El entrenamiento original se realizada sobre millones de secuencias de proteínas, y la model card de esta implementación cita el dataset `multimolecule/uniref` como fuente de datos. La información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset y si hubo fases de ajuste fino (RLHF/DPO no aplica típicamente a modelos MLM de proteínas) no está disponible en la información proporcionada. El artículo original de Science describe el uso de escala evolutiva para predecir estructura atómica; no obstante, esta ficha no incluye detalles adicionales de implementación más allá de lo citado.

## Capacidades
- Predicción de residuos enmascarados (fill-mask) en secuencias de proteínas, con ejemplos en la model card sobre proteína prión, interleucina 10, ébola, SARS-CoV, insulina, CDKN2A y HPV-16 E6.
- Extracción de representaciones contextuales (embeddings) de secuencias proteicas para tareas downstream.
- Inferencia sobre secuencias largas de aminoácidos (la longitud máxima no está documentada en la información disponible).
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo MLM).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de texto general).
- Capacidades multilingües: no aplica; el modelo opera sobre alfabeto de aminoácidos, no sobre lenguaje natural.
- Capacidad especial: token de máscara `<mask>` para la tarea de fill-mask, típica de los modelos ESM-2.

## Casos de uso
- Predicción de variantes puntuales en proteínas: dado un residuo enmascarado, el modelo devuelve una distribución de probabilidad sobre aminoácidos, útil para priorizar mutaciones candidatas en estudios de ingeniería de proteínas.
- Anotación funcional de proteínas: extraer embeddings de la capa oculta y entrenar clasificadores ligeros para familias enzimáticas, localización subcelular o unión a ligandos, aprovechando la información evolutiva capturada por el preentrenamiento.
- Detección de residuos conservados: usar las puntuaciones de fill-mask para identificar posiciones críticas en alineamientos, donde la sustitución por otros aminoácidos tiene baja probabilidad.
- Búsqueda de proteínas homólogas remotas: los embeddings del modelo sirven para calcular similitud semántica entre secuencias y detectar relaciones evolutivas más allá de la identidad de secuencia.
- Apoyo a modelado de estructura y función: las representaciones de ESM-2 se han empleado en pipelines de predicción de contacto y estructura; esta variante de 15B aporta mayor capacidad representacional que las de menor tamaño.
- Priorización de variantes en genómica clínica: evaluar el efecto probable de una mutación missense comparando la probabilidad del aminoácido original frente al mutante en el contexto local.
- Uso en investigación académica y pipelines de bioinformática: integración con la librería `multimolecule` y exportación de representaciones para análisis exploratorios de proteomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con pesos completos en fp32 se requieren aproximadamente 60,5 GB (coincide con el tamaño del repositorio); en fp16/bf16 se estiman unos 30 GB; no hay cuantizaciones documentadas oficialmente.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para fp32; una sola A100 80GB o H100 en fp16 podría ser suficiente, condicionado al tamaño real de activaciones y longitud de secuencia.
- ¿Cabe en consumer GPU? No con pesos completos; en fp16 sigue siendo inviable en RTX 4090 (24 GB). Se requeriría cuantización agresiva no documentada.
- Opciones de despliegue: inferencia con PyTorch y la librería `multimolecule`; no se detalla soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esm2-15b | 15,1B | no disponible | AGPL-3.0 | Hugging Face, safetensors |
| multimolecule/esm2-3b | 3B (según model card) | no disponible | AGPL-3.0 (misma familia) | Hugging Face |
| multimolecule/esm2-650m | 650M (según model card) | no disponible | AGPL-3.0 (misma familia) | Hugging Face |
| multimolecule/esm2-150m | 150M (según model card) | no disponible | AGPL-3.0 (misma familia) | Hugging Face |

Las variantes más pequeñas de la misma familia permiten reducir requisitos de hardware y facilitar despliegue, a costa de capacidad representacional. No se dispone de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias
- Licencia AGPL-3.0: impone obligaciones copyleft; el uso en productos comerciales cerrados puede requerir consulta legal, y la distribución de derivados puede obligar a liberar el código.
- Implementación no oficial: la model card advierte explícitamente de que es una implementación no oficial de MultiMolecule, no escrita por el equipo original de ESM-2.
- Riesgo de alucinación: aunque es un modelo MLM y no generativo en sentido amplio, las predicciones de fill-mask son probabilísticas y pueden asignar alta probabilidad a aminoácidos incorrectos en contextos atípicos.
- Contexto: la longitud máxima de secuencia no está documentada; secuencias muy largas pueden requerir truncar o segmentar.
- Idiomas: no aplica a texto natural; no debe usarse para tareas de lenguaje convencionales.
- Datos de entrenamiento: no se detalla composición del dataset ni sesgos potenciales derivados del sesgo en UniRef hacia organismos modelo.
- Producción: el tamaño de 15B parámetros y 60,5 GB requiere infraestructura de GPU de gama alta; no hay cuantizaciones oficiales que faciliten despliegue en hardware limitado.
- Benchmarks: la ausencia de resultados publicados en la información disponible impide verificar rendimiento frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/multimolecule/esm2-15b
- Paper original: https://doi.org/10.1126/science.ade2574
- Repositorio oficial ESM-2: https://github.com/facebookresearch/esm
- Variante esm2-3b: https://huggingface.co/multimolecule/esm2-3b
- Variante esm2-650m: https://huggingface.co/multimolecule/esm2-650m
- Variante esm2-150m: https://huggingface.co/multimolecule/esm2-150m
- Variante esm2-35m: https://huggingface.co/multimolecule/esm2-35m
- Variante esm2-8m: https://huggingface.co/multimolecule/esm2-8m
