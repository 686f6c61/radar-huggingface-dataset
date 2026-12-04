# Chungulus/Qwen4-35B-A3B-Q6_K-GGUF

## Resumen

Qwen4-35B-A3B-Q6_K-GGUF es una cuantizacion en formato GGUF (tipo Q6_K) del modelo multimodal Qwen4-35B-A3B, publicado por el usuario Chungulus. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta disenado para tareas de image-text-to-text, es decir, acepta tanto texto como imagenes como entrada. Esta version cuantizada permite ejecutar el modelo con llama.cpp en hardware mas modesto que el que requeriria el modelo original en precision completa.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). El repositorio safetensors del modelo base declara 20.480.458.752 parametros reales, un dato que conviene contrastar con la nomenclatura comercial del modelo. La cuantizacion Q6_K reduce el peso a unos 51,5 GB repartidos en cinco shards, e incluye el embedding n-gram original de Qwen4 en un fichero aparte (ple-...-Q8_0.gguf) y un proyector multimodal separado (mmproj-...-F16.gguf) para el procesamiento de imagenes.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local del modelo multimodal Qwen4 en cuantizacion de alta calidad (6 bits), manteniendo la licencia Apache 2.0 del original. Al tratarse de una cuantizacion recien publicada, sin descargas ni valoraciones, y con informacion tecnica limitada en la model card, muchos datos de rendimiento y entrenamiento deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, segun nomenclatura del modelo base |
| Parametros totales | 20.480.458.752 (dato real del repo safetensors del modelo base); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (pesos principales), Q8_0 (embedding n-gram), F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 shards) mas ficheros auxiliares GGUF para embedding n-gram y mmproj |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal con arquitectura de mezcla de expertos, orientado a tareas image-text-to-text. La cuantizacion Q6_K se genero directamente desde el repositorio oficial de Qwen mediante llama.cpp (commit 59b7165). Un detalle tecnico destacable es que el GGUF conserva el embedding n-gram original de Qwen4 en un fichero independiente, lo que permite colocarlo en disco de forma separada y gestionar su carga de manera aislada del resto de pesos. El proyector multimodal (mmproj) se distribuye en F16 para preservar la calidad en el procesamiento de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. El autor indica que verifico las codificaciones de tensores, la estructura de ficheros y los digests SHA-256, y que una prueba corta de generacion de texto paso correctamente con llama.cpp.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Procesamiento de imagenes como entrada (pipeline image-text-to-text), con soporte de preguntas y descripciones sobre imagenes mediante el proyector mmproj.
- Modo de razonamiento configurable: la model card muestra el flag `--reasoning off`, lo que indica que el modelo base incorpora etiquetas think para razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Uso de embedding n-gram propio de Qwen4, conservado en la cuantizacion.

## Casos de uso

- Despliegue local de un modelo multimodal: gracias a la cuantizacion Q6_K y al formato GGUF, se puede ejecutar en estaciones de trabajo con llama.cpp sin depender de servicios en la nube, manteniendo buena fidelidad respecto al modelo original.
- Descripcion y analisis de imagenes en local: usando `--mmproj` con el proyector F16, el modelo puede responder preguntas sobre imagenes cargadas desde disco, util para catalogacion de fotos o extraccion de informacion visual.
- Prototipado de asistentes multimodal: la combinacion de entrada de texto e imagen permite construir demos de asistentes que interpretan capturas, diagramas o documentos escaneados.
- Investigacion sobre cuantizacion: el repositorio sirve como referencia para estudiar el impacto de Q6_K en un modelo MoE multimodal con embedding n-gram separado.
- Generacion de texto con razonamiento controlado: el flag `--reasoning off` permite alternar entre respuestas directas y respuestas con etiquetas think, adecuado para tareas donde se quiere evitar cadenas de razonamiento largas.
- Entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de licencias copyleft o de uso limitado.
- Pruebas de integracion en pipelines de llama.cpp: util para validar el soporte de shards multiples y ficheros auxiliares en herramientas basadas en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 51,5 GB, por lo que la inferencia completa requiere del orden de 52-56 GB de memoria (VRAM o RAM unificada) para cargar los pesos Q6_K mas el proyector y el embedding n-gram.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU de 48 GB en adelante. Una RTX 4090 (24 GB) no puede alojar el modelo completo en VRAM.
- Cabe en GPU de consumo: no en una sola GPU de consumo; seria necesario repartir entre varias GPU o usar RAM del sistema con offloading parcial.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension herramientas compatibles con GGUF como Ollama o interfaces basadas en llama.cpp. vLLM y TGI no son la via natural para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q6_K-GGUF (este) | 20,48B reales, ~3B activos | no disponible | Apache 2.0 | GGUF Q6_K | Cuantizacion multimodal con mmproj y embedding n-gram separado |
| Qwen4-35B-A3B (original) | 20,48B reales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base en precision completa |
| Otras cuantizaciones del mismo base | 20,48B reales, ~3B activos | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q5_K_M, etc.) | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas para esta cuantizacion.
- La cuantizacion Q6_K puede introducir pequenas perdidas de calidad respecto al modelo en precision completa, especialmente en tareas sensibles.
- Longitud de contexto e idiomas soportados no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card y el fichero LICENSE del modelo base para condiciones adicionales.
- El repositorio no tiene descargas ni valoraciones, por lo que no hay evidencia de la comunidad sobre su funcionamiento en produccion.
- Requiere gestionar varios ficheros (shards, embedding n-gram y mmproj) y pasar los flags correctos en llama.cpp; una configuracion incorrecta puede degradar la calidad o impedir la carga.
- El dato de parametros reales (20,48B) difiere de la nomenclatura comercial (35B); conviene verificar el consumo real de memoria antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
