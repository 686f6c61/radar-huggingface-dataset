# Deondagreatest/Dolphin3.0-Llama3.2-1B-Q4_K_M-GGUF

## Resumen

Dolphin3.0-Llama3.2-1B-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Dolphin3.0-Llama3.2-1B, desarrollado originalmente por Cognitive Computations a partir de Llama 3.2 1B de Meta. Esta version concreta ha sido convertida por el usuario Deondagreatest mediante el espacio GGUF-my-repo de ggml.ai y llama.cpp, con el objetivo de facilitar la inferencia local en hardware modesto. Se trata de un modelo conversacional de proposito general, afinado para instrucciones, con un tamano de 1.235.818.528 parametros (aproximadamente 1,2 mil millones).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con un enfoque en instrucciones, codigo, matematicas y function calling, segun los datasets de ajuste supervisado listados en la model card. Su relevancia radica en que permite ejecutar un asistente conversacional en CPU o GPUs de consumo, con un peso de repositorio de solo 0,8 GB en cuantizacion Q4_K_M.

La ficha describe tanto el modelo base como esta cuantizacion especifica, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.818.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (esta version concreta); otras cuantizaciones del modelo base no disponibles en esta ficha |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Dolphin3.0-Llama3.2-1B, construido sobre Llama 3.2 1B de Meta, un transformer decoder-only denso de aproximadamente 1,2 mil millones de parametros. El ajuste se realizo mediante supervised fine-tuning (SFT) sobre una mezcla de datasets orientados a instrucciones, codigo, matematicas, function calling y conversacion. Entre los datasets citados figuran OpenCoder-LLM/opc-sft-stage1 y opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1, AI-MO/NuminaMath-CoT, AI-MO/NuminaMath-TIR, allenai/tulu-3-sft-mixture, cognitivecomputations/dolphin-coder, HuggingFaceTB/smoltalk, cognitivecomputations/samantha-data, m-a-p/CodeFeedback-Filtered-Instruction y m-a-p/Code-Feedback.

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, de la composicion porcentual del dataset ni de si se aplicaron etapas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Esta version GGUF ha sido generada con llama.cpp y el espacio GGUF-my-repo de ggml.ai, sin cambios en los pesos mas alla de la cuantizacion Q4_K_M.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento basico y respuesta a instrucciones.
- Generacion y explicacion de codigo, apoyada por los datasets OpenCoder y CodeFeedback.
- Razonamiento matematico, con datos de NuminaMath-CoT y NuminaMath-TIR.
- Soporte de function calling / tool calling, segun el dataset hermes-function-calling-v1.
- Capacidades de agente y razonamiento multi-paso, derivadas de orca-agentinstruct-1M-v1.
- Uso mediante llama.cpp (CLI y servidor) y compatibilidad con endpoints.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede ejecutarse con llama.cpp en equipos sin GPU dedicada gracias a su cuantizacion Q4_K_M y su tamano reducido (0,8 GB), gestionando dialogos multi-turno en ingles.
- Prototipado rapido de chatbots: sirve para validar flujos conversacionales antes de migrar a modelos mayores, con tiempos de arranque muy bajos y despliegue sencillo mediante `llama-server`.
- Generacion de codigo en entornos con recursos limitados: puede integrarse en editores o scripts para autocompletar y explicar fragmentos de codigo, aprovechando los datos de OpenCoder y CodeFeedback.
- Apoyo a tareas matematicas basicas: util para resolver problemas aritmeticos y de razonamiento paso a paso en herramientas educativas o de validacion, gracias al ajuste con NuminaMath.
- Function calling en automatizaciones ligeras: permite construir agentes simples que invoquen APIs o herramientas definidas por el desarrollador, apoyandose en hermes-function-calling-v1.
- Inferencia en dispositivos de borde: su tamano permite desplegarlo en Raspberry Pi, portatiles antiguos o contenedores pequenos para tareas de clasificacion, resumen o extraccion de informacion en ingles.
- Evaluacion y experimentacion academica: util como linea base de bajo coste para comparar tecnicas de cuantizacion o de ajuste fino en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB o menos con la cuantizacion Q4_K_M (repo de 0,8 GB); el modelo puede residir en RAM del sistema si se ejecuta en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para carga completa; tarjetas como GTX 1650, RTX 3050, RTX 4090 o A100 pueden ejecutarlo sobradamente, aunque el modelo esta pensado para entornos de bajos recursos.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF; tambien es posible usar los endpoints compatibles indicados en los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU el rendimiento dependera del numero de nucleos y del backend, y en GPU de gama baja se espera una generacion en tiempo real para contextos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.2-1B-Q4_K_M (esta ficha) | 1,2 B | no disponible | llama3.2 | GGUF | Hugging Face |
| Dolphin3.0-Llama3.2-1B (base) | 1,2 B | no disponible | llama3.2 | safetensors | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | no disponible en esta ficha | llama3.2 | safetensors, GGUF | Hugging Face / Meta |
| Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en esta ficha | Apache 2.0 (segun modelo original) | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion elevado por su tamano reducido (1,2 B), especialmente en tareas de conocimiento factual y razonamiento complejo.
- No se han publicado evaluaciones de sesgos ni de seguridad en la informacion disponible; se recomienda auditar las salidas antes de usarlo en produccion.
- La licencia llama3.2 impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; es necesario revisar los terminos antes de desplegarlo en productos.
- La longitud de contexto no esta documentada en la informacion proporcionada; el ejemplo de la model card usa 2048 tokens, por lo que no se debe asumir una ventana mayor sin verificacion.
- Esta cuantizacion Q4_K_M introduce una perdida de precision respecto al modelo original en safetensors; para tareas sensibles conviene evaluar variantes de mayor precision.
- El autor de la cuantizacion es un usuario independiente (Deondagreatest), no el equipo original de Cognitive Computations; la reproducibilidad y el soporte dependen de ese repositorio.
- El repositorio tiene muy pocas descargas (250) y ningun like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/Deondagreatest/Dolphin3.0-Llama3.2-1B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/cognitivecomputations/Dolphin3.0-Llama3.2-1B
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Modelo Llama 3.2 1B de Meta (referencia): https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset OpenCoder SFT Stage 1: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage1
- Dataset OpenCoder SFT Stage 2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset Orca AgentInstruct 1M: https://huggingface.co/datasets/microsoft/orca-agentinstruct-1M-v1
- Dataset Orca Math Word Problems 200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset Hermes Function Calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset NuminaMath-TIR: https://huggingface.co/datasets/AI-MO/NuminaMath-TIR
- Dataset Tulu 3 SFT Mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset Dolphin Coder: https://huggingface.co/datasets/cognitivecomputations/dolphin-coder
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Samantha Data: https://huggingface.co/datasets/cognitivecomputations/samantha-data
- Dataset CodeFeedback Filtered Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Code Feedback: https://huggingface.co/datasets/m-a-p/Code-Feedback
