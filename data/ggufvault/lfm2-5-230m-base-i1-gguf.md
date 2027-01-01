# ggufvault/LFM2.5-230M-Base-i1-GGUF

## Resumen

LFM2.5-230M-Base-i1-GGUF es una reproduccion cuantizada en formato GGUF del modelo base LiquidAI/LFM2.5-230M-Base, publicada por el usuario ggufvault el 29 de diciembre de 2026. Se trata de un modelo de generacion de texto de 229.693.184 parametros (aproximadamente 230M) pensado para despliegue en el borde (edge), con una ventana de contexto maxima de 128.000 tokens y arquitectura Lfm2ForCausalLM. La version cuantizada emplea cuantizacion no lineal de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generada con llama.cpp e imatrix, con proteccion de tensores de salida y embeddings en Q8_0.

El interes practico de esta ficha radica en que permite ejecutar un modelo de 230M con contexto largo en hardware muy modesto mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de GPU dedicada. Al estar calibrado con un corpus mixto de chat multiturno, tool calling, matematicas tipo chain-of-thought y codigo, la cuantizacion busca preservar el comportamiento conversacional y de llamada a herramientas del modelo original.

La licencia es "other", heredada del modelo base, y el modelo declara soporte para ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol. El repositorio ocupa 0,5 GB y acumula 641 descargas y 1 "me gusta" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix; proteccion de tensores Q8_0) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-230M-Base, con arquitectura declarada Lfm2ForCausalLM. La model card de esta reproduccion no detalla la composicion interna de la arquitectura (numero de capas, dimensiones, tipo de atencion o si incorpora componentes hibridos), por lo que esos datos no estan disponibles en la informacion proporcionada. Si se confirma que la ventana de contexto alcanza los 128.000 tokens, se trata de un contexto excepcionalmente largo para un modelo de 230M.

La cuantizacion se realizo con llama.cpp e imatrix usando el corpus de calibracion bartowski_v6, descrito como un hibrido GGUFVault v6 de chat, tool y codigo. La composicion declarada combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multiturno, llamada a funciones, razonamiento matematico y fragmentos de codigo. La plantilla de chat es ChatML de estilo Qwen, marcada como "thinking-ready", con tokens de parada `<|im_start|>` y `<|im_end|>`. No se proporciona informacion sobre el entrenamiento del modelo original (numero de tokens, datos, RLHF o DPO).

## Capacidades

- Generacion de texto en modo conversacional multiturno con plantilla ChatML.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` y la macro de plantilla correspondiente.
- Modo de razonamiento opcional: la plantilla admite la variable `preserve_thinking` y esta marcada como "thinking-ready", aunque no se detallan las etiquetas concretas.
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Capacidad de manejo de contexto largo gracias a la ventana declarada de 128.000 tokens.
- No se documentan capacidades de vision, audio ni generacion de imagenes en la informacion disponible.

## Casos de uso

- Asistente local en el borde: al ocupar 0,5 GB en el repositorio y ser un modelo de 230M, puede ejecutarse en portatiles, Raspberry Pi o moviles con llama.cpp u Ollama para respuestas conversacionales sin conexion.
- Clasificacion y enrutado de intenciones en pipelines de agentes: el soporte de tool calling y ChatML permite usar el modelo como primer eslabon que decide que herramienta invocar antes de delegar en un modelo mayor.
- Resumen de documentos largos: la ventana declarada de 128.000 tokens posibilita resumir contratos, articulos o registros extensos en una sola pasada sin truncado agresivo.
- Atencion al cliente automatizada en varios idiomas: con ocho idiomas declarados y chat multiturno, puede gestionar conversaciones basicas de soporte en entornos con recursos limitados.
- Generacion asistida de codigo en entornos de desarrollo integrados ligeros: aunque no hay benchmarks que lo confirmen, el corpus de calibracion incluyo instrucciones de Python, por lo que se plantea como autocompletado o explicacion de fragmentos cortos.
- Prototipado de agentes multi-paso en investigacion: permite validar bucles de razonamiento y llamada a herramientas con bajo coste de infraestructura antes de escalar a modelos mayores.
- Filtrado y preprocesado de datos en pipelines de entrenamiento: puede etiquetar, resumir o reformatear grandes volumenes de texto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el corpus de calibracion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 230M parametros, una cuantizacion de 4 bits ocupa aproximadamente 0,13 GB solo en pesos, mas overhead de contexto KV; una de 3 bits es aun menor.
- GPU recomendadas: no se indican. Por tamano, cualquier GPU consumer reciente (RTX 3060, RTX 4090) y muchas integradas pueden ejecutarlo; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, los modelos de tamano similar suelen incluir Qwen2.5-0.5B, SmolLM2-360M o Gemma 2 2B; sin embargo, no hay cifras que permitan comparar rendimiento, contexto o licencia de forma rigurosa con este modelo.

## Limitaciones y advertencias

- Licencia "other" heredada del modelo base: es imprescindible revisar los terminos de LiquidAI/LFM2.5-230M-Base antes de cualquier uso comercial.
- Al ser un modelo de 230M parametros, la calidad de razonamiento complejo, matematicas y codigo sera limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion alto en tareas factuales y de conocimiento abierto, dado el reducido numero de parametros.
- La cuantizacion IQ3_M introduce perdida adicional de precision frente a las versiones Q8_0 o Q6_K, disponibles en el repositorio separado ggufvault/LFM2.5-230M-Base-GGUF.
- Aunque se declaran ocho idiomas, no hay evaluaciones publicadas que confirmen la calidad real en cada uno de ellos, especialmente en arabe, coreano o japones.
- La arquitectura interna y los datos de entrenamiento del modelo base no se detallan en la informacion disponible; conviene consultar la model card original de LiquidAI.
- El modelo es "Base", no una version instruct afinada; el comportamiento conversacional dependera de la plantilla ChatML y de un prompt adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-230M-Base-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Repositorio con cuantizaciones estandar K-Quants: https://huggingface.co/ggufvault/LFM2.5-230M-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
