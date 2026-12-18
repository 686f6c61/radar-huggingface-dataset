# introvoyz04/scGPT

## Resumen

scGPT es un modelo fundacional para biología de célula única (*single-cell*) basado en un transformer generativo preentrenado sobre un repositorio de más de 33 millones de células. Lo desarrolla el laboratorio de Bo Wang (Universidad de Toronto) y el repositorio analizado aquí es una adaptación publicada por el usuario `introvoyz04` a partir del modelo base `apliko/scGPT`, con pesos extraídos del modelo original.

El modelo traslada la analogía entre lenguaje y biología celular: si los textos se componen de palabras, las células se definen por genes. scGPT destila representaciones de genes y células que pueden adaptarse mediante *transfer learning* a tareas downstream como anotación de tipos celulares, integración multi-batch y multi-ómica, predicción de respuesta a perturbaciones e inferencia de redes génicas.

Es relevante ahora porque el repositorio incluye una interfaz de carga vía TDC (`tdc_hf_interface`) y un tokenizador específico (`scGPTTokenizer`) que permiten usar el modelo en pipelines de investigación sin reentrenar desde cero. El repositorio ocupa 0,4 GB y declara 50.804.225 parámetros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo preentrenado (GPT) para datos de célula única |
| Parametros totales | 50.804.225 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biológico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

scGPT sigue el paradigma de los transformers generativos preentrenados aplicados a datos de secuenciación de célula única. El modelo se entrenó sobre un repositorio de más de 33 millones de células, tratando cada célula como una secuencia de genes análoga a una frase. La model card no detalla el número exacto de capas, dimensiones ocultas, mecanismo de atención ni la composición del dataset de entrenamiento.

El proceso de adaptación a tareas downstream se realiza mediante *transfer learning*: el modelo preentrenado se ajusta para tareas como anotación de tipos celulares, integración de lotes, integración multi-ómica, predicción de respuesta a perturbaciones e inferencia de redes génicas. Los pesos de este repositorio concreto fueron extraídos del modelo base `apliko/scGPT` y se exponen a través de la interfaz de TDC (Therapeutics Data Commons). No se documenta en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de representaciones (embeddings) de células y genes a partir de matrices de expresión génica.
- Anotación de tipos celulares.
- Integración multi-batch de datos de célula única.
- Integración multi-ómica.
- Predicción de respuesta a perturbaciones.
- Inferencia de redes génicas.
- Tokenización de vectores celulares mediante `scGPTTokenizer` y uso de máscaras de atención para manejar entradas dispersas.
- Extracción de embeddings por célula mediante la llamada directa al modelo con `attention_mask`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Anotación automática de tipos celulares en estudios de scRNA-seq: el modelo genera embeddings por célula que se usan para clasificar poblaciones celulares sin necesidad de reentrenar desde cero, aprovechando el preentrenamiento sobre 33 millones de células.
- Integración de lotes en estudios multi-centro: se usan los embeddings de scGPT para alinear datos de distintos experimentos y corregir efectos de lote antes de análisis diferenciales.
- Integración multi-ómica: combinar datos de transcripción y otras modalidades ómicas para construir representaciones conjuntas de células.
- Predicción de respuesta a perturbaciones: modelar el efecto de perturbaciones génicas sobre el estado celular para priorizar experimentos.
- Inferencia de redes génicas: derivar relaciones entre genes a partir de las representaciones aprendidas por el modelo.
- Investigación en descubrimiento de fármacos: uso de los embeddings como características en pipelines de TDC para tareas terapéuticas, tal como se describe en la cita del workshop de NeurIPS 2024.
- Análisis exploratorio de datos de célula única en notebooks de investigación: carga del modelo vía `tdc_hf_interface("scGPT")` y tokenización de matrices de expresión para obtener embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo tiene ~50,8 millones de parámetros y el repositorio ocupa 0,4 GB, por lo que en precisión completa cabría en GPUs consumer, aunque no se documenta el requisito exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explícita; por tamaño de pesos (0,4 GB) sería viable en GPUs con al menos unos pocos GB de VRAM, pero no se confirma.
- Opciones de despliegue: carga vía TDC (`tdc_hf_interface("scGPT")`) y `scGPTTokenizer`; la model card advierte de que la carga puede provocar un *segmentation fault* en configuraciones inadecuadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scGPT (este repo) | 50.804.225 | no disponible | MIT | Hugging Face (introvoyz04/scGPT) |
| apliko/scGPT (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de modelos fundacionales de célula única | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con otros modelos fundacionales de célula única en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero las predicciones biológicas (anotaciones, redes génicas) deben validarse experimentalmente.
- Limitaciones de contexto o idioma: el modelo no es lingüístico; no se documenta longitud de contexto ni idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución y sin garantía.
- La carga del modelo puede provocar un *segmentation fault* en configuraciones inadecuadas, según advierte la propia model card.
- Es un repositorio de terceros (`introvoyz04`) derivado de `apliko/scGPT`; los pesos fueron extraídos del modelo base y el código de migración a Hugging Face está "disponible bajo petición", lo que puede afectar a la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- No se documentan detalles de entrenamiento, dataset ni hiperparámetros, lo que dificulta auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/introvoyz04/scGPT
- Modelo base: https://huggingface.co/apliko/scGPT
- Código TDC.scGPT: https://github.com/mims-harvard/TDC/blob/main/tdc/model_server/models/scgpt.py
- Repositorio scGPT: https://github.com/bowang-lab/scGPT
- Paper scGPT (Nature Methods): https://doi.org/10.1038/s41592-024-02201-0
- Cita TDC (NeurIPS 2024 Workshop): https://openreview.net/forum?id=kL8dlYp6IM
