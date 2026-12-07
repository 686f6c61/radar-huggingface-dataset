# DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_wand-sk-like-1k

## Resumen

panda-v2-instance.pilarnet-m_ft_wand-sk-like-1k es un modelo de segmentación de instancias para datos de física de partículas, desarrollado por el grupo DeepLearnPhysics. Se trata de un ajuste fino (fine-tuning) del codificador panda-v2.pilarnet-m, preentrenado sobre el conjunto PILArNet-M, que ha sido adaptado mediante LoRA (rango 16) y reentrenado junto con la cabeza de segmentación sobre 1.000 eventos etiquetados del conjunto WAND SK-like. El modelo forma parte del detector Panda V2 (panda-detector-v2m1) y se distribuye a través de la librería pimm.

El modelo resuelve el problema de asignar identificadores de instancia, clases y confianzas a cada punto de una nube de puntos procedente de detectores de física de partículas, una tarea fundamental para la reconstrucción de trazas y la identificación de eventos en experimentos de física de altas energías y nuclear. Con 60.122.830 parámetros totales y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a la inferencia sobre GPU.

Este checkpoint concreto corresponde a los pesos evaluados en el split de test del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611), siendo el mejor checkpoint de validación de la ejecución `panda-v2-wand-n1000-from-lar-nersc`. Es relevante como ejemplo de transferencia de representaciones a nivel de sensor entre dominios de física, combinando preentrenamiento masivo con ajuste fino eficiente mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de nubes de puntos (point cloud) con codificador Panda V2 y cabeza de segmentación de instancias; adaptación LoRA de rango 16 |
| Parametros totales | 60.122.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el detector Panda V2 (`panda-detector-v2m1`), cuya columna vertebral es el codificador `panda-v2.pilarnet-m`, preentrenado sobre el conjunto de datos PILArNet-M de física de partículas. Sobre este codificador se aplica una adaptación LoRA de rango 16, que permite un ajuste eficiente en parámetros, y se reentrena la cabeza de segmentación de instancias de forma conjunta. El resultado es un modelo que produce, por cada punto de la nube, un identificador de instancia, una clase y una confianza.

El ajuste fino se realizó sobre 1.000 eventos etiquetados del conjunto WAND SK-like, un dominio distinto al del preentrenamiento, lo que constituye un ejercicio de transferencia de representaciones a nivel de sensor entre física de altas energías y física nuclear. El checkpoint publicado corresponde al mejor punto de validación de la ejecución `panda-v2-wand-n1000-from-lar-nersc`, y es el que se evalúa en el split de test del artículo asociado. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni el uso de RLHF/DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Segmentación de instancias sobre nubes de puntos: asigna un identificador de instancia, una clase y una confianza a cada punto de entrada.
- Transferencia de representaciones entre dominios de física (preentrenamiento en PILArNet-M, ajuste en WAND SK-like).
- Inferencia sobre GPU con soporte de FlashAttention; en GPUs sin FlashAttention se puede usar el backend `attention_backend="torch"`.
- Postprocesado integrado mediante `model.postprocess(output)` para obtener identificadores de instancia, clases y confianzas por punto.
- Integración con la librería `pimm` y carga mediante `pimm.from_pretrained`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción de eventos en detectores de física de partículas: el modelo segmenta las nubes de puntos de un evento para separar instancias (trazas o depósitos) y facilitar la reconstrucción posterior, aprovechando el preentrenamiento en PILArNet-M.
- Identificación de partículas en experimentos SK-like: al estar ajustado sobre 1.000 eventos de WAND SK-like, es adecuado para clasificar y separar instancias en datos con esa morfología concreta.
- Transferencia a nuevos detectores con pocos datos: el uso de LoRA de rango 16 demuestra un flujo de trabajo para adaptar un codificador preentrenado a un dominio nuevo con un conjunto etiquetado reducido.
- Evaluación comparativa de representaciones a nivel de sensor: sirve como referencia en estudios que comparan codificadores preentrenados en física de altas energías frente a física nuclear.
- Prototipado en investigación: con 60 millones de parámetros y 0,2 GB de pesos, permite iterar rápidamente en entornos de investigación con una sola GPU.
- Integración en pipelines de análisis con `pimm`: la API `from_pretrained` y `postprocess` facilita incorporar el modelo a flujos de procesamiento de eventos existentes.
- Reproducibilidad de resultados del artículo: al ser el checkpoint evaluado en el split de test, permite reproducir las cifras publicadas en arXiv:2609.00611.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que estos pesos son los evaluados en el split de test del artículo, pero no incluye cifras concretas de métricas de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,1 millones de parámetros y pesos en safetensors de 0,2 GB, la inferencia en precisión completa requiere del orden de unos pocos GB de VRAM, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible. La model card menciona el uso de CUDA y la opción de FlashAttention, lo que sugiere GPUs NVIDIA compatibles.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño, es plausible que quepa en GPUs de consumo, pero no se dispone de datos verificados.
- Opciones de despliegue: librería `pimm` (carga mediante `pimm.from_pretrained`), con backend de atención `torch` para GPUs sin FlashAttention.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de segmentación de instancias en nubes de puntos para física de partículas, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo especializado en un dominio muy concreto (nubes de puntos de física de partículas); no es aplicable a tareas de texto, visión general o lenguaje.
- El ajuste fino se realizó sobre solo 1.000 eventos de WAND SK-like, lo que puede limitar la generalización a otros detectores o distribuciones de datos distintas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución; es necesario contactar con el autor antes de usarlo en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación (concepto no aplicable a este tipo de modelo) ni métricas de robustez.
- La dependencia de la librería `pimm` y de transformaciones de evaluación específicas (`configs/panda/v2/wand-sk-like/instance-panda-v2m1-1a-transfer-lora.py`) implica que la preparación de entradas debe seguir estrictamente la configuración del repositorio.
- En GPUs sin FlashAttention es necesario pasar `attention_backend="torch"`, lo que puede afectar al rendimiento.
- El modelo tiene solo 59 descargas y 0 likes, por lo que su validación por la comunidad es aún muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.pilarnet-m_ft_wand-sk-like-1k
- Codificador base: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo (arXiv): https://arxiv.org/abs/2609.00611
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Dataset WAND SK-like: https://huggingface.co/datasets/DeepLearnPhysics/wand-sk-like
