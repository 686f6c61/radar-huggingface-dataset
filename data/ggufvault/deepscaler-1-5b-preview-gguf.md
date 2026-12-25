# ggufvault/DeepScaleR-1.5B-Preview-GGUF

## Resumen

DeepScaleR-1.5B-Preview es un modelo de lenguaje especializado en razonamiento matemático desarrollado por Agentica, destilado a partir de DeepSeek-R1-Distill-Qwen-1.5B y entrenado con aprendizaje por refuerzo escalado sobre problemas de competición. La ficha corresponde a la cuantización GGUF publicada por ggufvault, que incluye los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M para despliegue local con llama.cpp, Ollama, LM Studio y Jan.

El modelo parte de una arquitectura Qwen2ForCausalLM de 1.777.088.000 parámetros con una ventana de contexto de 131.072 tokens, lo que lo sitúa en la categoría de modelos pequeños aptos para GPU de consumo. Su relevancia reside en que, con menos de 2.000 millones de parámetros, obtiene un 43,1 en AIME 2024 y un 87,8 en MATH 500, resultados que superan a modelos de 7.000 millones como Qwen-2.5-7B-Instruct y a DeepSeek-R1-Distill-Qwen-1.5B en tareas de matemáticas de competición.

La licencia MIT y los formatos GGUF lo hacen directamente utilizable en entornos de producción con hardware limitado, siempre que la tarea sea de razonamiento matemático o generación de cadenas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1.78B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base agentica-org/DeepScaleR-1.5B-Preview) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Qwen2ForCausalLM con 1,78B parámetros, heredada de la línea DeepSeek-R1-Distill-Qwen-1.5B. La plantilla de chat es ChatML en formato Qwen, con compatibilidad con modo de razonamiento (etiquetas think) y soporte de tool calling mediante el formato `<tool_call>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La model card referencia los datasets utilizados en el entrenamiento del modelo base: AI-MO/NuminaMath-CoT, KbsdJames/Omni-MATH, RUC-AIBOX/STILL-3-Preview-RL-Data y hendrycks/competition_math, todos orientados a matemáticas de competición. El nombre "DeepScaleR" indica entrenamiento con aprendizaje por refuerzo sobre razonamiento, aunque la model card no detalla hiperparámetros ni número exacto de tokens de entrenamiento. La cuantización obra de ggufvault se genera con llama.cpp mediante conversión K-Quant estática, calibrada con el corpus bartowski_v6 (mezcla de chat, tool calling, código y chain-of-thought).

## Capacidades

- Razonamiento matemático de competición: problemas de AIME, AMC, MATH y OlympiadBench resueltos con cadenas de razonamiento largas.
- Generación de texto en inglés con plantilla ChatML y soporte de modo de razonamiento (etiquetas think).
- Tool calling / function calling con formato `<tool_call>` en el prompt.
- Razonamiento multi-paso: apto para agentes que requieren descomposición explícita de problemas.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- No dispone de visión, audio ni otra modalidad distinta del texto.

## Casos de uso

- Resolución automatizada de problemas matemáticos de nivel universitario o de competición: el modelo puede recibir un enunciado de AIME o MATH y generar una solución detallada con cadena de razonamiento, gracias a su entrenamiento específico con RL sobre datasets de matemáticas.
- Plataforma de tutoría de matemáticas: integrando el modelo en una aplicación que responde paso a paso a preguntas de estudiantes, con contexto suficiente (128K tokens) para mantener una sesión completa de ejercicios.
- Generación de soluciones verificadas para bancos de problemas: en pipelines offline que producen soluciones candidatas y las validan contra respuesta conocida, aprovechando los formatos GGUF para ejecución económica en CPU o GPU modesta.
- Fundamentos de agentes matemáticos: el soporte de tool calling permite conectar el modelo con una calculadora, un intérprete de Python o un solver simbólico mediante el formato `<tool_call>`.
- Inferencia local en portátil o mini-PC con Ollama o LM Studio: la cuantización Q4_K_M permite ejecutar el modelo en menos de 2 GB de VRAM, útil para desarrolladores que quieren razonamiento matemático sin dependencia de la nube.
- Evaluación de técnicas de RL y destilación: investigadores pueden usar este modelo como referencia ligera para comparar métodos de razonamiento en ELBO o modelos de la misma familia.
- Generación de cadenas de razonamiento etiquetadas para fine-tuning: el modelo produce reasoning traces coherentes en inglés que pueden reutilizarse como datos sintéticos en pipelines de destilación.

## Benchmarks y rendimiento

Datos del modelo base (pre-cuantización) según la model card de agentica-org/DeepScaleR-1.5B-Preview:

| Modelo | AIME 2024 | MATH 500 | AMC 2023 | Minerva Math | OlympiadBench | Avg. |
|---|---|---|---|---|---|---|
| Qwen-2.5-7B-Instruct | 13.3 | 79.8 | 50.6 | 34.6 | 40.7 | 43.8 |
| rStar-Math-7B | 26.7 | 78.4 | 47.5 | - | 47.1 | - |
| Eurus-2-7B-PRIME | 26.7 | 79.2 | 57.8 | 38.6 | 42.1 | 48.9 |
| Qwen2.5-7B-SimpleRL | 26.7 | 82.4 | 62.5 | 39.7 | 43.3 | 50.9 |
| DeepSeek-R1-Distill-Qwen-1.5B | 28.8 | 82.8 | 62.9 | 26.5 | 43.3 | 48.9 |
| Still-1.5B | 32.5 | 84.4 | 66.7 | 29.0 | 45.4 | 51.6 |
| DeepScaleR-1.5B-Preview | 43.1 | 87.8 | 73.6 | 30.2 | 50.0 | 57.0 |
| O1-Preview | 40.0 | 81.4 | - | - | - | - |

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q8_0 ≈ 1,9 GB; Q6_K ≈ 1,5 GB; Q5_K_M ≈ 1,3 GB; Q4_K_M ≈ 1,1 GB, sin contar KV cache.
- Memoria adicional por la ventana de 128K tokens: el KV cache puede añadir varios gigabytes si se usa el contexto completo, por lo que conviene limitar el contexto en despliegues pequeños.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, Apple Silicon M1/M2). Para máxima precisión, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en todas las RTX 30/40 series y en Apple Silicon; también en CPU con 8-16 GB de RAM usando llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles; el repositorio declara compatibilidad con transformers y endpoint compatible.
- Latencia y throughput: no disponible datos específicos por cuantización; en GPU de consumo debería esperarse una velocidad notablemente superior a cualquier modelo de 7B, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (este) | 1.78B | 128K | MIT | GGUF y safetensors |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 128K | MIT | safetensors y GGUF |
| Still-1.5B | 1.5B | no disponible | MIT | safetensors y GGUF |
| Qwen2.5-7B-Instruct | 7.6B | 128K | Apache-2.0 | safetensors y GGUF |
| Qwen2.5-7B-SimpleRL | 7.6B | 128K | Apache-2.0 | safetensors |

Frente a DeepSeek-R1-Distill-Qwen-1.5B, DeepScaleR mejora AIME 2024 (43,1 frente a 28,8) y MATH 500 (87,8 frente a 82,8) con menos de 2B de parámetros; frente a Qwen2.5-7B-SimpleRL, mejora AIME 2024 (43,1 frente a 26,7) y OlympiadBench (50,0 frente a 43,3) a costa de Minerva Math (30,2 frente a 39,7) y con un 25% de los parámetros.

## Limitaciones y advertencias

- Riesgo de alucinación en problemas fuera del dominio matemático: el modelo está especializado y probablemente genera pasos incorrectos en tareas no vistas durante el RL.
- Sesgos: solo se ha evaluado en inglés; los metadatos declaran `language: en`. La calidad en castellano o en otros idiomas no está documentada.
- Contexto efectivo menor que los 131.072 tokens nominales: en la práctica, el rendimiento en cadenas de razonamiento extremadamente largas no está verificado.
- Licencia MIT permite uso comercial y modificación, pero conviene revisar la licencia del modelo base (agentica-org) y de la línea Qwen2.
- Las cuantizaciones estáticas K-Quant pueden degradar la precisión del razonamiento matemático frente a los pesos originales; no se publican curvas de degradación por nivel de cuantización.
- La ventana de 128K implica costes de memoria en KV cache que en GPU de consumo limitan el contexto real utilizable.
- No es un modelo de propósito general: no se recomienda para diálogo abierto, redacción, código o multimodología.
- El modelo base puede requerir reintentos con distintas configuraciones de muestreo (la model card sugiere temperature=0.6, top_p=0.95) para obtener cadenas de razonamiento estables.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-GGUF
- Modelo base: https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Modelo de referencia upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repo secundario de cuantizaciones i1: https://huggingface.co/ggufvault/DeepScaleR-1.5B-Preview-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
