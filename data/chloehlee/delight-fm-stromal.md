# chloehlee/delight-fm-stromal

## Resumen

DELIGHT-FM Stromal es un modelo fundacional preentrenado para datos de expresión génica de célula única (single-cell RNA-seq), desarrollado por chloehlee dentro de la familia DELIGHT-FM. Está especializado en el compartimento estromal y se distribuye como checkpoint base para extracción de características y para el ajuste fino en tareas posteriores de clasificación y regresión celular. Con 33.935.989 parámetros y una longitud de contexto de 2048, se posiciona como un modelo ligero orientado a representaciones de expresión génica más que a generación de texto.

El modelo emplea una arquitectura basada en Mamba (geneformer_mamba), una familia de modelos de espacio de estados que escala de forma lineal con la longitud de secuencia, lo que resulta adecuado para secuencias de genes de hasta 2048 tokens. Se preentrenó sobre 206.814 células estromales con 18.253 características génicas de referencia, combinando modelado de genes enmascarados con supervisión auxiliar de clúster celular, tipo celular amplio y escala de edad, además de cabezas adversarias de lote y dominio.

Su relevancia actual radica en que ofrece un backbone abierto (Apache 2.0) para transferencia a nuevas tareas biológicas sin necesidad de entrenar desde cero, y en que forma parte de un ecosistema con checkpoints por compartimento (epitelio íleon, epitelio colon, estromal, inmune) y compañeros específicos de edad. La exportación conserva las cabezas de preentrenamiento y proporciona recursos de preprocesado, código de inferencia y cuadernos de ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (modelo de espacio de estados, familia Mamba, orientado a tokens de genes) |
| Parametros totales | 33.935.989 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de espacio de estados del tipo Mamba aplicada a secuencias de tokens génicos, identificada en los metadatos como `geneformer_mamba`. Cada célula se representa como una secuencia de hasta 2048 tokens, donde cada token corresponde a un gen con su identificador y un valor de expresión log-normalizado y z-scoreado por gen, recortado a ±5, junto con máscaras de genes de alta variabilidad (HVG) alineadas. Las características génicas de referencia son 18.253.

El preentrenamiento combina modelado de genes enmascarados con supervisión auxiliar: clasificación de clúster celular y de tipo celular amplio, una escala de edad aprendida y cabezas adversarias de lote y dominio. Se entrenó sobre un subconjunto de 206.814 células estromales, con un subconjunto de validación y prueba de 60.323 células. La época fundacional seleccionada es la 6.5. La selección del checkpoint maximizó la media de la F1 macro de clúster, la F1 macro de localización y la correlación de Pearson con la edad, excluyendo tareas de clase única. No se documentan en la información disponible el número total de tokens de entrenamiento ni detalles de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Extracción de características y embeddings de expresión génica de célula única para el compartimento estromal.
- Clasificación de tipo celular amplio y de clúster mediante cabezas guardadas incluidas en el paquete.
- Ajuste fino para nuevas tareas de clasificación celular o de localización mediante la creación de una nueva cabeza de tarea que transfiere el backbone preentrenado.
- Predicción de escala de edad auxiliar (no calibrada como log2(PCW); para ello existe el compañero `delight-fm-stromal-age`).
- Modelado de genes enmascarados y cabezas auxiliares de preentrenamiento conservadas en la exportación.
- Referencia de regulones reconstruidos SCENIC+ específicos de estroma incluida como recurso.
- No soporta tool calling, function calling, agentes ni capacidades multilingües; es un modelo de dominio biológico, no un modelo de lenguaje.

## Casos de uso

