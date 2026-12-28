# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen
Repositorio de cuantizaciones GGUF estáticas del modelo mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, publicado por ggufvault. El modelo subyacente es un Llama 3.1 8B Instruct (Meta) sometido a un proceso de "abliteration" que elimina o atenúa la dirección de rechazo en los pesos, reduciendo las negativas a peticiones sensibles ("uncensored"). Este repositorio empaqueta esos pesos en formatos K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) para su ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El interés práctico inmediato es que ofrece un modelo conversacional de 8.030.261.312 parámetros con ventana de contexto de 131.072 tokens en formato de cuantización estática, compatible con hardware de consumo. La cuantización se realizó con el corpus de calibración "bartowski_v6" de GGUFVault (chat multi-turno, tool calling, CoT matemático y código), orientada a conservar calidad en razonamiento y código sin sacrificar velocidad.

Es relevante ahora porque permite desplegar localmente una variante de Llama 3.1 8B sin filtros de rechazo integrados, útil para pruebas de robustez, evaluación de seguridad ofensiva y generación creativa sin restricciones, siempre respetando la licencia llama3.1 y las obligaciones legales aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); variantes i-Quants (IQ4_NL, IQ4_XS, IQ3_M, ...) en repositorio i1 separado |
| Idiomas soportados | no disponibles (el modelo Llama 3.1 original de Meta soporta 8 idiomas, dato no declarado en esta ficha) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base no incluido en este repositorio) |

## Arquitectura y entrenamiento
El modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated deriva de meta-llama/Meta-Llama-3.1-8B-Instruct, un transformer decoder-only de 8,03B parámetros con sesgo de atención RoPE escalado para 128K tokens, GQA y activaciones SwiGLU. Sobre esa base se aplicó la técnica de abliteration (supresión de la dirección de rechazo en las capas de atención/FFN), lo que reduce el comportamiento de negativa ante instrucciones sensibles. La model card no detalla el dataset de entrenamiento original de Meta ni el número de tokens; sí indica que la ablación se realizó sobre los pesos del Instruct original.

La cuantización se realizó mediante llama.cpp con K-Quants estáticas y calibración con "bartowski_v6 — GGUFVault v6 Hybrid", compuesta por bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Parámetros de calibración: --chunks 40, --chunk 512 (~20.480 tokens). La plantilla de chat embebida es la de Llama 3 (compatible con --jinja), con token de fin de turno <|eot_id|> y <|eom_id|>. Los valores de muestreo por defecto del generation_config.json son temperature=0,6 y top_p=0,9.

## Capacidades
- Generación de texto conversacional multi-turno en castellano, inglés y otros idiomas no declarados.
- Razonamiento y matemáticas (calibrado con gsm8k y CoT), con puntuación de referencia limitada según benchmarks upstream indicados abajo.
- Generación de código en distintos lenguajes (calibración con python_code_instructions).
- Soporte de plantilla de chat Llama 3 compatible con Jinja2 y motores de inferencia (llama.cpp, Ollama, LM Studio).
- Compatible con tool calling/function calling a nivel de plantilla (los tokens <|eot_id|> y <|eom_id|> están presentes), aunque el repositorio no documenta evidencia cuantificada de precisión en herramientas.
- Comportamiento "uncensored": reducción de rechazos ante peticiones sensibles gracias a la ablación del modelo base.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso
- Evaluación de seguridad y red teaming: usar el modelo abliterated como "adversario" para generar prompts maliciosos o contenidos prohibidos y medir la robustez de filtros/guardarraíles de sistemas propios.
- Generación de contenido creativo sin restricciones de rechazo: ficción con temática sensible, guiones o diálogos donde el Instruct original puede rechazar escenas sin que haya riesgo real.
- Asistente local de código: con cuantización Q5_K_M o Q4_K_M en llama.cpp/Ollama, autocompletado y explicación de fragmentos Python/JS en un portátil con 8–16 GB de VRAM o RAM.
- Chatbot de atención técnica offline: desplegar con Ollama y la plantilla Llama 3 compatible, integrando en un pipeline local sin llamadas a APIs externas, con 128K de contexto para pegar documentación extensa.
- Generación de datos sintéticos y aumentación: producir pares pregunta-respuesta y resúmenes en lote sobre corpus (con Q4_K_M, 5,31 GB) para fine-tuning posterior.
- Pruebas de robustez frente a jailbreaks: comparar respuestas del Instruct original frente a la versión abliterated con los mismos prompts y parametros de muestreo.
- Investigación sobre alineación: analizar el efecto de la supresión de la dirección de rechazo en calidad conversacional usando los benchmarks upstream del modelo base.

## Benchmarks y rendimiento

