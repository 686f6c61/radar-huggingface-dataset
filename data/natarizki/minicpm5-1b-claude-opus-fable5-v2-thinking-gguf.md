# Natarizki/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF

## Resumen

MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF es la version cuantizada en formato GGUF del checkpoint MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking, un fine-tune de 1B parametros construido sobre openbmb/MiniCPM5-1B. Lo publica el usuario Natarizki (el checkpoint Transformers original es de GnLOLot) y esta pensado para despliegue local en llama.cpp, Ollama, LM Studio, jan y KoboldCpp. Su rasgo diferencial frente a la version V1 es un refuerzo del soporte de tool calling y function calling, manteniendo la plantilla de chat nativa de MiniCPM5 incrustada en los metadatos del GGUF.

El modelo conserva las capacidades base de MiniCPM5-1B: generacion de texto, razonamiento con modo thinking (etiquetas think), generacion de codigo, seguimiento de instrucciones y conversacion. La ventana de contexto declarada en el config.json del modelo base es de 131.072 tokens (128K), aunque el contexto util real dependera del runtime GGUF y del hardware disponible. El repo ofrece dos cuantizaciones: Q8_0 (aproximadamente 1,1 GB) como opcion recomendada y F16 (aproximadamente 2,1 GB) como base de conversion a precision completa.

