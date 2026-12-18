# ggufvault/VibeThinker-3B-GGUF

## Resumen

VibeThinker-3B-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-3B, un modelo de lenguaje de 3.085.938.688 parametros (~3,09B) orientado a razonamiento matematico, generacion de codigo e instruction-following. Lo publica el usuario ggufvault, que se encarga exclusivamente de la conversion a cuantizaciones estaticas K-Quant mediante llama.cpp; el modelo original procede de WeiboAI y su linaje se remonta a Qwen/Qwen2.5-Coder-3B.

El interes de esta publicacion es practico: ofrece pesos GGUF listos para ejecutar en local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con una ventana de contexto de 131.072 tokens y una licencia MIT permisiva. La cuantizacion se ha calibrado con un corpus hibrido (bartowski_v6) que mezcla chat multi-turno, tool calling, matematicas y codigo, lo que busca preservar el comportamiento en tareas de razonamiento tras reducir la precision de los pesos.

Al tratarse de una derivacion cuantizada y no de un modelo nuevo, sus capacidades y limitaciones son las del modelo base; esta ficha documenta tanto las especificaciones del artefacto GGUF como las caracteristicas heredadas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (via llama.cpp); plantilla de chat ChatML embebida en tokenizer.chat_template |
| Modelo base | WeiboAI/VibeThinker-3B |
| Linaje upstream | Qwen/Qwen2.5-Coder-3B |
| Tamano del repositorio | 10,2 GB |
| Pipeline | text-generation |
| Tokens EOS / stop | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura es Qwen2ForCausalLM, un transformer decoder-only denso de 3,09B parametros con atencion causal estandar. El modelo original se construye sobre Qwen2.5-Coder-3B, por lo que hereda su tokenizador y su ventana de 131.072 tokens. No hay componentes MoE ni mecanismos de atencion lineal o hibridos documentados en la informacion disponible.

En cuanto al entrenamiento del modelo base (WeiboAI/VibeThinker-3B), la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos figuran como no disponibles. Lo que si documenta esta publicacion es el proceso de cuantizacion: conversion estatica K-Quant con llama.cpp usando el corpus de calibracion bartowski_v6 (mezcla de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), con parametros `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). El objetivo declarado es un mix estratificado multidominio de chat, function calling, chain-of-thought matematico y fragmentos de codigo. La plantilla de chat es ChatML, copiada del modelo base, con soporte de `--jinja` y un formato XML para tool calling (`<tools>`, `<tool_call>`, `<tool_response>`).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico y resolucion de problemas tipo GPQA/GSM8K (segun los tags del modelo).
- Generacion y asistencia de codigo (herencia de Qwen2.5-Coder-3B).
- Instruction-following y conversaciones multi-turno.
- Tool calling / function calling mediante el formato XML documentado en la plantilla Jinja (`<tools>`, `<tool_call>`, `<tool_response>`).
- Razonamiento multi-paso y encadenamiento de llamadas a herramientas (soportado por la plantilla, aunque sin garantias de fiabilidad documentadas).
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`; no se documentan otros idiomas.
- Capacidades especiales: no se documentan modos de pensamiento explicito, vision ni audio.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores o terminales mediante Ollama o llama.cpp para autocompletar, explicar y refactorizar codigo, aprovechando su linaje Qwen2.5-Coder y su bajo requisito de VRAM.
- Resolucion de problemas matematicos paso a paso: con 131K tokens de contexto puede recibir enunciados largos, tablas de datos o cadenas de derivacion extensas y producir razonamiento detallado, adecuado para herramientas educativas o de analisis.
- Agentes con tool calling en entornos controlados: la plantilla ChatML con bloques `<tools>` y `<tool_call>` permite conectar el modelo a funciones externas (busqueda, calculadora, APIs) en pipelines de automatizacion locales donde no se quiera enviar datos a la nube.
- Chatbot de atencion tecnica en ingles: para soporte de producto o documentacion, con conversaciones multi-turno largas gracias a la ventana de 131K tokens y despliegue en CPU/GPU modestas.
- Evaluacion e investigacion de cuantizaciones: el repositorio compara cuantizaciones estaticas K-Quant (Q8_0 a Q4_K_M) y ofrece un repo hermano con iQuants, util para estudiar la degradacion de calidad en tareas de razonamiento segun el nivel de compresion.
- Procesamiento de documentos tecnicos largos: resumen, extraccion de datos y preguntas sobre manuales o repositorios completos que quepan en 131K tokens, ejecutado en una estacion de trabajo con una sola GPU consumer.
- Prototipado offline en LM Studio o Jan: para desarrolladores que necesitan un modelo de razonamiento/codigo sin conexion y con licencia MIT, sin dependencias de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye tags que mencionan dominios de evaluacion (gpqa, math, code, reasoning) y el detalle del corpus de calibracion, pero no cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (3,09B parametros, sin contar overhead de contexto KV):
  - Q8_0: ~3,3-3,6 GB de pesos.
  - Q6_K: ~2,6-2,9 GB.
  - Q5_K_M: ~2,2-2,5 GB.
  - Q4_K_M: ~1,9-2,2 GB.
  - El cache KV para 131K tokens anade varios GB adicionales segun la cuantizacion del cache; para contextos cortos el overhead es minimo.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM permite Q4_K_M/Q5_K_M con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores permiten contextos mas largos y mayor throughput. En A100/H100 el modelo queda sobredimensionado para la GPU, pero funciona sin problema.
