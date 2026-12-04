# Convergent-ch/Quasar-3.0-Max-800M

## Resumen

Quasar 3.0 Max 800M es un modelo de lenguaje de tipo chat, en ingles, desarrollado por Convergent-ch a partir de su modelo base Quasar 3.0-800M. Se trata de un modelo pequeno (805.400.064 parametros, con embeddings de entrada y salida atados) construido con una arquitectura decoder al estilo Llama de 30 capas y una ventana de contexto de 2.048 tokens. Su proposito no es ampliar el conocimiento del modelo base, sino mejorar la calidad de las respuestas: seguir instrucciones con precision, mantenerse en el tema y reducir las repeticiones y los bucles.

La version Max anade dos etapas sobre Quasar 3.0: un segundo ajuste fino conversacional (SFT) sobre 71,2 millones de tokens de conversaciones de mayor calidad, instrucciones con restricciones, problemas verbales y texto enciclopedico, y un entrenamiento de preferencias con DPO centrado en instrucciones verificables automaticamente (numero de elementos de una lista, numero de frases, limites de palabras, respuestas si/no, resultados correctos en problemas aritmeticos). Todo el entrenamiento se ejecuto en una unica RTX 3060 Ti de 8 GB en unas 12 horas.

El modelo es relevante por su perfil de despliegue: cabe en unos 1 GB en cuantizacion Q8_0 GGUF, funciona sin GPU y alcanza unos 280 tokens por segundo en una RTX 3060 Ti. Esta pensado para entornos con recursos muy limitados que necesiten un asistente conversacional con soporte de tool calling basico y un formato de chat estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder al estilo Llama, 30 capas, hidden size 1536, 24 cabezas de atencion / 8 cabezas KV, SwiGLU 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 GGUF (857 MB); pesos originales en bf16 |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Tokenizer | Convergent BPE heredado de Zynthos-1, 32.768 tokens |
| Modelo base | Convergent-ch/Quasar-3.0-800M |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder al estilo Llama con 30 capas, dimension oculta de 1536, 24 cabezas de atencion con 8 cabezas KV (GQA), capa SwiGLU de 4096 y embeddings posicionales rotatorios (RoPE). El tokenizer es un BPE propio de Convergent, heredado de Zynthos-1, con un vocabulario de 32.768 tokens. Mantiene exactamente el mismo layout de pesos, tokenizer y formato de chat que Quasar 3.0-800M, por lo que es intercambiable con el modelo base en los mismos pipelines.

El entrenamiento de Max consta de dos etapas. La primera es un segundo ajuste fino supervisado con LoRA (rango 128, alpha 256, sobre todas las proyecciones de atencion y MLP, 104M parametros entrenables, fusionados despues en los pesos), una epoca, 1.329 pasos de 32 secuencias de 2.048 tokens, learning rate 2e-4 con decaimiento coseno y perdida solo en las respuestas del asistente. Los datos suman 71,2 millones de tokens (53,0 millones efectivamente entrenados) e incluyen conversaciones SmolTalk magpie-ultra sin la categoria de role-play (26,0M), articulos de Simple English Wikipedia (9,0M), SmolTalk OpenHermes (7,0M), instrucciones con restricciones (5,0M), MetaMathQA (4,0M), aritmetica paso a paso de Convergent (4,0M), codigo en Python, JavaScript, C++, C y HTML (3,0M), resumen (3,0M), uso de la herramienta de busqueda web (2,5M), tareas de razonamiento (2,0M), self-oss-instruct (2,0M), reescritura (1,5M), explore-instruct (1,0M), conversaciones cotidianas (0,75M) e identidad (0,45M). Se filtraron conversaciones en las que el asistente afirma ser de otra empresa, rechaza con "as an AI I can't" o interpreta un papel. La perdida de validacion sobre datos reservados del mismo mix bajo de 1,503 a 1,333.

