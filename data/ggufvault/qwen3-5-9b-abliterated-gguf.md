# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen

Qwen3.5-9B-abliterated-GGUF es un repositorio de pesos cuantizados en formato GGUF generado por ggufvault a partir del modelo lukey03/Qwen3.5-9B-abliterated, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de un modelo de 8.953.803.264 parámetros (aproximadamente 8,95B) con arquitectura Qwen3_5ForCausalLM (qwen3_5_text) y una ventana de contexto máxima de 262.144 tokens. La variante "abliterated" implica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir los comportamientos de negativa del modelo base, orientándolo a un uso sin filtros de contenido.

La relevancia de este repositorio reside en que ofrece cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que permite desplegar un modelo de casi 9B con contexto de 256K en hardware de consumo. El modelo está etiquetado únicamente para inglés y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer decoder-only |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo causal LM, identificada en los metadatos como Qwen3_5ForCausalLM con el subtipo qwen3_5_text. Con 8,95B de parámetros y una ventana de 262.144 tokens, se posiciona como un modelo denso de tamaño medio con contexto muy largo, adecuado para tareas conversacionales y de razonamiento multi-turno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La información disponible se limita al proceso de cuantización: las K-Quant estáticas se generaron con llama.cpp usando un corpus de calibración denominado "bartowski_v6" (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibración). La variante "abliterated" indica que se aplicó ablación de direcciones de rechazo sobre el modelo base, aunque no se documentan los detalles técnicos del procedimiento.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento y cadena de pensamiento (el template está marcado como "Thinking-Ready" y el corpus de calibración incluye datos de CoT).
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y bloque `<tools>` en el prompt.
- Capacidad de agentes y razonamiento multi-paso gracias a la ventana de 262.144 tokens.
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Matemáticas (el corpus de calibración incluye gsm8k).
- Comportamiento "uncensored": la ablación reduce las negativas del modelo base.
- El template Jinja2 embebido incluye lógica para contenido multimodal (imagen y vídeo con etiquetas `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el modelo está etiquetado como text-generation y solo inglés; no se confirma soporte de visión efectivo en esta variante.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, útil para usuarios que necesitan respuestas sin negativas en entornos privados.
- Generación de código en local: con soporte de tool calling y datos de calibración de código Python, puede integrarse en flujos de autocompletado o generación de scripts ejecutados en llama.cpp u Ollama.
- Razonamiento matemático asistido: la inclusión de gsm8k en la calibración y el modo thinking permiten resolver problemas paso a paso en aplicaciones educativas o de análisis.
- Agentes autónomos con herramientas: el formato `<tool_call>` permite conectar el modelo a APIs externas en pipelines de automatización, aprovechando el contexto largo para mantener el estado de la tarea.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, puede resumir o analizar contratos, informes o codebases completos en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp o en GPU de consumo con LM Studio.
- Investigación sobre alineación y seguridad: la variante abliterated sirve como objeto de estudio para comparar comportamientos de rechazo frente al modelo base Qwen3.5-9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,95B parámetros): Q8_0 ~9,5-10 GB; Q6_K ~7,5-8 GB; Q5_K_M ~6,5-7 GB; Q4_K_M ~5,5-6 GB (más overhead de contexto KV, que crece con los 262.144 tokens).
- GPU recomendadas: A100 40GB, H100, RTX 4090 24GB para Q8_0 con contexto largo; RTX 3090/4080 16GB para Q6_K/Q5_K_M; RTX 4070/3060 12GB para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB o superior con Q4_K_M; en GPUs de 8GB solo con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-abliterated-GGUF (este) | 8,95B | 262.144 | apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B | ~9B | 262.144 | no disponible | HF |
| lukey03/Qwen3.5-9B-abliterated | ~9B | 262.144 | apache-2.0 | HF (pesos completos) |
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | ~9B | 262.144 | apache-2.0 | GGUF iMatrix en HF |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de rendimiento para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una variante abliterated, es previsible que reduzca los rechazos ante contenido sensible, lo que puede aumentar la probabilidad de generar respuestas inapropiadas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM de 9B, puede inventar datos.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés; el rendimiento en castellano no está garantizado. El contexto de 262.144 tokens requiere memoria KV considerable y puede degradar la calidad en ventanas extremas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" traslada al usuario la responsabilidad sobre el contenido generado.
- Caveats para producción: la cuantización K-Quant introduce pérdida de precisión frente a los pesos originales; el repositorio no incluye benchmarks que validen la calidad tras cuantizar. La variante abliterated no está respaldada por evaluación de seguridad publicada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iMatrix: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
