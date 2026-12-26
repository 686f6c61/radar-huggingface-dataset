# ggufvault/AmphionLive-VoiceControl-9B-GGUF

## Resumen

AmphionLive-VoiceControl-9B-GGUF es la version cuantizada en formato GGUF del modelo AmphionLive-VoiceControl-9B, un modelo de lenguaje de 8,95 mil millones de parametros desarrollado por AmphionLive y derivado de la linea de destilacion XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. La ficha corresponde a la edicion de cuantizacion estatica en K-Quants publicada por ggufvault, orientada a despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Qwen3_5ForCausalLM (etiqueta interna `qwen3_5_text`) con una ventana de contexto maxima de 262.144 tokens y una plantilla de chat ChatML compatible con modo razonamiento y con llamadas a herramientas. Su especializacion declarada es el control de voz y el tool calling, lo que lo hace relevante para pipelines de agentes conversacionales y automatizacion local sin depender de API en la nube.

La publicacion incluye cuatro cuantizaciones estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. El repositorio ocupa 31,4 GB y acumulaba 2.342 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |
| Modelo base | AmphionLive/AmphionLive-VoiceControl-9B |
| Lineage | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 3.915 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0,6, top_p=0,95, top_k=20 |
| Tamano del repositorio | 31,4 GB |
| Descargas | 2.342 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Qwen3.5 (`Qwen3_5ForCausalLM`), con 8,95B de parametros densos y sin mezcla de expertos. La plantilla Jinja2 embebida en el GGUF incluye marcadores para imagen (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), audio (`<|mimo_audio_start|>`, `<|audio_pad|>`, `<|mimo_audio_end|>`) y video, lo que sugiere que la arquitectura upstream contempla entradas multimodales, aunque esta edicion se etiqueta exclusivamente como `text-generation`.

El entrenamiento se apoya en la destilacion de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, con una fase posterior de SFT aplicada por AmphionLive para especializar el control de voz y el uso de herramientas. No se dispone de datos publicados sobre el numero exacto de tokens de entrenamiento, la composicion del dataset de SFT ni el uso de RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos usando el corpus de calibracion `bartowski_v6` (mezcla de `calibration_datav5.txt`, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca), diseñado para equilibrar conversacion multi-turno, llamadas a funciones, matematicas y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 262.144 tokens de contexto.
- Llamadas a herramientas y funciones mediante el formato `<tool_call>` descrito en la plantilla del modelo.
- Razonamiento en modo thinking (plantilla ChatML "Thinking-Ready").
- Ejecucion de agentes y razonamiento multi-paso, segun los benchmarks de la linea base (AutomationBench, Terminal Bench, Toolathlon).
- Generacion y edicion de codigo, con resultados destacados en SWE Verified y SWE Pro de la linea base.
- Razonamiento matematico (GSM8K presente en el corpus de calibracion y en los datos de entrenamiento reportados).
- Control de voz como aplicacion objetivo declarada en el nombre y en las etiquetas del modelo.
- Soporte de entrada multimodal (imagen, audio, video) en la plantilla de chat, aunque no se garantiza que los pesos cuantizados procesen dichas modalidades.
- Compatibilidad con `--jinja` para renderizado de plantillas en llama.cpp.

## Casos de uso

- Atencion al cliente por chat con memoria larga: la ventana de 262.144 tokens permite mantener historiales extensos o adjuntar documentacion de soporte sin truncar, y el formato `<tool_call>` habilita consultas a sistemas de ticketing o CRM.
- Agentes de automatizacion local en escritorio: el modelo puede orquestar herramientas del sistema mediante function calling en entornos con Ollama o llama.cpp, sin enviar datos a servicios externos.
- Asistentes de voz en local: al estar entrenado sobre la linea AmphionLive-VoiceControl, puede actuar como cerebro de un pipeline de voz (ASR -> LLM -> TTS) con control de intenciones y respuestas estructuradas.
- Revision y edicion de codigo en pipelines de CI/CD: los benchmarks base de SWE Verified (61,1 avg@3) y SWE Pro (44,6 avg@3) indican capacidad para resolver incidencias de repositorio; puede integrarse en herramientas que consumen una API compatible con OpenAI.
- Automatizacion de tareas de terminal y ofimatica: los resultados de Terminal Bench 2.1 (37,1 avg@1) y OfficeQA (19,5 avg@1) permiten plantear bots que ejecutan comandos e interpretan documentos.
- Analisis de documentos largos: los 256K tokens de contexto son utiles para resumir o consultar contratos, manuales tecnicos o libros de codigo extensos en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de 6-8 GB de VRAM y permiten prototipado offline sin infraestructura de servidor.

