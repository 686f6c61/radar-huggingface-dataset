# DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_tpcpp-10m-1k

## Resumen

Panda V2 instance segmentation es un modelo de aprendizaje profundo para física de partículas, desarrollado por el grupo DeepLearnPhysics, que aborda la segmentación de instancias en nubes de puntos de detectores de proyección temporal (TPC). El modelo combina un encoder `panda-v2.pilarnet-m` preentrenado sobre el conjunto PILArNet-M con una cabeza de segmentación de instancias, adaptado mediante LoRA de rango 16 y afinado sobre 1.000 eventos etiquetados del conjunto TPCpp-10M. Forma parte del trabajo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611).

El modelo resuelve la tarea de asignar a cada punto de la nube de puntos un identificador de instancia, una clase y una confianza, lo que permite separar trazas y depósitos de energía superpuestos en el volumen del detector. Es relevante para la reconstrucción de eventos en experimentos como sPHENIX, donde la densidad de partículas hace necesaria una segmentación robusta a nivel de sensor.

Con 59,8 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a inferencia sobre GPU, distribuido en formato safetensors y consumido a través de la librería `pimm`. No es un modelo de lenguaje: no genera texto ni soporta instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de instancias sobre nube de puntos (encoder Panda V2 `pilarnet-m` + cabeza de instancias) |
| Parametros totales | 59.836.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada como nube de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `pimm`) |

## Arquitectura y entrenamiento

El modelo es un segmentador de instancias para nubes de puntos construido sobre el detector Panda V2 (`panda-detector-v2m1`). El encoder es `panda-v2.pilarnet-m`, preentrenado en el conjunto PILArNet-M, un corpus de eventos simulados de TPC. Sobre ese encoder se aplica una adaptación LoRA de rango 16 y un ajuste fino conjunto con la cabeza de segmentación sobre 1.000 eventos etiquetados de TPCpp-10M. El checkpoint publicado corresponde a la mejor validación de la ejecución `panda-v2-sphenix-n1000-from-lar`, evaluado sobre el split de test del artículo.

El entrenamiento parte de un régimen de transferencia desde LArTPC (argón líquido) hacia el dominio de sPHENIX, según indica el nombre de la ejecución. La model card no detalla el número de tokens ni la composición exacta del dataset más allá de las referencias a PILArNet-M y TPCpp-10M. Se recomienda usar las transformaciones de evaluación del fichero de configuración `configs/panda/v2/tpcpp-10m/instance-panda-v2m1-1a-transfer-lora.py` del repositorio `pimm`, y pasar `attention_backend="torch"` en GPUs sin FlashAttention.

## Capacidades

- Segmentación de instancias en nubes de puntos: asigna a cada punto un identificador de instancia, una clase y una confianza mediante `model.postprocess(output)`.
- Reconstrucción de eventos en detectores TPC: separación de trazas y depósitos superpuestos a nivel de sensor.
- Transferencia entre dominios: el ajuste desde LArTPC hacia sPHENIX permite reutilizar representaciones aprendidas en otro tipo de detector.
- Adaptación eficiente con LoRA de rango 16, lo que reduce el coste de afinado sobre nuevos conjuntos de eventos.
- Inferencia en GPU con backend de atención configurable (FlashAttention o `torch`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Reconstrucción de eventos en sPHENIX: el modelo segmenta las nubes de puntos de un evento para separar las trazas de partículas cargadas y los depósitos de energía, paso previo al análisis físico.
- Etiquetado de instancias en datos simulados de TPC: se usa para generar ground truth de instancias sobre grandes volúmenes de eventos simulados de TPCpp-10M.
- Transferencia a nuevos detectores: gracias al esquema LoRA de rango 16, se puede afinar sobre unos pocos miles de eventos etiquetados de un detector distinto partiendo del encoder preentrenado.
- Control de calidad de simulaciones: comparar la segmentación del modelo con la verdad de simulación permite detectar sesgos en los generadores de eventos.
- Preprocesado para pipelines de reconstrucción: la salida por punto (instancia, clase, confianza) se integra como etapa previa a algoritmos de tracking o clustering.
- Investigación en representaciones a nivel de sensor: el checkpoint sirve como base para estudiar la transferencia entre física de altas energías y física nuclear, objetivo del artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que los pesos corresponden al mejor checkpoint de validación evaluado sobre el split de test del artículo, pero no reproduce las métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 59,8 M de parámetros (unos 240 MB en fp32 y unos 120 MB en fp16), por lo que la VRAM necesaria para los pesos es inferior a 1 GB; el consumo real depende del tamaño del lote de nubes de puntos.
- GPU recomendadas: cualquier GPU con soporte CUDA; se menciona explícitamente el uso de FlashAttention cuando está disponible.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamaño del modelo.
- Opciones de despliegue: la librería `pimm` (`pimm.from_pretrained(..., device="cuda")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos con otros segmentadores de instancias para nubes de puntos en física de partículas, ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico de dominio: solo es válido para nubes de puntos de detectores TPC; no procesa texto, imágenes ni audio.
- Dependencia del preprocesado: requiere las transformaciones de evaluación del fichero de configuración de `pimm`; un preprocesado distinto degrada la salida.
- Backend de atención: en GPUs sin FlashAttention es obligatorio pasar `attention_backend="torch"`, lo que puede reducir el rendimiento.
- Afinado sobre solo 1.000 eventos: el ajuste fino es limitado y puede no generalizar a condiciones de detector o rangos de energía fuera de la distribución de TPCpp-10M.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de segmentaciones erróneas en eventos con alta ocupación o ruido.
- Sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_tpcpp-10m-1k
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Artículo: https://arxiv.org/abs/2609.00611
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Dataset TPCpp-10M: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
