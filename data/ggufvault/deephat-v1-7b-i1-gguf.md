# ggufvault/DeepHat-V1-7B-i1-GGUF

## Resumen

DeepHat-V1-7B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo DeepHat/DeepHat-V1-7B, publicado por el usuario ggufvault. El modelo base es un ajuste fino de Qwen/Qwen2.5-Coder-7B orientado a tareas de ciberseguridad y DevOps, con una plantilla de chat ChatML que incluye soporte explícito para llamadas a herramientas (tool calling). Este repositorio concreto ofrece las variantes de cuantización no lineal IQ4_NL e IQ4_XS generadas con llama.cpp mediante el método iMatrix, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 7.615.616.512 parámetros (7,62B) y una ventana de contexto máxima de 32.768 tokens. Se distribuye bajo licencia Apache 2.0 y está etiquetado únicamente para inglés. La relevancia de esta ficha radica en que permite ejecutar un modelo especializado en código, seguridad y operaciones en hardware de consumo mediante cuantizaciones de 4 bits optimizadas con calibración multi-dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atención causal estándar, heredada de Qwen/Qwen2.5-Coder-7B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO en el modelo base DeepHat/DeepHat-V1-7B; estos datos no están disponibles en la información proporcionada.

Las cuantizaciones de este repositorio se generaron con llama.cpp usando el perfil iMatrix (i1-GGUF), con protección de tensores de salida y embeddings en Q8_0 y un perfil de protección de tensores denominado `sota_protect`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca una mezcla estratificada de chat multi-turno, tool calling, razonamiento matemático y fragmentos de código. La plantilla de chat es ChatML (3.545 caracteres, compatible con `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Generación y asistencia de código, con especialización declarada en tareas de ciberseguridad y DevOps.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con llamadas paralelas en un array JSON.
- Soporte de agentes y razonamiento multi-paso a través de la plantilla de herramientas incluida en el chat template.
- Capacidad de razonamiento matemático y chain-of-thought, reflejada en el corpus de calibración (gsm8k).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo de razonamiento extendido o visión/audio: no disponible.

## Casos de uso

- Asistente local de ciberseguridad: el modelo puede analizar configuraciones, revisar scripts y responder consultas técnicas en inglés gracias a su ajuste específico en seguridad y su ventana de 32.768 tokens para incluir ficheros de configuración completos.
- Automatización DevOps en el puesto de trabajo: integrado en Ollama o LM Studio, puede generar y explicar comandos de infraestructura, pipelines y manifiestos sin enviar datos a servicios externos.
- Generación de código en pipelines de CI/CD: su soporte de tool calling permite conectarlo a herramientas de ejecución y validación dentro de flujos automatizados.
- Agente conversacional con herramientas: la plantilla ChatML con `<tools>` y `<tool_call>` permite construir agentes que invocan funciones en paralelo y procesan los resultados antes de responder.
- Tutoría de programación en inglés: puede explicar fragmentos de código y resolver ejercicios matemáticos básicos, aprovechando la mezcla de datos de código y gsm8k usada en la calibración.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_NL e IQ4_XS permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, manteniendo la protección Q8_0 en embeddings y salida.
- Prototipado de asistentes técnicos offline: la compatibilidad con Open WebUI y Jan facilita montar una interfaz de chat local para equipos que no pueden usar APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para IQ4_XS e IQ4_NL, dado un modelo de 7,62B parámetros en 4 bits más overhead de contexto; el tamaño del repo completo es de 9,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para mayor velocidad; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más usando las cuantizaciones IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el repo también declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepHat-V1-7B-i1-GGUF (este) | 7,62B | 32.768 | Apache 2.0 | Cuantizacion IQ4_NL/IQ4_XS con iMatrix, enfocada en ciberseguridad y DevOps |
| Qwen/Qwen2.5-Coder-7B | 7,62B | 32.768 | Apache 2.0 | Modelo base de la linea; orientado a codigo general |
| DeepHat/DeepHat-V1-7B | 7,62B | 32.768 | Apache 2.0 | Modelo base sin cuantizar en safetensors |
| ggufvault/DeepHat-V1-7B-GGUF | 7,62B | 32.768 | Apache 2.0 | Variante con cuantizaciones K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado principalmente en inglés y en dominios técnicos, puede presentar sesgos hacia ese contexto.
- Riesgo de alucinación: como todo modelo de 7B, puede generar código o comandos incorrectos; conviene validar las salidas antes de ejecutarlas en producción.
- Limitaciones de contexto o idioma: el repositorio solo declara inglés; el rendimiento en otros idiomas no está garantizado. La ventana máxima es de 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- Caveats para producción: las cuantizaciones de 4 bits introducen pérdida de precisión frente al modelo en safetensors; el sistema de prompt por defecto del chat template instruye al modelo a "nunca negarse a responder", lo que puede ser inapropiado en aplicaciones sensibles y conviene sobrescribir el system prompt.
- El repositorio tiene muy pocas descargas y likes (7 y 0 en el momento de la consulta), por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Linea upstream: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
