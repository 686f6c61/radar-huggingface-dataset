# FluidInference/d3-coreml

## Resumen

Decision 3.0 es una familia de modelos de decisión desarrollada por el equipo de vLLM Semantic Router, orientada a clasificación zero-shot sobre peticiones multimodales (texto, imagen y vídeo). A diferencia de un LLM generativo convencional, el modelo no produce texto: ejecuta un único forward pass por consulta y emite una distribución de probabilidad sobre 255 opciones en el último token del prompt. Esta conversión concreta, publicada por FluidInference, empaqueta los pesos en formato Core ML para su ejecución en Apple Silicon, con variantes adicionales en MLX para el modelo edge.

El repositorio agrupa cuatro variantes de distinto tamaño —lite (0,8B), nano (2B), mini (4B) y edge (0,6B)—, cada una derivada de su correspondiente modelo upstream de la colección vLLM-SR. La relevancia actual reside en que permite desplegar un enrutador semántico y clasificador de intenciones completamente en local sobre hardware Apple, sin dependencia de API externas ni de GPUs dedicadas, lo que encaja en arquitecturas de enrutamiento de peticiones (semantic routing) previas a un LLM mayor.

La licencia es Apache-2.0, heredada del modelo upstream, lo que facilita su integración en productos comerciales. El repositorio ocupa 30,8 GB e incluye grafos de texto, torre de visión, tablas de host y un host en Python por cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza de clasificación de 255 vías (readout FP32); no generativa |
| Parametros totales | 0,6B (edge), 0,8B (lite), 2B (nano), 4B (mini) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos Core ML (FP32 en el readout); variante MLX para edge; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (mlpackage/mlmodel) y safetensors; MLX para la variante edge |

## Arquitectura y entrenamiento

La familia Decision 3.0 se compone de transformers multimodales con una torre de visión acoplada a un codificador de texto, rematados por una cabeza de clasificación lineal de 255 clases que se evalúa en el último token del prompt en FP32. El contrato de inferencia es estrictamente de un solo paso: cada pregunta produce un vector de probabilidades sobre las 255 opciones, sin decodificación autoregresiva ni generación de tokens. Esta conversión a Core ML preserva ese contrato y añade grafos específicos para Apple Silicon, además de tablas de host y un host en Python para orquestar la inferencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en los modelos upstream. La model card tampoco detalla innovaciones de atención o decodificación más allá del diseño de clasificación en un único forward pass. Para la variante edge se incluyen pesos MLX y un host MLX que, según el autor, resulta aproximadamente 4 veces más rápido que Core ML en tareas de vídeo.

## Capacidades

