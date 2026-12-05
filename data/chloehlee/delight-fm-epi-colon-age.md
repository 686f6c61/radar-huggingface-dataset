# chloehlee/delight-fm-epi-colon-age

## Resumen

DELIGHT-FM Epi-colon Age es un modelo de regresión de edad biológica a partir de datos de expresión génica de célula única (scRNA-seq) en tejido epitelial de colon humano. Lo publica la autora chloehlee como parte de la familia DELIGHT-FM, y se construye mediante fine-tuning del backbone fundacional chloehlee/delight-fm-epi-colon, al que se le añade una cabeza de regresión ajustada que predice log2(PCW) (edad post-concepción en semanas, en escala logarítmica). El modelo resuelve un problema concreto de biología computacional: estimar la edad del tejido a partir del perfil transcriptómico de una célula y permitir experimentos in silico de perturbación génica o de regulones SCENIC+ para observar cómo cambia la edad predicha.

La arquitectura es un transformer híbrido con capas Mamba (geneformer_mamba), orientado a feature-extraction sobre secuencias de tokens génicos, con 20.852.225 parámetros totales (unos 20,9 millones) y una longitud de contexto de 2048 tokens. Trabaja sobre 18.253 features génicas de referencia, con entradas compuestas por IDs de token génicos, expresión log-normalizada z-scored en float32 recortada a ±5 y máscaras HVG alineadas.

Su relevancia actual reside en el auge de los modelos fundacionales de célula única y en la posibilidad de reutilizar un backbone biológico preentrenado para tareas downstream específicas de tejido, con un paquete que incluye pesos, código de inferencia, recursos de preprocesado y cuadernos de perturbación reproducibles bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (transformer híbrido con capas Mamba, código personalizado) |
| Parametros totales | 20.852.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (inferencia documentada en float32 con autocast/TF32 desactivado) |
| Idiomas soportados | no aplica (modelo biológico sobre tokens génicos); no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code) |
| Features génicas de referencia | 18.253 |
| Tarea | Regresión de log2(PCW) (edad post-concepción) |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 0,1 GB |
| Época fundacional seleccionada | 7.0 |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone fundacional DELIGHT-FM Epi-colon, que según la model card combina modelado enmascarado de genes con supervisión auxiliar de clúster celular, tipo celular amplio y escala de edad aprendida, además de cabezas adversarias de lote y dominio. Sobre ese backbone se ajusta una cabeza de regresión de salida única que predice log2(PCW); el paquete incluye tanto la cabeza ajustada como el backbone fine-tuneado. La arquitectura concreta es geneformer_mamba, un diseño de transformer con capas Mamba para secuencias de tokens génicos, implementado mediante código personalizado que exige trust_remote_code en transformers.

En cuanto a datos, el subconjunto de entrenamiento comprende 85.035 células y el de validación/test 25.155 células, con 18.253 features génicas de referencia y contexto de 2048. La selección del modelo maximizó la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson de edad, excluyendo tareas explícitas de clase única; los valores por componente están en metadata/selection.json. La inferencia se documenta en float32 con autocast y TF32 desactivados, y los pesos se mantienen sin cambios respecto al checkpoint fuente final. No se detalla en la información disponible el número total de tokens de preentrenamiento ni la composición exacta del corpus.

## Capacidades

- Extracción de features y embeddings a partir de perfiles de expresión génica de célula única.
- Regresión de edad biológica: predice log2(PCW) con conversión directa mediante 2**predicción (sin restar uno).
- Análisis de perturbación génica in silico: eliminación de tokens génicos seleccionados y medición del delta de edad predicha.
- Perturbación de regulones SCENIC+: eliminación conjunta de tokens diana mapeados de un eRegulon y, opcionalmente, del token del factor de transcripción.
- Interpretación de signo en perturbaciones: deltas positivos indican mayor edad predicha (log2(PCW)) y negativos, menor edad.
- Soporte de flujos reproducibles: baseline inmutable, verificación de orden de células, entradas, código, recursos y pesos.
- No dispone de generación de texto, tool calling, capacidades de agente ni multimodalidad; es un modelo especializado de biología computacional.
- Capacidades multilingües: no aplica.

## Casos de uso

