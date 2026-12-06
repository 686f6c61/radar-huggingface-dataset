# DeepLearnPhysics/panda-v2-instance.pilarnet-m

## Resumen

panda-v2-instance.pilarnet-m es un modelo de segmentación de instancias por punto (point-cloud instance segmentation) desarrollado por DeepLearnPhysics para procesar eventos del detector de partículas Panda V2 (`panda-detector-v2m1`). El modelo parte de un encoder `panda-v2.pilarnet-m` preentrenado sobre el conjunto PILArNet-M y se adapta mediante LoRA de rango 16, con un cabezal de segmentación afinado sobre 1 millón de eventos etiquetados. Los pesos publicados corresponden al mejor checkpoint de validación del run `panda-v2-lar-n1m-fp16` y son los que se evalúan en el artículo asociado.

El modelo tiene 60.427.164 parámetros totales y se distribuye en formato safetensors dentro de la librería `pimm` (particle imaging models), con un tamaño de repositorio de 0.2 GB. No es un modelo de lenguaje: no genera texto ni mantiene conversaciones, sino que asigna identificadores de instancia, clases y confianzas a cada punto de una nube de puntos procedente de un evento físico.

Su relevancia actual radica en la aplicación de técnicas de foundation models y adaptación eficiente (LoRA) a física de partículas, en la línea del trabajo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics". Es una pieza especializada para pipelines de análisis de detectores, no una herramienta de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de nube de puntos (Panda V2, `panda-v2.pilarnet-m`) con cabezal de segmentación de instancias; adaptación LoRA de rango 16 |
| Parametros totales | 60.427.164 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo sobre nubes de puntos, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el run de referencia es fp16) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria de inferencia | pimm |
| Dataset de entrenamiento | DeepLearnPhysics/PILArNet-M (1M eventos etiquetados para el fine-tuning) |
| Detector objetivo | Panda V2 (`panda-detector-v2m1`) |
| Backend de atencion | FlashAttention por defecto; `attention_backend="torch"` en GPUs sin FlashAttention |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos fases. Primero se dispone de un encoder preentrenado sobre PILArNet-M (`panda-v2.pilarnet-m`), que aprende representaciones a nivel de sensor para eventos de física de altas energías y nuclear. Sobre ese encoder se aplica una adaptación LoRA de rango 16 y se entrena conjuntamente con el cabezal de segmentación de instancias sobre 1 millón de eventos etiquetados de PILArNet-M. El resultado es un modelo que produce, para cada punto de la nube, un identificador de instancia, una clase y una confianza, según el método `postprocess` de la API `pimm`.

El pipeline de inferencia requiere preprocesar las entradas con las transformaciones de evaluación definidas en `configs/panda/v2/pilarnet-m/instance-panda-v2m1-0a-lora.py` del repositorio `particle-imaging-models`. El modelo se ejecuta en fp16 en el run de referencia y admite selección de backend de atención para GPUs sin FlashAttention. No se detalla en la información disponible el número total de tokens ni la composición completa del dataset más allá de PILArNet-M, ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Segmentación de instancias por punto sobre nubes de puntos de eventos del detector Panda V2.
- Asignación de clase e identificador de instancia a cada punto, con puntuaciones de confianza.
- Extracción de representaciones a nivel de sensor mediante el encoder preentrenado.
- Adaptación eficiente mediante LoRA, lo que permite reutilizar el encoder base en tareas derivadas.
- Ejecución en GPU con backend de atención configurable (FlashAttention o `torch`).
- Integración con la librería `pimm` mediante `from_pretrained` y `postprocess`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción de eventos en experimentos de física de partículas: el modelo asigna instancias a los puntos del detector Panda V2, lo que permite separar trazas y depósitos de energía superpuestos en un mismo evento.
- Análisis de datos de detectores de argón líquido: al estar entrenado sobre PILArNet-M, es adecuado para segmentar interacciones en detectores tipo LArTPC simulados con ese conjunto.
- Pipelines de selección de eventos: la salida por punto con clases y confianzas puede alimentar etapas posteriores de reconstrucción y clasificación de eventos en cadenas de análisis offline.
- Investigación en foundation models para física: sirve como punto de partida para fine-tuning con LoRA sobre nuevos detectores o conjuntos de datos, reutilizando el encoder `panda-v2.pilarnet-m`.
- Evaluación comparativa de métodos de segmentación de instancias en nubes de puntos: al ser los pesos exactos evaluados en el artículo, permite reproducir los resultados del split de test.
- Prototipado en entornos con GPUs modestas: con 60M de parámetros y 0.2 GB de pesos, el modelo es ligero y puede desplegarse en una sola GPU para experimentación.
- Docencia y divulgación en física computacional: permite ilustrar técnicas de adaptación eficiente y segmentación de instancias sobre datos realistas de detectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que estos pesos son los evaluados en el split de test del artículo "Panda Diplomacy: Sensor-level Representation Learning across High-Energy and Nuclear Physics" (arXiv:2609.00611), pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 60,4M de parámetros en fp16 los pesos ocupan aproximadamente 0,12 GB, por lo que el consumo vendrá dominado por activaciones y tamaño de lote.
- GPU recomendadas: no se especifican en la información disponible; el modelo se ejecuta en CUDA (`device="cuda"`) y admite GPUs sin FlashAttention usando `attention_backend="torch"`.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (0,2 GB de repositorio); no se detallan modelos concretos.
- Opciones de despliegue: librería `pimm` (obligatoria para la API `from_pretrained` y `postprocess`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación de instancias en nubes de puntos para física de partículas ni sus métricas.

## Limitaciones y advertencias

- Modelo de dominio específico: solo es válido para eventos del detector Panda V2 y datos compatibles con PILArNet-M; no es un modelo de propósito general.
- Requiere el preprocesado exacto definido en `configs/panda/v2/pilarnet-m/instance-panda-v2m1-0a-lora.py`; usar otras transformaciones puede degradar los resultados.
- Dependencia de la librería `pimm` y de su API concreta; no es directamente interoperable con ecosistemas estándar de inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Sin datos publicados de sesgos, tasas de alucinación o robustez fuera del dominio de evaluación.
- El modelo se distribuye como adaptación LoRA más cabezal sobre un encoder base; su comportamiento depende del encoder `panda-v2.pilarnet-m`.
- No dispone de soporte multilingüe ni de generación de texto; cualquier expectativa en ese sentido es incorrecta.
- Con solo 76 descargas y 0 likes, la validación por parte de la comunidad es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepLearnPhysics/panda-v2-instance.pilarnet-m
- Encoder base: https://huggingface.co/DeepLearnPhysics/panda-v2.pilarnet-m
- Dataset PILArNet-M: https://huggingface.co/datasets/DeepLearnPhysics/PILArNet-M
- Repositorio pimm: https://github.com/DeepLearnPhysics/particle-imaging-models
- Artículo: https://arxiv.org/abs/2609.00611
