# chloehlee/delight-fm-epi-colon

## Resumen

DELIGHT-FM Epi-colon es un modelo fundacional de extraccion de caracteristicas para datos de expresion genica de celula unica, desarrollado por chloehlee como parte de la familia DELIGHT-FM. Se trata de un checkpoint base preentrenado sobre un subconjunto de 85.035 celulas de epitelio de colon, con 25.155 celulas reservadas para validacion y test, y esta disenado para servir como punto de partida en tareas downstream de clasificacion y regresion celular, asi como para generar embeddings de celulas.

El modelo emplea la arquitectura geneformer_mamba, una variante de tipo Mamba (modelo de espacio de estados) adaptada al dominio genomico, con 33,9 millones de parametros totales y una longitud de contexto de 2.048 tokens geneticos. Maneja 18.253 caracteristicas genicas de referencia y combina preentrenamiento con modelado de genes enmascarados y supervision auxiliar (cluster celular, broad-cell y escala de edad aprendida), ademas de cabezas adversariales para lote y dominio.

Su relevancia actual reside en la creciente demanda de modelos fundacionales especializados en biologia computacional que permitan transfer learning eficiente sobre datos de scRNA-seq, reduciendo la necesidad de entrenar desde cero en cada nuevo cohorte o tejido. La licencia Apache 2.0 facilita su adopcion en entornos academicos e industriales, aunque requiere el uso de `trust_remote_code` y extensiones Mamba compiladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | geneformer_mamba (modelo de espacio de estados tipo Mamba adaptado a genes) |
| Parametros totales | 33.919.573 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura geneformer_mamba es una variante de los modelos de espacio de estados (SSM) del tipo Mamba, adaptada para procesar secuencias de tokens geneticos en lugar de tokens de texto. Cada gen se representa mediante un token ID, acompanado de su valor de expresion log-normalizada y z-scoreada por gen (recortada a ±5) en float32, junto con una mascara alineada de genes altamente variables (HVG). El contexto maximo es de 2.048 tokens, y el vocabulario de referencia cubre 18.253 caracteristicas genicas.

El preentrenamiento combina modelado de genes enmascarados (masked gene modeling) con supervision auxiliar multiobjetivo: clasificacion de cluster celular, clasificacion broad-cell y una escala de edad aprendida, ademas de cabezas adversariales de lote y dominio para mitigar el sesgo por batch. El checkpoint exportado conserva todas las cabezas preentrenadas. El modelo fue seleccionado en la epoca 7.0 maximizando la media de macro F1 de cluster, macro F1 de localizacion y correlacion de Pearson de edad, excluyendo tareas de clase unica. Los datos de entrenamiento provienen de un cohorte de epitelio de colon con una unica localizacion anatomica.

## Capacidades

- Extraccion de embeddings de celulas individuales a partir de perfiles de expresion genica de scRNA-seq.
- Clasificacion de tipos celulares y clusters mediante cabezas guardadas (broad-cell y cluster) especificas para epitelio de colon.
- Fine-tuning del backbone para nuevas tareas de clasificacion o regresion celular, transfiriendo todos los tensores preentrenados.
- Modelado de genes enmascarados para tareas de reconstruccion e imputacion de expresion.
- Prediccion de edad a traves de la cabeza de escala aprendida (no calibrada como log2 PCW; para prediccion calibrada se requiere el modelo companion `delight-fm-epi-colon-age`).
- Analisis de perturbaciones genicas y de regulones SCENIC+ (los flujos de perturbacion se alojan en el repositorio age companion).
- Procesamiento por lotes con cabezas adversariales de lote/dominio para reducir el efecto batch en los embeddings.

## Casos de uso

