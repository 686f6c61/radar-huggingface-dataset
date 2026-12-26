# Dr8g0nZ/Dolphin3.0-Llama3.1-8B

## Resumen

Dolphin3.0-Llama3.1-8B es un ajuste fino de instrucciones (instruct-tuning) del modelo base meta-llama/Llama-3.1-8B, desarrollado por Eric Hartford, Ben Gitter, BlouseJury y Cognitive Computations dentro de la coleccion Dolphin 3.0. Su objetivo es ofrecer un modelo generalista local de 8.030.277.632 parametros capaz de cubrir codigo, matematicas, uso agentico, function calling y generacion de texto general, manteniendo el control total del system prompt y del alineamiento por parte del propietario del sistema.

El modelo se distribuye como un repositorio de 16,1 GB en formato safetensors con pesos en precision completa (bf16/fp16) y esta planteado como sustituto local de modelos propietarios, evitando la dependencia de versiones, politicas de alineamiento y retencion de datos ajenas. La arquitectura subyacente es un transformer decoder-only denso con ventana de contexto de 128.000 tokens, heredada de Llama 3.1 8B, aunque la model card solo declara ingles como idioma soportado.

Su relevancia actual radica en la combinacion de licencia Llama 3.1 (uso comercial permitido bajo condiciones), tama\u00f1o manejable para GPU de consumo y capacitacion orientada a function calling y razonamiento multi-paso, lo que lo hace util para despliegues locales con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Llama 3.1 8B) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta hasta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; sin variantes GGUF oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only denso con normalizacion RMSNorm, atencion por grupos (GQA) y activacion SwiGLU, y lo somete a un ajuste fino supervised fine-tuning (SFT) sobre una mezcla curatorial de datasets. Los datos declarados incluyen OpenCoder-LLM/opc-sft-stage1, opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1, AI-MO/NuminaMath-CoT, NuminaMath-TIR, allenai/tulu-3-sft-mixture, cognitivecomputations/dolphin-coder, HuggingFaceTB/smoltalk, cognitivecomputations/samantha-data, m-a-p/CodeFeedback-Filtered-Instruction y m-a-p/Code-Feedback.

La mezcla cubre codigo, matematicas con cadena de pensamiento, instrucciones generales, conversacion y function calling. No se informa en la documentacion disponible del numero exacto de tokens de entrenamiento, de la composicion porcentual del dataset ni de si se emplearon fases de RLHF o DPO posteriores al SFT. El entrenamiento se ejecuto con infraestructura de patrocinadores (16x L40s y 8x y 16x H100), segun se recoge en la model card. La innovacion principal no es arquitectonica sino de enfoque: el propietario del sistema define el alineamiento y las reglas, sin filtros impuestos por el autor.

## Capacidades

- Generacion de texto general en ingles.
- Generacion y comprension de codigo, con datasets especificos de codigo en el entrenamiento.
- Matematicas y razonamiento paso a paso, incluyendo datos de cadena de pensamiento (NuminaMath-CoT y NuminaMath-TIR).
- Function calling y tool calling, entrenado sobre hermes-function-calling-v1 y orca-agentinstruct-1M-v1.
- Comportamiento agentico y razonamiento multi-paso, con soporte de instrucciones estructuradas.
- Conversacion multi-turno y seguimiento de instrucciones con system prompt definido por el usuario.
- Capacidad de "steerability": el alineamiento y las directrices se controlan desde el system prompt.
- Capacidades multimodales, de audio o de modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un system prompt propio, y su ventana de contexto amplia (heredada del modelo base, hasta 128.000 tokens) permite incluir historial, politicas y documentos de referencia sin truncar.
- Asistente de programacion en local: la inclusion de datasets de codigo (opc-sft-stage1/2, dolphin-coder, CodeFeedback) permite autocompletar, explicar y refactorizar codigo en un entorno con requisitos de privacidad.
- Automatizacion de herramientas mediante tool calling: disponible en integraciones con frameworks que usen el formato Hermes, apropiado para funciones acotadas como consulta de bases de datos, ejecucion de scripts o accesos a APIs.
- Agentes de multiples pasos: el modelo puede planificar y ejecutar flujos con instrucciones encadenadas, apoyado en orca-agentinstruct-1M-v1, lo que sirve para agentes de automatizacion de tareas repetitivas en un servidor propio.
- Generacion de enunciados y soluciones matematicas: los datasets de NuminaMath y orca-math permiten asistir a estudiantes o generar problemas graduados con soluciones razonadas.
- Asistente personal local sin telemetria: con licencia Llama 3.1 y despliegue en GPU de consumo, el modelo puede servir como asistente general donde no se quieran enviar datos a servicios de terceros.
- Prototipado de productos con alineamiento propio: el control del system prompt permite implementar politicas internas sin limites externos del autor, util para empresas que requieren directrices propias.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (fuente Open LLM Leaderboard) son los siguientes:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (0-Shot) | averaged accuracy | 76,21 |
| BBH (3-Shot) | acc_norm | 27,63 |
| MATH Lvl 5 (4-Shot) | exact_match | 10,5 |
| GPQA (0-shot) | acc_norm | 4,36 |
| MuSR (0-shot) | acc_norm | 8,97 |
| MMLU-PRO (5-shot) | accuracy | 22,13 |