- Anotación de tipos celulares estromales: cargar el modelo con las cabezas guardadas y clasificar células de nuevos conjuntos de scRNA-seq en tipos amplios o clústeres, aprovechando la supervisión de clúster del preentrenamiento.
- Transferencia a nuevas cohortes: ajustar una nueva cabeza de clasificación sobre el backbone congelado o parcialmente descongelado para etiquetas específicas de un estudio, reduciendo el coste frente a entrenar desde cero.
- Búsqueda y agrupamiento de células por similitud: usar los embeddings extraídos para clustering, visualización (UMAP/t-SNE) o recuperación de vecinos en análisis exploratorios de tejido estromal.
- Clasificación de localización tisular: entrenar una nueva cabeza de tarea para predecir localización a partir de las representaciones del backbone, ya que el paquete no incluye cabeza de localización guardada.
- Análisis de regulones: combinar los embeddings con la tabla de regulones SCENIC+ incluida para estudiar programas reguladores en células estromales.
- Integración por lotes: aprovechar las cabezas adversarias de lote y dominio del preentrenamiento para obtener representaciones más robustas en conjuntos con múltiples lotes o dominios.
- Base para modelado de edad: usar el checkpoint como punto de partida para el compañero de edad, que añade una cabeza de regresión calibrada para log2(PCW) y flujos de perturbación de edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la selección del checkpoint se basó en la media de la F1 macro de clúster, la F1 macro de localización y la correlación de Pearson con la edad, con valores registrados en `metadata/selection.json`, pero no se proporcionan cifras numéricas en la información disponible. Además, se advierte que los resultados son de validación y que el subconjunto de prueba original participó en la selección del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,9 millones de parámetros, el modelo en precisión completa (fp32) ocupa aproximadamente 136 MB de pesos; en fp16 unos 68 MB. El consumo real depende del tamaño de lote y de las extensiones Mamba compiladas.
- GPU recomendadas: cualquier GPU con suficiente memoria para el lote; el modelo es lo bastante pequeño para ejecutarse en GPU de consumo. Se recomienda una RTX 3090, RTX 4090 o superior para lotes grandes, y A100/H100 para procesamiento masivo de células.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, dado el reducido tamaño de los pesos.
- Opciones de despliegue: la vía documentada es `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y extensiones Mamba compiladas (PyTorch/CUDA 11.8 según los cuadernos). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Stromal | 33.935.989 | 2048 | geneformer_mamba (Mamba) | Apache 2.0 | Hugging Face (chloehlee) |
| DELIGHT-FM Epi-ileum | no disponible | no disponible | geneformer_mamba (Mamba) | Apache 2.0 | Hugging Face (chloehlee) |
| DELIGHT-FM Epi-colon | no disponible | no disponible | geneformer_mamba (Mamba) | Apache 2.0 | Hugging Face (chloehlee) |
| DELIGHT-FM Immune | no disponible | no disponible | geneformer_mamba (Mamba) | Apache 2.0 | Hugging Face (chloehlee) |

La comparación más directa es con los otros checkpoints de la misma familia DELIGHT-FM, que comparten arquitectura y licencia pero se especializan en distintos compartimentos celulares. No se dispone de datos de benchmarks ni de especificaciones detalladas de esos checkpoints en la información proporcionada. No se conocen en la información disponible otros modelos comparables de terceros con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con células estromales; su rendimiento en otros compartimentos o tejidos puede degradarse. Las cabezas adversarias de lote y dominio mitigan pero no eliminan sesgos por lote.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones de edad y las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente.
- Limitaciones de contexto e idioma: contexto máximo de 2048 tokens génicos y 18.253 características de referencia; requiere usar las estadísticas génicas y la tokenización de `resources/` que coincidan con el checkpoint. No es un modelo multilingüe.
- Restricciones de licencia: los pesos y el código se publican bajo Apache 2.0, pero los recursos de referencia y las dependencias conservan sus términos originales (ver `docs/THIRD_PARTY_NOTICES.md`).
- Caveats para producción: el checkpoint no incluye la cabeza final de regresión log2(PCW); para predicción de edad calibrada debe usarse `chloehlee/delight-fm-stromal-age`. Los resultados de selección son de validación y el subconjunto de prueba participó en la selección, por lo que se recomienda usar particiones disjuntas por donante y evaluar la generalización de forma independiente.
- Requiere `trust_remote_code=True` y revisar el código Python personalizado antes de habilitarlo. El entorno probado es Python 3.10 con PyTorch/CUDA 11.8 y extensiones Mamba compiladas.
- La expresión de scRNA-seq emparejada por tejido humano es obligatoria; las células originales del estudio no se distribuyen.

## Enlaces

- Hugging Face: https://huggingface.co/chloehlee/delight-fm-stromal
- Compañero de edad: https://huggingface.co/chloehlee/delight-fm-stromal-age
- Modelo fundacional general: https://huggingface.co/chloehlee/delight-fm
- DELIGHT-FM Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- DELIGHT-FM Epi-colon: https://huggingface.co/chloehlee/delight-fm-epi-colon
- DELIGHT-FM Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Repositorio de código: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
