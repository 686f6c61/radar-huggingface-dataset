# ETME-TECH/EliasAI-Micro-v3.2

## Resumen

EliasAI-Micro-v3.2 es un modelo de lenguaje conversacional en alemán de tamano ultrakompacto (aproximadamente 1.000 millones de parametros segun los pesos safetensors publicados), desarrollado por Elias Rickert bajo el sello ETME TECH. Se construye como un ajuste fino del modelo base Qwen/Qwen3.5-0.8B-Base, del que hereda la arquitectura transformer de la familia Qwen 3.5, y esta disenado especificamente para entornos de borde (edge): portatiles, moviles Android y Raspberry Pi 5.

El modelo resuelve el problema de disponer de un asistente conversacional aleman con razonamiento breve, llamada a herramientas (tool calling) compatible con MCP y OpenAI, y anclaje dinamico de system prompt, todo ello en un tamano que cabe en menos de 1 GB cuantizado. Incorpora un modo de pensamiento corto en aleman mediante etiquetas think antes de cada respuesta, y ha sido entrenado con SFT y DPO+RPO para eliminar bucles de repeticion y mejorar el calculo aritmetico y horario.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parametros puede ejecutar tool calling nativo con JSON limpio y abstenerse de invocar herramientas en conversacion trivial, algo poco habitual en esta escala. Su licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integracion en aplicaciones locales y despliegues sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, tag qwen3_5_text) |
| Parametros totales | 1.006.672.704 (segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_0 (~615 MB), Q8_0 (~1,01 GB); pesos safetensors en BF16 |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base, un transformer denso de la familia Qwen 3.5 orientado a texto. Sobre esa base se aplica una pipeline en dos etapas descrita por el autor. La primera etapa consiste en SFT con aproximadamente 7.066 ejemplos que combinan conocimiento, anclaje de system prompt, tool calling MCP y replay de dialogos V7, usando LoRA nativo en BF16 con rango r=32 y entrenamiento conjunto de tokens especiales. La segunda etapa aplica DPO con RPO (rpo_alpha=0.55) sobre 844 pares (350 pares on-policy propios mas 550 pares depurados), con LoRA de rango r=16, orientada a eliminar bucles de repeticion y corregir errores tipicos de modelos pequenos en aritmetica y horas.

La innovacion destacable es el entrenamiento conjunto de tokens especiales para las etiquetas think, tools, tool_call y tool_response, que permite al modelo alternar entre razonamiento interno, invocacion de herramientas y respuesta final. El autor reporta una precision de recompensa de validacion del 98,15 por ciento con un margen de +0,906 en la etapa DPO. No se detalla la composicion exacta del corpus de preentrenamiento del modelo base ni el numero total de tokens vistos.

## Capacidades

- Generacion de texto conversacional en aleman con tono estable y personalidad definida.
- Razonamiento breve en aleman mediante etiquetas think antes de responder.
- Tool calling nativo compatible con MCP y con el esquema de OpenAI, con parametros JSON limpios.
- Herramientas de ejemplo soportadas: math_calculate, math_time_calc, search_web, search_current_time y herramientas MCP personalizadas.
- Abtencion inteligente de herramientas: no invoca tools en conversacion trivial (saludos, identidad, charla), con 0 fugas de herramienta en 68 pruebas sin MCP.
- Anclaje dinamico de system prompt: utiliza como conocimiento propio hechos, precios, horarios o codigos incluidos en el system prompt.
- Calculo aritmetico y horario mejorado, incluyendo potencias y sumas de minutos.
- Capacidad multilingue limitada: el modelo esta entrenado y orientado al aleman; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local en aleman: el modelo gestiona dialogos multi-turno con razonamiento breve y respuestas estables, adecuado para integrarse en portatiles o moviles Android sin conexion a la nube.
- Automatizacion del hogar con MCP: mediante herramientas personalizadas como led_set_color, el modelo traduce ordenes en lenguaje natural a llamadas JSON para controlar dispositivos, con abtencion cuando la peticion no requiere accion.
- Calculo y conversion de horarios en produccion: el uso de math_time_calc y math_calculate permite resolver sumas de tiempo y operaciones aritmeticas exactas sin depender de la precision del modelo, util en agendas y planificadores.
- Busqueda web asistida: con search_web y search_current_time, el modelo puede responder a preguntas sobre hechos actuales o personajes publicos invocando la herramienta y sintetizando el resultado en aleman.
- Atencion al cliente de nicho en aleman: el anclaje de system prompt permite inyectar precios, horarios de apertura y condiciones de pago, de modo que el modelo responde con datos del negocio sin necesidad de fine-tuning adicional.
- Despliegue en Raspberry Pi 5 o dispositivos de borde: con cuantizacion Q4_0 (~615 MB) el modelo cabe en memoria y ofrece latencia baja, apropiado para kioscos, asistentes de voz locales o demos embebidas.
- Prototipado rapido de agentes con tool calling: la compatibilidad con el esquema OpenAI y MCP permite integrarlo en pipelines existentes de agentes sin adaptadores adicionales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| V7-Live-Benchmark (sin herramientas) | 14 / 14 superados (100 %) | Evalua etiquetas think, contenido, estilo, pureza linguistica y parada EOS |
| MCP-Tool-Calling-Benchmark | 8 / 8 interno | Pruebas internas de llamada a herramientas |
| MCP-Tool-Calling-Benchmark | 12 / 12 end-to-end en vivo | Ejecutado en llama-server, incluye 5/5 de abtencion en charla trivial |
| Fugas de herramienta sin MCP | 0 / 68 | Pruebas de no invocacion sin herramientas conectadas |
| Throughput | ~268 tokens/s | GPU de escritorio, cuantizacion Q8_0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB con Q4_0 y 1,0 GB con Q8_0 para los pesos; el consumo real depende del contexto y del backend.
- GPU recomendadas: cualquier GPU de escritorio moderna sirve; el autor reporta ~268 tokens/s en GPU de escritorio con Q8_0. Para maxima velocidad, A100 o H100 no son necesarias dado el tamano, pero funcionan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: llama.cpp y llama-server (usado por el autor), Ollama, y cualquier runtime compatible con GGUF; los pesos safetensors permiten vLLM o TGI si se dispone de GPU.
- Latencia y throughput: ~268 tokens/s en GPU de escritorio con Q8_0; en Raspberry Pi 5 y moviles Android el rendimiento sera inferior pero funcional segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EliasAI-Micro-v3.2 | ~1,0 B | No disponible | Aleman | Apache 2.0 | safetensors, GGUF |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | No disponible | Multilingue (base) | No disponible en la informacion | safetensors |
| EliasAI-7B-v3.2 | ~7 B | No disponible | Aleman | No disponible en la informacion | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada. La comparacion con Qwen3.5-0.8B-Base es estructural (es su modelo base), no de rendimiento.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en aleman: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en hechos, cifras y datos actuales cuando no hay herramientas conectadas o anclaje de system prompt.
- Longitud de contexto no documentada: no se puede planificar el uso con contextos largos sin verificacion empirica.
- El rendimiento en tool calling depende de la definicion correcta de las herramientas y del esquema JSON; errores en el esquema pueden provocar llamadas fallidas.
- Las cifras de benchmarks (14/14, 8/8, 12/12, 0/68) son pruebas internas del autor, no evaluaciones independientes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base puede tener condiciones propias que conviene revisar antes de produccion.
- El modelo es muy pequeno (~1 B): la profundidad de razonamiento y el conocimiento factual son limitados en comparacion con modelos de mayor tamano.
- Fecha de publicacion futura (2026-12-09) en los metadatos: verificar la vigencia y el estado real del repositorio antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-Micro-v3.2
- Sitio del autor: https://etme.tech
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
