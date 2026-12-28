# ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-GGUF es una cuantizacion GGUF de tipo iMatrix (perfil `IQ4_NL` e `IQ4_XS`) del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario ggufvault. El modelo base es un derivado destilado de la linea Qwen3.5-9B de Alibaba, adaptado por Xiaomi para tareas agenticas, uso de herramientas y generacion de codigo. Esta version cuantizada esta pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de vision mediante fichero `mmproj`.

El modelo combina entrada de texto e imagen (pipeline `image-text-to-text`) con una plantilla de chat ChatML compatible con modo thinking y function calling. Su relevancia actual reside en que permite desplegar un modelo multimodal de cerca de 9.400 millones de parametros en hardware de consumo con cuantizaciones de 4 bits calibradas con iMatrix, manteniendo el soporte de herramientas y vision.

El repositorio ocupa 12,3 GB e incluye los ficheros GGUF de las variantes `IQ4_NL` e `IQ4_XS`, junto con el proyector multimodal necesario para el pipeline de imagen. La licencia es MIT y el modelo esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub; etiqueta de la model card: 9,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (GGUF con iMatrix); las variantes estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con fichero `mmproj` para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5, e incorpora un proyector multimodal que permite procesar imagenes y videos mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`) y audio mediante `<|mimo_audio_start|>`, `<|audio_pad|>` y `<|mimo_audio_end|>`. La plantilla de chat es ChatML con soporte de etiquetas think, lo que habilita un modo de razonamiento previo a la respuesta.

El modelo original fue destilado por Xiaomi a partir de Qwen3.5-9B y ajustado con aprendizaje supervisado (SFT) sobre datos orientados a agentes, uso de herramientas y codigo, segun las etiquetas del repositorio. La cuantizacion GGUF de ggufvault emplea calibracion iMatrix con el corpus `bartowski_v6` (mezcla de chat multi-turno, llamadas a funciones, matematicas de tipo chain-of-thought y codigo, con 40 fragmentos de 512 tokens, aproximadamente 20.480 tokens de calibracion) y un perfil de proteccion de tensores `sota_protect`. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con plantilla ChatML.
- Modo thinking habilitado en la plantilla de chat (etiquetas think) para razonamiento previo a la respuesta.
- Comprension de imagenes y videos mediante el proyector multimodal (`mmproj`).
- Entrada de audio segun los tokens especiales definidos en la plantilla (`<|audio_pad|>`), aunque la model card no detalla el alcance real de esta capacidad.
- Soporte de function calling y tool calling con el formato `<tool_call><function=...>` y parametros estructurados.
- Flujos agenticos y razonamiento multi-paso (etiqueta `agentic`).
- Generacion de codigo e instrucciones de programacion (etiquetas `code`, `tool-use`).
- Destilacion de capacidades de modelos mayores de la familia Qwen3.5.
- Compatibilidad con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada con vision: el modelo puede gestionar conversaciones multi-turno e interpretar imagenes enviadas por el usuario (capturas, fotos de productos, tickets), usando la plantilla ChatML y el proyector `mmproj` para responder en el mismo hilo.
- Agente de automatizacion con tool calling: gracias al soporte de function calling en formato `<tool_call>`, el modelo puede invocar APIs, consultar bases de datos o ejecutar acciones en un entorno controlado con bucles multi-paso.
- Generacion y revision de codigo en local: la etiqueta `code` y la calibracion con `iamtarun/python_code_instructions_18k_alpaca` lo hacen adecuado para completar funciones, revisar fragmentos y proponer refactorizaciones en pipelines de CI/CD o editores locales.
- Analisis de documentos escaneados o capturas: el pipeline `image-text-to-text` permite extraer informacion estructurada de imagenes y combinarla con instrucciones de texto en un mismo prompt.
- Asistente de razonamiento y matematicas: el modo think y la calibracion con `openai/gsm8k` permiten plantear problemas paso a paso, util para tutoria o resolucion de ejercicios.
- Despliegue embebido o de escritorio: al ser GGUF cuantizado en 4 bits, puede integrarse en aplicaciones locales (LM Studio, Ollama, Jan) para resumen, traduccion y clasificacion sin depender de la nube.
- Prototipado de agentes multimodal en investigacion: la combinacion de vision, tool calling y etiquetas think facilita experimentos reproducibles en un entorno local con pesos abiertos.
- Automatizacion de soporte tecnico con imagenes: analizar capturas de errores o diagramas y generar diagnosticos con pasos accionables, invocando herramientas de diagnostico mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye informacion sobre la calibracion (corpus `bartowski_v6`, 40 fragmentos de 512 tokens) y los parametros de muestreo por defecto (`temperature=0.6`, `top_p=0.95`, `top_k=20`), pero no tablas de MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-7 GB para `IQ4_XS` e `IQ4_NL` en el modelo de texto, mas el proyector `mmproj` para vision (habitualmente entre 0,5 y 1,5 GB adicionales segun la variante). El repo completo ocupa 12,3 GB, pero solo se carga una variante por ejecucion.
- GPU recomendadas: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 o superiores para uso comodo con contexto amplio; A100 o H100 si se requiere alto throughput en produccion.
- Cabe en GPU de consumo a partir de 8 GB de VRAM en cuantizacion 4-bit y contexto moderado; con 12 GB o mas se gana margen para contexto y cache KV.
- Opciones de despliegue: llama.cpp (nativo con soporte `mmproj`), Ollama, LM Studio, Jan y Open WebUI. No esta indicado para vLLM ni TGI en formato GGUF.
- Latencia y throughput estimados: no disponible. Dependeran de la GPU, la variante de cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF (este) | 9,41B | no disponible | MIT | GGUF IQ4_NL / IQ4_XS con mmproj | Multimodal, agentico, tool calling, modo think |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | no disponible | no disponible | MIT (segun repo) | Pesos originales | Modelo base sin cuantizar; requiere transformers |
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF | 9,41B | no disponible | MIT | GGUF Q8_0 / Q6_K / Q5_K_M / Q4_K_M | Variantes estaticas K-quants del mismo modelo |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible | Pesos originales | Modelo de la familia Qwen3.5-9B del que deriva la linea |

No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks que permitan evaluar la calidad de la cuantizacion en tareas concretas; conviene validar en el caso de uso propio.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos, no mitigado de forma especifica en la informacion disponible.
- La longitud de contexto no esta indicada; para despliegues con documentos largos es necesario verificar el limite real del modelo base y configurar la cache KV en consecuencia.
- Los idiomas soportados no estan declarados; no hay garantia de calidad multilingue fuera del ingles y el chino, habituales en la familia Qwen.
- La capacidad de audio inferida de la plantilla (`<|audio_pad|>`) no esta documentada en la model card, por lo que no debe asumirse soporte completo de audio.
- La cuantizacion de 4 bits introduce perdida de precision; para tareas sensibles (matematicas complejas, codigo critico) conviene comparar con las variantes `Q6_K` o `Q8_0` del repo hermano.
- La licencia MIT del repositorio permite uso comercial, pero se recomienda revisar tambien la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y de la familia Qwen3.5 subyacente, ya que pueden aplicar terminos adicionales.
- El proyecto ha sido cuantizado por un tercero (ggufvault); la calidad de la calibracion depende del corpus `bartowski_v6` y del perfil `sota_protect`, sin validacion independiente documentada.
- Requiere el fichero `mmproj` adecuado para el pipeline multimodal; usar solo el GGUF de texto deshabilita la vision.

## Enlaces

- Repo de cuantizacion: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Linea Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repo de cuantizaciones estaticas K-quants: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
