# DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_pilarnet-m-1k

## Resumen

panda-v2-instance.pilarnet-m_ft_pilarnet-m-1k es un modelo de segmentación de instancias para el detector Panda V2 (`panda-detector-v2m1`), desarrollado por DeepLearnPhysics. Se trata de un modelo de visión por computador adaptado al dominio de la física de partículas: opera sobre nubes de puntos (point clouds) que representan eventos de interacción en el detector y devuelve, para cada punto, un identificador de instancia, una clase y una confianza. No es un modelo de lenguaje ni un transformer generativo de texto, sino una red de segmentación entrenada específicamente sobre datos de física experimental.

El modelo parte del encoder `panda-v2.pilarnet-m`, preentrenado sobre el conjunto PILArNet-M, y se adapta mediante LoRA (rango 16) y un ajuste fino con la cabeza de segmentación sobre 1.000 eventos etiquetados de PILArNet-M. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-lar-n1000-from-lar`, evaluado sobre el split de test del artículo asociado (arXiv:2609.00611, "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics").

Con 60.427.164 parámetros totales y un repositorio de apenas 0,2 GB, es un modelo compacto pensado para inferencia sobre GPU en pipelines de análisis de datos de física de partículas. Su relevancia radica en aplicar técnicas de aprendizaje profundo (LoRA, segmentación de instancias sobre point clouds) a la reconstrucción de eventos en detectores de neutrinos y física de altas energías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de instancias sobre nube de puntos (encoder `panda-v2.pilarnet-m` + cabeza de segmentación); adaptación LoRA de rango 16 |
| Parametros totales | 60.427.164 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada como nube de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Dataset de entrenamiento | DeepLearnPhysics/PILArNet-M |
| Tamano del repositorio | 0,2 GB |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo es una red de segmentación de instancias que procesa nubes de puntos generadas por el detector Panda V2. El encoder `panda-v2.pilarnet-m` está preentrenado sobre el conjunto PILArNet-M, un dataset de eventos de física de partículas. Sobre ese encoder se aplica una adaptación LoRA de rango 16, seguida de un ajuste fino conjunto con la cabeza de segmentación sobre 1.000 eventos etiquetados de PILArNet-M. Los pesos publicados corresponden al mejor checkpoint de validación de la ejecución `panda-v2-lar-n1000-from-lar`, seleccionado y evaluado sobre el split de test del artículo.

La innovación principal del trabajo ("Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics") es el aprendizaje de representaciones a nivel de sensor que se transfiere entre dominios de física de altas energías y física nuclear. El uso de LoRA permite adaptar un encoder preentrenado a la tarea de segmentación con un coste de ajuste reducido. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens o eventos de preentrenamiento, la composición completa del dataset ni si se emplearon técnicas de refuerzo (RLHF/DPO), que en cualquier caso no aplican a este tipo de modelo.

## Capacidades

- Segmentación de instancias sobre nubes de puntos: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Procesamiento de eventos del detector Panda V2 (`panda-detector-v2m1`) a nivel de sensor.
- Transferencia desde un encoder preentrenado en PILArNet-M, lo que permite reutilizar representaciones aprendidas.
- Adaptación eficiente mediante LoRA (rango 16), orientada a ajustes con pocos datos etiquetados (1.000 eventos en este caso).
- Inferencia en GPU con soporte de FlashAttention y fallback a backend de atención `torch`.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingües: es un modelo puramente de visión sobre point clouds.

## Casos de uso

- Reconstrucción de eventos en detectores de física de partículas: el modelo segmenta las trazas o depósitos de energía en instancias individuales, lo que permite separar partículas superpuestas en un mismo evento del detector Panda V2.
- Análisis de datos de experimentos de neutrinos: al operar sobre nubes de puntos de PILArNet-M, puede emplearse para identificar y clasificar interacciones en detectores de argón líquido en pipelines de análisis offline.
- Etiquetado asistido de nuevos datos: dado que el modelo se ajustó con solo 1.000 eventos, sirve como base para preetiquetar eventos adicionales y reducir el esfuerzo de anotación manual en campañas de física experimental.
- Transferencia a nuevos detectores o dominios: el esquema encoder + LoRA permite reajustar el modelo con un conjunto pequeño de eventos etiquetados de otro detector, reutilizando las representaciones del encoder preentrenado.
- Control de calidad y validación de simulaciones: comparar las instancias predichas sobre eventos simulados frente a las generadas por el simulador permite detectar discrepancias en la modelización del detector.
- Prototipado rápido en investigación: con 60 millones de parámetros y 0,2 GB de pesos, el modelo se puede cargar y evaluar rápidamente en una GPU para experimentar con variantes de segmentación o de preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,4 millones de parámetros y pesos en safetensors de 0,2 GB, la carga en precisión nativa requiere del orden de 0,25 GB solo para los pesos, más memoria para activaciones de la nube de puntos.
- GPU recomendadas: no especificadas en la información disponible; el modelo se ejecuta con `device="cuda"` y aprovecha FlashAttention cuando está disponible.
- GPUs sin FlashAttention: es necesario pasar `attention_backend="torch"` a `pimm.from_pretrained`.
- Cabida en GPU de consumo: probable por el tamaño del modelo, pero no confirmado en la información proporcionada.
- Opciones de despliegue: librería `pimm` (carga mediante `pimm.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación de instancias sobre nubes de puntos en el dominio de física de partículas.

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado sobre eventos de PILArNet-M y el detector Panda V2; su rendimiento fuera de ese dominio no está garantizado.
- Ajuste fino con solo 1.000 eventos etiquetados, lo que puede limitar la generalización a configuraciones o rangos de energía no representados.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües; cualquier uso en esos ámbitos es inadecuado.
- Riesgo de sesgo hacia la distribución de datos de PILArNet-M y hacia el detector concreto para el que se diseñó.
- La evaluación se realizó sobre el split de test del artículo; no hay benchmarks públicos independientes en la información disponible.
- Requiere seguir las transformaciones de evaluación del fichero de configuración `configs/panda/v2/pilarnet-m/instance-panda-v2m1-1a-transfer-lora.py` del repositorio `pimm` para preparar las entradas correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_pilarnet-m-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Dataset: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Repositorio del código: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
