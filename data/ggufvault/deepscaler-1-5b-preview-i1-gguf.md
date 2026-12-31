# ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF

## Resumen

DeepScaleR-1.5B-Preview-i1-GGUF es la version cuantizada en formato GGUF del modelo agentica-org/DeepScaleR-1.5B-Preview, un modelo de razonamiento matematico de 1.780 millones de parametros derivado de DeepSeek-R1-Distill-Qwen-1.5B. La cuantizacion la ha realizado ggufvault mediante llama.cpp con el metodo i1-GGUF basado en matrices de importancia (imatrix), ofreciendo variantes IQ4_NL, IQ4_XS e IQ3_M con proteccion de tensores de salida y embeddings en Q8_0.

El modelo base se entrena con tecnicas de refuerzo sobre problemas de competicion matematica y mantiene la arquitectura Qwen2ForCausalLM con una ventana de contexto de 131.072 tokens. Su relevancia actual reside en que consigue resultados competitivos frente a modelos de 7.000 millones de parametros en benchmarks como AIME 2024 (43,1) y MATH 500 (87,8), todo ello en un tamano que cabe en GPUs de consumo y se ejecuta en llama.cpp, Ollama o LM Studio.

Esta ficha cubre la distribucion cuantizada de ggufvault, pensada para despliegue local, no el modelo base original. La licencia es MIT y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | agentica-org/DeepScaleR-1.5B-Preview |
| Linaje | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), compatible con --jinja |
| Tamano del repo | 3,5 GB |
| Metodo de cuantizacion | IQ no lineal con proteccion Q8_0 en tensores de salida y embeddings |
| Corpus de calibracion | bartowski_v6 (chat, tool calling, codigo y chain-of-thought) |
| Sampling por defecto | temperature=0.6, top_p=0.95 |
| Tokens de parada | <|im_end|>, <|im_start|> |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion por ventana deslizante y RoPE, con 1.780 millones de parametros y una ventana de contexto maxima de 131.072 tokens. Deriva de DeepSeek-R1-Distill-Qwen-1.5B, que a su vez es un destilado de Qwen2.5-1.5B entrenado sobre trazas de razonamiento de DeepSeek-R1. El modelo DeepScaleR se entrena con aprendizaje por refuerzo (RL) sobre problemas de matematicas de competicion, empleando datasets como AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math. La model card del modelo base no detalla el numero exacto de tokens de entrenamiento ni si hubo fases de SFT/DPO adicionales.

