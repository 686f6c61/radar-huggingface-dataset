# ggufvault/AgentCPM-Explore-GGUF

## Resumen

AgentCPM-Explore-GGUF es la versión cuantizada en formato GGUF del modelo openbmb/AgentCPM-Explore, un modelo de lenguaje de 4.02B parámetros orientado a tareas de agente, razonamiento y uso de herramientas. La cuantización corre a cargo del usuario ggufvault, que ofrece los cuantizados estáticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, listos para desplegar en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base desciende de Qwen/Qwen3-4B-Thinking-2507 y emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto de 262.144 tokens. La versión GGUF resulta relevante porque acerca un modelo de 4B con capacidades de agente (BFCL-v3, TAU1 y TAU2) y un contexto de 256K a hardware de consumo, sin necesidad de GPU de centro de datos ni de infraestructura propietaria.

La licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales, y el formato GGUF facilita la integración con el ecosistema de inferencia local basado en llama.cpp. El repositorio, con cerca de 3.980 descargas, se publicó el 24 de diciembre de 2026 y se actualizó el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.02B (4.411.424.256 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con 4.02B parámetros totales y una ventana de contexto máxima de 262.144 tokens. El modelo base openbmb/AgentCPM-Explore proviene de la línea Qwen/Qwen3-4B-Thinking-2507, que incorpora un modo de razonamiento explícito con etiquetas think. La cuantización GGUF se realizó mediante conversión estática K-Quant con llama.cpp y la plantilla de chat ChatML de Qwen, incluida en el repositorio base (4.168 caracteres, compatible con `--jinja`).

El proceso de calibración de la cuantización emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Modo de razonamiento explícito con etiquetas think (heredado de Qwen3-4B-Thinking-2507).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con argumentos en JSON.
- Capacidad de agente multi-paso: la plantilla soporta respuestas de herramienta en `<tool_response>` y detección de multi-step tool use.
- Razonamiento matemático y resolución de problemas, respaldado por los datos de AIME25, HMMT25 y GSM8K en la calibración.
- Generación de código (LiveCodeBench, CFEval, OJBench en los benchmarks del modelo base).
- Instrucciones seguidas con formato (IFEval 87.4 en el modelo base).
- Capacidades de escritura creativa y redacción (WritingBench, Creative Writing v3).
- Multilingüe limitado al inglés según los metadatos del repositorio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, y su soporte de tool calling permite consultar sistemas de pedidos o bases de datos de clientes mediante function calling.
- Agente de automatización de tareas en escritorio: desplegado con Ollama o LM Studio, el modelo puede coordinar llamadas a herramientas locales (lectura de ficheros, ejecución de comandos, consultas a APIs) en ciclos multi-paso, aprovechando su entrenamiento en BFCL-v3 y TAU.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar código o invocar herramientas del repositorio mediante function calling.
- Asistente de razonamiento matemático: el modo thinking y los datos de AIME25 y HMMT25 lo hacen adecuado para resolver problemas matemáticos paso a paso, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Prototipado rápido de agentes con herramientas: la plantilla ChatML con `<tools>` y `<tool_call>` permite construir agentes en entornos de laboratorio con llama.cpp y Open WebUI sin infraestructura adicional.
- Automatización de flujos de búsqueda y comercio (TAU Retail y Airline): el modelo puede simular o ejecutar tareas de reserva, consulta de inventario o gestión de pedidos mediante llamadas a funciones, con soporte para respuestas de herramienta en `<tool_response>`.
- Generación de documentación técnica y redacción: los resultados de WritingBench y Creative Writing v3 del modelo base indican que puede producir textos estructurados y documentación con formato consistente.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo base Qwen/Qwen3-4B-Thinking-2507, copiados de su model card como referencia previa a la cuantización.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 (25.02-25.05) | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |

No se han publicado benchmarks específicos de la versión cuantizada GGUF en la información disponible; los valores de la tabla son los del modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia de un modelo de 4.02B en GGUF: Q8_0 aproximadamente 4,3-4,8 GB; Q6_K 3,4-3,8 GB; Q5_K_M 3,0-3,4 GB; Q4_K_M 2,6-3,0 GB (más margen para overhead de KV cache).
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB y tarjetas de 8 GB en cuantizaciones Q4_K_M o inferiores.
- GPUs de centro de datos: A100, H100 y L40S pueden ejecutar el modelo con amplio margen y mayor throughput.
- Opciones de despliegue: llama.cpp (binario y servidor), Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles con la API de OpenAI.
- Contexto largo: aunque la ventana máxima es de 262.144 tokens, el uso de contextos muy largos incrementa el consumo de VRAM por la KV cache; conviene evaluar cuantizaciones de KV o limitar el contexto en GPUs de 8-12 GB.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Agente (BFCL-v3) | Licencia | Formato disponible |
|---|---|---|---|---|---|
| AgentCPM-Explore-GGUF (este) | 4.02B | 262.144 | no disponible (base: 71.2) | Apache 2.0 | GGUF cuantizado |
| Qwen3-4B-Thinking-2507 (base) | 4.02B | 262.144 | 71.2 | Apache 2.0 | safetensors, GGUF |
| Qwen3-4B Thinking | 4.02B | 262.144 | 65.9 | Apache 2.0 | safetensors, GGUF |
| Qwen3-30B-A3B Thinking | 30B totales (3B activos) | 262.144 | 69.1 | Apache 2.0 | safetensors, GGUF |

La versión GGUF mantiene la misma arquitectura y licencia que el modelo base; la diferencia principal frente a Qwen3-4B Thinking es el rendimiento superior en benchmarks de razonamiento y agente (AIME25 81.3 frente a 65.6; BFCL-v3 71.2 frente a 65.9). Frente a Qwen3-30B-A3B Thinking, el modelo de 4B obtiene mejores resultados en varios benchmarks de agente y razonamiento a pesar de tener menos parámetros, con la ventaja de ejecutarse íntegramente en GPU de consumo.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La cuantización reduce la precisión numérica; los benchmarks del modelo base no son representativos del rendimiento tras cuantizar a Q4_K_M o Q5_K_M.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de conocimiento factual y razonamiento matemático complejo.
- El uso de 262.144 tokens de contexto puede degradar la calidad y aumentar la memoria; en GPUs pequeñas se recomienda limitar el contexto.
- El modo thinking con etiquetas think puede aumentar la latencia y el número de tokens generados; conviene configurar presupuestos de tokens razonables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener términos adicionales de uso aceptable que deben revisarse en el repositorio original.
- El tool calling depende de que el entorno de despliegue respete la plantilla ChatML y las etiquetas `<tool_call>` y `<tool_response>`; usos incorrectos de la plantilla degradan el comportamiento del agente.
- No se han publicado resultados de benchmarks de la versión cuantizada ni métricas de latencia o throughput.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
- Modelo base: https://huggingface.co/openbmb/AgentCPM-Explore
- Linaje Qwen: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Cuantizaciones i1-GGUF: https://huggingface.co/ggufvault/AgentCPM-Explore-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
