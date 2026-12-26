# ggufvault/VibeThinker-1.5B-i1-GGUF

## Resumen

VibeThinker-1.5B-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, publicada por el usuario ggufvault. El modelo base es un transformer de tipo causal con arquitectura Qwen2ForCausalLM, derivado a su vez de Qwen/Qwen2.5-Math-1.5B, con 1.777 millones de parámetros (1,78B) y una ventana de contexto máxima de 131.072 tokens.

Esta edición i1-GGUF emplea cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con el corpus bartowski_v6, una mezcla híbrida de chat, tool calling, código y chain-of-thought. El objetivo es permitir el despliegue local en entornos de consumo mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI, manteniendo protección Q8_0 en los tensores de salida y embeddings.

El modelo está orientado a tareas de matemáticas, código y razonamiento conversacional, con plantilla ChatML y soporte explícito de function calling. Su relevancia radica en ofrecer un modelo de razonamiento de 1,78B parámetros con licencia MIT y cuantizaciones compactas que caben en GPUs de gama media y en CPU, lo que lo hace viable para prototipado y experimentación sin infraestructura de datos centro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal denso) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo ggufvault/VibeThinker-1.5B-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con plantilla ChatML Jinja2 integrada |

## Arquitectura y entrenamiento

El modelo base emplea la clase Qwen2ForCausalLM, un transformer causal denso con atención de tipo Qwen2. Al ser un modelo denso de 1,78B parámetros, todos los parámetros permanecen activos en cada paso de inferencia, lo que simplifica el despliegue y evita la complejidad de enrutamiento de arquitecturas MoE. La ventana de contexto de 131.072 tokens es inusualmente amplia para este tamaño y permite tareas que requieren mantener documentos largos o historiales extensos.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información proporcionada. La cuantización de esta edición se realizó con llama.cpp usando un perfil de calibración "sota_protect" sobre el corpus bartowski_v6, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus híbrido cubre conversación multi-turno, tool calling, cadenas de razonamiento matemático y fragmentos de código en Python, lo que sesga la calibración hacia esos dominios. Las cuantizaciones aplican protección Q8_0 a los tensores de salida y de embedding para conservar precisión en las capas críticas.

## Capacidades

- Generación de texto en inglés con foco en razonamiento matemático y cadenas de pensamiento (chain-of-thought) con salida final en formato `\boxed{}`.
- Generación y análisis de código, especialmente Python, según la composición del corpus de calibración.
- Tool calling y function calling mediante marcado XML con etiquetas `tool_call`, con plantilla Jinja2 compatible con `--jinja`.
- Razonamiento conversacional multi-turno con formato ChatML.
- Ventana de contexto de 131.072 tokens para documentos largos, historiales extensos y contextos de razonamiento prolongados.
- Tareas de tipo GPQA (preguntas de razonamiento de nivel de posgrado), según las etiquetas del repositorio.
- Modelo denso simple de desplegar, sin enrutamiento MoE.

## Casos de uso

