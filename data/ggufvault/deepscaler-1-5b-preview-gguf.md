# ggufvault/DeepScaleR-1.5B-Preview-GGUF

## Resumen
DeepScaleR-1.5B-Preview es un modelo de razonamiento matematico de 1.78 mil millones de parametros desarrollado por Agentica, afinado mediante aprendizaje por refuerzo sobre DeepSeek-R1-Distill-Qwen-1.5B. Esta ficha corresponde a la reedicion cuantizada en GGUF publicada por ggufvault, pensada para ejecucion local con llama.cpp, Ollama y LM Studio. La arquitectura es Qwen2ForCausalLM, con una ventana de contexto maxima de 131.072 tokens y plantilla de chat ChatML compatible con modo de razonamiento.

El modelo resuelve problemas de matematicas competitivas, incluidas las pruebas de AIME, MATH 500, AMC 2023, Minerva Math y OlympiadBench. Es relevante porque consigue, con 1.5B parametros, puntuaciones superiores a varios modelos de 7B en 2024, con un promedio de 57.0 en la tabla de benchmarks publicada por el autor del modelo base.

Los archivos GGUF disponibles emplean cuantizacion estatica de tipo K-Quant en cuatro variantes: Q8_0, Q6_K, Q5_K_M y Q4_K_M. La licencia es MIT y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatica con llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en un repositorio separado i1-GGUF |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso derivado de la familia Qwen2, con 1,78B de parametros y ventana de contexto de 131.072 tokens. Linaje: DeepSeek-R1-Distill-Qwen-1.5B (destilado de R1) sirve de base a agentica-org/DeepScaleR-1.5B-Preview, que a su vez es el origen de esta cuantizacion GGUF.

El afinado del modelo base utiliza aprendizaje por refuerzo con datos de matematicas competitivas; la model card cita los conjuntos AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math. La cuantizacion GGUF se realizo con calibracion "bartowski_v6 — GGUFVault v6 Hybrid", un corpus que mezcla chat multiturno, llamada a herramientas, codigo y razonamiento en cadena, a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat embedida es ChatML copiada de DeepSeek-R1-Distill-Qwen-1.5B, con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generacion de texto y razonamiento matematico competitivo (AIME, MATH 500, AMC, OlympiadBench, Minerva Math).
- Razonamiento en cadena con etiquetas think, heredado de la destilacion de DeepSeek R1.
- Plantilla ChatML con soporte de llamada a herramientas y funciones (bloques `tool_call` con argumentos en JSON).
- Uso potencial en agentes y razonamiento de varios pasos, aunque el entrenamiento principal se orienta a matematicas.
- Cuantizacion GGUF preparada para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idioma declarado: solo ingles.

## Casos de uso
- Correccion de problemas matematicos en un entorno educativo: el modelo razona paso a paso sobre problemas de competicion y puede desplegarse localmente por escuela con Ollama en hardware modesto.
- Generacion de soluciones de olimpiada matematicas: apropiado para conjuntos de AIME y OlympiadBench, donde el modelo base obtiene 43.1 y 50.0 respectivamente.
- Evaluacion automatica en pipelines de investigacion sobre aprendizaje por refuerzo: util para comparar con modelos de 7B como Qwen2.5-7B-Instruct o Eurus-2-7B-PRIME.
- Despliegue en CPU o GPU consumer para prototipos: los archivos Q4_K_M y Q5_K_M permiten inferencia local con llama.cpp y LM Studio.
- Integracion con IDEs o asistentes de codigo matematico: la plantilla ChatML permite conectar el modelo a un cliente compatible con la API de Ollama.
- Generacion de cadenas de razonamiento para datasets de entrenamiento: el modelo puede producir trazas CoT utilizables como datos sinteticos.
- Aplicaciones de chat multiturno con contexto largo: con 131.072 tokens de ventana, puede mantener conversaciones extensas sobre un conjunto de problemas, aunque su entrenamiento principal es matematico.

## Benchmarks y rendimiento
Datos del modelo base antes de la cuantizacion, extraidos de la model card de agentica-org/DeepScaleR-1.5B-Preview:

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Promedio |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13.3 | 79.8 | 50.6 | 34.6 | 40.7 | 43.8 |
| rStar-Math-7B | 26.7 | 78.4 | 47.5 | no disponible | 47.1 | no disponible |
| Eurus-2-7B-PRIME | 26.7 | 79.2 | 57.8 | 38.6 | 42.1 | 48.9 |
| Qwen2.5-7B-SimpleRL | 26.7 | 82.4 | 62.5 | 39.7 | 43.3 | 50.9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28.8 | 82.8 | 62.9 | 26.5 | 43.3 | 48.9 |
| Still-1.5B | 32.5 | 84.4 | 66.7 | 29.0 | 45.4 | 51.6 |
| DeepScaleR-1.5B-Preview | 43.1 | 87.8 | 73.6 | 30.2 | 50.0 | 57.0 |
| O1-Preview | 40.0 | 81.4 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada: un modelo de 1,78B parametros requiere aproximadamente 1-2 GB en cuantizacion Q4_K_M y Q5_K_M; en Q8_0 se aproxima a 2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer y tambien en CPU con llama.cpp y Ollama, incluidos equipos portatiles.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; vLLM y TGI son compatibles con el modelo base en transformers, aunque la model card del GGUF no los menciona explicitamente.
- Latencia y throughput: no disponibles.
- Tamano del repositorio GGUF: 6,2 GB en total (sumando las cuatro variantes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2024 | Promedio benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (GGUF) | 1,78B | 131.072 | 43.1 | 57.0 | MIT | GGUF local |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B aprox. | no disponible | 28.8 | 48.9 | MIT | Peso original y GGUF |
| Still-1.5B | 1,5B aprox. | no disponible | 32.5 | 51.6 | no disponible | no disponible |
| Qwen2.5-7B-SimpleRL | 7B | no disponible | 26.7 | 50.9 | no disponible | no disponible |
| Eurus-2-7B-PRIME | 7B | no disponible | 26.7 | 48.9 | no disponible | no disponible |

## Limitaciones y advertencias
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgo: no se detalla analisis de sesgos en la model card.
- Riesgo de alulcinacion: al ser un modelo afinado para matematicas y sin RLHF generalista declarado, puede producir razonamientos erroneos o inventar pasos en dominios ajenos a matematicas.
- Contexto: aunque la ventana es de 131.072 tokens, el entrenamiento principal se centra en matematica y el uso en conversaciones generales largas no esta validado.
- Uso comercial permitido por licencia MIT, aunque la licencia del base model y de los datasets subyacentes debe verificarse por separado.
- Cuantizacion: los resultados de benchmark corresponden al modelo base sin cuantizar; el chat template embedido muestra una discrepancia entre el bloque documentado con `<|im_start|>` y el template Jinja transcripto con `<|User|>`, por lo que conviene validar la plantilla en tiempo de ejecucion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Linaje: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
- Datasets: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT, https://huggingface.co/datasets/KbsdJames/Omni-MATH, https://huggingface.co/datasets/RUC-AIBOX/STILL-3-Preview-RL-Data, https://huggingface.co/datasets/hendrycks/competition_math
