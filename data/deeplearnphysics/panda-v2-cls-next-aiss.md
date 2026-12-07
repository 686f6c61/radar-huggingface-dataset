# DeepLearnPhysics/panda-v2-cls.next-aiss

## Resumen

panda-v2-cls.next-aiss es un modelo de clasificación de eventos para física de partículas, desarrollado por el grupo DeepLearnPhysics. Se trata de un cabezal de clasificación (`EventClassifier`) que opera sobre las características medias del encoder del modelo base `panda-v2.next-aiss`, un modelo fundacional preentrenado sobre el conjunto de datos NEXT-AISS. El modelo resuelve el problema de discriminación señal-fondo en eventos de física de altas energías representados como nubes de puntos a nivel de sensor.

El modelo parte del encoder de `panda-v2.next-aiss` y lo adapta mediante LoRA de rango 16, ajustando conjuntamente el adaptador y el cabezal de clasificación sobre los 417.000 eventos etiquetados de NEXT-AISS. Los pesos publicados corresponden al mejor checkpoint de validación del experimento `panda-v2-next-lora-mean-nall`, evaluado sobre la partición de test del artículo asociado.

Con 55,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a investigación en física de partículas más que a propósito general. Su relevancia radica en aplicar técnicas de aprendizaje de representaciones a nivel de sensor (point clouds) a la física experimental, un campo donde los modelos fundacionales específicos son aún escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de nubes de puntos (panda-v2.next-aiss) con cabezal de clasificación de eventos y adaptadores LoRA (rango 16) |
| Parametros totales | 55.683.254 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio científico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder de `panda-v2.next-aiss`, un modelo fundacional de representaciones a nivel de sensor entrenado sobre el conjunto NEXT-AISS para física de altas energías y nuclear. La entrada se procesa como nube de puntos (point cloud) de los sensores, y la clasificación se realiza a partir de la característica media del encoder, es decir, se agrega la representación de todos los puntos en un vector medio que alimenta el cabezal `EventClassifier`.

El ajuste se lleva a cabo con LoRA de rango 16 sobre el encoder, junto con el entrenamiento del cabezal, sobre la totalidad de los 417.000 eventos etiquetados de NEXT-AISS. Los pesos publicados son el mejor checkpoint de validación del experimento `panda-v2-next-lora-mean-nall` y son los que se evalúan en la partición de test del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de clasificación supervisada de dominio científico.

## Capacidades

- Clasificación de eventos de física de partículas: discriminación señal-fondo a partir de nubes de puntos a nivel de sensor.
- Extracción de representaciones: utiliza la característica media del encoder `panda-v2.next-aiss` como entrada al clasificador.
- Adaptación eficiente con LoRA: el adaptador de rango 16 permite reutilizar el encoder preentrenado con coste de ajuste reducido.
- Procesamiento de nubes de puntos: adecuado para datos de sensores con geometría irregular propios de detectores de partículas.
- Integración con la librería pimm: carga mediante `pimm.from_pretrained` y ejecución directa sobre lotes (`model(batch)`).
- Compatibilidad de backend de atención: soporta FlashAttention y, en GPUs sin ella, el backend `torch` pasando `attention_backend="torch"`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión natural ni multilingüismo, por tratarse de un modelo de dominio científico especializado.

## Casos de uso

- Discriminación señal-fondo en análisis de física de altas energías: el modelo clasifica eventos completos a partir de la representación agregada de los sensores, lo que permite filtrar eventos de fondo antes de análisis estadísticos costosos.
- Selección de eventos en pipelines de reconstrucción: puede insertarse como etapa de clasificación tras la lectura de nubes de puntos de los detectores, reduciendo el volumen de datos que pasa a etapas posteriores.
- Reproducción de resultados de investigación: al ser el checkpoint evaluado en el test del artículo, sirve para replicar y comparar los resultados publicados en arXiv:2609.00611.
- Punto de partida para fine-tuning con LoRA: el adaptador de rango 16 y el encoder preentrenado permiten adaptar el modelo a nuevos conjuntos de datos de detectores con coste computacional moderado.
- Transferencia entre experimentos de física: al tratarse de un modelo fundacional de representaciones a nivel de sensor, puede emplearse como inicialización para clasificación en otros experimentos de física nuclear o de altas energías.
- Evaluación de modelos fundacionales en dominios científicos: útil para investigadores que comparan enfoques de aprendizaje de representaciones frente a arquitecturas específicas por experimento.
- Prototipado en GPUs de consumo: con 55,7 millones de parámetros y 0,2 GB de pesos, es viable para experimentación en hardware modesto, siempre que se disponga de la librería pimm y de los transforms de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que estos pesos son los evaluados en la partición de test del artículo arXiv:2609.00611, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55,7 millones de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 0,22 GB, y en 16 bits unos 0,11 GB, a lo que hay que sumar el coste de activaciones y del procesamiento de nubes de puntos.
- GPU recomendadas: no se especifican en la información disponible; el modelo menciona soporte de FlashAttention y un backend alternativo `torch` para GPUs sin ella.
- GPU de consumo: por tamaño de parámetros y repositorio (0,2 GB), es plausible ejecutarlo en GPUs de consumo, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: la vía documentada es la librería pimm (`pimm.from_pretrained`), con selección de backend de atención (`attention_backend="torch"` en GPUs sin FlashAttention). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos fundacionales de nubes de puntos para física de partículas) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de dominio muy específico: está diseñado para clasificación de eventos en física de partículas a partir de nubes de puntos; no es un modelo de lenguaje ni de propósito general.
- Dependencia de la librería pimm: la carga y el preprocesado requieren pimm y los transforms de evaluación definidos en `configs/panda/v2/next-aiss/cls-panda-v2m1-0a-lora.py`; sin ellos los resultados pueden no ser reproducibles.
- Licencia no disponible: no se indica la licencia en la información proporcionada, por lo que el uso comercial no puede confirmarse y debe verificarse antes de cualquier despliegue en producción.
- Sesgos y alucinación: no se documentan sesgos conocidos; en un clasificador supervisado el riesgo principal es la generalización deficiente fuera de la distribución de NEXT-AISS, no la alucinación en el sentido de los modelos generativos.
- Limitaciones de contexto e idioma: no aplican en el sentido habitual; el modelo no procesa texto ni tiene ventana de contexto lingüística.
- Reproducibilidad: los pesos corresponden a un checkpoint concreto de un experimento de entrenamiento; cambios en los transforms o en el backend de atención pueden alterar los resultados.
- Madurez: con 67 descargas y 0 likes en el momento de la consulta, es un artefacto de investigación reciente con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-cls.next-aiss
- Modelo base (encoder): https://huggingface.co/DeepLearnPhysics/panda-v2.next-aiss
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/next-aiss
- Repositorio de la librería pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