Es relevante porque permite ejecutar un modelo con modo de razonamiento y capacidades de function calling en hardware muy modesto, incluso en CPU, con licencia Apache-2.0 y soporte multilingue limitado a ingles y chino. Con 1.080.632.832 parametros y un repo de 3,3 GB, encaja en el nicho de asistentes locales ligeros y pipelines de agentes con requisitos de recursos minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de MiniCPM5-1B); detalles de atencion no disponibles |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) segun config.json del modelo base; contexto util limitado por el runtime |
| Tipos de cuantizacion | Q8_0 (recomendada, aproximadamente 1,1 GB) y F16 (aproximadamente 2,1 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla de chat MiniCPM5 embebida |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM5-1B de OpenBMB, un transformer denso de aproximadamente 1,08B parametros. Sobre ese modelo base, GnLOLot realizo un fine-tune post-entrenamiento con datos de "Fable 5" en su version V2, orientado a reforzar el comportamiento de tool calling y function calling respecto a la V1 (MiniCPM5-1B-Claude-Opus-Fable5-Thinking). El modelo soporta modo thinking con razonamiento en cadena (emitido mediante etiquetas think) y modo sin thinking controlado por el parametro enable_thinking=False en la plantilla de chat.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de fine-tune, ni sobre el uso de tecnicas concretas como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas de la arquitectura del modelo base (tipo de atencion, posicional, etc.) en la informacion proporcionada. La cuantizacion a GGUF se realizo con llama.cpp: la variante F16 actua como base de conversion a precision completa y Q8_0 es la recomendada por el autor para este tamano de modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat MiniCPM5 integrada en el GGUF.
- Modo thinking (razonamiento en cadena con etiquetas think) activado por defecto; modo sin thinking mediante enable_thinking=False.
- Tool calling y function calling, reforzado en la version V2 respecto a V1.
- Generacion de codigo, depuracion y flujos de ingenieria de software.
- Seguimiento de instrucciones y adherencia a restricciones de tarea.
- Contexto largo de hasta 128K tokens segun config.json.
- Capacidades multilingues limitadas a ingles y chino.
- No se declaran capacidades de vision, audio ni modalidades distintas de texto.

## Casos de uso

- Asistente local en CPU o GPU de gama baja: con 1,08B parametros y Q8_0 de aproximadamente 1,1 GB, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, ofreciendo razonamiento con modo thinking en entornos sin conectividad.
- Agentes con function calling en prototipos: el refuerzo V2 en tool calling permite experimentar con flujos de llamada a APIs (busqueda, calculo, consultas a bases de datos) en local antes de escalar a modelos mayores, con BFCL live del 63,33% como referencia.
- Generacion de codigo asistida en el editor o terminal: el modelo puede integrarse en plugins locales tipo jan o KoboldCpp para autocompletado, explicacion de funciones y depuracion basica sin enviar codigo a servicios externos.
- Pipelines de CI/CD ligeros: mediante llama-server en modo servidor HTTP se puede exponer el modelo para tareas de revision de diffs, generacion de mensajes de commit o resumen de logs, con requisitos de memoria muy bajos.
- Atencion al cliente automatizada de bajo coste en ingles o chino: conversaciones multi-turno con contexto configurable (el autor sugiere -c 8192 en los ejemplos de llama-cli) y respuesta con razonamiento previo para consultas complejas.
- Educacion y prototipado de agentes: al soportar API-Bank (22,10%) y Tau-Bench (Airline 0,36), sirve como banco de pruebas local para estudiar el comportamiento de modelos de 1B en tareas de agente sin coste de inferencia en la nube.
- Investigacion sobre thinking mode en modelos pequenos: permite comparar modos Think (temperature=0.9, top_p=0.95) y No Think (temperature=0.7, enable_thinking=False) en un modelo de 1B con plantilla embebida.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint Transformers MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking (el GGUF es una conversion del mismo):

| Modelo | BFCL non_live | BFCL live | API-Bank |
|---|---|---|---|
| MiniCPM5-1B (Base) | 41,51% | 60,24% | 7,30% |
| MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking | 43,06% | 63,33% | 22,10% |

| Dominio Tau-Bench | MiniCPM5-1B (Base) | MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking |
|---|---|---|
| Airline | 0,34 (17/50) | 0,36 (18/50) |
| Retail | 0,052 (6/115) | 0,070 (8/115) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en pesos para Q8_0 y aproximadamente 2,1 GB para F16; a ello se suma el cache KV, que crece con la longitud de contexto elegida.
- GPU recomendadas: cualquiera con al menos 2-3 GB de VRAM para Q8_0 con contexto moderado; el modelo cabe en GPUs consumer como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Caben en consumer GPU: si, en practicamente cualquier GPU dedicada reciente con 4 GB o mas; tambien es viable en CPU y en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, jan y KoboldCpp; el autor proporciona comandos de ejemplo con -c 8192 y -n 512.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para contextos cercanos a 128K, el consumo de memoria del cache KV puede superar ampliamente el de los pesos, por lo que el autor recomienda ajustar -c segun la VRAM/RAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF | 1,08B | 128K (segun config.json) | Si (reforzado en V2) | Apache-2.0 | GGUF en este repo |
| MiniCPM5-1B (Base) | 1,08B | 128K | Si (base, BFCL live 60,24%, API-Bank 7,30%) | Apache-2.0 | HF: openbmb/MiniCPM5-1B |
| MiniCPM5-1B-Claude-Opus-Fable5-Thinking-GGUF (V1) | 1,08B | 128K | Si (sin refuerzo V2) | Apache-2.0 | HF: GnLOLot/...-Thinking-GGUF |
| MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking (Transformers) | 1,08B | 128K | Si (reforzado) | Apache-2.0 | HF: GnLOLot/...-V2-Thinking |

No se dispone de comparativas frente a otros modelos de 1B de terceros en la informacion disponible.

## Limitaciones y advertencias

- El modelo puede emitir bloques de razonamiento (etiquetas think) antes de la respuesta final, lo que alarga las salidas y requiere trocear o mostrar correctamente el contenido en produccion.
- Escala 1B: es un modelo ligero para despliegue local, con menor capacidad de razonamiento y generalizacion que modelos de mayor tamano; los resultados de Tau-Bench Retail (0,070) son bajos.
- El contexto util real depende del runtime GGUF y del hardware; aunque el config declara 128K, en la practica sera menor.
- Solo ingles y chino declarados; no hay garantia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de este tamano; conviene validar salidas de codigo y de llamadas a herramientas.
- El modelo es un fine-tune comunitario sobre MiniCPM5-1B; la licencia Apache-2.0 se hereda del modelo base, sin restricciones adicionales conocidas para uso comercial.
- No se han publicado detalles sobre el dataset de fine-tune, sesgos conocidos ni evaluaciones de seguridad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es muy reciente y carece de validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Natarizki/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF
- Checkpoint Transformers base: https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking
- Version GGUF anterior (V1): https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-Thinking-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en chino: https://huggingface.co/Natarizki/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF/blob/main/README-cn.md
