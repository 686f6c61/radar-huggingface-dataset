# DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_pilarnet-m-1k

## Resumen

panda-v2-instance.tpcpp-10m_ft_pilarnet-m-1k es un modelo de segmentación de instancias para datos de física de partículas, desarrollado por el grupo DeepLearnPhysics. Se construye sobre el encoder Panda V2 (`panda-detector-v2m1`), preentrenado en el conjunto TPCpp-10M, y se adapta mediante LoRA (rango 16) junto con una cabeza de segmentación, afinado sobre 1.000 eventos etiquetados de PILArNet-M. El resultado es un checkpoint especializado en identificar y separar partículas individuales dentro de nubes de puntos 3D generadas por detectores de proyección temporal (TPC).

El modelo aborda un problema clásico en el análisis de detectores: la segmentación por instancias de las trazas de partículas a partir de la señal de los sensores, sin depender de reconstrucción geométrica explícita. Forma parte del trabajo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics", que propone un enfoque de aprendizaje de representaciones a nivel de sensor compartido entre física de altas energías y física nuclear.

Con 60,4 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia sobre nubes de puntos. Su relevancia radica en la transferencia de un encoder preentrenado a gran escala (TPCpp-10M) hacia una tarea concreta con pocos datos etiquetados (1.000 eventos), un patrón habitual en dominios científicos donde el etiquetado es costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Panda V2 (panda-detector-v2m1) con cabeza de segmentación de instancias; adaptación LoRA de rango 16 |
| Parametros totales | 60.427.164 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo sobre nubes de puntos, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | pimm |
| Datos de preentrenamiento | DeepLearnPhysics/tpcpp-10m |
| Datos de afinado | DeepLearnPhysics/PILArNet-M (1.000 eventos etiquetados) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo se compone de un encoder Panda V2 preentrenado sobre el conjunto TPCpp-10M, un corpus a gran escala de eventos de detectores TPC, y una cabeza de segmentación de instancias que produce, por cada punto de la nube, un identificador de instancia, una clase y una confianza. La adaptación al dominio objetivo se realiza en dos fases: primero se insertan adaptadores LoRA de rango 16 en el encoder, y después se afina conjuntamente el encoder adaptado y la cabeza sobre 1.000 eventos etiquetados de PILArNet-M. El checkpoint publicado corresponde al mejor punto de validación de la ejecución `panda-v2-lar-n1000-from-sphenix`, y es el que se evalúa en el split de test del artículo.

El preentrenamiento sobre TPCpp-10M aporta representaciones genéricas de la señal de sensores que se transfieren a la tarea de segmentación con un presupuesto de datos muy reducido. La combinación de LoRA con el afinado de la cabeza reduce el coste de adaptación y permite reutilizar el encoder sin reentrenarlo por completo. El modelo admite distintos backends de atención: por defecto usa FlashAttention cuando está disponible, y en GPUs sin soporte se debe pasar `attention_backend="torch"` a `pimm.from_pretrained`.

## Capacidades

- Segmentación de instancias sobre nubes de puntos 3D procedentes de detectores TPC.
- Asignación por punto de identificador de instancia, clase y confianza mediante `model.postprocess(output)`.
- Transferencia desde un encoder preentrenado a gran escala con solo 1.000 eventos etiquetados.
- Adaptación eficiente mediante LoRA de rango 16, lo que facilita el reajuste a nuevos dominios o detectores.
- Inferencia en GPU con backend de atención configurable (FlashAttention o `torch`).
- Integración con la librería `pimm` para carga, preprocesado e inferencia.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Segmentación de trazas en detectores TPC: el modelo separa las partículas individuales dentro de un evento a partir de la señal de los sensores, lo que permite contar y clasificar partículas sin reconstrucción geométrica previa.
- Análisis de eventos en física de neutrinos: al trabajar directamente sobre la nube de puntos del detector, se puede aplicar a eventos de experimentos tipo LArTPC para identificar interacciones y vértices.
- Preprocesado para pipelines de reconstrucción: las instancias segmentadas sirven como entrada a etapas posteriores de reconstrucción de energía o trayectoria, reduciendo la ambigüedad entre partículas solapadas.
- Prototipado rápido con pocos datos: gracias al preentrenamiento en TPCpp-10M y al ajuste LoRA, un grupo puede adaptar el modelo a un nuevo detector con un conjunto etiquetado pequeño (del orden de 1.000 eventos).
- Evaluación comparativa de encoders: al estar publicado como checkpoint del artículo, sirve como referencia reproducible para comparar estrategias de transferencia en física de partículas.
- Investigación en aprendizaje de representaciones a nivel de sensor: el modelo ejemplifica el enfoque de "Panda Diplomacy" para compartir representaciones entre física de altas energías y física nuclear.
- Despliegue en infraestructura moderada: con 60 millones de parámetros y 0,2 GB de pesos, cabe en GPUs de gama media para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que estos son los pesos evaluados en el split de test del artículo, pero no incluye las métricas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,4 millones de parámetros en safetensors y un repositorio de 0,2 GB, la huella de pesos es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; la model card menciona el uso de CUDA y la opción de FlashAttention, lo que sugiere GPUs NVIDIA compatibles.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: librería `pimm` (`pimm.from_pretrained`), con backend de atención FlashAttention o `torch`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo específico de física de partículas: no es un modelo de lenguaje ni un modelo multimodal general; no debe evaluarse con benchmarks de texto.
- Entrenado y afinado sobre PILArNet-M y TPCpp-10M: el rendimiento fuera de esos dominios o en otros detectores no está garantizado.
- Afinado con solo 1.000 eventos etiquetados: posible sobreajuste al subconjunto y menor robustez ante distribuciones distintas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de un despliegue en producción.
- Riesgo de errores en la asignación de instancias en eventos con partículas muy solapadas o de baja energía; no se documentan métricas de error en la información disponible.
- Requiere el preprocesado con las transformaciones de evaluación del repositorio `pimm`; un preprocesado incorrecto degrada la salida.
- En GPUs sin FlashAttention es obligatorio usar `attention_backend="torch"`, lo que puede afectar al rendimiento.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.tpcpp-10m_ft_pilarnet-m-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Dataset de preentrenamiento: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Dataset de afinado: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Repositorio de código pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
