# ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-i1-GGUF es una version cuantizada en formato GGUF del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con 9.41 mil millones de parametros, derivado de la linea Qwen3.5 (arquitectura Qwen3_5ForConditionalGeneration) y destilado por Xiaomi MiMo con supervision fine-tuning orientada a tareas agenticas, codigo y uso de herramientas.

El modelo resuelve el problema de desplegar localmente un modelo de 9B con capacidades de vision, razonamiento y tool calling sobre hardware de consumo, mediante cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp e iMatrix (calibracion ponderada). La relevancia actual radica en que permite ejecutar un modelo multimodal de casi 9.000 millones de parametros en GPUs consumer y en entornos como Ollama, LM Studio o llama.cpp, con licencia MIT, lo que facilita su adopcion en proyectos comerciales y de investigacion.

El repositorio ocupa 12.3 GB e incluye pesos cuantizados y el proyector multimodal (mmproj) necesario para el procesamiento de imagenes. La plantilla de chat es ChatML compatible con modo thinking y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9.41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo separado ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B |
| Linea upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 3.915 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Defaults de generacion | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repo | 12.3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa texto e imagen (y, segun la plantilla Jinja embebida, tambien audio y video mediante tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|mimo_audio_start|>`, `<|audio_pad|>`, `<|video_pad|>`). El modelo original fue destilado por Xiaomi MiMo a partir de la linea Qwen3.5-9B, con supervision fine-tuning (SFT) y enfasis en capacidades agenticas, codigo y tool use, segun las etiquetas del repositorio.

La cuantizacion i1-GGUF se realizo con llama.cpp usando iMatrix (calibracion ponderada) y un perfil de proteccion de tensores (`sota_protect`). El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original, la composicion exacta del dataset de destilacion ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector mmproj incluido en el repositorio.
- Soporte de video y audio a nivel de plantilla de chat (tokens `<|video_pad|>` y `<|audio_pad|>`), aunque la informacion disponible no detalla el alcance real de estas modalidades.
- Tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt.
- Capacidades agenticas y razonamiento multi-paso, segun las etiquetas `agentic` y `tool-use`.
- Modo thinking mediante plantilla ChatML thinking-ready (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos, segun las etiquetas `code` y el corpus de calibracion (gsm8k, instrucciones de codigo Python).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede invocar herramientas (consultas a bases de datos, gestion de pedidos) mediante el formato `<tool_call>` integrado en el prompt.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con mmproj, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en local.
- Generacion de codigo asistida en IDE: el modelo esta destilado con enfasis en codigo y tool use, por lo que puede integrarse en asistentes de programacion que ejecutan comandos o consultan documentacion via function calling.
- Agentes autonomos de varios pasos: las etiquetas `agentic` y `tool-use` indican que el modelo esta preparado para planificar y encadenar llamadas a herramientas en flujos de automatizacion.
- Razonamiento matematico y resolucion de problemas: el corpus de calibracion incluye gsm8k y el modelo soporta modo thinking, adecuado para tareas de calculo paso a paso.
- Despliegue en estaciones de trabajo sin GPU dedicada o con GPU consumer: las cuantizaciones IQ4_NL e IQ4_XS permiten ejecutar el modelo en Ollama, LM Studio o llama.cpp en equipos de 8-16 GB de VRAM.
- Prototipado de aplicaciones multimodales con licencia permisiva: al ser MIT, puede usarse en productos comerciales internos sin restricciones de licencia copyleft.
- Clasificacion y extraccion de informacion de imagenes en pipelines locales: util en entornos con requisitos de privacidad donde no se puede enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la metodologia de calibracion (corpus `bartowski_v6`, 20.480 tokens, `--chunks 40`, `--chunk 512`) y los parametros de generacion por defecto, pero no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) para esta cuantizacion ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_NL o IQ4_XS, el peso de los parametros ronda los 4,5-5,5 GB; sumando el proyector mmproj y el contexto KV, se estima un uso total de 6-8 GB de VRAM para contextos moderados. El dato exacto no esta disponible en la informacion proporcionada.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para ejecucion comoda; A100/H100 no son necesarias para esta cuantizacion, aunque pueden usarse.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas de VRAM usando IQ4_NL/IQ4_XS; en GPUs de 6 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card); el repositorio tambien indica compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-i1-GGUF (este) | 9.41B | no disponible | Texto + imagen (mmproj), plantilla con audio/video | MIT | GGUF en Hugging Face |
| ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF | 9.41B | no disponible | Texto + imagen | MIT | GGUF K-quants en Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9.41B | no disponible | Texto + imagen | MIT | Pesos originales en Hugging Face |
| Qwen/Qwen3.5-9B (upstream) | ~9B | no disponible | Texto (linea upstream) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la diferencia principal entre el modelo base y esta ficha es el formato (GGUF cuantizado con iMatrix frente a pesos originales) y el runtime objetivo (llama.cpp/Ollama frente a transformers).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen3.5 y de un corpus de calibracion predominantemente en ingles (OpenHermes, gsm8k), es previsible un sesgo hacia el ingles, aunque no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 9B destilado, puede generar contenido plausible pero incorrecto, especialmente en tareas de codigo y matematicas fuera de dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan disponibles. La plantilla incluye tokens para audio y video, pero no hay evidencia de que el modelo los procese realmente en esta cuantizacion.
- Restricciones de licencia: MIT, permisiva para uso comercial; aun asi, conviene verificar la licencia del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y de Qwen3.5-9B, ya que la informacion disponible no detalla posibles condiciones adicionales del upstream.
- Caveats para produccion: las cuantizaciones IQ4_NL e IQ4_XS introducen perdida de precision frente a los pesos originales; para tareas sensibles se recomienda validar contra el modelo base. El repositorio es una cuantizacion de terceros (ggufvault), no oficial de Xiaomi MiMo, por lo que no hay garantia de soporte ni de actualizaciones. La calibracion se hizo con solo ~20.480 tokens, lo que puede afectar la calidad en dominios no representados en el corpus.
- El repositorio tiene 796 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-i1-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Linea upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
