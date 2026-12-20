# dotimothy/DeepSeek-R1-Distill-Llama-8B-GPTQ-a16w4

## Resumen

DeepSeek-R1-Distill-Llama-8B-GPTQ-a16w4 es una compilación del modelo de razonamiento DeepSeek-R1-Distill-Llama-8B (destilado por DeepSeek a partir de Llama 3.1 8B) optimizada y empaquetada específicamente para la plataforma de aceleración de IA SiMa.ai Modalix. El repositorio lo publica el usuario dotimothy bajo licencia MIT y utiliza la librería `llima` (LLiMa runtime) de SiMa.ai en lugar de los formatos estándar de Hugging Face.

El modelo conserva la arquitectura Llama 3.1 de 8 000 millones de parámetros con una ventana de contexto máxima de 8192 tokens, pero sus pesos han sido pre-cuantizados con GPTQ en un esquema A16W4 (activaciones BF16, pesos INT4) y posteriormente compilados para ejecutarse sobre el runtime Neat de SiMa.ai. El resultado es un artefacto de aproximadamente 12,3 GB en el repositorio que no se carga con `transformers`, `vLLM` ni `llama.cpp`, sino mediante la CLI `llima` o el servidor GenAI de SiMa.ai.

Su relevancia es acotada pero concreta: permite desplegar un modelo de razonamiento de 8B en hardware de borde de SiMa.ai (Modalix) con un rendimiento medido de entre 7 y 11 tokens por segundo según la longitud de entrada, algo relevante para escenarios embebidos donde no hay GPU NVIDIA disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 3.1 (transformer decoder-only), destilado de DeepSeek-R1 |
| Parametros totales | 8B (según model card: "Llama 3.1 (8B parameters)") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | A16W4: activaciones BF16, pesos INT4 simétrico GPTQ (group size 256, actorder estático); KV cache y embeddings en INT8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Compilado para SiMa.ai Modalix (directorios `devkit/` y `elf_files/`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura subyacente es Llama 3.1 de 8B parámetros, un transformer decoder-only con atención completa estándar. Sobre ese checkpoint, DeepSeek aplicó un proceso de destilación desde DeepSeek-R1 para transferir capacidades de razonamiento (generación de cadenas de pensamiento antes de la respuesta final). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la destilación; esos datos corresponden al modelo base `deepseek-ai/DeepSeek-R1-Distill-Llama-8B` y no se reproducen aquí.

La innovación técnica de esta variante concreta es el pipeline de cuantización y compilación: los pesos se pre-cuantizaron con GPTQ usando la receta publicada por SiMa.ai (archivos `quantize.py`, `recipe.yaml` y `quantize-versions.txt` incluidos en el repo, adaptados de la receta de Llama-3.1-8B-Instruct), con cuantización simétrica INT4 de grupo 256 y actorder estático en todas las capas `Linear` del decoder y en `lm_head`, más KV cache y embeddings en INT8. Después se compilaron para el runtime Neat 0.5.0 de SiMa.ai Modalix. El chat template abre la respuesta dentro de un bloque de razonamiento (etiquetas think), de modo que el modelo emite su cadena de pensamiento antes de la respuesta final.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante cadena de pensamiento (etiquetas think en el chat template).
- Razonamiento matemático y resolución de problemas, con recomendación de DeepSeek de pedir la respuesta final en `\boxed{}`.
- Generación y comprensión de código (heredada del modelo base destilado).
- Conversación multi-turno dentro de la ventana de 8192 tokens.
- Compatibilidad con API compatible con OpenAI y con Ollama a través del servidor GenAI de SiMa.ai.
- Integración con Neat GenAI Studio, que añade chat, renderizado Markdown, entrada y salida de voz, RAG y cambio de modelo.
- No se documentan capacidades de visión, audio nativo ni tool calling explícito en la información disponible.

## Casos de uso

- Inferencia de razonamiento en hardware de borde: desplegar un modelo de 8B con cadena de pensamiento en un dispositivo SiMa.ai Modalix sin GPU NVIDIA, usando `llima run` o el servidor GenAI, con un throughput medido de 7-11 tokens/s.
- Asistente local con RAG: Neat GenAI Studio permite montar un asistente con recuperación aumentada sobre documentos locales en el propio dispositivo Modalix, aprovechando la ventana de 8192 tokens para incluir contexto recuperado.
- Resolución de problemas matemáticos en entornos aislados: el modelo produce razonamiento explícito y respuesta final en `\boxed{}`, útil en escenarios sin conexión a la nube donde se requiere trazabilidad del razonamiento.
- Generación de código asistida en el borde: integrado vía API compatible con OpenAI en herramientas de desarrollo locales, el modelo puede completar y explicar fragmentos de código sin enviar datos a servicios externos.
- Chat multi-turno con entrada de voz: Neat GenAI Studio añade reconocimiento y síntesis de voz sobre este modelo, habilitando interfaces conversacionales habladas en el dispositivo.
- Evaluación de modelos destilados en plataformas emergentes: investigadores que comparan el rendimiento de DeepSeek-R1-Distill-Llama-8B en aceleradores de borde frente a GPU convencionales pueden usar este artefacto como referencia reproducible con las métricas de TTFT y tokens/s publicadas.
- Servicio de inferencia interno con API OpenAI-compatible: el servidor GenAI de SiMa.ai expone el modelo con una API estándar, facilitando la integración con clientes existentes que ya hablan ese protocolo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de rendimiento de inferencia en Modalix con Neat runtime 0.5.0, batch size 1, cinco muestras por longitud de entrada y hasta 128 tokens generados:

| Tokens de entrada | TTFT medio (s) | Tasa de generación media (tokens/s) |
|---:|---:|---:|
| 128 | 0,65 | 11,01 |
| 256 | 0,88 | 10,86 |
| 512 | 1,32 | 10,80 |
| 1024 | 2,35 | 10,43 |
| 2048 | 4,71 | 9,46 |
| 3072 | 7,87 | 9,19 |
| 4096 | 11,54 | 8,58 |
| 5120 | 16,28 | 7,84 |
| 6144 | 21,68 | 7,58 |
| 7168 | 28,71 | 7,03 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivo SiMa.ai Modalix con runtime Neat 0.5.0 (LLiMa runtime incluido). No está pensado para GPU convencional.
- VRAM estimada: no disponible como cifra de VRAM; el modelo se ejecuta sobre la memoria del SoC Modalix con pesos INT4 y KV cache INT8. El repositorio ocupa 12,3 GB.
- GPU recomendadas: no aplica; el artefacto está compilado para Modalix y no se carga en A100, H100 ni RTX 4090 mediante las herramientas estándar.
- Cabe en consumer GPU: no, en el formato publicado no es ejecutable en GPU de consumo; requeriría reconvertir desde el checkpoint original `deepseek-ai/DeepSeek-R1-Distill-Llama-8B`.
- Opciones de despliegue: CLI `llima run`, servidor GenAI de SiMa.ai (API compatible con OpenAI y Ollama) y Neat GenAI Studio. No se documenta soporte de vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: TTFT entre 0,65 s (128 tokens de entrada) y 28,71 s (7168 tokens); generación entre 11,01 y 7,03 tokens/s según longitud de entrada, medido en Modalix con batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| dotimothy/DeepSeek-R1-Distill-Llama-8B-GPTQ-a16w4 | 8B | 8192 | A16W4 (GPTQ INT4) | MIT | SiMa.ai Modalix |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | BF16 original | MIT | GPU/CPU estándar (transformers, vLLM, llama.cpp) |
| Llama 3.1 8B Instruct | 8B | 128K (modelo original) | múltiples (GGUF, GPTQ, AWQ) | Llama 3.1 Community License | GPU/CPU estándar |

La diferencia clave frente al checkpoint original de DeepSeek es el formato: este repositorio es un artefacto compilado para Modalix, no un checkpoint portable. Frente a Llama 3.1 8B Instruct, comparte base arquitectónica pero añade destilación de razonamiento de DeepSeek-R1 y pierde portabilidad. No se dispone de datos de benchmarks de calidad para comparar rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para SiMa.ai Modalix con Neat runtime 0.5.0; no es utilizable en GPU NVIDIA, CPU genérica ni con `transformers`, `vLLM` o `llama.cpp`.
- La ventana de contexto es de 8192 tokens, inferior a los 128K del Llama 3.1 original; el razonamiento puede consumir varios miles de tokens, por lo que el espacio efectivo para prompt más respuesta es reducido.
- Riesgo de alucinación inherente a modelos de 8B destilados; la cadena de pensamiento no garantiza corrección factual.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base y su dataset de entrenamiento.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT declarada por el autor del repositorio, pero el modelo base DeepSeek-R1-Distill-Llama-8B y Llama 3.1 tienen sus propias condiciones; conviene verificar la compatibilidad para uso comercial en producción.
- El chat template asume que el cliente oculta o colapsa el razonamiento previo a la etiqueta de cierre think; clientes que no lo hagan mostrarán la cadena de pensamiento completa al usuario.
- DeepSeek recomienda no usar system prompt en este modelo; las instrucciones deben ir en el mensaje de usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dotimothy/DeepSeek-R1-Distill-Llama-8B-GPTQ-a16w4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- Tutorial Serve GenAI Models: https://developer.sima.ai/software/tutorials/serve-genai-models
- Tutorial Run an LLM: https://developer.sima.ai/software/tutorials/run-an-llm
- Neat GenAI Studio: https://github.com/dotimothy/neat-genai-studio
- README de Neat GenAI Studio: https://github.com/dotimothy/neat-genai-studio#readme
