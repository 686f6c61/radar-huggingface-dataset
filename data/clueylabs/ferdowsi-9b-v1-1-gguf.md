# ClueyLabs/ferdowsi-9b-v1.1-GGUF

## Resumen

Ferdowsi 9B v1.1 GGUF es la version cuantizada en formato GGUF de Ferdowsi 9B v1.1, un modelo de lenguaje multimodal (texto e imagen) desarrollado por ClueyLabs y especializado en persian (farsi) e ingles. Parte de los pesos limpios de Qwen/Qwen3.5-9B y se ha afinado con 15,20 millones de tokens unicos de datos persas curados, lo que supone 2,26 veces mas datos que la version v1. El modelo tiene 9.197.093.888 parametros y una ventana de contexto que no se detalla en la informacion disponible.

El modelo destaca por su enfoque en persa nativo: cubre dialogos iranies cotidianos, cambio de registro, calibracion de conocimiento persa, gestion de incertidumbre y falsas premisas, y tool calling estructurado. Ademas conserva las capacidades multimodales del modelo base, con un proyector de vision incluido (mmproj-bf16.gguf de 879 MB) y pesos de vision identicos bit a bit respecto al modelo original. Se distribuye bajo licencia Apache 2.0 y esta pensado para su uso en Ollama, LM Studio y llama.cpp.

La relevancia actual radica en que ClueyLabs lo presenta como el mejor modelo open-weight por debajo de 27B en persa segun su propia suite de cuatro benchmarks, con una puntuacion media de 69,51, superando a Qwen3.5-9B (69,25), Gemma-4-E4B (+4,42) y gpt-oss-20b (+11,15). Estas cifras provienen de la model card del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es Qwen/Qwen3.5-9B; el repo GGUF no detalla la arquitectura interna) |
| Parametros totales | 9.197.093.888 (aproximadamente 9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (9,1 GB, recomendada), Q4_K_M (5,4 GB); proyector de vision mmproj en BF16 (879 MB) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, atencion, etc.), solo que se parte de los pesos de Qwen/Qwen3.5-9B y que el pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal. El repositorio GGUF incluye un proyector de vision en BF16 y la model card afirma que los 333 tensores de vision se mantienen identicos bit a bit respecto al modelo base, con 30/30 aciertos en Vision-30.

El entrenamiento de la version v1.1 se realizo sobre 15,20 millones de tokens unicos de datos persas curados (frente a 6,72 millones en v1), dentro de un calendario dual-mode de 33,55 millones de tokens totales y 24,43 millones de tokens unicos. Los datos provienen de corpus persas abiertos y profesores locales open-weight, sin salidas de modelos propietarios de frontera ni filtracion de benchmarks. Destacan 5,00 millones de tokens de dialogos iranies nativos (4,18 veces mas que en v1) en ocho dominios cotidianos, 1,73 millones de tokens de cultura creativa y cambio de registro, 952.000 tokens de calibracion de conocimiento persa (7.137 items) y 2,02 millones de tokens de calibracion de incertidumbre y falsas premisas (11.119 items). Se aplico una preservacion KL de cinco flujos con un umbral de 0,008 nats para evitar olvido catastrofico. No se menciona si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en persa e ingles, con soporte de conversaciones multiturno.
- Razonamiento con modo thinking (etiquetas think) y tool calling estructurado; la model card reporta 45/45 (100%) en Tool30 en modo thinking.
- Capacidades multimodales de imagen a texto mediante el proyector de vision incluido.
- Generacion de codigo: HumanEval-164 con 137/164 aciertos segun el autor.
- Traduccion ingles a persa (WMT24++ en→fa_IR, 48,70 segun el autor, sin contaminacion arabe).
- Conocimiento persa y cultural: proverbios contextuales (MasalBench, 95,3%) y conocimiento calibrado (94,87% en 409 MCQ).
- Gestion de incertidumbre y falsas premisas, con reduccion de alucinacion reportada.
- Capacidad de agentes y razonamiento multi-paso mediante tool calling; la model card indica una reduccion del 60% en llamadas no autorizadas por inyeccion de prompt.
- Soporte bilingue persa-ingles con cambio de registro y estilo.

## Casos de uso

