# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen
DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es un repositorio de pesos cuantizados en formato GGUF derivado de `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, un modelo de generación de texto de aproximadamente 9,4 mil millones de parámetros afinado a partir de `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`. La cuantización la ha realizado el usuario `ggufvault` con llama.cpp, generando ficheros estáticos K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un ajuste de una arquitectura tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con plantilla de chat ChatML preparada para modo razonamiento y tool calling, y la variante de `xtools-at` se autodenomina "uncensored" y "heretic", lo que implica un entrenamiento orientado a reducir las restricciones de contenido del modelo original. Las etiquetas indican un pipeline de destilación, SFT, RL y GSPO sobre un modelo Qwen3.5 de 9B, con soporte declarado para inglés, chino, coreano, japonés, español y ruso.

Su relevancia práctica es que permite ejecutar en hardware de consumo un modelo de 9B con modo razonamiento y llamadas a herramientas sin depender de API externas, con licencia apache-2.0 y pesos ya empaquetados en cuatro niveles de cuantización que cubren desde GPUs de 8-12 GB hasta entornos de inferencia en CPU con memoria abundante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso con modo razonamiento; se desconocen detalles internos) |
| Parametros totales | 9.197.093.888 segun metadatos del Hub; la model card indica 9,41B |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF estaticos: Q8_0, Q6_K, Q5_K_M, Q4_K_M (y variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo -i1-GGUF) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); los pesos originales del modelo base estan en safetensors segun library_name transformers |

## Arquitectura y entrenamiento
La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, una variante de la familia Qwen3.5 para modelos de 9 mil millones de parámetros. La model card no detalla capas, dimensiones de atención, tipo de atención (full, sliding window o híbrida) ni longitud de contexto nativa, por lo que esos extremos quedan como no disponibles. El modelo hereda la misma plantilla de chat ChatML que el base de `xtools-at`, con soporte de mensajes de sistema, tool calling mediante bloques `<tools>` y `<tool_call>`, y tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla Jinja2 embebida incluye también gestión de marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque no se confirma que el modelo tenga torre de visión operativa en esta variante cuantizada.

En cuanto al entrenamiento, las etiquetas del repositorio señalan un linaje de destilación (`distillation`) sobre DeepSeek, seguido de `sft`, `rl` y `gspo` (probablemente Group Sequence Policy Optimization). No se han publicado cifras de tokens de entrenamiento, composición del dataset ni hiperparámetros. La cuantización GGUF se generó con llama.cpp usando un corpus de calibración llamado `bartowski_v6`, una mezcla estratificada de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unas 20.480 tokens de calibración).

## Capacidades
- Generación de texto multi-turno con plantilla ChatML y soporte de mensaje de sistema.
- Modo razonamiento ("thinking mode"), indicado en la etiqueta `reasoning` y en la calificación "Thinking-Ready" de la plantilla.
- Tool calling y function calling mediante bloques `<tools>` y `<tool_call>`, con salida JSON.
- Capacidad de seguir cadenas de razonamiento multi-paso, compatible con agentes que iteren llamadas a herramientas.
- Soporte multilingüe declarado para inglés, chino, coreano, japonés, español y ruso.
- Capacidades de código y matemáticas inferidas por el corpus de calibración (GSM8K y Python Code Instructions), aunque no hay evaluación publicada.
- Plantilla Jinja2 con soporte de imagen y vídeo a nivel de formato, sin confirmación de torre de visión funcional en esta variante.
- Compatible con endpoints y runtimes estándar de llama.cpp/Ollama/LM Studio.

## Casos de uso
- Inferencia local en portátiles con GPU de 8-12 GB: con Q4_K_M (unos 5,5-6 GB de memoria de pesos) el modelo se ejecuta cómodamente con llama.cpp o LM Studio, permitiendo un asistente de chat privado sin conexión a la nube.
- Servidor de asistente en Ollama dentro de una red interna: al estar empaquetado en GGUF y con plantilla ChatML embebida, puede desplegarse con `ollama pull` desde el fichero local para dar servicio a equipos internos de desarrollo.
- Generación de código asistida con tool calling: los bloques `<tool_call>` permiten integrar el modelo en un bucle de agente que invoque herramientas (lectura de ficheros, ejecución de tests) en pipelines de CI/CD como paso de revisión o generación de parches.
- Atención al cliente multilingüe: el soporte declarado de seis idiomas, incluido español, permite operar conversaciones de soporte en una única instancia cuantizada sin API externa, aunque la longitud de contexto queda como no disponible y debe verificarse antes de producción.
- Razonamiento matemático con modo thinking: la presencia de GSM8K en el corpus de calibración sugiere aplicaciones de resolución paso a paso, útil en tutores automáticos o asistencia técnica con explicaciones razonadas.
- Experimentación en investigación sobre alineación y refusals: al estar etiquetado como "uncensored" y "heretic", el modelo es interesante como objeto de estudio para medir cómo cambian las tasas de rechazo antes y después de un ajuste de seguridad, o para comparar comportamiento entre cuantizaciones Q8_0 y Q4_K_M.
- Despliegue en entornos sin GPU (CPU): los ficheros GGUF de Q5_K_M y Q4_K_M pueden correr en CPU con llama.cpp con memoria RAM suficiente (8-16 GB), útil para prototipos y demos en entornos aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para pesos (sin contar KV cache): Q8_0 ≈ 9,8-10,5 GB, Q6_K ≈ 7,5-8,5 GB, Q5_K_M ≈ 6,5-7,5 GB, Q4_K_M ≈ 5,5-6,5 GB. La KV cache añade memoria proporcional al contexto, que no se especifica.
- GPUs recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo, RTX 3090 (24 GB) o RTX 4080 (16 GB) para Q6_K y Q5_K_M, RTX 4070/4060 Ti 16 GB o similares para Q4_K_M con contextos moderados.
- Cabe en GPU de consumo: sí, desde GPUs de 8-12 GB con Q4_K_M en contextos cortos; con 16 GB caben Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints (la etiqueta `endpoints_compatible` lo indica).
- Latencia y throughput: no disponibles. La variante -i1-GGUF ofrece iQuants (IQ4_NL, IQ4_XS, IQ3_M) con calibración iMatrix para reducir tamaño con menor degradación, útil en GPUs de 8-12 GB.
- El repositorio tiene 31,7 GB, por lo que descargar solo el fichero de la cuantización deseada es la opción práctica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF (este) | 9,2-9,41B | no disponible | apache-2.0 | GGUF | Hugging Face (3.092 descargas) |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (modelo base) | 9,2-9,41B | no disponible | apache-2.0 | safetensors (transformers) | Hugging Face |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9B (aprox.) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-8B (referencia de familia) | 8B | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face |

Los datos de rendimiento comparativo de todos ellos no están disponibles en la información proporcionada; la diferencia clave de este repositorio respecto al modelo base es la disponibilidad en GGUF para inferencia local sin GPU de datacenter.

## Limitaciones y advertencias
- Al estar etiquetado como "uncensored" y "heretic", el ajuste elimina o debilita mecanismos de rechazo; no es adecuado para aplicaciones expuestas al público sin filtros y auditoría propia.
- Riesgo elevado de alucinación: es un modelo de 9B sin benchmarks publicados, por lo que la fiabilidad en tareas de razonamiento o factuales no está cuantificada.
- La longitud de contexto no se declara; no debe asumirse un máximo de 32K o 128K sin verificar la configuración real del GGUF (`tokenizer.chat_template` y metadatos de `max_position_embeddings`).
- El nombre comercial "DeepSeek-V4-Pro" no está respaldado por especificaciones técnicas publicadas en la model card; el modelo base real es una Qwen3.5 de 9B afinada, y el nombre puede inducir a error sobre su capacidad.
- Solo se declara soporte para en, zh, ko, ja, es y ru; otros idiomas no están garantizados.
- Aunque la licencia es apache-2.0, la procedencia exacta del modelo base y sus datos de entrenamiento no se detallan, lo que introduce incertidumbre sobre las obligaciones de atribución.
- La model card está truncada en la información disponible; faltan fichas de cuantización y notas del autor, por lo que el comportamiento con cuantizaciones extremas (IQ3_M y menores) no está documentado en esta entrada.
- Algunos resultados de búsqueda asociados al nombre del repositorio no guardan relación con el modelo; conviene no extrapolar información de fuentes no verificadas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Variante i-Quants: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración bartowski: https://huggingface.co/bartowski (referencia del método; el corpus concreto no está enlazado en la model card)
- teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Paper de GSPO (si procede): no disponible en la información proporcionada
