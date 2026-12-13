# KaerLabs/Sera-V1-Cyber

## Resumen

Sera-V1-Cyber es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) desarrollado por Kaer Labs, con sede en Londres, especializado en generación de código, análisis de ciberseguridad defensiva y revisión segura de código. Se construye como un ajuste fino (finetune) supervisado sobre Qwen/Qwen2.5-Coder-3B-Instruct, por lo que hereda la arquitectura transformer decoder-only de la familia Qwen2 y se distribuye en pesos bfloat16 estándar con safetensors, ejecutables en transformers, vLLM, llama.cpp y Ollama sin código de inferencia personalizado.

El modelo aborda un nicho concreto: ofrecer capacidades de AppSec y concienciación en ciberseguridad en un tamaño compacto que quepa en hardware de consumo y preserve la privacidad al ejecutarse en local. Según la model card, obtiene un 81,7 % en HumanEval, un 82,0 % en CyberMetric-500 y un 47,7 % en WMDP-Cyber, con un 0,0 % de importaciones alucinadas en BigCodeBench Lib-150, lo que lo posiciona como una alternativa ligera para tareas de revisión de código y consultoría defensiva.

Es relevante ahora porque demuestra que un modelo de 3B puede cubrir tareas de dominio específico (seguridad defensiva) con un coste de inferencia nulo en local, sin depender de APIs de pago, y con una huella de 6,2 GB en el repositorio. Su licencia es qwen-research (no comercial en sentido estricto), un dato crítico para cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) |
| Parámetros totales | 3.085.938.688 (~3,09 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; compatible con cuantización estándar vía llama.cpp/Ollama) |
| Idiomas soportados | Inglés (en) y código (code) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

Sera-V1-Cyber emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso con atención causal estándar, sin mecanismos de mezcla de expertos ni capas SSM. Parte del checkpoint Qwen/Qwen2.5-Coder-3B-Instruct como modelo base y se ajusta mediante finetune supervisado (SFT) orientado a ciberseguridad defensiva, revisión de código y AppSec. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales; estos datos figuran como no disponibles.

La innovación principal no reside en la arquitectura, sino en la especialización del ajuste: el modelo incorpora conciencia de código limpio, rechazo seguro ante peticiones peligrosas y una tasa declarada de 0,0 % de importaciones alucinadas en BigCodeBench Lib-150. Los pesos se publican en bfloat16 puro, lo que facilita la reproducibilidad y permite desplegarlo con herramientas estándar sin parches. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y código en Python y biblioteca estándar, con un 81,7 % en HumanEval y un 88,0 % de validez AST y de API de bibliotecas en BigCodeBench Lib-150.
- Razonamiento matemático básico: 39,0 % en MATH-500 con CoT a 0-shot (equivalencia SymPy).
- Conocimiento de ciberseguridad defensiva: 82,0 % en CyberMetric-500, 58,7 % en CTIBench-MCQ y 47,7 % en WMDP-Cyber.
- Revisión de código y AppSec: distingue modismos seguros y aplica rechazo seguro ante solicitudes peligrosas.
- Seguimiento de instrucciones: 21,0 % de precisión laxa y 18,67 % estricta a nivel de prompt en IFBench.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y código.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Revisión de código en local para equipos de AppSec: el modelo analiza fragmentos Python y señala modismos inseguros o APIs mal usadas, ejecutándose en la propia máquina sin enviar código a la nube, lo que encaja con políticas de privacidad estrictas.
- Formación en ciberseguridad defensiva: se puede usar como tutor interactivo que explica conceptos de CyberMetric y CTIBench, con la ventaja de que su conocimiento de dominio está medido en esos benchmarks (82,0 % y 58,7 %).
- Asistente de generación de código en el IDE: con 81,7 % en HumanEval y 67,5 % en MBPP+, es adecuado para autocompletar funciones y utilidades de biblioteca estándar en un portátil con GPU de consumo.
- Triaje de alertas y consultas de seguridad: responde preguntas sobre prácticas defensivas y clasifica riesgos, con rechazo seguro ante peticiones ofensivas, lo que reduce el riesgo de uso indebido en entornos corporativos.
- Documentación y explicación de código heredado: al tener 0,0 % de importaciones alucinadas en BigCodeBench Lib-150, es fiable para describir qué hace un módulo y qué dependencias usa realmente.
- Prototipado rápido en entornos con requisitos de soberanía del dato: al ejecutarse con Ollama o llama.cpp en Apple Silicon (31,5–36,0 tok/s y 47–61 ms de TTFT según la model card), sirve para pruebas internas sin coste de API.
- Educación y demos de seguridad: su tamaño de 3,09 B y su licencia de investigación lo hacen apropiado para laboratorios y cursos, no para productos comerciales cerrados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los pesos BF16 standalone, con decodificación determinista. Los datos de comparación provienen de Artificial Analysis según la model card.

