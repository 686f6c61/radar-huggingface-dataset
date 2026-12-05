# DeepLearnPhysics/panda-v2.tpcpp-10m

## Resumen

Panda-v2.tpcpp-10m es un codificador (encoder) de representaciones para nubes de puntos procedentes de cámaras de proyección temporal (TPC, Time Projection Chamber) en experimentos de física de partículas. Lo desarrolla el grupo DeepLearnPhysics y se distribuye a través de la librería `pimm` (particle imaging models). No es un modelo de lenguaje: es un modelo de visión 3D auto-supervisado que transforma cada punto de una traza de ionización en un vector de 1170 canales que puede alimentar tareas posteriores de reconstrucción, clasificación o segmentación.

El modelo se ha preentrenado mediante auto-destilación (self-distillation) sobre 1 millón de eventos del conjunto TPCpp-10M, simulados en la TPC de sPHENIX, durante 20 épocas (208.334 pasos con batch 96). Los pesos publicados corresponden al codificador del profesor EMA, que es el que se usa en evaluación.

Su relevancia actual reside en que aplica aprendizaje auto-supervisado a nivel de sensor en física de altas energías y nuclear, un campo donde el etiquetado es costoso. El modelo tiene 53.415.792 parámetros, un tamaño contenido que permite inferencia en GPU de consumo, y se publica con snapshots intermedios cada 5.208 pasos para estudiar la evolución del entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de nubes de puntos con auto-destilación (EMA teacher); detalles internos no disponibles |
| Parametros totales | 53.415.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | No aplica (modelo no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Entrada | Nubes de puntos con 4 características por punto |
| Salida | 1170 canales por punto de entrada |
| Librería de carga | pimm |
| Dataset de preentrenamiento | DeepLearnPhysics/tpcpp-10m (1M eventos) |
| Pasos de entrenamiento | 208.334 (20 épocas, batch 96) |

## Arquitectura y entrenamiento

El modelo es un codificador jerárquico de nubes de puntos que se invoca a través de `pimm.from_pretrained` y devuelve la etapa más gruesa de la jerarquía con su cadena de pooling; mediante `upcast().feat` se obtiene una fila por punto de entrada con 1170 canales. Cada punto de entrada tiene 4 características, que deben prepararse con las transformaciones de evaluación del fichero `configs/panda/v2/tpcpp-10m/instance-panda-v2m1-0a-lora.py` del repositorio `pimm`.

El preentrenamiento sigue el esquema Panda V2 auto-supervisado (`panda-ssl-v2m1`) sobre 1 millón de eventos de TPCpp-10M simulados en la TPC de sPHENIX, durante 20 épocas y 208.334 pasos con batch 96. Los pesos liberados son los del codificador del profesor EMA, que es la práctica habitual en auto-destilación para obtener representaciones más estables. El repositorio incluye snapshots intermedios etiquetados de `01-of-40` a `40-of-40`, cada 5.208 pasos (0,5 millones de eventos), lo que permite analizar la dinámica del entrenamiento. En GPUs sin FlashAttention debe pasarse `attention_backend="torch"`, lo que confirma que el codificador usa mecanismos de atención.

## Capacidades

- Extracción de características por punto en nubes de puntos 3D de trazas de ionización en TPC.
- Representaciones de 1170 canales por punto, útiles como entrada a cabezas supervisadas (clasificación de partículas, segmentación semántica, regresión de energía).
- Aprendizaje auto-supervisado a nivel de sensor, sin necesidad de etiquetas durante el preentrenamiento.
- Transferencia a tareas posteriores mediante ajuste fino o adaptadores (el ejemplo de configuración usa LoRA).
- Soporte de snapshots intermedios para experimentos de progresión de entrenamiento.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reconstrucción de trazas en TPC: el codificador genera una representación por punto que puede alimentar un decodificador de agrupamiento para separar trazas superpuestas en eventos de sPHENIX.
- Clasificación de partículas (PID): las características de 1170 canales por punto sirven como entrada a una cabeza ligera que distingue electrones, piones, protones, etc., a partir de la forma de la traza.
- Segmentación semántica de eventos: asignar cada punto a una categoría (traza primaria, secundaria, ruido) usando el codificador como extractor congelado y una cabeza entrenada con pocas etiquetas.
- Ajuste fino con LoRA en experimentos con datos escasos: la configuración `instance-panda-v2m1-0a-lora.py` demuestra el flujo para adaptar el modelo a un subconjunto pequeño de eventos etiquetados.
- Estudio de dinámica de entrenamiento: los 40 snapshots permiten analizar cómo evolucionan las representaciones y elegir el punto óptimo para una tarea concreta sin reentrenar desde cero.
- Preprocesamiento para pipelines de análisis offline: usar el codificador como primer estadio de un pipeline que reduzca nubes de puntos crudas a representaciones compactas antes de etapas más costosas.
- Investigación en aprendizaje auto-supervisado multimodal en física: el modelo sirve como línea base para comparar estrategias de auto-destilación en datos de sensores de física de partículas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 53,4 M de parámetros en fp32, los pesos ocupan aproximadamente 214 MB; en fp16, unos 107 MB. La VRAM real depende del tamaño del lote de puntos y de las activaciones intermedias, no disponible.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para el lote; el modelo cita FlashAttention, por lo que se beneficia de GPUs Ampere o superiores (A100, H100, RTX 30xx/40xx).
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; en GPUs sin FlashAttention debe usarse `attention_backend="torch"`.
- Opciones de despliegue: la librería `pimm` con `pimm.from_pretrained(..., device="cuda")`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (codificadores de nubes de puntos para TPC en física de partículas) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- Modelo específico de dominio: solo procesa nubes de puntos con 4 características por punto y requiere las transformaciones de evaluación exactas del repositorio `pimm`; un preprocesamiento distinto invalida las representaciones.
- Entrenado únicamente con simulación de la TPC de sPHENIX (TPCpp-10M); el rendimiento en datos reales de detector no está documentado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Riesgo de sesgo hacia la distribución de simulación empleada (energías, geometría y tipos de evento de sPHENIX).
- El repositorio ocupa 8,8 GB por los 40 snapshots; conviene descargar solo la revisión necesaria.
- No es un modelo generativo ni conversacional; no debe evaluarse con métricas de lenguaje.
- En GPUs sin FlashAttention es obligatorio cambiar el backend de atención, lo que puede alterar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2.tpcpp-10m
- Repositorio `pimm`: https://github.com/DeepLearnPhysics/particle-imaging-models
- Dataset TPCpp-10M: https://huggingface.co/datasets/DeepLearnPhysics/tpcpp-10m
- Paper (arXiv 2609.00611): https://arxiv.org/abs/2609.00611