- Atencion al cliente en persa: el modelo puede gestionar conversaciones multiturno en dominios cotidianos iranies (charla casual, ta'arof, consejo practico) gracias a los 5,00 millones de tokens de dialogos nativos con los que se entreno.
- Asistentes conversacionales locales con Ollama: al distribuirse en GGUF con Q4_K_M (5,4 GB) y Q8_0 (9,1 GB) y un Modelfile listo para usar, permite desplegar un chatbot persa en estaciones de trabajo sin GPU de datacenter.
- Traduccion automatica ingles-persa: util en pipelines de localizacion de contenido, con un rendimiento reportado de 48,70 en WMT24++ y ausencia de contaminacion arabe segun el autor.
- Agentes con tool calling: integrable en flujos de agentes que requieren llamadas a funciones estructuradas, con un 100% en Tool30 en modo thinking y menor tasa de llamadas no autorizadas.
- Analisis de imagenes con texto en persa: el proyector de vision permite tareas image-text-to-text, como describir o responder preguntas sobre imagenes en persa o ingles.
- Generacion y revision de codigo: con 137/164 en HumanEval-164, es adecuado para asistencia de programacion en entornos donde se requiera soporte persa e ingles.
- Educacion y tutoria en persa: la calibracion de conocimiento persa (94,87% en MCQ) y la gestion de falsas premisas lo hacen util para responder preguntas educativas con menor riesgo de invencion.
- Procesamiento de texto cultural persa: proverbios, registro formal e informal y contenido creativo, con un 95,3% en MasalBench.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y no han sido verificados de forma independiente. La tabla siguiente recoge los resultados reportados:

| Benchmark | Ferdowsi 9B v1.1 | Referencia citada |
|---|---|---|
| Media 4-benchmarks publicos persas | 69,51 | Qwen3.5-9B: 69,25; Gemma-4-E4B: +4,42 pp por debajo; gpt-oss-20b: +11,15 pp por debajo |
| Global-MMLU-fa CS | 63,64% | v1: +3,41 pp; Stock: 0,00 de regresion |
| MasalBench (proverbios contextuales) | 95,3% | Qwen4-35B-A3B: 93,1% |
| WMT24++ en→fa_IR | 48,70 | Qwen4-35B-A3B: 48,01 |
| HumanEval-164 | 137/164 | Stock: +4 |
| Tool30 (modo thinking) | 45/45 (100%) | v1: +2 |
| Vision-30 | 30/30 | Pesos de vision identicos bit a bit |
| Conocimiento persa (409 MCQ) | 94,87% | Stock: 88,26%; v1: 90,22% |
| Preferencia ciega en chat persa multiturno | 68,3% | 8/8 dominios ganados frente a Stock |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB para Q4_K_M y 9,1 GB para Q8_0, mas el proyector de vision de 879 MB si se usa la modalidad de imagen.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU de consumo como RTX 4090 (24 GB) con Q8_0 y en GPU con 8 GB o mas con Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para Q4_K_M y 10-12 GB para Q8_0, segun el margen de contexto.
- Opciones de despliegue: Ollama (incluye Modelfile), LM Studio y llama.cpp; el modelo base canonico en BF16 esta pensado para transformers, vLLM y SGLang.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1.1 GGUF | 9B | No disponible | Media 4-bench persa: 69,51 | Apache 2.0 | GGUF en Hugging Face; BF16, MLX y versiones 4B/2B en la familia |
| Qwen3.5-9B (Stock) | 9B | No disponible | Media 4-bench persa: 69,25 | No disponible en la informacion | Modelo base de referencia |
| Gemma-4-E4B | No disponible | No disponible | +4,42 pp por debajo de Ferdowsi v1.1 | No disponible en la informacion | No disponible en la informacion |
| gpt-oss-20b | 20B (no confirmado) | No disponible | +11,15 pp por debajo de Ferdowsi v1.1 | No disponible en la informacion | No disponible en la informacion |
| Qwen4-35B-A3B | 35B (A3B, MoE) | No disponible | WMT24++: 48,01; MasalBench: 93,1% | No disponible en la informacion | No disponible en la informacion |

Las comparaciones proceden de la model card del autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Los benchmarks y comparativas provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el autor reporta mejoras en calibracion de incertidumbre y falsas premisas, pero no se cuantifica una tasa absoluta de alucinacion; el riesgo persiste como en cualquier LLM.
- Limitaciones de idioma: el soporte se limita a persa e ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del modelo base Qwen3.5-9B, no detallados aqui.
- Caveats para produccion: la cuantizacion GGUF puede degradar ligeramente el rendimiento respecto a BF16; el autor recomienda Q8_0; el proyector de vision es un archivo separado que debe cargarse junto al modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni de validacion por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-GGUF
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1
- Pagina de la organizacion: https://huggingface.co/ClueyLabs
- Web del autor: https://clueylabs.com/
- MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-8bit
- MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1.1-MLX-4bit
- Ferdowsi 9B v1 (BF16): https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Ferdowsi 9B v1 (GGUF): https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Ferdowsi 4B v1: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 2B v1: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
