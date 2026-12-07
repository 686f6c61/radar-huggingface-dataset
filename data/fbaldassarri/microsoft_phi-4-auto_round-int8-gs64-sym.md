# fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-sym

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del modelo Phi-4 de Microsoft, publicada por el usuario fbaldassarri. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del checkpoint original `microsoft/phi-4` mediante la técnica de cuantización de solo pesos (WoQ) implementada por Intel AutoRound en su versión 0.16.1. El resultado es un artefacto de aproximadamente 4.700 millones de parámetros almacenados en 8 bits con grupo de tamaño 64 y esquema simétrico, pensado para reducir la huella de memoria y acelerar la inferencia en hardware Intel.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de cuantización INT8 con AutoRound sobre un modelo denso de tipo transformer causal con arquitectura phi3, útil para quienes necesitan desplegar Phi-4 en entornos con restricciones de memoria. Por otro, el autor publica una receta de replicación completa y telemetría de calibración, lo que permite auditar el proceso y reproducirlo. Conviene subrayar que el modelo está etiquetado como `inference: false` en su model card y que no se han publicado evaluaciones de calidad posteriores a la cuantización.

El modelo base Phi-4 es un transformer denso de 14.700 millones de parámetros (según el checkpoint original de Microsoft), pero los pesos de esta versión cuantizada suman 4.702.131.200 parámetros almacenados, coherente con la compresión a 8 bits del checkpoint original. El contexto, los idiomas y las capacidades funcionales heredan las del modelo base, si bien esta ficha solo puede afirmar con certeza lo que figura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, tipo `phi3` (hereda de microsoft/phi-4) |
| Parametros totales | 4.702.131.200 (pesos cuantizados a 8 bits; el checkpoint original de Phi-4 tiene 14.700 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | INT8, group size 64, simetrica, WoQ (SignRound / AutoRound) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Phi-4 es un transformer causal denso de la familia phi3, entrenado por Microsoft. Esta version no introduce cambios arquitectonicos: es una cuantizacion de solo pesos (weights-only quantization) que sustituye los tensores en bfloat16 por enteros de 8 bits con escala por grupo de 64 elementos y cuantizacion simetrica. La calibracion se realizo con 64 muestras, 200 iteraciones de ajuste SignSGD, longitud de secuencia 256 y tamano de lote 2, sobre CPU, con `torch.bfloat16` como tipo de carga. El proceso completo duro 18.638,3 segundos (unos 310,6 minutos) y finalizo el 3 de diciembre de 2026.

La innovacion tecnica destacable es el uso del algoritmo SignRound de Intel AutoRound, que optimiza los parametros de cuantizacion por bloque minimizando la perdida de reconstruccion respecto a la salida en bfloat16. La telemetria publicada indica una mejora media de 2,87x en la perdida por bloque frente al redondeo simple (round-to-nearest), con un peor bloque (indice 39) que solo mejora 1,13x. No se dispone de informacion sobre los datos de entrenamiento originales de Phi-4 ni sobre si hubo RLHF o DPO en esta version, ya que la model card no los detalla.

## Capacidades

- Generacion de texto conversacional: el modelo es de tipo instruct/chat y debe usarse con su plantilla de chat integrada, no con prompts de texto plano.
- Razonamiento y matematicas: hereda las capacidades del checkpoint original Phi-4, si bien esta ficha no puede confirmar el nivel exacto tras la cuantizacion.
- Generacion de codigo: capacidad heredada del modelo base, no verificada en esta version.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (`language: en`).
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en CPU Intel: el modelo esta cuantizado explicitamente para inferencia en CPU Intel mediante intel-extension-for-pytorch, lo que permite ejecutar Phi-4 en servidores sin GPU dedicada y con requisitos de memoria reducidos.
- Inferencia en iGPU Intel Arc: la model card indica soporte para iGPU Arc (por ejemplo, Core Ultra 185H) mediante intel-extension-for-pytorch, adecuado para estaciones de trabajo ligeras o portatiles.
- Inferencia en NPU Intel (AI Boost): soporte declarado via OpenVINO para las NPU de la serie Core Ultra, util para asistentes locales de baja latencia y bajo consumo.
- Prototipado de asistentes conversacionales en ingles: al ser un modelo instruct con plantilla de chat, sirve para construir chatbots de proposito general en entornos de desarrollo con recursos limitados.
- Evaluacion de pipelines de cuantizacion: la receta de replicacion y la telemetria permiten usar este artefacto como referencia para validar flujos de AutoRound en otros modelos.
- Educacion e investigacion: el tamano manejable (18,4 GB de repositorio) y la licencia MIT facilitan su uso en laboratorios academicos para experimentos de cuantizacion y evaluacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye telemetria de perdida de reconstruccion por bloque durante la cuantizacion (mejora media de 2,87x frente a round-to-nearest), que no equivale a metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: al almacenarse en INT8, los pesos ocupan aproximadamente 4,7 GB, mas overhead de activaciones y cache KV; el repo completo pesa 18,4 GB.
- GPU recomendadas: no se especifican GPU en la model card; el artefacto esta orientado a CPU Intel, iGPU Arc y NPU Intel.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), intel-extension-for-pytorch (CPU/iGPU Arc), OpenVINO (NPU Intel). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-sym | 4.702.131.200 (INT8) | No disponible | MIT | Hugging Face | Cuantizacion INT8 de Phi-4 para hardware Intel |
| microsoft/phi-4 (modelo base) | 14.700 millones (bfloat16) | No disponible | MIT | Hugging Face | Checkpoint original sin cuantizar |
| Otras cuantizaciones de Phi-4 (GPTQ, AWQ, GGUF) | Variable | No disponible | MIT (heredada) | Hugging Face | No verificadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara `inference: false`, lo que sugiere que el autor no garantiza que el artefacto funcione correctamente para inferencia tal cual; conviene validarlo antes de usarlo en produccion.
- No hay evaluaciones de calidad publicadas tras la cuantizacion; la telemetria de perdida de reconstruccion no garantiza que se conserven las capacidades del modelo base.
- El modelo solo declara soporte de ingles (`language: en`), por lo que no debe asumirse un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion inherente al modelo base Phi-4; la cuantizacion puede amplificarlo en tareas de razonamiento largo.
- La licencia MIT se hereda del modelo base, pero conviene revisar el enlace de licencia original de Microsoft antes de un uso comercial.
- El artefacto esta optimizado para hardware Intel (CPU, iGPU Arc, NPU); su rendimiento en GPU NVIDIA o AMD no esta documentado.
- El proceso de cuantizacion se realizo sobre CPU con calibracion limitada (64 muestras, secuencia 256), lo que puede afectar a la fidelidad en contextos largos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_round-int8-gs64-sym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- Pipeline de replicacion: https://git.epicdynamic.com/auto-round-pipeline
