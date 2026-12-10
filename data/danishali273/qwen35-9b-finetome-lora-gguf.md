# Danishali273/qwen35-9b-finetome-lora-GGUF

## Resumen

qwen35-9b-finetome-lora-GGUF es un modelo de lenguaje y vision (vision-language model) derivado de Qwen3.5-9B, afinado mediante LoRA y convertido a formato GGUF por el usuario Danishali273 con la herramienta Unsloth. El repositorio publica dos artefactos: el modelo de lenguaje cuantizado en Q4_K_M y el proyector multimodal (mmproj) en F16, lo que permite su uso tanto en modo texto como multimodal a traves de llama.cpp.

El modelo cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta pensado para inferencia local en llama.cpp y llama-cpp. La model card es minima y no documenta el dataset de afinado, la licencia, los idiomas soportados ni resultados de evaluacion, por lo que la mayor parte de las especificaciones tecnicas deben considerarse no disponibles.

Su relevancia practica es limitada por el momento: el repositorio registra cero descargas y cero likes, fue creado en diciembre de 2026 y no incluye informacion sobre el proceso de entrenamiento ni sobre el rendimiento. Se trata, por tanto, de un artefacto experimental de un autor individual mas que de un modelo con validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B), con proyector multimodal para vision; detalles no disponibles |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y F16 (proyector mmproj) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 6,8 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen3.5-9B y que fue afinado con LoRA y convertido a GGUF mediante Unsloth. El repositorio incluye un proyector multimodal en F16 (F16-mmproj.gguf), lo que confirma que el modelo base incorpora capacidades de vision y que el artefacto esta preparado para inferencia multimodal con llama-mtmd-cli. No se detalla la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion) ni el diseno del adaptador de vision.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de afinado, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas. La unica referencia al proceso es la mencion generica a un entrenamiento "2x mas rapido" con Unsloth, que describe la herramienta y no el modelo. Tampoco se especifica si el LoRA se fusiono con los pesos base antes de la conversion a GGUF ni que hiperparametros se emplearon.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Procesamiento de imagenes y texto (vision-language model), con soporte de inferencia multimodal via llama-mtmd-cli.
- Compatibilidad con el formato de plantillas de chat de llama.cpp mediante el flag `--jinja`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking mode): no disponible.
- Capacidades de audio: no disponibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con infraestructura de inferencia compatible, sin mas detalle.

## Casos de uso

- Prototipado local de asistentes conversacionales: el GGUF Q4_K_M permite ejecutar un modelo de 9,2 B en hardware de consumo mediante llama.cpp, adecuado para pruebas de concepto de chat sin depender de APIs externas.
- Descripcion de imagenes en local: el artefacto mmproj en F16 habilita el uso de llama-mtmd-cli para tareas de captioning o respuesta a preguntas sobre imagenes en entornos sin conexion.
- Evaluacion de modelos afinados con LoRA: util para investigadores que quieran inspeccionar el efecto de un ajuste fino sobre Qwen3.5-9B comparando con el modelo base.
- Integracion en pipelines de llama.cpp: el formato GGUF y el flag `--jinja` facilitan su incorporacion en scripts existentes de generacion de texto o multimodal.
- Experimentacion con cuantizacion Q4_K_M: sirve para medir la perdida de calidad frente a pesos de mayor precision en tareas de vision y texto.
- Base para nuevos ajustes finos: al ser un modelo pequeno y en formato abierto, puede reutilizarse como punto de partida para adaptaciones con Unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de 9,2 B ocupa aproximadamente 5-6 GB; con overhead de contexto y el proyector mmproj F16, se recomienda un minimo de 8 GB de VRAM para texto y 10-12 GB para multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para uso en consumo; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para texto y 12 GB o mas para vision.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (previa importacion del GGUF), y servidores compatibles con llama.cpp. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| qwen35-9b-finetome-lora-GGUF | 9,2 B | no disponible | Si (mmproj) | no disponible | GGUF |
| Qwen3.5-9B (base) | 9,2 B | no disponible | Si | no disponible | safetensors, GGUF |
| Qwen2.5-VL-7B | 7 B | 32k (tipico) | Si | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B | 8 B | 128k | No | Llama 3.1 Community | safetensors, GGUF |

La comparativa con Qwen3.5-9B base es la mas directa, pero no se dispone de datos de evaluacion del afinamiento que permitan cuantificar diferencias. Frente a Qwen2.5-VL-7B y Llama 3.1 8B, el modelo aqui descrito carece de documentacion publica de rendimiento y de licencia clara, lo que limita la comparacion objetiva.

## Limitaciones y advertencias

- Ausencia total de informacion sobre el dataset de afinado: no se puede evaluar que sesgos o comportamientos especificos se han introducido.
- Riesgo de alucinacion no cuantificado; al ser un ajuste fino no documentado, puede degradar capacidades del modelo base.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion. Es imprescindible verificar la licencia del Qwen3.5-9B base antes de cualquier uso en produccion.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con documentos largos.
- Repositorio sin descargas ni validacion comunitaria: no hay evidencia externa de calidad ni de estabilidad.
- Solo se publican dos archivos (Q4_K_M y mmproj F16); no hay versiones en otras cuantizaciones ni pesos en safetensors.
- El flag `--jinja` es necesario para el formato de chat; sin el, el comportamiento conversacional puede ser incorrecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Danishali273/qwen35-9b-finetome-lora-GGUF
- Unsloth (herramienta de afinado y conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