- Predicción de edad tisular en cohortes de colon: dado un perfil scRNA-seq preprocesado con las estadísticas de referencia del repositorio, el modelo estima log2(PCW) por célula, útil para estudiar envejecimiento epitelial en estudios longitudinales o comparativos.
- Análisis de envejecimiento diferencial por tipo celular: aplicando el modelo a subpoblaciones epiteliales de colon, se pueden comparar edades predichas entre tipos celulares y detectar poblaciones con edad transcriptómica desviada.
- Cribado in silico de genes candidatos: mediante eliminación de tokens génicos y comparación con el baseline inmutable, se priorizan genes cuya pérdida desplaza la edad predicha, generando hipótesis para validación experimental.
- Estudio de programas reguladores con SCENIC+: la perturbación de eRegulones epiteliales de colon (usando resources/regulons.tsv) permite evaluar qué programas reguladores reconstruidos modulan la edad predicha.
- Control de calidad y armonización de datasets: los embeddings del backbone pueden emplearse como representación para detectar lotes anómalos o células mal anotadas antes de análisis downstream.
- Reproducción de experimentos computacionales: los cuadernos incluidos (predicción de edad y perturbaciones génicas/SCENIC+) permiten replicar el flujo completo con un modelo guardado y un baseline verificado, adecuado para publicaciones que requieran reproducibilidad.
- Evaluación de hipótesis de rejuvenecimiento celular: comparando deltas de edad predicha ante perturbaciones, se pueden explorar intervenciones que reduzcan la edad transcriptómica estimada, siempre como respuesta del modelo y no como efecto causal demostrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la selección del modelo maximizó la media de macro F1 de clúster, macro F1 de localización y correlación de Pearson de edad, con valores por componente en metadata/selection.json, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 20,85 millones de parámetros en float32, el peso de los parámetros ocupa aproximadamente 83 MB; sumando activaciones, contexto de 2048 tokens y extensiones Mamba compiladas, el consumo total es moderado y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA 11.8 y suficiente memoria para el stack de PyTorch y las extensiones Mamba; una RTX 3090, RTX 4090 o superior es más que suficiente. También es viable en GPUs de gama media con memoria suficiente.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers con AutoModelForSequenceClassification y trust_remote_code=True; requiere Python 3.10, stack PyTorch/CUDA 11.8 probado y extensiones Mamba compiladas según requirements.txt. No se documentan opciones como vLLM, llama.cpp u Ollama, que no son aplicables a este tipo de modelo biológico.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Epi-colon Age (este modelo) | 20,85 M | 2048 | Regresión de edad en epitelio de colon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum Age | no disponible | no disponible | Regresión de edad en íleon | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal Age | no disponible | no disponible | Regresión de edad en estroma | Apache 2.0 | Hugging Face |
| DELIGHT-FM Immune Age | no disponible | no disponible | Regresión de edad en inmune | Apache 2.0 | Hugging Face |
| DELIGHT-FM (fundacional) | no disponible | no disponible | Cabeza amplia de célula | Apache 2.0 | Hugging Face |

La comparación con modelos de propósito general como Geneformer o scGPT no está disponible en la información proporcionada; los únicos comparables documentados son los miembros de la propia familia DELIGHT-FM, que comparten backbone y licencia pero se especializan por tejido.

## Limitaciones y advertencias

- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente; los deltas de edad predicha no deben interpretarse como causalidad biológica.
- La eliminación de genes o regulones es una operación sobre tokens: elimina el token seleccionado, sus valores de expresión y las máscaras HVG alineadas, lo que puede introducir artefactos respecto a una perturbación biológica real.
- Los sufijos de signo de SCENIC+ identifican programas de regulones reconstruidos y no se usan para invertir la eliminación en sobreexpresión; no se debe asumir que un delta negativo equivale a un efecto de sobreexpresión.
- Los resultados son seleccionados sobre validación, pero el subconjunto de test original participó en la selección del modelo; las métricas reportadas pueden estar optimistas y las nuevas tareas downstream deben usar particiones disjuntas por donante y evaluar la generalización de forma independiente.
- Es obligatorio usar las estadísticas de referencia y la tokenización de resources/ que coincidan con el modelo; sustituir el backbone fundacional o reajustar la cabeza de edad entre trabajos de perturbación invalida la comparación.
- Requiere datos de scRNA-seq humano emparejados por tejido; no es aplicable a otros tejidos, especies u otras modalidades ómicas sin validación adicional.
- La inferencia debe realizarse en float32 con autocast y TF32 desactivados; desviarse de esta configuración puede alterar los resultados.
- Requiere trust_remote_code=True y código personalizado; conviene revisar el código Python antes de habilitarlo en entornos de producción.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un subconjunto específico de células epiteliales de colon, puede no representar bien poblaciones poco frecuentes o donantes atípicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de predicciones de edad poco fiables fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial de los pesos y el código de este repositorio, pero los activos de referencia y dependencias mantienen sus términos originales (ver docs/THIRD_PARTY_NOTICES.md).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-epi-colon-age
- Modelo base: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Modelo fundacional: https://huggingface.co/chloehlee/delight-fm
- DELIGHT-FM Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- DELIGHT-FM Epi-ileum Age: https://huggingface.co/chloehlee/delight-fm-epi-ileum-age
- DELIGHT-FM Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- DELIGHT-FM Stromal Age: https://huggingface.co/chloehlee/delight-fm-stromal-age
- DELIGHT-FM Immune: https://huggingface.co/chloehlee/delight-fm-immune
- DELIGHT-FM Immune Age: https://huggingface.co/chloehlee/delight-fm-immune-age
- Repositorio de código y flujos: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil de la autora: https://huggingface.co/chloehlee
