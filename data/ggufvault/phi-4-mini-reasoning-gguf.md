# ggufvault/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es una colección de pesos cuantizados en formato GGUF del modelo Phi-4-mini-reasoning de Microsoft, publicada por el usuario ggufvault. El modelo base es un transformer de 3.836.021.856 parámetros (3,84B) orientado a razonamiento matemático, generación de código y conversación, con una ventana de contexto máxima de 131.072 tokens. La versión aquí descrita ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para facilitar el despliegue local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI. La relevancia de esta ficha radica en que traduce el modelo de Microsoft a un formato ejecutable en hardware de consumo, algo necesario para investigadores y desarrolladores que quieren evaluar un modelo de razonamiento de 3,8B sin depender de infraestructura en la nube ni de pesos en precisión completa. El repo ocupa 13,0 GB en total, aunque cada cuantización individual va de 2,64 GB (Q4_K_M) a 4,08 GB (Q8_0). Licencia MIT y soporte únicamente en inglés según los metadatos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Phi3ForCausalLM (transformer decoder-only) |
| Parámetros totales | 3.836.021.856 (3,84B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | GGUF static K-Quant: Q8_0 (4,08 GB), Q6_K (3,30 GB), Q5_K_M (2,96 GB), Q4_K_M (2,64 GB) |
| Idiomas soportados | inglés (según metadatos; no disponible información de otros idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base microsoft/Phi-4-mini-reasoning) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Phi-4 de Microsoft y utiliza la arquitectura Phi3ForCausalLM, es decir, un transformer causal de tipo decoder-only con 3.836.021.856 parámetros. La ficha del repositorio no aporta detalles sobre la composición del dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO; esta información no está disponible en la información proporcionada. Sí se documenta, en cambio, el procedimiento de cuantización: la conversión se realizó con llama.cpp mediante cuantizaciones estáticas K-Quant, usando como corpus de calibración un conjunto denominado "bartowski_v6 — GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)". Ese corpus combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada diseñada para conservar calidad en conversación multi-turno, llamada a funciones y herramientas, razonamiento matemático de cadena de pensamiento y fragmentos de código. El repositorio embebe la plantilla de chat de Phi (568 caracteres, compatible con `--jinja`) y marca los tokens de parada `<|end|>` y `<|endoftext|>`. Se menciona además que ggufvault publica por separado cuantizaciones ponderadas iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en el repositorio ggufvault/Phi-4-mini-reasoning-i1-GGUF.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de tipo system/user/assistant.
- Razonamiento matemático y de cadena de pensamiento, con corpus de calibración específicamente orientado a este tipo de evaluación (GSM8K incluido en la calibración).
- Generación y análisis de código (Python incluido en el corpus de calibración).
- Soporte de tool/function calling mediante los tokens especiales `<|tool|>` y `<|/tool|>` presentes en la plantilla de chat.
- Ventana de contexto de 128K tokens para conversaciones largas y documentos extensos.
- Etiquetas think mencionadas en la taxonomía del modelo (razonamiento de tipo "0.5B/3.8B" de la familia Phi-4-mini-reasoning); no se detallan más mecanismos en la información disponible.
- Compatible con runtimes GGUF: llama.cpp (`llama serve`), Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Despliegue local de un asistente de razonamiento en portátil o estación de trabajo: con Q4_K_M (2,64 GB) el modelo cabe en cualquier GPU con 4-6 GB de VRAM o incluso ejecutarse en CPU con llama.cpp, algo que permite a un investigador evaluar un modelo de 3,8B de la familia Phi-4 sin conexión a la nube.
- Tutor de matemáticas y resolución de problemas paso a paso: al estar calibrado con GSM8K y diseñado para razonamiento de cadena de pensamiento, se puede usar como motor de un chatbot educativo que muestra el razonamiento intermedio.
- Copiloto de código en un IDE local (por ejemplo, integrado en LSP o extendiendo LM Studio): el modelo puede autocompletar y explicar fragmentos de Python y otros lenguajes, y aprovechar la ventana de 128K para analizar repositorios pequeños.
- Atención al cliente o asistente de soporte multi-turno: la plantilla de chat permite conversaciones con system prompt, y la ventana de 128K soporta hilos largos de conversación o documentos de referencia.
- Agente con llamada a herramientas: para prototipos de agentes que consultan APIs o ejecutan comandos en un bucle de varios pasos, gracias al soporte de token de herramienta en la plantilla y la etiqueta `endpoints_compatible`.
- Generación de documentación técnica a partir de código: dado el contexto largo y la calibración con instrucciones de Python, puede resumir archivos o explicar funciones dentro de pipelines de documentación.
- Fine-tuning ligero o evaluación comparativa de cuantizaciones: como repositorio de referencia para medir el impacto de Q4_K_M frente a Q8_0 en la misma tarea, útil para ingenieros que eligen el peso a desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el propósito del corpus de calibración y las recomendaciones de cuantización, sin cifras numéricas (MMLU, HumanEval, GSM8K u otras) ni comparativas de precisión entre cuantizaciones.

## Requisitos de hardware

- VRAM/RAM mínima por cuantización (según la tabla de la model card): Q8_0 ~5,0 GB, Q6_K ~4,0 GB, Q5_K_M ~3,7 GB, Q4_K_M ~3,2 GB. El recomendado rápido es Q4_K_M (2,64 GB de archivo), seguido de Q5_K_M y Q6_K como opciones de más calidad.
- Cabe en GPU de consumo: cualquier RTX 3060 8 GB o superior, RTX 4060, y también en GPUs integradas o Apple Silicon con memoria unificada de 8 GB o más usando Q4_K_M con offload parcial a CPU.
- GPU recomendadas para servicio: RTX 4090, RTX 3090, A10 o A100/H100 para lotes concurrentes; el modelo no necesita GPUs de centro de datos para una sola instancia.
- Opciones de despliegue: llama.cpp (`llama serve -hf ggufvault/Phi-4-mini-reasoning-GGUF:Q4_K_M -ngl 99 -fa auto --jinja`), Ollama, LM Studio, Jan, Open WebUI; los modelos están marcados como `endpoints_compatible` en el Hub.
- Latencia y throughput: no disponible (no se publican mediciones). Como referencia estructural, un modelo de 3,8B en Q4_K_M ocupa ~2,6 GB y normalmente satura la memoria de vídeo de una GPU de 8 GB con holgura, pero estos datos no están en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de comparabilidad directa. La siguiente tabla resume las alternativas evidentes dentro de la familia Phi-4-mini y los modelos de 3-4B de razonamiento, con los datos disponibles en la información:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-4-mini-reasoning-GGUF (esta ficha) | 3,84B | 128K | MIT | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| microsoft/Phi-4-mini-reasoning (base) | 3,84B | 128K | MIT | Peso completo en HF (no disponible tamaño exacto aquí) |
| ggufvault/Phi-4-mini-reasoning-i1-GGUF | 3,84B | 128K | MIT | GGUF iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Otras cuantizaciones GGUF de Phi-4-mini-reasoning | 3,84B | 128K | MIT | no disponible en la información proporcionada |

Comparativa de rendimiento (MMLU, GSM8K, HumanEval): no disponible.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés; el uso en castellano no está respaldado por los metadatos y puede degradar la calidad.
- Riesgo de alucinación: inherente a los modelos generativos de 3,84B; no se documentan tasas de error ni evaluaciones de seguridad o sesgo en la model card.
- Sesgos: no se proporciona información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- La cuantización introduce pérdida de precisión: Q4_K_M es el mínimo recomendado por el autor, pero por debajo de Q6_K la degradación en razonamiento y código no está cuantificada en esta ficha.
- Los archivos son estáticos K-Quant; el autor advierte de que las variantes ponderadas iMatrix están en un repositorio separado (`-i1-GGUF`), por lo que los usuarios deben elegir con cuidado.
- Licencia MIT: permite uso comercial, pero el modelo base y la cuantización deben atribuirse correctamente y cumplir la licencia MIT.
- Riesgo de confusión con la versión i1-GGUF: la plantilla de chat y los tokens de parada deben respetarse exactamente (`<|end|>`, `<|endoftext|>`), y `--jinja` es necesario para la plantilla embebida.
- No se han publicado curvas de calidad o evaluaciones de seguridad para el modelo base en la información disponible; cualquier uso en producción requiere validación propia.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/ggufvault/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Phi-4-mini-reasoning-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (proyecto): https://github.com/ggml-org/llama.cpp
