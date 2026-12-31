# ggufvault/Qwen3.5-2B-GGUF

## Resumen

Qwen3.5-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen3.5-2B de Qwen (Alibaba), publicada por el usuario ggufvault. El repositorio ofrece los pesos originales convertidos con llama.cpp a cuatro cuantizaciones estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M), junto con el proyector multimodal (`mmproj`) necesario para el procesamiento de imagen y video. El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con 2,27B de parametros y pipeline `image-text-to-text`.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de ~2B parametros en equipos de consumo, mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, sin GPU de datacenter. Al estar bajo licencia Apache 2.0, puede integrarse en productos comerciales sin restricciones de atribucion mas alla de las habituales de la licencia.

El repo ocupa 7,3 GB e incluye plantilla de chat ChatML compatible con modo thinking y tool calling, con 3.458 descargas acumuladas desde su creacion el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 2,27B segun model card; 1.942.653.248 en metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF aparte |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + mmproj (proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, derivado a su vez de Qwen/Qwen3.5-2B-Base, con arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto, imagenes y video (segun la plantilla Jinja, con tokens `<|image_pad|>` y `<|video_pad|>`). La model card no detalla el numero de capas, dimension de atencion ni datos de entrenamiento del modelo original. No se indica si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion.

La cuantizacion se realizo con llama.cpp en modalidad estatica (K-quants). Para la calibracion se uso el corpus `bartowski_v6` Hybrid (chat + tool + code + CoT), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40 --chunk 512` (~20.480 tokens de calibracion). El repo incluye la plantilla de chat ChatML de Qwen (7.755 caracteres), con soporte de bloque `<tools>` y de llamadas `<tool_call>`, y etiquetas think para modo razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagen y video (pipeline `image-text-to-text`, tokens de vision y video en la plantilla).
- Tool calling y function calling mediante el bloque `<tools>` y `<tool_call>` con JSON.
- Modo thinking (razonamiento extendido) segun la plantilla ChatML configurada como Thinking-Ready.
- Capacidades de codigo y matematicas parcialmente reflejadas en el corpus de calibracion (Python y GSM8K), aunque no hay evaluacion publicada que las cuantifique.
- Compatible con entornos de agentes que requieran ciclo de herramientas y multiples pasos, gracias al formato de tool calling.

## Casos de uso

- Atencion al cliente en local: el modelo gestiona conversaciones multi-turno con ChatML y puede integrarse en un chatbot con techo de contexto razonable para uso en CPU o GPU modesta, sin enviar datos a la nube.
- Descripcion de imagenes y accesibilidad: con el proyector `mmproj` puede generar descripciones de imagenes en aplicaciones de lectura asistida o generacion de alt-text en CMS.
- Analisis de video en aplicaciones ligeras: la plantilla admite tokens de video, util para resumenes breves o clasificacion de clips cortos en herramientas de escritorio.
- Asistente de codigo embebido en IDE: el modelo soporta tool calling y plantilla con chat; puede invocarse localmente para autocompletado o explicacion de fragmentos, reduciendo dependencia de APIs externas.
- Agentes con herramientas en automatizacion personal: su formato `<tool_call>` permite orquestar consultas a APIs, bases de datos o scripts desde LM Studio u Ollama.
- Clasificacion y extraccion de informacion multimodal: para pipelines que reciben PDF escaneados o capturas, el modelo puede devolver texto estructurado combinando vision y salidas en formato JSON.
- Prototipado rapido de asistentes conversacionales con razonamiento intermedio: el modo thinking permite ver cadenas de razonamiento en aplicaciones de investigacion o educacion.
- Integracion en Open WebUI o Jan como modelo local por defecto en equipos de desarrollo con 8-16 GB de RAM/VRAM, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta generica `eval-results`, pero no incluye tablas de MMLU, HumanEval, GSM8K u otros indicadores.

## Requisitos de hardware

- VRAM aproximada para inferencia (2,27B parametros):
  - Q8_0: ~2,4-2,6 GB (pesos) + overhead de contexto y proyector multimodal; entorno de 4-5 GB.
  - Q6_K: ~1,9-2,1 GB; entorno de 3-4 GB.
  - Q5_K_M: ~1,6-1,8 GB; entorno de 3 GB.
  - Q4_K_M: ~1,3-1,5 GB; entorno de 2,5-3 GB. Es la opcion tipica para equipos modestos.
- GPU recomendadas: sistemas con GPU consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 4070, Apple Silicon M1/M2/M3 con 8-16 GB de memoria unificada) son suficientes para Q4_K_M a Q8_0 con contexto corto. En A100/H100 el modelo queda infrautilizado salvo por concurrencia.
- Cabe en GPU de consumo: si, con Q4_K_M/Q5_K_M en GPUs de 4-6 GB o superiores; Q8_0 requiere al menos ~6 GB para dejar margen al contexto y al `mmproj`.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; transformers tambien es compatible porque el repo declara `transformers` como libreria. El codigo llama.cpp estandar soporta la carga de `mmproj` para vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| Qwen3.5-2B-GGUF (este repo) | 2,27B | No disponible | Texto + vision + video | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3.5-2B (original) | 2,27B | No disponible | Texto + vision + video | Apache 2.0 | Pesos originales |
| ggufvault/Qwen3.5-2B-i1-GGUF | 2,27B | No disponible | Texto + vision + video | Apache 2.0 | Si (IQ4_NL, IQ4_XS, IQ3_M) |
| Alternativas 2-3B multimodales (Gemma, Phi, SmolVLM) | ~2-3B | No disponible en esta ficha | Texto + imagen | Diversas | Parcial |

No se dispone de datos comparativos adicionales en la informacion de busqueda; las cifras de benchmarks comparativos estan marcadas como no disponibles.

## Limitaciones y advertencias

- Modelo de 2,27B parametros: el conocimiento factual y el razonamiento complejo son limitados frente a modelos de 7B o superiores; riesgo alto de alucinaciones en temas especializados.
- Sin datos publicados de contexto maximo en la model card; hay que consultar la ficha del modelo original Qwen/Qwen3.5-2B para fijar la longitud de ventana real.
- Idiomas soportados no documentados en esta model card; si se necesita multilingue conviene verificar con el modelo base.
- Documentacion ausente de sesgos, seguridad o filtros de contenido; no se indica alineacion, por lo que en produccion se recomienda moderar salidas.
- Las cuantizaciones Q5_K_M y Q4_K_M degradan calidad frente a Q8_0 en tareas de tool calling estructurado y vision; realizar validacion especifica antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el proyector multimodal y el codigo de inferencia pueden tener condiciones adicionales segun el proyecto que los integre.
- El repo pesa 7,3 GB e incluye varias cuantizaciones; descargar solo el archivo GGUF necesario y el `mmproj` correspondiente.
- No hay garantia de reproducibilidad de benchmarks ni de soporte del autor; el repo es una cuantizacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base sin alinear: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repo GGUF i1 (cuantizaciones IQ): https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