La segunda etapa es un entrenamiento de preferencias con DPO. Se probaron cuatro rondas: la primera (respuesta de referencia de SmolTalk frente a la respuesta propia, 4.078 pares) fue rechazada porque alargo las respuestas hasta 205 palabras de media y empeoro el test; la segunda (respuestas propias verificadas automaticamente, 1.081 pares) se conservo y los pesos se promediaron 50/50 con el modelo de la etapa 1; la tercera (mismo metodo con respuestas muestreadas del modelo promediado, 604 pares) produjo el modelo final; la cuarta (558 pares) fue rechazada porque degradaba las respuestas de conocimiento (67/111 comprobaciones frente a 73/111). Las rondas 2 y 3 usan unas 550 instrucciones por ronda generadas a partir de plantillas (listas con un numero exacto de elementos, un numero dado de frases, limites de palabras, respuestas si/no, respuestas de una palabra, capitales).

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno.
- Seguimiento de instrucciones con restricciones verificables: numero exacto de elementos en una lista, numero de frases, limites de palabras, respuestas si/no, respuestas de una palabra.
- Problemas verbales aritmeticos y calculos paso a paso (con `repeat_penalty 1.0` para evitar que el modelo se autocorrija los numeros).
- Generacion de codigo basico en Python, JavaScript, C++, C y HTML.
- Resumen de texto y reescritura.
- Tool calling basico: llama a una herramienta `web_search` cuando se le ofrece y la pregunta requiere datos factuales.
- Tareas de razonamiento de tipo plantilla incluidas en el entrenamiento.
- Identidad de marca consistente ("I am Quasar 3.0 Max, made by Convergent").
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional en dispositivos de bajos recursos: el modelo cabe en 1 GB en Q8_0 GGUF y funciona sin GPU con 4 GB de RAM, por lo que puede desplegarse en mini-PC, Raspberry Pi de gama alta o portatiles modestos para un chatbot local de atencion basica.
- Generacion de respuestas con formato estricto: util para producir listas con un numero exacto de elementos, respuestas de una palabra o salidas si/no en pipelines de clasificacion o extraccion, gracias al entrenamiento DPO sobre instrucciones verificables.
- Prototipado rapido de agentes con busqueda web: el modelo invoca la herramienta `web_search` cuando se le ofrece, lo que permite construir un agente de preguntas factuales con un bucle simple de llamada a herramienta y respuesta.
- Generacion de codigo en entornos educativos o de scripting ligero: soporta Python, JavaScript, C++, C y HTML, adecuado para autocompletar fragmentos o ejemplos docentes, no para produccion critica.
- Asistencia en problemas aritmeticos verbales: con `repeat_penalty 1.0` puede resolver problemas de palabras paso a paso, util en tutoria automatizada de matematicas basicas.
- Resumen y reescritura de textos cortos: dado su contexto de 2.048 tokens, encaja en el resumen de parrafos o articulos breves y en la reescritura de correos o notas.
- Despliegue en CI/CD como modelo de pruebas: al ser pequeno y rapido (unos 280 tokens/s en RTX 3060 Ti), sirve como modelo de humo para validar pipelines de inferencia con TGI, vLLM o llama.cpp antes de pasar a modelos mayores.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor reporta una evaluacion propia sobre un test de chat de 60 prompts con tres semillas (111 comprobaciones automaticas en total):

| Metrica | Quasar 3.0 | Quasar 3.0 Max |
|---|---|---|
| Comprobaciones automaticas superadas | 54 / 111 | 73 / 111 |
| Respuestas con bucles | 53 / 180 | 1 / 180 |
| Perdida de validacion (SFT) | no disponible | 1,333 (desde 1,503) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q8_0 GGUF; alrededor de 1,6 GB en bf16.
- RAM minima: 4 GB, sin GPU requerida.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; el autor cita una RTX 3060 Ti (8 GB) como referencia de entrenamiento e inferencia.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores; tambien en CPU.
- Opciones de despliegue: Ollama (con el Modelfile del repositorio, que incluye plantilla de chat, formato de tool calling y sampling `temperature 0.3`, `top_p 0.9`, `repeat_penalty 1.15`), llama.cpp, Transformers, text-generation-inference (el modelo esta etiquetado como `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: aproximadamente 280 tokens por segundo en una RTX 3060 Ti con Q8_0 en Ollama.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quasar 3.0 Max 800M | 805M | 2.048 | Apache 2.0 | Modelo de la ficha; DPO sobre instrucciones verificables, tool calling basico |
| Quasar 3.0-800M | 805M | 2.048 | Apache 2.0 | Modelo base del mismo autor; sin la segunda etapa SFT ni DPO |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Alternativa de tamano similar con contexto mucho mayor y soporte multilingue |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Alternativa de HuggingFace con contexto mayor y entrenamiento en mas tokens |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Conocimiento muy limitado: el modelo solo ha visto 3,44 mil millones de tokens de preentrenamiento, por lo que su base factual es estrecha y sigue inventando hechos con facilidad, segun admite el propio autor.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion alto en preguntas de conocimiento; el modelo esta optimizado para seguir instrucciones, no para ser factual.
- El DPO se entreno sobre instrucciones verificables automaticamente, lo que puede producir respuestas demasiado cortas o rigidas en preguntas abiertas de conocimiento.
- Tendencia a bucles en calculos largos si se usa `repeat_penalty` alto; el autor recomienda `repeat_penalty 1.0` para aritmetica, lo que exige configuracion especifica por caso de uso.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad para produccion.
- Sin vision, audio ni modo de razonamiento extendido; el tool calling se limita a la herramienta `web_search` del formato incluido en el Modelfile.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni casos de produccion documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
- Modelo base: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