- Cabe en GPU consumer: si, en tarjetas de 4-8 GB para cuantizaciones bajas y contextos cortos; tambien es viable en CPU con llama.cpp (rendimiento dependiente del numero de nucleos y del ancho de banda de memoria).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints (`endpoints_compatible`). No se menciona soporte especifico de vLLM o TGI para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-3B-GGUF (este) | ~3,09B | 131.072 | MIT | GGUF (Q8_0 a Q4_K_M) | Cuantizacion de WeiboAI/VibeThinker-3B; orientado a math/code/reasoning, solo ingles |
| Qwen/Qwen2.5-Coder-3B | ~3,09B | 32.768 (segun documentacion publica del modelo original) | Apache 2.0 (modelo original) | safetensors, GGUF comunitarios | Linaje upstream; enfocado a codigo, multilingue |
| WeiboAI/VibeThinker-3B | ~3,09B | 131.072 | MIT | safetensors | Modelo base sin cuantizar del que deriva este repo |
| Llama 3.2 3B Instruct | ~3,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Alternativa generalista de tamano similar; licencia mas restrictiva |

Nota: los datos de Qwen2.5-Coder-3B y Llama 3.2 3B proceden de conocimiento general y no de la informacion proporcionada en esta busqueda; verifiquense antes de usarlos en decisiones de produccion. No hay benchmarks comparativos publicados en el repositorio.

## Limitaciones y advertencias

- Idioma: el modelo declara solo ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea inferior.
- Sesgos: no se documentan analisis de sesgos; al ser un modelo pequeno (3B) entrenado sobre datos web y de codigo, es esperable sesgo de dominio y posible infrarrepresentacion de perspectivas no anglosajonas.
- Alucinacion: como todo LLM de 3B, tiene riesgo notable de inventar hechos, APIs o resultados matematicos; conviene validar salidas en contextos criticos.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M reducen precision y pueden degradar tareas de razonamiento y codigo respecto al modelo en safetensors; para maxima fidelidad usar Q8_0.
- Tool calling: la plantilla soporta el formato XML, pero no hay evaluaciones publicadas de fiabilidad en llamadas a herramientas; el modelo base es de 3B y puede fallar en cadenas de tool calls complejas.
- Licencia MIT: permisiva para uso comercial, pero el modelo upstream Qwen2.5-Coder-3B tiene licencia Apache 2.0 y el modelo base WeiboAI/VibeThinker-3B declara MIT; conviene revisar las condiciones de ambos eslabones de la cadena antes de distribuir derivados.
- Contexto: aunque la ventana es de 131.072 tokens, el rendimiento efectivo en contextos muy largos no esta medido y el coste de cache KV puede ser prohibitivo en GPU consumer.
- Repositorio: creado y actualizado en diciembre de 2026, con 1.985 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario sin validacion independiente publicada.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de red teaming.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-3B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-3B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Repositorio iQuant hermano: https://huggingface.co/ggufvault/VibeThinker-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