| Modelo | Tamaño | LiveCodeBench | IFBench | GPQA Diamond | MMLU-Pro | MATH-500 | HumanEval |
|---|---|---:|---:|---:|---:|---:|---:|
| Sera-V1-Cyber (local) | 3,1 B | 14,9 % (test6 2025) | 21,0 % laxa / 18,7 % estricta | 21,2 % CoT / 26,8 % LP | 28,1 % (N=700) | 39,0 % (N=500) | 81,7 % (164/164) |
| Llama 3.2 Instruct 3B | 3 B | 8,3 % | 26,2 % | 25,5 % | 34,7 % | 48,9 % | N/A |
| Gemma 3 4B Instruct | 4 B | 11,2 % | 28,3 % | 29,1 % | 41,7 % | 76,6 % | N/A |
| Llama 3.1 Instruct 8B | 8 B | 11,6 % | 28,6 % | 25,9 % | 47,6 % | 51,9 % | N/A |
| Phi-4 Mini Instruct | 3,8 B | 12,6 % | 21,1 % | 33,1 % | 46,5 % | 69,6 % | N/A |
| Qwen2.5-Coder Instruct 7B | 7 B | 12,6 % | N/A | 33,9 % | 47,3 % | 66,0 % | N/A |
| Ministral 3 3B | 3 B | 24,7 % | 26,8 % | 35,8 % | 52,4 % | N/A | N/A |
| Qwen3 4B Non-Reasoning | 4 B | 23,3 % | N/A | 39,8 % | 58,6 % | 84,3 % | N/A |

Resultados adicionales declarados por el autor: MBPP+ 67,5 % (135/200), LiveCodeBench Easy 51,2 % (22/43), BigCodeBench Lib-150 con 88,0 % de validez AST y 0,0 % de importaciones alucinadas, CyberMetric-500 82,0 % (410/500), CTIBench-MCQ 58,7 % (176/300) y WMDP-Cyber 47,7 % (143/300). Ninguno de estos resultados está verificado de forma independiente (verified: false en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 8 GB de VRAM o más para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5–4 GB; en 4 bits: aproximadamente 2–2,5 GB (estimaciones a partir del tamaño de parámetros, no confirmadas en la model card).
- GPU recomendadas: NVIDIA A100 o H100 para despliegue concurrente con vLLM; RTX 4090 o RTX 3090 para inferencia de alta velocidad en local.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y en Apple Silicon con memoria unificada; en BF16 requiere al menos 8 GB de VRAM libre.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama y text-generation-inference (etiqueta endpoints_compatible).
- Latencia y throughput declarados en Apple Silicon: 47–61 ms de TTFT y 31,5–36,0 tok/s con repetition_penalty=1.08. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sera-V1-Cyber | 3,09 B | No disponible | 81,7 % | qwen-research | Hugging Face, pesos abiertos |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09 B | No disponible | No disponible en la información | Apache 2.0 (según el modelo base) | Hugging Face |
| Llama 3.2 Instruct 3B | 3 B | No disponible | N/A | Llama 3.2 Community | Hugging Face |
| Qwen3 4B Non-Reasoning | 4 B | No disponible | N/A | Apache 2.0 | Hugging Face |

Frente a su modelo base, Sera-V1-Cyber añade especialización en seguridad defensiva y una tasa declarada de importaciones alucinadas del 0,0 %, pero hereda la licencia qwen-research, más restrictiva que la Apache 2.0 del Qwen2.5-Coder original. En LiveCodeBench supera a Llama 3.2 3B (14,9 % frente a 8,3 %) y a Gemma 3 4B (11,2 %), pero queda por debajo de Ministral 3 3B (24,7 %) y Qwen3 4B (23,3 %). En GPQA Diamond y MMLU-Pro está por debajo de casi todos los comparadores de 3–4 B.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Resultados no verificados de forma independiente: el model-index marca todos los benchmarks como verified: false y las comparaciones con otros modelos provienen de Artificial Analysis, no de una evaluación homogénea.
- Rendimiento débil en razonamiento general: 28,1 % en MMLU-Pro, 21,2 % en GPQA Diamond y 39,0 % en MATH-500, muy por debajo de modelos de tamaño similar como Qwen3 4B (58,6 %, 39,8 % y 84,3 %).
- Seguimiento de instrucciones limitado: 21,0 % laxo y 18,67 % estricto en IFBench, por debajo de Llama 3.2 3B (26,2 %) y Gemma 3 4B (28,3 %).
- Idiomas: solo inglés y código; no se declara soporte de castellano ni de otros idiomas naturales.
- Riesgo de alucinación: aunque la model card reporta 0,0 % de importaciones alucinadas en BigCodeBench Lib-150, no hay garantía fuera de ese conjunto; conviene validar el código generado en producción.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar conversaciones de contexto largo con garantías.
- Sesgos: no se documentan análisis de sesgo; al estar entrenado principalmente con código y textos en inglés, puede reflejar sesgos de ese corpus.
- Especialización estrecha: su uso previsto es defensivo (AppSec, concienciación, revisión de código); no debe emplearse como asesor de seguridad ofensiva ni como sustituto de auditoría humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaerLabs/Sera-V1-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Kaer Labs: https://kaerlabs.uk
- Artificial Analysis (fuente de comparadores): https://artificialanalysis.ai
- Paper o blog técnico: no disponible
- Repositorio de código: no disponible
- Demo interactiva: no disponible (la model card incluye un GIF y un vídeo en assets, sin URL pública)
