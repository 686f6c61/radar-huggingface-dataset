# ggufvault/UI-Venus-1.5-2B-i1-GGUF

## Resumen

UI-Venus-1.5-2B-i1-GGUF es una cuantización en formato GGUF del modelo multimodal inclusionAI/UI-Venus-1.5-2B, publicada por el usuario ggufvault. El modelo base está orientado a tareas de interfaz gráfica de usuario (GUI): comprensión de capturas de pantalla, agentes que operan interfaces y razonamiento visual en inglés y otros idiomas. La arquitectura es Qwen3VLForConditionalGeneration (qwen3_vl), un transformer multimodal de visión-lenguaje con aproximadamente 2.031.739.904 parámetros según los metadatos del Hub (la model card indica 2,44B).

Esta variante "i1-GGUF" emplea cuantizaciones no lineales compactas (IQ4_NL, IQ4_XS e IQ3_M) generadas con llama.cpp e imatrix sobre un corpus de calibración híbrido (bartowski_v6), con protección de tensores de salida y embeddings en Q8_0. Su relevancia radica en que permite ejecutar un modelo visión-lenguaje de 2B parámetros en hardware de consumo mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo un formato de chat ChatML con soporte de tool calling.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 4,3 GB. No se dispone de información detallada sobre idiomas soportados ni sobre resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal visión-lenguaje |
| Parametros totales | 2.031.739.904 (metadatos Hub); 2,44B según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), plantilla ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3-VL, un transformer multimodal que procesa texto e imágenes (y vídeo, según la plantilla de chat con tokens `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`). La cuantización i1-GGUF se ha generado con llama.cpp mediante cuantización con imatrix, usando un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este perfil busca preservar calidad en conversación multi-turno, tool calling, razonamiento matemático y código.

La técnica de cuantización aplica cuantizaciones no lineales IQ* con protección de tensores de salida y embeddings en Q8_0 (perfil sota_protect). La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` e `<|im_start|>`, y soporta llamadas a herramientas mediante etiquetas `<tool_call>`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Comprensión de imágenes (image-text-to-text) y, según la plantilla, entrada de vídeo.
- Razonamiento visual orientado a interfaces gráficas (GUI): interpretación de capturas de pantalla y elementos de UI.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` con argumentos en JSON.
- Uso como agente para tareas multi-paso sobre interfaces (tags "agent" y "gui").
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Automatización de agentes GUI: el modelo puede interpretar capturas de pantalla y decidir acciones sobre elementos de interfaz, integrándose en pipelines de automatización de escritorio o navegador.
- Asistentes de soporte técnico visual: un usuario envía una captura de pantalla de un error y el modelo describe el problema y sugiere pasos, aprovechando su capacidad image-text-to-text.
- Testing de interfaces: generación de descripciones y verificación de estados de UI en pipelines de QA visual, ejecutando el modelo localmente con llama.cpp u Ollama.
- Automatización de flujos RPA con tool calling: el modelo emite llamadas a funciones estructuradas en JSON para invocar acciones (clicks, escritura, navegación) en un entorno controlado.
- Prototipado de asistentes multimodales en local: despliegue en LM Studio, Jan u Open WebUI para experimentar con un VLM de 2B parámetros sin depender de APIs externas.
- Extracción de información de capturas: transcripción y estructuración de datos visibles en imágenes (formularios, tablas, diálogos) para alimentar bases de datos o informes.
- Educación y demos: ejecución en portátiles con GPU de consumo para demostrar conceptos de agentes visuales y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~2B parámetros en IQ4_NL/IQ4_XS, aproximadamente 1,5-2,5 GB de VRAM o RAM; en IQ3_M, en torno a 1,2-2 GB. Los valores exactos dependen del archivo GGUF concreto y del contexto configurado.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650 4GB, RTX 3050, RTX 4060) y también en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UI-Venus-1.5-2B-i1-GGUF | ~2,03B | no disponible | Sí (imagen/vídeo) | Apache 2.0 | GGUF en HF |
| inclusionAI/UI-Venus-1.5-2B | ~2,03B | no disponible | Sí | Apache 2.0 | Pesos originales en HF |
| ggufvault/UI-Venus-1.5-2B-GGUF | ~2,03B | no disponible | Sí | Apache 2.0 | GGUF K-quants en HF |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo orientado a GUI, puede presentar sesgos hacia interfaces y flujos de trabajo comunes en sus datos de entrenamiento.
- Riesgo de alucinación: como todo VLM de 2B parámetros, puede describir elementos de interfaz inexistentes o interpretar incorrectamente capturas de baja resolución; conviene validar las acciones en entornos de producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Caveats para producción: las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de calidad frente a los pesos originales; para tareas críticas se recomienda IQ4_NL o los K-quants del repositorio separado. La cuantización no altera la arquitectura multimodal, pero el soporte de visión en llama.cpp depende de la versión y del runtime utilizado (Ollama, LM Studio, etc.).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/UI-Venus-1.5-2B
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/UI-Venus-1.5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
