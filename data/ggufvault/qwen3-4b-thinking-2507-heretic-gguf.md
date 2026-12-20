# ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF

## Resumen

Qwen3-4B-Thinking-2507-heretic-GGUF es un repositorio de cuantizaciones GGUF estáticas (Q6_K, Q5_K_M y Q4_K_M) generadas por ggufvault a partir del modelo heretic-org/Qwen3-4B-Thinking-2507-heretic, que a su vez deriva de Qwen/Qwen3-4B-Thinking-2507. Se trata, por tanto, de una variante "abliterated" o decensored de un modelo de razonamiento de 4.022 millones de parámetros con arquitectura Qwen3ForCausalLM y una ventana de contexto declarada de 262.144 tokens.

El interés del repositorio es doble: por un lado, ofrece pesos ya cuantizados y listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin necesidad de convertir el modelo original; por otro, la variante heretic reduce drásticamente las negativas del modelo base (5/100 frente a 99/100 según las cifras publicadas por el autor de la variante) manteniendo una divergencia KL de 0,0033 respecto al modelo original, lo que la hace atractiva para casos de uso donde las políticas de rechazo del modelo alineado resultan demasiado restrictivas.

La cuantización se ha realizado con el método estático K-Quant de llama.cpp y un corpus de calibración híbrido (bartowski_v6) que combina chat multi-turno, tool calling, matemáticas de tipo chain-of-thought y fragmentos de código. El repositorio ocupa 9,0 GB e incluye la plantilla de chat ChatML de Qwen con soporte de thinking y de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers/safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 4,02 B de parámetros con atención completa y ventana de contexto de 262.144 tokens. La plantilla de chat es ChatML con soporte de etiquetas think para el modo de razonamiento, y stop tokens `<|im_end|>` y `<|im_start|>`. Los parámetros de muestreo por defecto del `generation_config.json` son temperature=0,6, top_p=0,95 y top_k=20.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base Qwen3-4B-Thinking-2507. La variante heretic se caracteriza por un proceso de "abliteration" que elimina o atenúa las direcciones de rechazo en el espacio de activaciones, reduciendo las negativas de 99/100 a 5/100 con una divergencia KL de 0,0033 respecto al modelo original. La cuantización GGUF se ha realizado con llama.cpp mediante K-Quants estáticas calibradas con el corpus bartowski_v6 (Bartowski calibration_datav5.txt + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca), orientado a chat multi-turno, function calling, matemáticas y código.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think (thinking mode) heredado de Qwen3-Thinking-2507.
- Razonamiento matemático y chain-of-thought (entrenado con GSM8K en la calibración).
- Generación de código (Python y otros lenguajes; calibración con python_code_instructions_18k_alpaca).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con JSON de nombre y argumentos.
- Capacidades de agente y razonamiento multi-paso (benchmarks BFCL-v3, TAU1 y TAU2 en el modelo base).
- Ventana de contexto larga de 262.144 tokens.
- Comportamiento "uncensored"/"decensored": reducción drástica de negativas (5/100 frente a 99/100 del original).
- Capacidades multilingües: no disponible (no se declara lista de idiomas).
- Capacidades de visión o audio: no disponible (modelo de texto).

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede mantener conversaciones multi-turno con contexto de hasta 262.144 tokens en un equipo de consumo con cuantización Q4_K_M, útil para prototipos donde las negativas del modelo alineado resultan limitantes.
- Generación de código en local: con soporte de tool calling y calibración en código Python, puede integrarse en editores y pipelines de desarrollo que requieran ejecución offline.
- Razonamiento matemático paso a paso: el modo thinking permite resolver problemas de matemáticas con cadenas de razonamiento explícitas, adecuado para herramientas educativas o de verificación.
- Agentes con function calling: la plantilla ChatML con `<tool_call>` permite construir agentes que invocan APIs y herramientas externas en flujos multi-paso.
- Análisis de documentos largos: la ventana de 256K tokens permite procesar libros, informes o repositorios completos en una sola pasada.
- Evaluación de seguridad y red-teaming: la variante heretic es útil para estudiar el comportamiento de modelos sin alineación de rechazo en entornos controlados.
- Despliegue en edge/offline: los GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en portátiles y estaciones sin GPU dedicada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Qwen3-4B-Thinking-2507 (no al heretic ni a las cuantizaciones GGUF). Se incluyen como referencia:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 (25.02-25.05) | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |

Métricas de la variante heretic (pre-cuantización):

| Métrica | This model | Original (Qwen3-4B-Thinking-2507) |
|---|---|---|
| Divergencia KL | 0,0033 | 0 (por definición) |
| Negativas (Refusals) | 5/100 | 99/100 |

No se han publicado resultados de benchmarks específicos para las cuantizaciones GGUF (Q6_K, Q5_K_M, Q4_K_M) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0-3,5 GB para Q4_K_M, 3,5-4,0 GB para Q5_K_M y 4,0-4,5 GB para Q6_K (estimación a partir de 4,02 B de parámetros y la sobrecarga de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100; el modelo cabe holgadamente en cualquier GPU consumer con 6 GB o más de VRAM.
- Cabe en GPU consumer: sí, en RTX 2060 6 GB, RTX 3060, RTX 4060, RTX 4070 y superiores; también en Apple Silicon con 8 GB de memoria unificada o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con el endpoint de transformers y con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible (no se publican cifras de tokens/s en la información proporcionada).
- Tamaño del repositorio: 9,0 GB (incluye las tres cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic-GGUF (este) | 4,02 B | 262.144 | Apache 2.0 | GGUF en HF (Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3-4B-Thinking-2507 | 4,02 B | 262.144 | Apache 2.0 | HF (safetensors y GGUF oficiales) |
| heretic-org/Qwen3-4B-Thinking-2507-heretic | 4,02 B | 262.144 | Apache 2.0 | HF (safetensors) |
| Qwen3-4B-Thinking | 4,02 B | 32.768 (según versión) | Apache 2.0 | HF |

La diferencia principal frente al modelo oficial es la eliminación de negativas (5/100 frente a 99/100) con una divergencia KL de 0,0033, a costa de una posible pérdida de alineación de seguridad. Frente a la versión heretic en safetensors, este repositorio aporta pesos GGUF listos para llama.cpp/Ollama/LM Studio. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una variante abliterated, es previsible que presente sesgos y respuestas no filtradas en temas sensibles.
- Riesgo de alucinación: presente como en cualquier modelo de 4 B; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Limitaciones de contexto o idioma: la ventana de 262.144 tokens es la máxima declarada, pero el rendimiento efectivo en contextos muy largos no está verificado en la información disponible; no se declara lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante heretic elimina mecanismos de rechazo, lo que puede incumplir políticas de uso responsable en productos orientados al público.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto al modelo en safetensors; no se han publicado benchmarks de las cuantizaciones. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria. La fecha de creación (2026-12-20) y el tamaño del repo (9,0 GB) deben verificarse antes de su uso en producción.
- La variante heretic no es un modelo oficial de Qwen; su calidad y seguridad deben evaluarse de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante iMatrix iQuant: https://huggingface.co/ggufvault/Qwen3-4B-Thinking-2507-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Open WebUI: https://openwebui.com
