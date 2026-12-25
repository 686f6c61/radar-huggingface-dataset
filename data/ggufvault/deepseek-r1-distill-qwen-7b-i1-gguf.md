# ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-7B-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicada por el usuario ggufvault. No es un modelo entrenado desde cero, sino una destilación de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2, de 7,62 mil millones de parámetros, empaquetada para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta versión concreta reside en la cuantización: emplea cuantizaciones no lineales compactas (IQ4_NL e IQ4_XS) generadas con iMatrix y protección de tensores de salida y embeddings en Q8_0, calibradas sobre un corpus híbrido de conversación, tool calling, código y cadena de pensamiento (bartowski_v6). Esto permite desplegar un modelo con capacidad de razonamiento explícito en hardware de consumo, manteniendo una ventana de contexto declarada de 131.072 tokens.

El repositorio ocupa 9,6 GB, se distribuye bajo licencia MIT y está etiquetado para text-generation con plantilla ChatML de Qwen, lista para el modo de pensamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, protección Q8_0 en salida y embeddings); la variante estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M se publica en otro repositorio |
| Idiomas soportados | no disponible en los metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp); librería declarada: transformers |

## Arquitectura y entrenamiento

El modelo base es una destilación de DeepSeek-R1 sobre Qwen2-7B: un transformer decoder-only denso de 7,62B parámetros con plantilla de chat ChatML y soporte de razonamiento mediante etiquetas think. El proceso de destilación transfiere patrones de cadena de pensamiento del modelo R1 original (MoE de 671B parámetros totales y 37B activos) a una arquitectura densa mucho más pequeña, de modo que el modelo genera trazas de razonamiento antes de la respuesta final.

Esta versión i1-GGUF no añade entrenamiento: aplica cuantización post-entrenamiento con llama.cpp usando calibración iMatrix sobre el corpus bartowski_v6, una mezcla estratificada de chat multi-turno, llamadas a funciones, matemáticas de cadena de pensamiento (openai/gsm8k), código Python (iamtarun/python_code_instructions_18k_alpaca) y datos de conversación (teknium/OpenHermes-2.5). Los parámetros de muestreo por defecto del modelo base son temperature=0.6 y top_p=0.95.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo de razonamiento explícito mediante etiquetas think.
- Razonamiento matemático paso a paso, con trazas de cadena de pensamiento antes de la respuesta.
- Generación y explicación de código, incluyendo problemas algorítmicos y competiciones de programación.
- Soporte de tool calling y function calling, reforzado por la presencia de datos de herramientas en el corpus de calibración.
- Razonamiento multi-paso orientado a agentes, gracias a la destilación de R1.
- Capacidad multilingüe: no confirmada en los metadatos del repositorio; el modelo base se asocia a inglés y chino, pero el repositorio cuantizado no declara lista de idiomas.
- Ejecución local en CPU y GPU mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Ventana de contexto de 131.072 tokens declarada por el autor de la cuantización.

## Casos de uso

- Asistencia matemática educativa: generar soluciones paso a paso con traza de razonamiento visible, útil para explicar ejercicios de álgebra, cálculo o estadística en una aplicación de tutoría.
- Generación de código en pipelines locales: el modelo puede resolver problemas de programación y producir explicaciones intermedias, integrándose en flujos de revisión de código o generación de pruebas unitarias en equipos sin acceso a APIs externas.
- Agente de automatización con tool calling: usar la plantilla ChatML y las capacidades de llamada a funciones para orquestar herramientas locales (consultas a bases de datos, APIs internas) en flujos multi-paso.
- Análisis de documentos largos: con 131.072 tokens de contexto, resumir o extraer información de manuales, contratos o repositorios extensos sin troceado agresivo.
- Prototipado en portátiles y estaciones de trabajo con GPU de consumo: la cuantización IQ4 permite ejecutar inferencia local con 4-6 GB de VRAM, adecuada para demos, pruebas internas o entornos de desarrollo sin conexión.
- Servicio de chat privado en Ollama o LM Studio: despliegue de un asistente conversacional con razonamiento sobre datos que no deben salir del entorno local.
- Evaluación comparativa de cuantizaciones: como referencia IQ4 frente a las variantes K-quant del mismo modelo base para medir degradación de calidad en tareas de razonamiento.

