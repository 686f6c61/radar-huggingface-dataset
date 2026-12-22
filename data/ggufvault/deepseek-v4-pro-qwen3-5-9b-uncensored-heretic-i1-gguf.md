# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF

## Resumen

`ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF` es una recopilación de cuantizaciones GGUF en formato `IQ4_NL` e `IQ4_XS` del modelo base `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, publicado por el usuario ggufvault. El modelo original procede de la estirpe `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` y emplea la arquitectura `Qwen3_5ForConditionalGeneration` con 9,41 mil millones de parámetros (9.197.093.888 según los metadatos del Hub).

Se trata de un modelo de generación de texto orientado a razonamiento, con soporte de plantilla ChatML lista para modo de pensamiento (etiquetas think) y de llamada a herramientas mediante el formato `<tool_call>`. El repositorio ofrece pesos cuantizados con protección de tensores de salida y embeddings en `Q8_0`, calibrados con un corpus híbrido de chat, herramientas, código y cadena de pensamiento, pensados para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia actual reside en que permite desplegar un modelo de 9B con capacidades de razonamiento y tool calling en hardware de consumo, con licencia Apache 2.0 y soporte declarado para seis idiomas (inglés, chino, coreano, japonés, español y ruso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only) |
| Parametros totales | 9,41B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer decoder-only de 9,41B parámetros. La model card no detalla el número de capas, dimensiones ocultas, cabezas de atención ni la longitud máxima de contexto. La plantilla Jinja2 incrustada incluye marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`) y gestión de mensajes multimodales, lo que sugiere soporte de entrada de imagen y vídeo en la arquitectura subyacente, aunque no se documenta el codificador visual ni los datos de entrenamiento multimodal.

Las etiquetas del repositorio indican un pipeline de entrenamiento que incluye destilación (`distillation`), ajuste supervisado (`sft`), aprendizaje por refuerzo (`rl`), `gspo` (variante de optimización de política) y `mtp` (multi-token prediction). No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO. La cuantización se realizó con llama.cpp usando iMatrix y un perfil de protección de tensores `sota_protect` con corpus de referencia `bartowski_v6`; la calibración empleó `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento en modo de pensamiento (etiquetas think) y cadena de pensamiento (CoT), según las etiquetas `reasoning` y la plantilla "Thinking-Ready".
- Llamada a herramientas y funciones mediante el formato `<tool_call>` con JSON de argumentos, documentado en la model card.
- Soporte declarado de seis idiomas: inglés, chino, coreano, japonés, español y ruso.
- Capacidades de código y matemáticas inferidas del corpus de calibración (GSM8K y Python code instructions) y de las etiquetas del repositorio.
- Plantilla Jinja2 con marcadores de imagen y vídeo (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), lo que indica compatibilidad estructural con entradas multimodales, aunque no se documenta el rendimiento en visión.
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de razonamiento en estación de trabajo: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando cuantizaciones IQ4, resolviendo problemas de matemáticas y lógica paso a paso con el modo de pensamiento activado.
- Automatización de agentes con tool calling: la plantilla ChatML con bloque `<tool_call>` permite integrar el modelo en flujos que invocan APIs externas, bases de datos o funciones Python, encadenando varias llamadas en un mismo turno.
- Generación y revisión de código en local: el corpus de calibración incluye instrucciones de código Python (`python_code_instructions_18k_alpaca`), por lo que el modelo es adecuado para autocompletado, explicación y refactorización en entornos sin conexión.
- Atención al cliente multilingüe: con soporte para en, zh, ko, ja, es y ru, puede desplegarse como backend de chat en centros de soporte que atiendan usuarios en esos idiomas, siempre que se verifique la calidad real por idioma.
- Procesamiento de documentos con entrada multimodal: la plantilla incluye marcadores de imagen y vídeo, lo que permite experimentar con extracción de información de capturas o vídeos si el runtime lo soporta.
- Investigación sobre modelos sin censura: al tratarse de una variante "uncensored/heretic", es útil para estudiar el comportamiento de modelos con filtros de seguridad relajados en entornos controlados de evaluación de riesgos.
- Chat integrado en IDE o escritorio: la compatibilidad con LM Studio, Jan y Open WebUI facilita su uso como asistente personal en aplicaciones de escritorio con cuantización IQ4_XS para reducir el consumo de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_XS o IQ4_NL de un modelo de 9,41B, el peso de los archivos ronda los 5-6 GB; se necesita además espacio para la caché KV, que depende del contexto configurado (no disponible la longitud máxima).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) permiten cargar el modelo completo con contexto amplio; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) son suficientes para cuantizaciones IQ4 con contexto moderado; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantización IQ4_XS y contexto reducido; en 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con GGUF; la model card menciona `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF | 9,41B | no disponible | apache-2.0 | GGUF en HF |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | 9,41B (base) | no disponible | apache-2.0 | safetensors en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | no disponible | no disponible | no disponible | safetensors en HF |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF | 9,41B | no disponible | apache-2.0 | GGUF estatico Q8_0/Q6_K/Q5_K_M/Q4_K_M |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- El modelo es una variante "uncensored/heretic", por lo que los filtros de seguridad del modelo original están relajados; no es adecuado para producción orientada a usuarios finales sin una capa adicional de moderación.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- La longitud de contexto no está documentada en la información disponible, lo que impide garantizar el comportamiento en conversaciones largas.
- La cuantización IQ4 introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la exactitud conviene usar cuantizaciones superiores (Q6_K, Q8_0) del repositorio hermano.
- El soporte multilingüe está declarado por etiquetas, pero no se aportan evaluaciones por idioma; el rendimiento en español, ruso, coreano o japonés puede ser inferior al del inglés o el chino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara una relación de cuantización con un modelo "uncensored" cuyos términos de uso originales no se detallan en la información disponible.
- El tamaño del repositorio (12,6 GB) incluye varias cuantizaciones; descargar solo el archivo deseado para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
