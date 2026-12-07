# br1-pist/Gemma-4-27B-AgentCoder

## Resumen

Gemma-4-27B-AgentCoder es un ajuste fino del modelo instructivo multimodal google/gemma-4-26B-A4B-it de Google, desarrollado por Bruno Pistone (br1-pist). El modelo parte de la arquitectura Gemma 4 con mezcla de expertos (MoE) y se ha especializado mediante Group Relative Policy Optimization (GRPO) combinado con Reinforcement Learning from AI Feedback (RLAIF) en tareas de codificacion agentica, conversaciones multiturno y uso de herramientas (tool calling).

El objetivo del entrenamiento es premiar la recopilacion de evidencia, la seleccion adecuada de herramientas, el razonamiento sobre causas raiz y la verificacion de afirmaciones. Cada ejemplo de entrenamiento representa un punto de decision en una conversacion de agente registrada: la politica genera turnos candidatos del asistente y un juez LLM los puntua contra una rubrica y una respuesta de referencia.

El checkpoint resultante es un export fusionado en BF16 que conserva el codificador de vision y el procesador del modelo base, aunque el entrenamiento GRPO solo utilizo datos de texto y uso de herramientas, sin ejemplos de imagen o video. El modelo tiene 25.805.933.872 parametros reales segun safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4) con codificador de vision |
| Parametros totales | 25.805.933.872 (25,8 B) |
| Parametros activos | 4 B (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export en BF16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B A4B, un transformer con mezcla de expertos en el que se activan aproximadamente 4.000 millones de parametros por token. Incluye un codificador de vision y procesador de imagen/video, aunque el `audio_config` es `null`, por lo que no es un modelo de audio. El ajuste fino emplea LoRA sobre las proyecciones de atencion y MLP compartidas del modelo de lenguaje, mientras que los modulos de vision y los parametros de los expertos enrutados permanecen congelados.

El entrenamiento utiliza GRPO con RLAIF: cada ejemplo es un punto de decision en una conversacion de agente grabada, la politica genera turnos candidatos y un juez LLM los evalua contra una rubrica y una respuesta de referencia. Se usan respuestas de herramientas registradas, sin ejecutar herramientas reales ni desplegar tareas interactivas completas. El objetivo premia la recopilacion de evidencia, la seleccion de herramientas, el razonamiento causal y la verificacion de afirmaciones. El export fusionado se guardo con Transformers 5.23.0 y usa `Gemma4ForConditionalGeneration` con `Gemma4Processor`.

Una innovacion tecnica relevante es el soporte nativo de modo pensamiento con delimitadores de canal de razonamiento (etiquetas think) y un protocolo propio de tool calling: las llamadas se renderizan como `<|tool_call>call:function_name{...}<tool_call|>` y las respuestas como `<|tool_response>...<tool_response|>`. Se recomienda `attn_implementation="sdpa"` porque las capas de atencion global tienen dimension de cabeza 512, lo que excede el limite de los kernels estandar de FlashAttention 2 en CUDA.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo pensamiento opcional (`enable_thinking`).
- Generacion y asistencia de codigo, incluyendo investigacion de repositorios.
- Tool calling / function calling con esquemas JSON y protocolo nativo de Gemma 4.
- Razonamiento multi-paso y flujos de agente con turnos encadenados.
- Conversaciones multiturno con historial de llamadas a herramientas.
- Capacidad multimodal heredada del modelo base (vision imagen/video) presente en los pesos, aunque no entrenada en este ajuste.
- No soporta audio (`audio_config` es `null`).

## Casos de uso

- Asistente de codigo en produccion: el modelo puede generar funciones y parches en Python y otros lenguajes, integrarse en pipelines de CI/CD como revisor o generador de codigo, y verificar sus propias afirmaciones gracias al entrenamiento en verificacion.
- Investigacion de repositorios: dado un arbol de ficheros, el modelo puede razonar sobre la estructura, proponer comandos de exploracion y encadenar llamadas a herramientas como `list_files` para localizar la causa de un fallo.
- Agente de soporte tecnico multiturno: gestiona conversaciones con historial de tool calls, manteniendo el contexto de las respuestas de herramientas previas y decidiendo el siguiente paso.
- Automatizacion de tareas de desarrollo: orquesta llamadas a funciones (busqueda, lectura de ficheros, ejecucion de tests) en flujos de varios pasos con razonamiento explicito.
- Generacion de codigo asistida por herramientas: combina generacion de texto con function calling para consultar documentacion o APIs antes de escribir el codigo.
- Evaluacion y depuracion de agentes: al estar entrenado sobre puntos de decision de conversaciones de agente, sirve como modelo de referencia para analizar trayectorias y seleccion de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de entrenamiento registradas no establecen una mejora sobre el modelo base en una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para inferencia comoda.
- En cuantizacion de 8 bits: alrededor de 26 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantizacion de 4 bits o con offload.
- En cuantizacion de 4 bits: aproximadamente 13-15 GB de pesos, cabe en GPUs consumer de 16-24 GB (RTX 4080, 4090, A5000).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 o A6000 para cuantizaciones de 8/4 bits.
- Despliegue: transformers 5.23.0 con `AutoModelForImageTextToText`, `device_map="auto"` y `attn_implementation="sdpa"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-27B-AgentCoder | 25,8 B (4 B activos) | no disponible | Apache 2.0 | Hugging Face (br1-pist) |
| google/gemma-4-26B-A4B-it | 26 B (4 B activos) | no disponible | Apache 2.0 | Hugging Face (Google) |
| Modelos de codigo agentico de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base, del que este checkpoint es un ajuste fino con LoRA fusionado.

## Limitaciones y advertencias

- El entrenamiento GRPO no ejecuto herramientas reales ni desplego tareas interactivas completas; uso respuestas de herramientas registradas, lo que puede limitar la generalizacion a entornos reales.
- No se han publicado evaluaciones independientes que demuestren mejora sobre el modelo base; las metricas de entrenamiento no son evidencia de rendimiento superior.
- El modelo esta entrenado principalmente en ingles; el soporte multilingue no esta documentado.
- Aunque conserva los pesos de vision, no recibio entrenamiento con imagenes o video, por lo que su rendimiento multimodal puede degradarse respecto al base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en afirmaciones sobre codigo o APIs no verificadas.
- Sesgos no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene revisar ambas antes de desplegar en produccion.
- Requiere Transformers 5.23.0 y `sdpa`; el uso de FlashAttention 2 falla por la dimension de cabeza de 512 en las capas de atencion global.
- El template por defecto tiene `enable_thinking=False`; para reproducir el comportamiento de entrenamiento hay que pasar `enable_thinking=True` y `preserve_thinking=True`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/br1-pist/Gemma-4-27B-AgentCoder
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