No se han publicado en la informacion disponible resultados comparativos con modelos de la misma categoria, ni tampoco resultados verificados independientemente.

## Requisitos de hardware

- VRAM aproximada en precision completa (bf16/fp16, 16 GB de pesos): 16-18 GB, apropiada para A100 40 GB, H100 80 GB y A10G 24 GB.
- VRAM aproximada con cuantizacion a 4 bits (si se generan pesos GGUF): 5-6 GB; con cuantizacion 8 bits: 8-9 GB. No se distribuyen GGUF oficiales en este repositorio, por lo que habria que cuantizar manualmente.
- GPU de consumo compatibles: RTX 4090 24 GB permite inferencia con comodidad en bf16; RTX 3090 24 GB y RTX 4070 Ti 16 GB son adecuadas en 8 bits; la serie RTX 4080/4070 12-16 GB queda al limite en bf16 y obliga a cuantizar.
- Opciones de despliegue: vLLM (recomendado para batch y alta concurrencia), TGI, llama.cpp u Ollama tras cuantizacion a GGUF, y Transformers con capas especificas de generacion.
- Latencia y throughput estimados: no disponible; no hay datos publicados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B | 8.030.277.632 | no disponible (base 128.000) | llamada llama3.1 | en | safetensors |
| Llama-3.1-8B | 8.030.277.632 | 128.000 | llama3.1 | multilingue | safetensors, GGUF, integrado en ecosistemas |
| Hermes 3 Llama 3.1 8B | no disponible en la informacion proporcionada | no disponible | llama3.1 | en | safetensors |
| Qwen 2.5 7B Instruct | no disponible en la informacion proporcionada | no disponible | apache-2.0 / no disponible en la fuente | multilingue | safetensors, GGUF |

La comparativa se limita a datos disponibles en este informe; no se ha aportado informacion comparativa adicional. En terminos de licencia, Llama 3.1 impone condiciones de uso comercial (con las restricciones de la licencia Llama), mientras que alternativas como Qwen 2.5 se distribuyen bajo Apache 2.0. El contexto de Dolphin3.0 no esta declarado en su ficha, aunque el modelo base soporta 128.000 tokens y, en la practica, las recetas de ajuste fino suelen degradar la longitud maxima efectiva.

## Limitaciones y advertencias

- Sesgos: el alineamiento abierto del proyecto Dolphin implica que el modelo puede responder a instrucciones sin filtros, lo que aumenta el riesgo de contenido sensible o sesgado segun el system prompt del usuario.
- Riesgo de alucinacion: al ser un modelo de 8B, la generacion de datos facticos y matematicas complejas debe verificarse; los resultados de MATH y GPQA son bajos (10,5 y 4,36).
- Cobertura de idioma: la ficha declara exclusivamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud efectiva tras el ajuste fino no esta documentada; no conviene asumir 128.000 tokens sin validar cada caso.
- Licencia: llama3.1 permite uso comercial pero con restricciones (por ejemplo, politicas de uso aceptable y la obligacion de incluir aviso de licencia y conservar la marca), por lo que un despliegue en produccion requiere revision legal.
- Produccion: no hay resultados verificados de benchmarks independientes del autor; el modelo base no incluye garantia de latencia ni de comportamiento ante prompts adversariales.
- Modelo con 0 descargas y 0 likes en el repositorio, lo que indica escasa validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/Dr8g0nZ/Dolphin3.0-Llama3.1-8B
- Coleccion Dolphin 3.0 (referencia en la model card): https://huggingface.co/collections/cognitivecomputations/dolphin-30-677ab47f73d7ff66743979a3
- Repositorio base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Discordu del proyecto: https://discord.gg/cognitivecomputations
- Open LLM Leaderboard (fuente de los benchmarks): https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard#/?search=cognitivecomputations%2FDolphin3.0-Llama3.1-8B
- Perfil de autores: https://huggingface.co/ehartford, https://huggingface.co/bigstorm, https://huggingface.co/BlouseJury, https://huggingface.co/cognitivecomputations
- Sponzores citados: https://crusoe.ai/, https://akash.network/, https://www.lazarusai.com/, https://cerebras.ai/, https://a16z.com/supporting-the-open-source-ai-community/