## Benchmarks y rendimiento

Los siguientes resultados estan copiados del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y corresponden a metricas previas a la cuantizacion y a la especializacion de AmphionLive. No se han publicado resultados especificos para la version GGUF.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

## Requisitos de hardware

- VRAM estimada para inferencia con 8,95B de parametros en Q4_K_M: aproximadamente 5,5-6,5 GB incluyendo overhead de contexto.
- VRAM estimada en Q5_K_M: aproximadamente 6,5-7,5 GB.
- VRAM estimada en Q6_K: aproximadamente 7,5-8,5 GB.
- VRAM estimada en Q8_0: aproximadamente 9,5-10,5 GB.
- GPU recomendadas para produccion: A100 40GB, H100, L40S o RTX A6000; para un solo usuario con contexto moderado basta con una RTX 4070, RTX 4080, RTX 4090 o equivalentes con 8-24 GB.
- Cabe en GPU de consumo: si, desde GPUs con 6-8 GB en Q4_K_M y 10-12 GB en Q8_0; con contexto muy largo (superior a 32K tokens) la cache KV reduce el margen disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con GGUF (vLLM solo con backend compatible).
- Latencia y throughput estimados: no disponible de forma oficial; como referencia general para un modelo denso de 9B en Q4_K_M, una RTX 4090 suele producir entre 40 y 80 tokens por segundo en generacion, pero no se han publicado cifras verificadas para este repositorio.
- El contexto de 262.144 tokens requiere cuantizacion de cache KV o reduccion efectiva en la mayoria de configuraciones domesticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B (GGUF) | 8,95B | 262.144 | Apache 2.0 | GGUF en Hugging Face | Especializado en voice-control y tool calling |
| Qwen3.5-9B | 9B | no disponible en la fuente | Apache 2.0 | Hugging Face | Referencia base de los benchmarks; ligeramente inferior en SWE Pro y AutomationBench |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible en la fuente | no disponible | Hugging Face | Origen de la destilacion; SFT de AmphionLive se aplica sobre el |
| AmphionLive-VoiceControl-9B-i1-GGUF | 8,95B | 262.144 | Apache 2.0 | GGUF en Hugging Face | Variante con cuantizacion iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5 y de datos de destilacion conviene auditar respuestas en dominios sensibles.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B; la ventana de 256K no elimina el riesgo en tareas factuales sin recuperacion externa.
- Limitacion de idioma: el repositorio no declara idiomas soportados; se desaconseja asumir buen rendimiento en castellano sin evaluacion previa.
- Contexto largo: los 262.144 tokens declarados no garantizan calidad uniforme en todo el rango; la atencion suele degradarse en tramos muy extensos y el consumo de VRAM crece con la cache KV.
- Capacidades multimodales: la plantilla contiene marcadores de imagen, audio y video, pero la ficha se publica como `text-generation`; no se garantiza que los GGUF procesen entradas no textuales.
- Licencia Apache 2.0: permite uso comercial con atribucion; conviene revisar tambien la licencia del modelo base y del lineage MiMo por si impusieran condiciones adicionales no recogidas en este repositorio.
- Produccion: los benchmarks disponibles son del modelo previo a la cuantizacion y al ajuste de AmphionLive; no hay mediciones oficiales del impacto de Q4_K_M/Q5_K_M/Q6_K/Q8_0 sobre dichas metricas.
- Repositorio: 31,4 GB para el conjunto de cuantizaciones; descargar solo el archivo GGUF necesario para la VRAM disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Modelo base AmphionLive: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Lineage XiaomiMiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
