# ggufvault/DR-Tulu2-4B-i1-GGUF

## Resumen

DR-Tulu2-4B-i1-GGUF es una version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, publicada por el usuario ggufvault. Se trata de un modelo de 4.205.751.296 parametros (etiquetado como 4.54B en la model card) orientado a tareas de investigacion profunda (deep research), busqueda y uso como agente, derivado de la arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-4B).

El modelo base ha sido afinado por AllenAI sobre datasets especificos de dominios web, ciencia y finanzas (allenai/dr-tulu2-web, dr-tulu2-science, dr-tulu2-finance), lo que lo especializa en flujos de busqueda, recuperacion de informacion y razonamiento multi-paso. Esta version concreta aplica cuantizacion no lineal IQ4_XS con proteccion de tensores de embedding y salida en Q8_0, generada con llama.cpp e iMatrix, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en que ofrece capacidades de agente de investigacion en un tamano de 4B parametros ejecutable en hardware de consumo, con licencia Apache 2.0 y un promedio de 49.3 en diez benchmarks de deep research segun los datos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, linaje Qwen3.5) |
| Parametros totales | 4.205.751.296 (etiquetado como 4.54B en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (con proteccion Q8_0 en embeddings y tensores de salida); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo ggufvault/DR-Tulu2-4B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer denso de aproximadamente 4.2B de parametros con plantilla de chat ChatML (Qwen / Thinking-Ready) copiada de Qwen/Qwen3.5-4B, con 7.756 caracteres y compatible con `--jinja`. La plantilla incluye soporte para vision (etiquetas vision_start, image_pad y video_pad) y para llamadas a herramientas mediante el bloque `<tool_call>`.

El modelo base allenai/DR-Tulu2-4B fue afinado sobre tres datasets especificos de dominio: allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de esta version se realizo con llama.cpp e iMatrix, usando como corpus de calibracion el mix "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y modo thinking-ready.
- Razonamiento multi-paso y cadenas de pensamiento (CoT), segun el corpus de calibracion y los benchmarks de deep research.
- Investigacion profunda (deep research) y busqueda web, con resultados destacados en BrowseComp, GAIA, DeepSearchQA y FinSearchComp.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Uso como agente en flujos de busqueda y recuperacion de informacion.
- Capacidades multimodales de imagen y video a nivel de plantilla de chat (etiquetas vision_start, image_pad, video_pad), aunque no se detalla la arquitectura de vision.
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- Especializacion en dominios web, ciencia y finanzas.

## Casos de uso

- Agente de investigacion web automatizada: el modelo puede encadenar busquedas, leer resultados y sintetizar respuestas con tool calling, adecuado por su entrenamiento especifico en allenai/dr-tulu2-web y su puntuacion de 44.6 en BrowseComp.
- Asistente de busqueda cientifica: con 39.0 en FrontierScience-Research y 46.8 en SEAL-0, puede emplearse para localizar y resumir literatura cientifica en pipelines de investigacion.
- Analisis financiero asistido: el dataset dr-tulu2-finance y la puntuacion de 57.8 en FinSearchComp lo hacen util para consultas y sintesis de informacion financiera.
- Automatizacion de tareas de agente en local: al ejecutarse en GGUF con Ollama o llama.cpp, puede integrarse en entornos sin conexion o con requisitos de privacidad para agentes multi-paso.
- Generacion y asistencia de codigo en pipelines de desarrollo: el corpus de calibracion incluye codigo Python y tool calling, lo que permite usarlo como asistente en editores o CI/CD con llamadas a funciones.
- Razonamiento matematico y resolucion de problemas: el corpus de calibracion incluye GSM8K, lo que lo hace adecuado para tareas de matematicas de nivel escolar y razonamiento estructurado.
- Despliegue en estaciones de trabajo de consumo: al ser un modelo de 4B en IQ4_XS, puede ejecutarse en portatiles y equipos con GPU modesta para prototipado de agentes de investigacion.

## Benchmarks y rendimiento

Datos copiados del modelo base allenai/DR-Tulu2-4B (cifras de referencia previas a la cuantizacion):

| Benchmark | DR-Tulu2-4B |
|---|---|
| BrowseComp | 44.6 |
| BrowseComp-Plus (BM25) | 53.1 |
| FinSearchComp | 57.8 |
| FrontierScience-Research | 39.0 |
| SEAL-0 | 46.8 |
| GAIA | 78.7 |
| DeepSearchQA | 57.7 |
| HLE | 31.7 |
| HSCodeComp | 41.8 |
| DeepResearch Bench II (rubric score) | 41.3 |
| Promedio | 49.3 |

Comparativa de promedio en 10 benchmarks:

| Modelo | Promedio en 10 benchmarks |
|---|---|
| DR-Tulu2-4B | 49.3 |
| Tongyi-DR (with summarizer) | 39.6 |
| Qwen3.5-4B (starting model) | 30.8 |
| Qwen3.5-397B | 50.2 |
| Nemotron 3 Super | 40.8 |
| GPT-5 | 52.0 |
| GPT-6.1-sol | 67.9 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 2.7 GB en total, por lo que la cuantizacion IQ4_XS requiere aproximadamente 2.5-3 GB de VRAM para los pesos, mas overhead de contexto KV.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, al ser un modelo de 4B en ~4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Promedio 10 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (base de esta ficha) | ~4.2B | no disponible | 49.3 | apache-2.0 | Hugging Face (allenai) |
| Qwen3.5-4B (modelo de partida) | ~4B | no disponible | 30.8 | no disponible en la informacion | Hugging Face (Qwen) |
| Tongyi-DR (with summarizer) | no disponible | no disponible | 39.6 | no disponible | no disponible |
| Nemotron 3 Super | no disponible | no disponible | 40.8 | no disponible | no disponible |

El modelo supera claramente a su modelo de partida Qwen3.5-4B en tareas de deep research (49.3 frente a 30.8) y se acerca a Qwen3.5-397B (50.2) pese a tener dos ordenes de magnitud menos de parametros.

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en tareas de investigacion y busqueda conviene verificar las fuentes.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas con contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base allenai/DR-Tulu2-4B.
- Cuantizacion: la version IQ4_XS introduce perdida de precision respecto al modelo base; los benchmarks mostrados corresponden al modelo sin cuantizar, no a esta version.
- Capacidades de vision: la plantilla de chat incluye etiquetas de imagen y video, pero no se documenta la arquitectura de vision ni su rendimiento real.
- Caveat de produccion: el modelo esta especializado en deep research y busqueda; su rendimiento en tareas generales fuera de ese dominio no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Linaje Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo de cuantizaciones estandar: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Dataset ciencia: https://huggingface.co/datasets/allenai/dr-tulu2-science
- Dataset finanzas: https://huggingface.co/datasets/allenai/dr-tulu2-finance
