# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF es una cuantización GGUF en formato i1 (iMatrix) del modelo DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, publicada por el usuario ggufvault. Se trata de un fine-tune de una base Qwen3.5 de 9B orientado a escritura creativa, generación de tramas y continuidad de escenas, con un proceso de "abliteración" que elimina los mecanismos de rechazo del modelo original. La cuantización está pensada para despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 8.953.803.264 parámetros según los metadatos del Hub (9.41B según la model card) y se distribuye en cuantizaciones no lineales IQ4_NL e IQ4_XS con protección Q8_0 en tensores de salida y embeddings. La calibración se realizó con el corpus bartowski_v6 (mezcla de chat, tool calling, código y cadena de pensamiento) usando 40 chunks de 512 tokens, aproximadamente 20.480 tokens de calibración.

Es relevante ahora porque ofrece una alternativa de 9B ejecutable en GPU de consumo con cuantizaciones agresivas de 4 bits, orientada a casos de uso creativos sin las restricciones de contenido del modelo base, y con soporte de plantilla ChatML compatible con modo thinking y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 8.953.803.264 (metadatos Hub) / 9.41B (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con protección Q8_0 en output/embeddings) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, un transformer decoder-only de la familia Qwen3.5 con aproximadamente 9B parámetros. El modelo base es DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, cuyo linaje upstream es trohrbaugh/Qwen3.5-9B-heretic-v2. Este repositorio es únicamente una cuantización GGUF del modelo base, no un entrenamiento nuevo.

La cuantización se realizó con llama.cpp mediante el método i1 (iMatrix), que aplica cuantizaciones no lineales IQ4_NL e IQ4_XS con protección de tensores críticos en Q8_0 (output y embeddings). El corpus de calibración es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens). La plantilla de chat es ChatML (Qwen / Thinking-Ready), de 7.756 caracteres, compatible con `--jinja`, y los tokens de parada son `<|im_end|>` y `<|im_start|>`. La plantilla incluye soporte para imágenes y vídeos a nivel de Jinja, aunque no se confirma que el modelo procese visión.

## Capacidades

- Generación de texto en inglés y chino.
- Escritura creativa y de ficción: generación de tramas, subtramas, escenas y continuidad de historias.
- Modo thinking (cadena de pensamiento) mediante etiquetas think en la plantilla ChatML.
- Tool calling / function calling con formato `<tool_call>` con argumentos JSON.
- Conversación multi-turno con plantilla ChatML.
- Razonamiento matemático y generación de código, apoyados por el corpus de calibración (GSM8K y Python code instructions).
- Comportamiento sin rechazo ("uncensored") gracias al proceso de abliteración del modelo base.

## Casos de uso

- Escritura de ficción asistida: el modelo está afinado específicamente para generación de tramas, subtramas y continuación de escenas, lo que permite integrarlo en herramientas de escritura donde el usuario necesita sugerencias narrativas sin bloqueos de contenido.
- Generación de guiones y narrativa interactiva: con la plantilla ChatML y modo thinking, puede mantener conversaciones multi-turno construyendo una historia coherente a lo largo de varias interacciones.
- Asistente creativo local sin conexión: al estar en GGUF con cuantización IQ4, se puede ejecutar en un portátil con GPU de consumo mediante Ollama o LM Studio, sin enviar prompts a servicios externos.
- Automatización de pipelines de contenido editorial: con tool calling puede invocar funciones para guardar borradores, consultar bases de datos de personajes o generar variantes de una escena.
- Prototipado de agentes conversacionales: la combinación de modo thinking y tool calling permite construir agentes de múltiples pasos en entornos de desarrollo local con llama.cpp.
- Investigación sobre alineación y seguridad: al ser un modelo "uncensored", sirve como caso de estudio para evaluar comportamientos sin filtros de rechazo en entornos controlados.
- Generación de código y resolución de problemas matemáticos básicos: el corpus de calibración incluye GSM8K y código Python, por lo que puede emplearse como asistente de programación en tareas sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con IQ4_NL o IQ4_XS, el modelo ocupa aproximadamente 5-6 GB en disco y en VRAM (el repo completo pesa 12,8 GB, que incluye varias cuantizaciones).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 8 GB o más de VRAM puede ejecutar las cuantizaciones IQ4.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. En GPUs de 8 GB puede ejecutarse con contexto reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card indica compatibilidad con `--jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF | 8.95B / 9.41B | no disponible | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización iMatrix de un fine-tune creativo sin censura |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9.41B | no disponible | apache-2.0 | safetensors (modelo base) | Modelo original sin cuantizar |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF | 9.41B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones estáticas K-quants del mismo modelo base |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | no disponible | no disponible | no disponible | no disponible | Linaje upstream del fine-tune |

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterado): no aplica filtros de rechazo, lo que implica riesgo de generar contenido sensible, ofensivo o inapropiado sin advertencia. No es adecuado para aplicaciones orientadas al público general sin capas de moderación adicionales.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas factuales y de razonamiento complejo.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto no está especificada en la información disponible; debe verificarse antes de usarlo en tareas que requieran ventanas largas.
- Aunque la plantilla Jinja incluye manejo de imágenes y vídeos, no se confirma que el modelo tenga capacidades de visión reales; el pipeline declarado es text-generation.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el proceso de abliteración pueden introducir obligaciones o riesgos no documentados en esta ficha.
- Es una cuantización de 4 bits: puede haber pérdida de calidad frente al modelo en safetensors, especialmente en tareas de razonamiento matemático y código.
- El repositorio tiene 0 likes y 847 descargas en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