## Benchmarks y rendimiento

El repositorio reproduce las figuras del modelo base pre-cuantización, no resultados medidos sobre los pesos GGUF. Para el modelo destilado DeepSeek-R1-Distill-Qwen-7B, la model card incrustada incluye la tabla global de DeepSeek-R1 y comparativas, pero no una tabla completa con las cifras del checkpoint de 7B. La única fila parcialmente visible en el material disponible está cortada:

| Modelo | AIME 2024 pass@1 | AIME 2024 cons@64 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | CodeForces rating |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Como referencia del modelo principal DeepSeek-R1 (671B, MoE) incluido en la model card, se listan MMLU 90,8, MATH-500 97,3, AIME 2024 79,8 y LiveCodeBench 65,9, entre otros. Esos valores no son extrapolables al checkpoint de 7B.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB con IQ4_NL o IQ4_XS para el archivo cuantizado (7,62B parámetros a ~4 bits más overhead de contexto y KV cache).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100. Cualquier GPU con 8 GB o más ejecuta el modelo con comodidad; con 6 GB puede funcionar con contextos reducidos.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante y en Apple Silicon con 16 GB unificados o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repositorio no declara compatibilidad con vLLM ni TGI para esta variante GGUF concreta (no disponible).
- Latencia y throughput estimados: no disponibles. Dependen del hardware y de la longitud de la cadena de pensamiento generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-7B (original) | 7,62B | 131.072 | MIT | safetensors | Pesos sin cuantizar; requiere más VRAM (~15 GB en fp16) |
| DeepSeek-R1-Distill-Qwen-7B-GGUF (ggufvault, K-quants) | 7,62B | 131.072 | MIT | GGUF | Variante con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Esta versión i1-GGUF (IQ4_NL, IQ4_XS) | 7,62B | 131.072 | MIT | GGUF | Cuantización iMatrix con protección de tensores |
| DeepSeek-R1-Distill-Llama-8B | ~8B | no disponible | MIT | safetensors/GGUF | Destilación sobre Llama; cifras comparativas no disponibles en el material |

No se dispone de datos de rendimiento específicos para esta cuantización ni para los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones: los modelos de razonamiento destilados pueden generar cadenas de pensamiento plausibles pero incorrectas; validar salidas en contextos matemáticos y de código crítico.
- Sesgos conocidos: no documentados explícitamente en el repositorio; el modelo base hereda los sesgos de su corpus de entrenamiento.
- Idiomas: la lista de idiomas del repositorio cuantizado es no disponible; el modelo base se centra en inglés y chino, con menor calidad esperada en castellano.
- Degradación por cuantización: IQ4_NL e IQ4_XS introducen pérdida de precisión frente a fp16, especialmente perceptible en tareas de razonamiento largo o matemáticas de varios pasos.
- Licencia MIT: permite uso comercial, redistribución y modificación, pero conviene revisar la licencia del modelo base (MIT) y la atribución requerida.
- Contexto declarado de 131.072 tokens: la calidad efectiva con contextos muy largos en un modelo destilado de 7B no está verificada en esta cuantización; las ventanas extensas requieren más VRAM de KV cache.
- Etiquetas think: el modelo base requiere el formato ChatML con etiquetas think en el prompt; usar mal la plantilla degrada la calidad de las respuestas.
- No apto como sustituto de un modelo grande en tareas de conocimiento especializado o razonamiento de largo alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Variante K-quants de ggufvault: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio DeepSeek (figuras y documentación): https://github.com/deepseek-ai/DeepSeek-V2
- Logo assets: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