- Anotacion automatica de tipos celulares en estudios de scRNA-seq de epitelio de colon: el modelo carga las cabezas broad-cell y cluster guardadas y clasifica celulas nuevas sin reentrenamiento, aprovechando los 2.048 tokens de contexto para capturar programas de expresion completos.
- Generacion de embeddings para analisis de clustering y visualizacion (UMAP/t-SNE): los embeddings del backbone sirven como representacion compacta de cada celula para pipelines de analisis exploratorio y deteccion de subpoblaciones.
- Transfer learning en cohortes de colon independientes: se parte del checkpoint base y se ajusta una nueva cabeza de clasificacion sobre particiones donor-disjoint, reduciendo el coste computacional frente a entrenar desde cero.
- Estudio de envejecimiento tisular: mediante el modelo companion `delight-fm-epi-colon-age` se predicen edades calibradas en log2(PCW) y se analizan efectos de edad por gen y por regulon reconstruido.
- Analisis de perturbaciones in silico: el modelo permite medir la respuesta del modelo ante perturbaciones genicas como aproximacion al efecto sobre la expresion, util para priorizar hipotesis experimentales.
- Integracion en pipelines de biologia computacional: al exponerse como `AutoModel` de transformers con pesos safetensors, puede integrarse en flujos de Python existentes para extraccion por lotes de caracteristicas celulares.
- Referencia de regulones epiteliales: el paquete incluye `resources/regulons.tsv` con la tabla SCENIC+ reconstruida del compartimento epitelial, utilizable como referencia en analisis de redes regulatorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la seleccion del checkpoint maximizo la media de macro F1 de cluster, macro F1 de localizacion y correlacion de Pearson de edad, pero los valores numericos de cada componente se remiten a `metadata/selection.json`, que no se incluye en la informacion proporcionada. Ademas, se advierte que estos resultados fueron seleccionados sobre validacion y que el subconjunto de test original participo en la seleccion del modelo, por lo que no constituyen una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 33,9 millones de parametros, los pesos en precision completa ocupan aproximadamente 136 MB; en float16 unos 68 MB. El consumo real dependera de las activaciones y del tamano de lote.
- GPU recomendadas: cualquier GPU con soporte CUDA 11.8 y suficiente memoria para las extensiones Mamba compiladas; el modelo es lo bastante pequeno para GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, con margen amplio dado el reducido numero de parametros, aunque las extensiones Mamba compiladas requieren un stack PyTorch/CUDA compatible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y extensiones Mamba compiladas (Python 3.10, PyTorch/CUDA 11.8 segun los notebooks). No se documentan opciones como vLLM, llama.cpp u Ollama para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DELIGHT-FM Epi-colon | 33,9 M | 2.048 | geneformer_mamba (SSM) | Apache 2.0 | Hugging Face |
| DELIGHT-FM Epi-ileum | no disponible | no disponible | geneformer_mamba (SSM) | Apache 2.0 | Hugging Face |
| DELIGHT-FM Stromal | no disponible | no disponible | geneformer_mamba (SSM) | Apache 2.0 | Hugging Face |
| DELIGHT-FM Immune | no disponible | no disponible | geneformer_mamba (SSM) | Apache 2.0 | Hugging Face |

Los modelos de la misma familia comparten arquitectura y licencia, pero se especializan en distintos compartimentos tisulares (ileon, estroma, inmune). No se dispone de datos de parametros ni contexto para los companions en la informacion proporcionada. No se dispone de informacion sobre benchmarks comparativos con Geneformer, scGPT u otros modelos fundacionales de celula unica.

## Limitaciones y advertencias

- El cohorte de colon epitelial tiene una unica localizacion anatomica, por lo que no se incluye clasificacion de localizacion en este modelo.
- Los resultados de seleccion son de validacion y el subconjunto de test original participo en la seleccion del modelo; nuevas tareas downstream deben usar particiones donor-disjoint y evaluacion independiente.
- La cabeza auxiliar de edad del modelo fundacional es una escala de plateau aprendida, no una prediccion calibrada de log2(PCW); para edad calibrada debe usarse el modelo companion `delight-fm-epi-colon-age`.
- El checkpoint no contiene la cabeza de regresion log2-PCW final ajustada; el fine-tuning crea una nueva cabeza de tarea.
- Las perturbaciones miden la respuesta del modelo, no efectos causales establecidos experimentalmente.
- Requiere `trust_remote_code=True` y extensiones Mamba compiladas, lo que anade complejidad de despliegue y riesgo de seguridad si no se revisa el codigo personalizado.
- Requiere datos de expresion de scRNA-seq humano emparejados por tejido; las celulas del estudio original no se distribuyen.
- Debe usarse la estadistica de genes de referencia y los ficheros de tokenizacion coincidentes en `resources/`; un desajuste invalida las predicciones.
- Licencia Apache 2.0 para codigo y pesos, pero los assets de referencia y dependencias conservan sus terminos originales (ver `docs/THIRD_PARTY_NOTICES.md`).
- No se documentan sesgos demograficos ni de otro tipo, ni evaluacion multilingue (no aplica al dominio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chloehlee/delight-fm-epi-colon
- Modelo companion de edad: https://huggingface.co/chloehlee/delight-fm-epi-colon-age
- Modelo base de la familia: https://huggingface.co/chloehlee/delight-fm
- DELIGHT-FM Epi-ileum: https://huggingface.co/chloehlee/delight-fm-epi-ileum
- DELIGHT-FM Stromal: https://huggingface.co/chloehlee/delight-fm-stromal
- DELIGHT-FM Immune: https://huggingface.co/chloehlee/delight-fm-immune
- Repositorio de codigo: https://github.com/ChloeHJ/delight_fm_v1
- Dataset de soporte: https://huggingface.co/datasets/chloehlee/delight_fm_v1-data
- Perfil del autor: https://huggingface.co/chloehlee
