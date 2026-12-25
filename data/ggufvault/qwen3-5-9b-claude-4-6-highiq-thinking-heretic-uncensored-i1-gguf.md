# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF es un conjunto de cuantizaciones GGUF en formato IQ4 generadas por ggufvault a partir del ajuste fino DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED, cuya ascendencia es trohrbaugh/Qwen3.5-9B-heretic-v2. El modelo subyacente parte de la familia Qwen3.5 de Alibaba y ha sido afinado y modificado para eliminar rechazos (variante denominada "heretic") y potenciar escritura creativa, ficcion, generacion de tramas y continuacion de escenas. Los archivos estan pensados para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 9,41B de parametros segun la model card y 8.953.803.264 parametros de peso segun los metadatos del Hub. El repositorio ocupa 12,8 GB e incluye cuantizaciones no lineales IQ4_NL e IQ4_XS con proteccion de tensores de entrada/salida en Q8_0, calibradas con el corpus bartowski_v6.

Su relevancia actual radica en que permite desplegar un modelo de casi 9.000 millones de parametros con plantilla ChatML "thinking-ready" y llamadas a herramientas en hardware de consumo, a costa de asumir un ajuste fino alternativo sin las garantias de seguridad de los modelos oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso, no se detalla si es hibrido) |
| Parametros totales | 9,41B (model card); 8.953.803.264 pesos (metadatos Hub) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ4_NL e IQ4_XS (version i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio hermano |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quantized); lib transformers |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.5 con 9,41B de parametros y arquitectura `Qwen3_5ForConditionalGeneration`, segun los metadatos del repositorio. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, mekanismo de atencion o longitud de contexto maxima. La model card menciona una plantilla Jinja2 de ChatML con campos opcionales de vision (`vision_start`, `image_pad`, `video_pad`), lo que sugiere que el linaje de la plantilla proviene de un modelo entrenable con capacidades multimodales, aunque los pesos de este repositorio son solo de texto.

El ajuste fino base (DavidAU) proviene de `trohrbaugh/Qwen3.5-9B-heretic-v2`, una modificacion que elimina restricciones de rechazo. No se documentan los datos de entrenamiento del ajuste fino ni si hubo RLHF o DPO. Para la cuantizacion, ggufvault emplea calibracion stratified con el corpus `bartowski_v6` (composicion declarada: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca), con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibracion). Se aplica proteccion de tensores de salida y embeddings en Q8_0 y cuantizacion no lineal IQ4 con iMatrix.

## Capacidades

- Generacion de texto conversacional en ingles y chino con plantilla ChatML.
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas y storytelling, segun las etiquetas del repositorio.
- Soporte de etiquetas think (modo de razonamiento) heredado de la plantilla "Thinking-Ready"; la model card no detalla parametros de control.
- Soporte de tool calling / function calling mediante la plantilla Jinja2 y la etiqueta `tool_call`.
- Capacidad de conversacion multi-turno con sistema, usuario y asistente.
- No se documentan capacidades de codigo, matematicas ni vision mas alla de las menciones en los datos de calibracion y la plantilla.

## Casos de uso

- Generacion de ficcion asistida: el modelo puede producir tramas, subtramas y continuaciones de escena con el ajuste "heretic", adecuado para escritores que necesitan borradores sin rechazos tematicos.
- Continuacion de novelas y guiones: con la plantilla ChatML y soporte de razonamiento think, permite mantener contexto de escena y generar dialogos coherentes en chino e ingles.
- Personajes conversacionales de rol: el ajuste sin restricciones permite mantener personajes con estilo consistente en interacciones multi-turno.
- asistente local de escritura en Ollama/LM Studio: ejecutable en portatiles con GPU de consumo por el formato IQ4_NL e IQ4_XS.
- Generacion de ideas y desarrollo de mundo: util para brainstorming de worldbuilding y desarrollo de personajes en talleres creativos.
- Integracion como backend de chat en aplicaciones locales (Open WebUI, Jan): compatible con endpoints de chat completions y plantilla con tool calling para flujos simples de automatizacion.
- Prototipado de agentes conversacionales con function calling en entornos donde no se requiere cumplimiento estricto de politicas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo documenta parametros de calibracion (corpus, chunks y tokens), no metricas de evaluacion tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para cuantizacion IQ4 (~4,5-5,5 bits por peso) con 9,41B de parametros; el repositorio ocupa 12,8 GB por incluir varias cuantizaciones.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080/4090, A10, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM con IQ4_XS/IQ4_NL y contexto corto; con 16 GB se puede ampliar contexto y caché KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; plantilla `--jinja` lista para tool calling.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (ggufvault i1-GGUF) | 9,41B | no disponible | sin benchmarks publicados | apache-2.0 | GGUF en Hub |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 9,41B | no disponible | no disponible | apache-2.0 (segun repo) | Hugging Face |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Versiones oficiales Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo para elaborar una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un ajuste "uncensored", puede producir contenido sensible, ofensivo o inapropiado sin filtros de rechazo.
- Riesgo de alucinacion: no evaluado en los datos disponibles; el modo razonamiento no garantiza exactitud factual.
- Limitaciones de contexto e idioma: solo se declaran en y zh; el contexto maximo no esta documentado.
- Licencia: apache-2.0 declarada en este repositorio; conviene verificar la licencia y condiciones del modelo base y de los ajustes finos intermedios antes de uso comercial.
- Caveats para produccion: no hay benchmarks, ni informes de seguridad; la ausencia de filtros de rechazo limita su uso en entornos con politicas de contenido. La plantilla incluye campos de vision/video aunque este repositorio es solo de texto.
- Inestabilidad numerica posible: las cuantizaciones IQ4 no lineales pueden degradar el rendimiento en tareas de razonamiento o codigo frente al modelo original en bf16/fp16.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base (ajuste fino): https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Lineage: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio hermano (K-quants estandar): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
