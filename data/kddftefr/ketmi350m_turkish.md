# kddftefr/ketmi350m_turkish

## Resumen

LFM2.5-350M es un modelo de lenguaje de 350 millones de parametros desarrollado por Liquid AI, disenado especificamente para despliegue en dispositivo (on-device) y entornos de borde. Se trata de un fine-tune del checkpoint base LiquidAI/LFM2.5-350M-Base, publicado por el usuario kddftefr bajo el identificador kddftefr/ketmi350m_turkish, aunque la model card conserva la descripcion del modelo original de Liquid AI. La arquitectura es hibrida, combinando 10 bloques de convolucion doblemente gateada con 6 bloques de atencion GQA (Grouped Query Attention) en 16 capas totales.

El modelo emplea un presupuesto de entrenamiento de 28 billones (T) de tokens, una ventana de contexto de 32.768 tokens y un vocabulario de 65.536 entradas. Su propuesta de valor radica en ofrecer inferencia rapida en CPU y hardware movil: segun la model card, alcanza 313 tok/s de decodificacion en una CPU AMD y 188 tok/s en Snapdragon Gen4, funcionando con menos de 1 GB de memoria. Soporta llama.cpp, MLX, vLLM, ONNX y OpenVINO.

Es relevante ahora porque representa la tendencia de modelos pequenos optimizados para edge computing, donde la latencia y el consumo de memoria son criticos. Liquid AI lo posiciona para extraccion de datos, salidas estructuradas y uso de herramientas, no para tareas intensivas en conocimiento ni programacion. El fine-tune publicado por kddftefr no documenta cambios especificos respecto al modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 10 bloques de convolucion doblemente gateada + 6 bloques GQA (16 capas) |
| Parametros totales | 354.483.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF (llama.cpp), ONNX, MLX 8-bit, OpenVINO int8 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors (nativo), GGUF, ONNX, MLX, OpenVINO |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM2, un diseno hibrido que intercala bloques de convolucion doblemente gateada con bloques de atencion GQA. De las 16 capas totales, 10 son bloques convolucionales y 6 son bloques de atencion, lo que reduce el coste computacional frente a un transformer puro y mejora la eficiencia en inferencia secuencial. El vocabulario es de 65.536 tokens y el corte de conocimiento se situa a mediados de 2024.

El entrenamiento se realizo con un presupuesto de 28 billones de tokens, ampliando el pre-entrenamiento desde los 10T tokens de la generacion anterior, seguido de un proceso de reinforcement learning multi-etapa a gran escala. La model card menciona decodificacion a 313 tok/s en CPU AMD y 188 tok/s en Snapdragon Gen4, con un consumo de memoria inferior a 1 GB. No se detalla la composicion exacta del dataset ni si se aplico RLHF o DPO en el fine-tune especifico publicado por kddftefr.

## Capacidades

- Generacion de texto conversacional en 9 idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, espanol y portugues.
- Soporte de tool calling / function calling mediante tokens especiales de llamada a herramienta y formato Pythonic o JSON.
- Capacidad de agentes y razonamiento multi-paso, incluyendo ejecucion de funciones y sintesis de resultados.
- Salidas estructuradas y extraccion de datos, recomendado explicitamente por el autor.
- No se recomienda para tareas intensivas en conocimiento ni programacion.
- No dispone de vision ni audio segun la informacion disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Extraccion de datos estructurados: el modelo puede procesar documentos y devolver JSON o campos concretos, aprovechando su ventana de 32.768 tokens y su entrenamiento orientado a salidas estructuradas.
- Asistentes conversacionales en dispositivo: con menos de 1 GB de memoria y 313 tok/s en CPU, puede ejecutarse en moviles o portatiles sin conexion para atencion al cliente basica.
- Tool calling en pipelines de automatizacion: integrado mediante function calling, puede invocar APIs y encadenar llamadas en flujos de agentes ligeros.
- Clasificacion y etiquetado de texto multilingue: su soporte para 9 idiomas permite categorizar contenido en arabe, chino, japones o coreano en entornos de borde.
- Resumen de documentos en navegador: existe una demo WebGPU de resumen que ilustra su uso en cliente sin backend.
- Filtrado y enrutamiento de consultas: por su baja latencia, puede actuar como primera capa de un sistema mayor para decidir que consultas requieren un modelo de mayor tamano.
- Prototipado rapido en hardware Intel: mediante OpenVINO int8 puede desplegarse en CPUs, GPUs y NPUs de Intel para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de velocidad de inferencia: 313 tok/s de decodificacion en CPU AMD y 188 tok/s en Snapdragon Gen4, con consumo inferior a 1 GB de memoria.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cuantizacion de 8 bits; aproximadamente 0,7 GB para los pesos en safetensors en precision nativa.
- GPU recomendadas: no se especifican modelos concretos; el enfoque es CPU y hardware de borde (AMD CPU, Snapdragon Gen4).
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna puede ejecutarlo, aunque el diseno esta optimizado para CPU y NPU.
- Opciones de despliegue: llama.cpp, MLX (Apple Silicon), vLLM, ONNX Runtime, OpenVINO, Transformers.
- Latencia y throughput: 313 tok/s en AMD CPU y 188 tok/s en Snapdragon Gen4 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LFM2.5-350M (este fine-tune) | 350M | 32.768 | lfm1.0 | Edge / on-device |
| LFM2.5-350M-Base | 350M | 32.768 | lfm1.0 | Base para fine-tuning |
| LFM2.5-350M-GGUF | 350M | 32.768 | lfm1.0 | Cuantizado para llama.cpp |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No recomendado para tareas intensivas en conocimiento ni programacion, segun el propio autor.
- Riesgo de alucinacion inherente a modelos de 350M; la ventana de contexto es amplia pero la capacidad de razonamiento es limitada.
- El fine-tune especifico de kddftefr no documenta que cambios introduce respecto al modelo base ni si anade turco pese al nombre del repositorio.
- La licencia lfm1.0 puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- El corte de conocimiento a mediados de 2024 limita la actualidad de la informacion factual.
- No soporta vision ni audio.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kddftefr/ketmi350m_turkish
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Modelo original: https://huggingface.co/LiquidAI/LFM2.5-350M
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Demo WebGPU: https://huggingface.co/spaces/webml-community/lfm2.5-webgpu-summarizer
- GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- ONNX: https://huggingface.co/LiquidAI/LFM2.5-350M-ONNX
- MLX: https://huggingface.co/LiquidAI/LFM2.5-350M-MLX-8bit
- OpenVINO: https://huggingface.co/OpenVINO/LFM2.5-350M-int8-ov
- Paper: https://arxiv.org/abs/2511.23404