- Asistente matemático local: el modelo puede resolver problemas paso a paso en un entorno sin conexión usando Ollama o llama.cpp; la ventana de 131.072 tokens permite introducir enunciados extensos y contextos de problema detallados, y la cuantización IQ3_M/ IQ4_XS cabe en memoria de consumo.
- Tutor de código en Python: la combinación de entrenamiento en código y math lo hace útil para explicar fragmentos, generar soluciones y corregir errores en cuadernos de desarrollo, aunque en inglés.
- Agente de herramientas ligeras: con el soporte de tool calling documentado (etiquetas `tool_call` y `ide` JSON), puede actuar como orquestador de llamadas a funciones en prototipos de agentes, ejecutándose en LM Studio o llama.cpp con `--jinja`.
- Análisis de documentos largos: la ventana de 131.072 tokens permite resumir, extraer datos o responder preguntas sobre textos extensos en inglés cuando no es viable desplegar un modelo de mayor tamaño.
- Prototipado de pipelines CI/CD: el modelo puede integrarse como paso de revisión o generación de código en scripts locales, sin necesidad de GPU dedicada si se ejecuta en CPU con IQ3_M.
- Chatbot de soporte interno multilingüe con fallback en inglés: aunque solo está etiquetado para inglés, puede servir como base de pruebas de conversación multi-turno con ChatML antes de escalar a un modelo mayor.
- Evaluación comparativa de cuantizaciones: el repositorio es útil para comparar calidad de IQ4_NL, IQ4_XS e IQ3_M frente a los K-Quants estándar del repo alternativo, midiendo degradación en tareas de math y code.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye dos imágenes de la ficha del modelo base WeiboAI/VibeThinker-1.5B como referencia previa a la cuantización, pero no se transcriben cifras numéricas de MMLU, HumanEval, GSM8K ni GPQA en el texto proporcionado. No se debe asumir rendimiento numérico concreto sin consultar esas imágenes o la ficha del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (1,78B parámetros): aproximadamente 1,1–1,3 GB para IQ3_M, 1,2–1,5 GB para IQ4_XS, 1,3–1,6 GB para IQ4_NL, y 2–3 GB para Q8_0 en los K-Quants del repo alternativo, considerando overhead de KV cache y runtime.
- GPU recomendadas: cualquier GPU moderna con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 3060, Apple Silicon M-series) es suficiente; también cabe holgadamente en A100, H100 y RTX 4090 con uso mínimo de memoria.
- Cabe en GPUs de consumo: sí, en toda la gama actual de 4 GB o superior y en GPUs integradas con 8 GB o más de memoria compartida; en CPU puede ejecutarse vía llama.cpp con IQ3_M o IQ4_XS.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI; el repo está etiquetado como `llama.cpp`, `ollama` y `lmstudio`, y es compatible con endpoints_transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/VibeThinker-1.5B-i1-GGUF | 1,78B | 131.072 | MIT | GGUF en HF (3,5 GB repo) |
| WeiboAI/VibeThinker-1.5B | 1,78B | 131.072 | MIT (según repo derivado) | Modelo base en HF |
| ggufvault/VibeThinker-1.5B-GGUF | 1,78B | 131.072 | MIT | K-Quants estándar en HF |
| Qwen/Qwen2.5-Math-1.5B (antecesor) | ~1,5B | no disponible | no disponible en la info | Modelo origen de la cadena |

La comparativa con modelos de tamaño equivalente de otras familias (Llama-3.2-1B, Gemma-2-2B, Phi-3-mini) no está documentada en la información proporcionada, por lo que no se aportan cifras de rendimiento comparativo.

## Limitaciones y advertencias

- Idiomas: el repositorio está etiquetado exclusivamente para inglés (`en`); no hay garantía de calidad en castellano u otros idiomas.
- Riesgo de alucinación: modelos de 1,78B con foco en razonamiento matemático son propensos a inventar resultados en contextos largos; conviene validar salidas en aplicaciones críticas.
- Sesgos conocidos: no documentados en la información disponible; al provenir de Qwen2.5-Math-1.5B y estar calibrado con datasets en inglés, cabe esperar sesgo cultural y de dominio hacia textos técnicos y angloparlantes.
- Licencia: MIT, según los metadatos del repositorio; es necesario verificar la licencia del modelo base WeiboAI/VibeThinker-1.5B antes de uso comercial.
- Cuantizaciones IQ3_M/IQ4_XS introducen pérdida de precisión frente al modelo original en FP/BF16; los benchmarks publicados en las imágenes de la model card corresponden al modelo base, no a las versiones cuantizadas.
- La longitud de contexto real efectiva puede degradarse con cuantizaciones agresivas o con cadenas de razonamiento muy largas; no hay validación publicada de la ventana de 131.072 tokens en las IQ.
- La correctitud del tool calling depende del runtime (llama.cpp con `--jinja`, Ollama, LM Studio) y de que se respete la plantilla ChatML y los tokens de parada `<|im_end|>`.

## Enlaces

- Hugging Face del repositorio cuantizado: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Repositorio de K-Quants estándar alternativo: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- llama.cpp: https://github.com/ggml-org/llama.cpp
