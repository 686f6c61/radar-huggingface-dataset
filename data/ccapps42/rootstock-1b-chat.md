# ccapps42/Rootstock-1B-chat

## Resumen

Rootstock-1B-chat es la version ajustada por instrucciones del modelo base Rootstock-1B, un modelo de lenguaje de 1.084 millones de parametros orientado a ingles y Python, entrenado desde cero en una unica GPU NVIDIA RTX 3090 de 24 GB. El desarrollo corre a cargo de Chad A. Capps como proyecto unipersonal, y la arquitectura y los pesos son propios, aunque reutiliza la clase `Qwen3ForCausalLM` de Transformers como contenedor.

El modelo parte de un preentrenamiento de 46,61 mil millones de tokens y anade sobre-ajuste supervisado (SFT) en conversacion, llamada a funciones, restricciones de instrucciones, respuesta a preguntas ancladas en un pasaje y trabajo con ficheros Python, seguido de 50 pasos de aprendizaje por refuerzo con recompensas verificables (RLVR). Su interes practico radica en que ofrece un checkpoint pequeno, con licencia Apache 2.0 y disenado explicitamente para function calling y tareas cortas de codigo, ejecutable en hardware de consumo.

El autor delimita el alcance con claridad: es util para invocar funciones de una lista proporcionada, responder preguntas sobre un pasaje incluido en el prompt y resolver tareas breves de Python; no es fiable para conocimiento factual de memoria, matematicas mas alla de problemas verbales cortos ni instrucciones de tipos no vistos en el entrenamiento. La ventana de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo decoder-only, implementado con la clase `Qwen3ForCausalLM` (pesos entrenados desde cero) |
| Parametros totales | 1.084.034.560 (1,084 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | ingles (y Python como lenguaje de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo transformer causal decoder-only de 1,084 B de parametros entrenado desde cero con 46,61 mil millones de tokens de preentrenamiento. La ejecucion completa se realizo en una sola RTX 3090 de 24 GB. El tokenizador es propio: BPE a nivel de byte con 50.304 entradas, entrenado sobre una muestra de 6 GB extraida con las proporciones de la mezcla de preentrenamiento (aproximadamente un 30 % Python procedente de SwallowCode-v2). El patron de division es el de GPT-4 (cl100k), lo que agrupa las secuencias de espacios consecutivos; los digitos se separan uno por token y el respaldo a nivel de byte elimina los tokens desconocidos. En una muestra de la mezcla de entrenamiento promedia 3,88 caracteres por token, un 10,7 % mas de tokens que el tokenizador cl100k de OpenAI con la mitad de vocabulario.

La mezcla de datos declarada incluye Salesforce/xlam-function-calling-60k, glaiveai/glaive-function-calling-v2, Team-ACE/ToolACE, NousResearch/hermes-function-calling-v1, HuggingFaceTB/smoltalk y smoltalk2, bigcode/self-oss-instruct-sc2-exec-filter-50k, meta-math/MetaMathQA, wikimedia/wikipedia, tokyotech-llm/swallow-code-v2, openai/gsm8k y allenai/IF_multi_constraints_upto5. Sobre el modelo base se aplica SFT en conversacion, llamada a funciones, restricciones de instrucciones, QA anclado en pasaje y edicion de ficheros Python, y a continuacion 50 pasos de RLVR. Se reservaron 16 tokens especiales antes del entrenamiento para chat y herramientas: `<|endoftext|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|tool_call|>`, `<|tool_result|>` y siete tokens de reserva `<|spare_0|>` a `<|spare_6|>`.

## Capacidades

- Generacion de texto conversacional en ingles con formato de turnos mediante tokens especiales (`<|im_start|>`, `<|im_end|>`, roles `<|system|>`, `<|user|>`, `<|assistant|>`).
- Llamada a funciones con herramientas declaradas en el turno de sistema como firmas de funciones Python con docstrings; las invocaciones se emiten como `<|tool_call|>` seguido de un objeto JSON con `name` y `arguments`, y los resultados se devuelven en un turno `<|tool_result|>`.
- Respuesta a preguntas sobre un pasaje incluido en el prompt (QA anclado en contexto).
- Tareas cortas de programacion en Python, incluido trabajo con ficheros.
- Seguimiento de restricciones de instrucciones multiples (la mezcla incluye allenai/IF_multi_constraints_upto5).
- Raznamiento moderado en problemas verbales matematicos cortos (mezcla con GSM8K y MetaMathQA).
- No dispone de modo de razonamiento explicito, vision, audio ni plantilla de chat integrada en esta release.
- No se ha publicado informacion sobre capacidades multilingues adicionales al ingles.

## Casos de uso

- Despacho de herramientas en agentes ligeros: con las firmas Python de las herramientas en el turno de sistema, el modelo emite la llamada en JSON listo para ejecutar; encaja en entornos con pocas herramientas y presupuesto minimo de VRAM.
- Respuesta a preguntas sobre documentacion proporcionada: para QA extractivo sobre manuales, politicas o fichas que se insertan en el prompt, el modelo esta entrenado especificamente con datos de QA anclado en pasaje.
- Asistentes de codigo para utilidades Python: generacion de funciones cortas como invertir palabras de una frase o manipular ficheros, con trayectoria de ejecucion en entornos de desarrollo y documentacion interna.
- Evaluacion de seguimiento de instrucciones restringidas: util como banco de pruebas barato para estudiar cumplimiento de restricciones multiples antes de escalar a modelos mayores.
- Control de herramientas en sistemas embebidos o perifericos: con 1,084 B de parametros puede ejecutarse en GPU de consumo, lo que permite prototipar agentes de automatizacion local sin acceso a API.
- Generacion de datos sinteticos de function calling: como modelo pequeno entrenado sobre xLAM, ToolACE y Hermes, puede producir llamadas de ejemplo para entrenar o validar modelos mayores, siempre con revision posterior.
- Prototipado de interfaces conversacionales con turnos y tool results: el formato de transcript con tokens `<|tool_result|>` permite simular el ciclo completo de una conversacion con herramientas en tests de integracion.

## Benchmarks y rendimiento

La model card menciona que los resultados se obtuvieron con decodificacion voraz en un harness propio del autor, con BFCL como uno de los conjuntos de evaluacion, y advierte que las cifras son comparables solo dentro de su tabla y no son puntuaciones de leaderboard. Sin embargo, la informacion proporcionada se interrumpe antes de mostrar la tabla de resultados, por lo que no hay cifras disponibles.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,2 GB de pesos (el repositorio ocupa 2,2 GB) mas cache KV; no se especifica la longitud de contexto para estimar la cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; el propio autor entrenó el modelo en una NVIDIA RTX 3090 de 24 GB, por lo que este hardware es sobradamente suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas de gama media y alta recientes con 4 GB o mas; en cuantizaciones de 4 u 8 bits seria viable en integradas, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: Transformers 4.51 o posterior (probado con 5.5.4) mediante `AutoModelForCausalLM`; los tags del repositorio incluyen `text-generation-inference` y `endpoints_compatible`. No se documentan ficheros GGUF ni recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.
- Decodificacion: las evaluaciones del autor usan decodificacion voraz (`do_sample=False`); el ejemplo de uso recomienda `max_new_tokens=256`.

## Comparativa con modelos similares

No se han publicado datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria. La siguiente tabla recoge unicamente los datos verificables de la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rootstock-1B-chat | 1,084 B | no disponible | Apache 2.0 | Hugging Face (ccapps42/Rootstock-1B-chat), 0 descargas en la fecha de consulta |
| Rootstock-1B-base | 1,084 B | no disponible | no disponible | Hugging Face (ccapps42/Rootstock-1B), modelo base separado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conocimiento factual de memoria poco fiable: el autor indica explicitamente que el modelo no es bueno para hechos fuera del prompt.
- Matematicas limitadas a problemas verbales cortos; no debe usarse para calculo simbolico ni problemas largos.
- Solo fue entrenado para los tipos de instruccion presentes en su mezcla; las peticiones fuera de ese patron degradan la calidad.
- El idioma de trabajo es el ingles; el soporte en castellano no esta documentado y no debe asumirse.
- No incluye plantilla de chat en esta release: es obligatorio construir el prompt a mano con `<|im_start|>`, los tokens de rol y `<|im_end|>`; el formato exacto del turno de sistema para herramientas forma parte del entrenamiento y debe respetarse literalmente.
- El proceso de herramientas es especifico: simbolo `<|tool_call|>` seguido de JSON con `name` y `arguments`, resultados en `<|tool_result|>`, parametros opcionales marcados con `= None`; otros esquemas de function calling no estan soportados de forma documentada.
- Riesgo de alucinacion relevante en informacion factual y fuera de los dominios de entrenamiento; conviene validar las salidas en produccion.
- Proyecto unipersonal en fase temprana: 0 descargas y 0 registros de me gusta en la fecha de consulta, sin paper publicado todavia (en preparacion) y sin benchmarks disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni evaluaciones de seguridad o sesgo.
- Requiere `transformers` 4.51 o posterior; entornos anteriores no cargaran el modelo de forma fiable.

## Enlaces

- Hugging Face: https://huggingface.co/ccapps42/Rootstock-1B-chat
- Modelo base: https://huggingface.co/ccapps42/Rootstock-1B
- Paper: en preparacion segun la model card, sin enlace disponible
- Repositorios, demos o blogs adicionales: no disponibles en la informacion proporcionada