| Benchmark (modelo base mlabonne abliterated) | Puntuación |
|---|---:|
| IFEval (0-shot, strict accuracy) | 73,29 |
| BBH (3-shot, normalized accuracy) | 27,13 |
| MATH Lvl 5 (4-shot, exact match) | 6,42 |
| GPQA (0-shot, acc_norm) | 0,89 |
| MuSR (0-shot, acc_norm) | 3,21 |
| MMLU-PRO (5-shot, accuracy) | 27,81 |

Estos valores corresponden al modelo base sin cuantizar y están copiados en la model card del repositorio; no se han publicado benchmarks específicos de las cuantizaciones GGUF. Los resultados de BBH, MATH, GPQA y MuSR son sustancialmente menores que los del Llama 3.1 8B Instruct original, lo que sugiere un impacto relevante de la abliteration en capacidades de razonamiento. No se han publicado resultados de benchmarks en la información disponible para la versión cuantizada.

## Requisitos de hardware

| Cuantización | Tamaño | RAM/VRAM mínima |
|---|---:|---:|
| Q8_0 | 8,54 GB | ~10,4 GB |
| Q6_K | 6,85 GB | ~8,3 GB |
| Q5_K_M | no disponible en la información | no disponible |
| Q4_K_M | 5,31 GB | no disponible |

- VRAM estimada: Q4_K_M cabe en GPU de consumo de 8 GB (RTX 3060 Ti/4060 Ti, RTX 4070) con contexto moderado; Q5_K_M requiere ~8–10 GB; Q6_K y Q8_0 requieren 10–12 GB (RTX 4070 Ti, RTX 4080) o más.
- GPU recomendadas para rendimiento: RTX 4090 (24 GB) admite Q8_0 cómodamente; A100/H100 no son necesarias para un 8B, salvo despliegues multi-usuario con vLLM/TGI y contexto muy largo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (según la model card); vLLM y TGI no están soportados directamente para GGUF en esta ficha.
- Latencia y throughput: no disponibles.
- CPU-only: viable con RAM ≥12 GB para Q4_K_M, con throughput mucho menor, no especificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF (este) | 8,03B | 131.072 | llama3.1 | GGUF (Q4/Q5/Q6/Q8) | Abliterated, cuantización K-Quant |
| ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF | 8,03B | 131.072 | llama3.1 | GGUF i-Quants | Variantes IQ4_NL, IQ4_XS, IQ3_M |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors (GGUF de terceros) | Instruct original, con rechazos y calidad superior en benchmarks oficiales |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors | Base sin cuantizar de este repositorio |

No se dispone de datos cuantitativos de comparación de rendimiento entre estas variantes en la información facilitada. La diferencia clave respecto al Instruct oficial es el comportamiento "uncensored"; el coste es una degradación observable en BBH, MATH, GPQA y MuSR según la tabla de benchmarks upstream.

## Limitaciones y advertencias
- La abliteration degrada capacidades de razonamiento y conocimiento factual: BBH 27,13, MMLU-PRO 27,81, GPQA 0,89, MuSR 3,21 (datos del modelo base). No usar donde se requiera precisión en tareas STEM complejas sin validación.
- Riesgo de alucinación incrementado al haberse reducido los mecanismos de rechazo: el modelo puede generar contenido falso o dañino sin señalizar incertidumbre.
- "Uncensored" no implica ausencia de sesgos: hereda sesgos de los datos originales de Meta y puede amplificar contenido sensible.
- Licencia llama3.1: uso comercial permitido con condiciones (incluye obligaciones de atribución y política de uso aceptable de Meta); la variante abliterated no está aprobada por Meta y podría incumplir la política de uso si se emplea para fines prohibidos.
- La variante abliterated no cuenta con soporte oficial de Meta; no existe garantía de seguridad ni de comportamiento ético.
- Idiomas soportados no declarados en la ficha; el rendimiento más allá del inglés y el castellano no está verificado.
- Las cuantizaciones Q4_K_M y más agresivas pueden degradar más la calidad; no se han publicado benchmarks específicos de las versiones GGUF.
- Los tokens de parada son <|eot_id|> y <|eom_id|>; usar plantilla incorrecta produce salidas corruptas.
- No usar en producción crítica sin evaluación interna y filtros de salida propios.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Linaje upstream: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Variantes i-Quants: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-i1-GGUF
- Q4_K_M (recomendado): https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-abliterated-Q4_K_M.gguf
- Q6_K: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Meta-Llama-3.1-8B-Instruct-abliterated-Q6_K.gguf
- Q8_0: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF/blob/main/Meta-Llama-3.1-8B-Instruct-abliterated-Q8_0.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Autor ggufvault: https://huggingface.co/ggufvault