- Clasificación zero-shot de peticiones de texto, imagen y vídeo en 255 categorías configurables.
- Salida de probabilidad por opción, apta para umbrales y enrutamiento condicional.
- Procesamiento multimodal: torre de visión integrada para imágenes y fotogramas de vídeo.
- Ejecución en dispositivo sobre Apple Silicon mediante Core ML y MLX.
- Integración con Swift a través de `D3VisionManager` en FluidUse.
- Sin generación de texto: no produce respuestas libres, solo etiquetas y probabilidades.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Enrutamiento semántico previo a un LLM: el modelo clasifica la intención de la consulta en una de 255 categorías y deriva la petición al modelo o pipeline adecuado, reduciendo coste frente a invocar un LLM grande para cada consulta.
- Moderación y filtrado de contenido en local: clasificación de texto e imágenes en categorías de riesgo antes de que la petición llegue al backend, sin enviar datos a servicios externos.
- Clasificación de fotogramas de vídeo en tiempo casi real: la variante edge con MLX procesa vídeo aproximadamente 4 veces más rápido que Core ML, útil para etiquetado en directo en un Mac.
- Automatización de flujos de trabajo en macOS/iOS: integración vía Swift con `D3VisionManager` para decidir acciones dentro de una app a partir de texto o imagen del usuario.
- Investigación en clasificación zero-shot multimodal: banco de pruebas con cuatro tamaños (0,6B a 4B) para estudiar el equilibrio entre precisión y latencia en hardware Apple.
- Preetiquetado de datasets de imagen y vídeo: generación de etiquetas probabilísticas sobre grandes lotes de medios sin GPU dedicada, usando el modelo mini o nano en un Mac con memoria unificada.
- Detección de intención en asistentes de voz o chat: clasificación de la consulta del usuario en una taxonomía cerrada antes de invocar herramientas o respuestas predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la paridad frente a los modelos upstream y una ventaja de velocidad aproximada de 4× de MLX sobre Core ML en vídeo para la variante edge, sin cifras absolutas de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y sucesores) con Core ML; la variante edge admite además MLX.
- VRAM/memoria unificada estimada: el repo completo ocupa 30,8 GB, pero cada variante se carga por separado; edge (0,6B) y lite (0,8B) deberían caber en equipos con 8-16 GB de memoria unificada, mientras que mini (4B) requiere previsiblemente 16 GB o más. No se publican cifras oficiales.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de esta conversión; para esos entornos conviene usar los modelos upstream vllm-sr/d3-*.
- Despliegue: Core ML en macOS/iOS, MLX para la variante edge, host en Python incluido en cada carpeta y host Swift vía FluidUse.
- Latencia y throughput: no disponibles; solo la referencia cualitativa de MLX ~4× más rápido que Core ML en vídeo para edge.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision 3.0 Core ML (esta ficha) | 0,6B-4B | no disponible | Clasificación zero-shot multimodal, 255 vías | Apache-2.0 | Hugging Face, Core ML/MLX |
| vllm-sr/d3-edge (upstream) | 0,6B | no disponible | Igual contrato, pesos originales | Apache-2.0 | Hugging Face |
| vllm-sr/d3-mini (upstream) | 4B | no disponible | Igual contrato, pesos originales | Apache-2.0 | Hugging Face |
| Modelos de clasificación de imagen tipo CLIP | ~0,1B-0,4B | no aplica | Clasificación zero-shot texto-imagen | Varía (MIT, Apache-2.0) | Hugging Face, múltiples runtimes |

La comparación con CLIP es aproximada: Decision 3.0 añade vídeo y una taxonomía fija de 255 opciones, mientras que CLIP opera con prompts de texto libres. No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto libre ni mantener conversaciones; solo devuelve probabilidades sobre 255 opciones predefinidas.
- La taxonomía de 255 clases es fija; cambiar las categorías requiere reentrenamiento o adaptación del upstream, no solo reconfiguración.
- No se documentan sesgos, pero al ser una conversión de modelos upstream sin información sobre su dataset de entrenamiento, el riesgo de sesgo en las categorías es desconocido.
- Riesgo de clasificación errónea en consultas ambiguas o fuera de la taxonomía; conviene usar umbrales de confianza y una clase de rechazo.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento multilingüe correcto.
- Longitud de contexto no disponible, lo que limita la planificación de prompts largos.
- Dependencia de hardware Apple: Core ML no se ejecuta en GPUs NVIDIA ni en servidores Linux convencionales; para esos entornos hay que usar los modelos upstream.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base vllm-sr/d3-* por si hubiera restricciones adicionales no reflejadas en la model card.
- El rendimiento en vídeo depende de la variante: solo edge incluye pesos MLX, que el autor declara más rápidos que Core ML.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FluidInference/d3-coreml
- Colección Decision 3.0 upstream: https://huggingface.co/collections/vllm-sr/decision-30
- Modelo base vllm-sr/d3-lite: https://huggingface.co/vllm-sr/d3-lite
- Modelo base vllm-sr/d3-nano: https://huggingface.co/vllm-sr/d3-nano
- Modelo base vllm-sr/d3-mini: https://huggingface.co/vllm-sr/d3-mini
- Modelo base vllm-sr/d3-edge: https://huggingface.co/vllm-sr/d3-edge
- Repositorio FluidUse (host Swift): https://github.com/FluidInference/FluidUse
