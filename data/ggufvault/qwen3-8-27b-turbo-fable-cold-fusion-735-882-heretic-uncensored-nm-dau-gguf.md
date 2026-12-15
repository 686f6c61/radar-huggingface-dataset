# ggufvault/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-GGUF es una cuantizacion en formato GGUF del modelo DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, realizada por el usuario ggufvault con llama.cpp. El modelo original es un fine-tune multimodal (image-text-to-text) de 27,78 mil millones de parametros derivado de la linea Qwen3.8-27B de Qwen, orientado a casos de uso generales y con las restricciones de contenido habituales relajadas (etiqueta "uncensored", "heretic").

El repositorio proporciona unicamente los pesos cuantizados estaticos en K-Quants (Q4_K_M, Q6_K, Q8_0) listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, junto con el proyector multimodal (mmproj) necesario para el pipeline de vision. La relevancia actual reside en que permite ejecutar un modelo multimodal de ~28B en hardware de consumo o estaciones de trabajo con GPU unica, manteniendo el template de chat ChatML de Qwen con soporte de razonamiento y tool calling.

El modelo base esta publicado bajo licencia Apache 2.0, con idioma declarado ingles, y no cuenta todavia con descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 27,78B (segun la model card del cuantizador) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo -i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia de modelos multimodales de Qwen que combinan un transformer de lenguaje con un codificador visual y proyectores de imagen/video (el template Jinja incluye tokens `vision_start`, `image_pad`, `video_pad` y `vision_end`). El modelo es un fine-tune del modelo de DavidAU, que a su vez deriva de Qwen/Qwen3.8-27B. Las etiquetas de la model card mencionan tecnicas de ajuste como "Cold Fusion", "GAIN Training" y "Multi-stage tuning", pero no se detallan hiperparametros, volumen de datos ni composicion del dataset de entrenamiento.

El proceso de cuantizacion es una conversion estatica K-Quant mediante llama.cpp, calibrada con un corpus denominado `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El chat template ChatML de Qwen (con soporte de modo pensamiento) se copia del modelo base y esta embebido en la clave `tokenizer.chat_template` del GGUF, listo para `--jinja`.

## Capacidades

- Generacion de texto y razonamiento en ingles con template ChatML y soporte de modo pensamiento (etiquetas think en el template).
- Comprension de imagenes y videos (pipeline image-text-to-text), con tokens dedicados de vision y proyector mmproj.
- Tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades de agente y razonamiento multi-paso, segun el template y las etiquetas del modelo.
- Generacion de codigo y resolucion de problemas matematicos (el dataset de calibracion incluye codigo Python y GSM8K, lo que sugiere cobertura en estas areas).
- Multilingue: limitado al ingles segun el campo `language`.
- Modo "uncensored": el ajuste relaja las restricciones de contenido del modelo original.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, gracias al pipeline image-text-to-text y al template de vision, gestionando conversaciones multi-turno en ingles.
- Analisis de documentos e imagenes en local: extraccion de informacion de facturas, tickets o formularios escaneados sin enviar datos a la nube, usando las cuantizaciones Q4_K_M o Q6_K en una GPU de consumo.
- Agentes con tool calling: integracion en flujos de automatizacion donde el modelo decide llamadas a funciones mediante `<tool_call>` y JSON, por ejemplo en asistentes de calendario o consultas a bases de datos.
- Generacion de codigo asistida: el modelo puede completar y explicar codigo Python, aprovechando la calibracion con instrucciones de codigo, integrable en editores via servidor llama.cpp o Ollama.
- Razonamiento matematico y chain-of-thought: resolucion de problemas paso a paso con el modo pensamiento del template ChatML, util en tutoria automatizada o validacion de ejercicios.
- Despliegue en estaciones de trabajo sin conexion: ejecucion via Ollama o LM Studio para prototipado rapido de aplicaciones de vision-lenguaje en entornos air-gapped.
- Investigacion sobre alineacion y censura: el ajuste "heretic/uncensored" permite estudiar el comportamiento del modelo con prompts que el modelo base rechazaria, en contextos de evaluacion controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (estimacion a partir de 27,78B parametros, no verificada en la model card): Q8_0 ~30 GB, Q6_K ~23 GB, Q5_K_M ~20 GB, Q4_K_M ~17 GB, mas el proyector mmproj y el overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones IQ mas agresivas del repo -i1-GGUF (IQ3_M, IQ4_XS) y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye mmproj para vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU (GGUF) | 27,78B | no disponible | Si (imagen/video) | apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (upstream) | ~27B (no verificado) | no disponible | no disponible | no disponible | HF |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU (base sin cuantizar) | 27,78B | no disponible | Si | apache-2.0 | HF (safetensors) |
| ggufvault/...-i1-GGUF (variante iMatrix) | 27,78B | no disponible | Si | apache-2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un fine-tune "uncensored", es esperable una menor alineacion de seguridad y mayor probabilidad de contenido sensible.
- Riesgo de alucinacion: no cuantificado; los modelos de ~28B en tareas de vision y tool calling pueden inventar llamadas o contenido de imagenes.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica, por lo que no debe asumirse una ventana concreta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "heretic/uncensored" puede implicar responsabilidades adicionales en produccion; conviene revisar la model card del modelo base de DavidAU.
- Caveats para produccion: el modelo no tiene descargas ni validacion comunitaria; las cuantizaciones K-Quant estaticas degradan calidad respecto al original en Q4_K_M; el soporte multimodal requiere cargar el mmproj correcto y un runtime de llama.cpp actualizado.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo (0,6 GB, insuficiente para los pesos completos, probablemente solo metadatos o un subconjunto).

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-i1-GGUF
- Linea upstream Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