La cuantizacion de ggufvault aplica el metodo i1-GGUF con matrices de importancia calibradas sobre el corpus bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada busca preservar el rendimiento en chat multi-turno, tool calling, razonamiento matematico y codigo. Los tensores de salida y embeddings se mantienen en Q8_0 para reducir la degradacion en tareas de generacion de codigo y razonamiento. El modelo incorpora la plantilla ChatML de DeepSeek-R1-Distill-Qwen-1.5B, lista para modo thinking y para tool calling, con soporte de etiquetas think en el prompt.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a problemas matematicos.
- Razonamiento matematico de nivel de competicion (AIME, MATH, AMC, OlympiadBench).
- Modo thinking con etiquetas think, heredado de DeepSeek-R1-Distill-Qwen-1.5B.
- Soporte de tool calling y function calling mediante la plantilla ChatML con bloques de herramientas.
- Capacidad de agentes y razonamiento multi-paso dentro de la ventana de contexto de 131.072 tokens.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Multilingue: solo ingles declarado; no se garantiza calidad en castellano.
- Compatible con inferencia local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo puede resolver ejercicios de AIME, MATH u OlympiadBench generando trazas de razonamiento paso a paso; su tamano de 1,78B lo hace viable en equipos modestos para generar datos sinteticos o asistir en preparacion de olimpiadas.
- Generacion de datos sinteticos de razonamiento: al ser un modelo pequeno con buen rendimiento en matematicas, se puede desplegar en pipelines batch para producir cadenas de pensamiento que sirvan de dataset de entrenamiento o destilacion para otros modelos.
- Tutor educativo local: integrado en Ollama o LM Studio, puede servir como asistente de matematicas sin conexion, con la ventaja de que el modelo completo cabe en GPUs de consumo.
- Verificacion y correccion de soluciones matematicas: gracias a la ventana de 131.072 tokens, puede recibir enunciados largos junto con soluciones candidatas y generar criticas paso a paso.
- Tool calling en agentes ligeros: la plantilla ChatML con soporte de herramientas permite integrarlo en flujos de agentes que llamen a calculadoras, interpretes de Python o APIs de datos para resolver problemas compuestos.
- Prototipado de pipelines de razonamiento en entornos con recursos limitados: util para investigadores que necesitan iterar rapidamente sobre prompts de chain-of-thought sin depender de GPUs de datacenter.
- Evaluacion comparativa local: sirve como referencia para medir el impacto de distintas cuantizaciones (IQ4_NL frente a IQ4_XS o IQ3_M) sobre el rendimiento matematico en un modelo de razonamiento conocido.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base antes de la cuantizacion, copiados de la model card de agentica-org/DeepScaleR-1.5B-Preview. No se han publicado resultados especificos de las variantes cuantizadas de ggufvault.

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Avg. |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13,3 | 79,8 | 50,6 | 34,6 | 40,7 | 43,8 |
| rStar-Math-7B | 26,7 | 78,4 | 47,5 | - | 47,1 | - |
| Eurus-2-7B-PRIME | 26,7 | 79,2 | 57,8 | 38,6 | 42,1 | 48,9 |
| Qwen2.5-7B-SimpleRL | 26,7 | 82,4 | 62,5 | 39,7 | 43,3 | 50,9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28,8 | 82,8 | 62,9 | 26,5 | 43,3 | 48,9 |
| Still-1.5B | 32,5 | 84,4 | 66,7 | 29,0 | 45,4 | 51,6 |
| DeepScaleR-1.5B-Preview | 43,1 | 87,8 | 73,6 | 30,2 | 50,0 | 57,0 |
| O1-Preview | 40,0 | 81,4 | - | - | - | - |

El modelo base supera a O1-Preview en AIME 2024 y MATH 500 y supera a modelos de 7.000 millones de parametros en la mayoria de las metricas, a excepcion de Minerva Math.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con IQ3_M, 1,4 GB con IQ4_XS y 1,5 GB con IQ4_NL, mas overhead de contexto KV (crece con la ventana usada; con 131.072 tokens puede requerir varios GB adicionales).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de datacenter, A100 o H100 no son necesarias pero funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien corre en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2024 | MATH 500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (este) | 1,78B | 131.072 | 43,1 | 87,8 | MIT | GGUF en ggufvault |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 131.072 | 28,8 | 82,8 | MIT | Hugging Face |
| Still-1.5B | 1,5B | no disponible | 32,5 | 84,4 | no disponible | Hugging Face |
| Qwen2.5-7B-SimpleRL | 7B | no disponible | 26,7 | 82,4 | no disponible | Hugging Face |

DeepScaleR-1.5B-Preview supera claramente a sus antecesores de 1,5B en AIME 2024 y MATH 500, y compite con modelos de 7B en razonamiento matematico con una huella de parametros cuatro veces menor.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: como todo modelo de razonamiento pequeno, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente fuera del dominio matematico.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; el entrenamiento se centra en matematicas de competicion, lo que puede sesgar las respuestas hacia ese dominio.
- Cuantizacion: las variantes IQ3_M e IQ4_XS introducen perdida adicional frente al modelo en BF16; no hay benchmarks publicados de las versiones cuantizadas, por lo que el impacto real no esta medido.
- Contexto largo: aunque soporta 131.072 tokens, el coste de KV cache crece linealmente y el rendimiento en ventanas muy largas no esta verificado.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y del linaje DeepSeek-R1-Distill-Qwen-1.5B.
- Uso en produccion: el modelo esta orientado a razonamiento matematico; para tareas generales de chat o codigo conviene evaluar alternativas mas grandes.
- Etiquetas think: el modelo usa etiquetas think en el prompt; los clientes deben gestionarlas correctamente para no filtrarlas en la salida final.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Linaje DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
