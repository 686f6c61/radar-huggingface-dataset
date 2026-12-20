# ITLL/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF

## Resumen

MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF es la version cuantizada en formato GGUF del modelo GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking, un ajuste fino de 1B parametros derivado de openbmb/MiniCPM5-1B. Lo publica el usuario ITLL y esta pensado para despliegue local en runtimes compatibles con llama.cpp (Ollama, LM Studio, jan, KoboldCpp). El modelo incorpora un modo de razonamiento con etiquetas think y una plantilla de chat de MiniCPM5 embebida directamente en los metadatos del GGUF.

La version V2 refuerza especialmente el soporte de tool calling y function calling respecto a la V1, manteniendo capacidades de generacion de codigo, seguimiento de instrucciones y conversacion. Su tamano de 1.080.632.832 parametros lo situa en la categoria de modelos ligeros para ejecucion en CPU o GPU de consumo, con una ventana de contexto declarada de hasta 128K tokens (131.072) segun el config.json del modelo base.

Es relevante ahora porque ofrece una alternativa Apache-2.0 de muy bajo coste computacional para tareas de agentes y function calling en local, con cuantizaciones Q8_0 (~1,1 GB) y F16 (~2,1 GB) listas para usar en entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5, derivado de openbmb/MiniCPM5-1B); detalles internos no disponibles |
| Parametros totales | 1.080.632.832 (~1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | hasta 128K tokens (131.072, segun config.json del modelo base) |
| Tipos de cuantizacion | Q8_0 (~1,1 GB, recomendada por defecto), F16 (~2,1 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existe checkpoint Transformers en el repo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de MiniCPM5-1B, un transformer de 1B parametros de OpenBMB. Sobre esa base se ha realizado un post-entrenamiento con datos de "Fable 5" (V2), orientado a mejorar tool calling, function calling, generacion de codigo y seguimiento de instrucciones. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La innovacion destacable de esta publicacion es la integracion de la plantilla de chat nativa de MiniCPM5 dentro de los metadatos del GGUF, lo que permite usar el modelo en llama.cpp, Ollama, LM Studio, jan o KoboldCpp sin configurar plantillas externas. Ademas, el modelo soporta un modo de razonamiento (thinking) con etiquetas think que puede activarse o desactivarse mediante el parametro enable_thinking.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones.
- Modo de razonamiento con etiquetas think (chain-of-thought); desactivable con enable_thinking=False.
- Tool calling y function calling, reforzados en la version V2 respecto a V1.
- Generacion de codigo, depuracion y flujos de ingenieria de software.
- Razonamiento multi-paso orientado a agentes (segun los benchmarks Tau-Bench y BFCL reportados).
- Capacidades multilingues limitadas a ingles y chino.
- Contexto largo de hasta 128K tokens (sujeto a los limites del runtime y del hardware).
- Compatible con endpoints (tag endpoints_compatible) y con la mayoria de runtimes GGUF.

## Casos de uso

- Agentes locales de tool calling: el modelo puede invocar funciones y APIs en flujos de automatizacion ejecutados en portatiles o servidores sin GPU, gracias a su tamano de 1B y a las cuantizaciones Q8_0/F16.
- Asistente de codigo en IDE o CLI: integrado via llama.cpp u Ollama, puede generar y depurar funciones, sugerir refactors y responder preguntas tecnicas con un coste de memoria inferior a 2 GB en Q8_0.
- Automatizacion de tareas con function calling en pipelines internos: su mejora en BFCL y API-Bank respecto al modelo base lo hace adecuado para orquestar llamadas a APIs en entornos con requisitos de privacidad.
- Chatbot de atencion al cliente en ingles o chino: soporta conversaciones multi-turno con contexto largo (hasta 128K tokens teoricos), util para historiales extensos o documentacion adjunta.
- Prototipado rapido de agentes multi-paso: los resultados en Tau-Bench (dominios Airline y Retail) permiten experimentar con agentes de reservas o comercio en entornos de laboratorio, aunque con expectativas moderadas por la escala 1B.
- Despliegue en entornos con recursos limitados: Raspberry Pi, mini-PC o portatiles sin GPU pueden ejecutar la cuantizacion Q8_0 en CPU mediante llama.cpp u Ollama.
- Evaluacion comparativa de ajustes finos: util como referencia para estudiar el efecto del post-entrenamiento con datos Fable 5 sobre un modelo base de 1B.

## Benchmarks y rendimiento

Resultados reportados por el autor para el checkpoint Transformers base (MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking):

| Modelo | BFCL non_live | BFCL live | API-Bank |
|---|---|---|---|
| MiniCPM5-1B (Base) | 41,51% | 60,24% | 7,30% |
| MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking | 43,06% | 63,33% | 22,10% |

| Dominio Tau-Bench | MiniCPM5-1B (Base) | MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking |
|---|---|---|
| Airline | 0,34 (17/50) | 0,36 (18/50) |
| Retail | 0,052 (6/115) | 0,070 (8/115) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Los datos anteriores corresponden al checkpoint Transformers original; la model card no reporta mediciones especificas sobre las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,1 GB en Q8_0 y ~2,1 GB en F16 solo para los pesos; anadir overhead del runtime y de la KV cache segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien en CPU y dispositivos tipo Raspberry Pi.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, jan, KoboldCpp y otros runtimes GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del runtime, hardware y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking (GGUF) | ~1B | 128K | Si (reforzado en V2) | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-1B (base) | ~1B | 128K | Si (limitado) | Apache-2.0 | Transformers / GGUF |
| MiniCPM5-1B-Claude-Opus-Fable5-Thinking (V1) | ~1B | 128K | Si (menos reforzado) | Apache-2.0 | Transformers / GGUF |

En BFCL y API-Bank, la V2 supera al modelo base (API-Bank 22,10% frente a 7,30%; BFCL live 63,33% frente a 60,24%). No se dispone de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede emitir bloques de razonamiento (etiquetas think) antes de la respuesta final, lo que incrementa el numero de tokens generados.
- Escala 1B: no es un modelo de frontera; su rendimiento en tareas complejas de razonamiento y codigo es limitado, como reflejan los resultados de Tau-Bench (0,36 en Airline y 0,070 en Retail).
- El contexto util real depende del runtime GGUF y del hardware; 128K es el maximo teorico del config.json, no un valor garantizado en produccion.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- Riesgo de alucinacion propio de modelos pequenos; conviene validar salidas en aplicaciones criticas.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base (openbmb/MiniCPM5-1B) y del checkpoint Transformers original.
- No se han publicado resultados de benchmarks especificos sobre las cuantizaciones GGUF; los datos reportados corresponden al checkpoint Transformers.
- El autor es un usuario individual (ITLL / GnLOLot); no hay garantia de soporte ni mantenimiento continuo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ITLL/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF
- Checkpoint Transformers base: https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking
- Version GGUF anterior (V1): https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-Thinking-GGUF
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp: https://github.com/ggml-org/llama.cpp
