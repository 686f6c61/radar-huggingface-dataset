# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario hletrd (con codigo de Xylolabs), disenada especificamente para ejecutarse en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer multimodal de 27.781 millones de parametros desarrollado por el equipo Qwen (Alibaba), y esta cuantizacion emplea formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b propios de la pila de software tt-metal/ttnn de Tenstorrent.

El problema que resuelve es la implantacion eficiente del modelo en hardware NPU de Tenstorrent, donde los formatos de cuantizacion convencionales (GPTQ, AWQ, GGUF) no son directamente utilizables. El autor empaqueta los pesos en formatos nativos de Tensix (bfloat4_b para atencion, DeltaNet y MLP; bfloat8_b para la cabeza LM) manteniendo el resto en bf16, lo que reduce el tamano del repositorio a 17,6 GB en el formato BFP4 y 30,9 GB en BFP8, frente a los ~55 GB del modelo en bf16.

La relevancia actual radica en que permite desplegar un modelo de 27B con capacidades de imagen-texto en aceleradores de Tenstorrent con una degradacion de calidad medida (KL medio de 0,02894 frente a BF16 en BFP4, y 0,00074 en BFP8), lo que lo hace atractivo para entornos de inferencia en hardware no-GPU. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, segun el modelo base Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para el resto de tensores |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json y pack_tensix.py) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.8-27B, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). La model card menciona explicitamente capas de atencion, capas DeltaNet y bloques MLP como las secciones cuantizadas, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (estado recurrente lineal) en determinadas capas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, mas alla de la referencia al informe tecnico Qwen3 (arXiv:2505.09388).

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en el proceso de cuantizacion: se emplea una tecnica de block floating point (BFP) adaptada a Tensix, donde cada bloque de valores comparte un exponente y los mantiene en formato bfloat4_b o bfloat8_b. El autor proporciona scripts (pack_tensix.py, verify_grid.py) para empaquetar las matrices en el formato nativo de ttnn y verificar la ida y vuelta de valores. La evaluacion de calidad se mide mediante divergencia KL frente al modelo en BF16 sobre posiciones de texto en ingles y coreano, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento y respuesta conversacional mediante plantilla de chat (apply_chat_template).
- Procesamiento multimodal: la model card cita evaluacion sobre articulos de Wikipedia y respuestas generadas, aunque no detalla tareas de vision especificas.
- Soporte multilingue limitado a lo evidenciado en la evaluacion (ingles y coreano); no se confirma cobertura adicional.
- Inferencia en hardware Tensix mediante ttnn y tt-metal, con precision configurable (baseline).
- Compatibilidad con Hugging Face Transformers para ejecucion en GPU/CPU (el ejemplo de uso carga el modelo con dtype bfloat16 y device_map auto).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para NPU Wormhole y Blackhole, por lo que encaja en entornos que ya operan con tt-metal y quieren servir un modelo de 27B sin GPU. Se usaria cargando la carpeta bfp4 o bfp8 y lanzando el demo text_demo.py de tt-metal.
- Inferencia multimodal en el borde: al ocupar 17,6 GB en BFP4, permite ejecutar tareas de imagen-texto en un unico dispositivo Tensix con memoria DRAM limitada, reduciendo coste frente a soluciones GPU equivalentes.
- Prototipado de investigacion en hardware abierto: investigadores que evaluan el rendimiento de formatos block floating point pueden usar este repositorio como referencia reproducible, con scripts de empaquetado y verificacion incluidos.
- Generacion de texto asistida en ingles y coreano: la evaluacion KL cubre ambos idiomas, lo que respalda su uso en aplicaciones de resumen o redaccion en esos mercados.
- Servicio de chat con contexto conversacional: el uso de apply_chat_template y la generacion con max_new_tokens permite integrarlo en asistentes multi-turno, siempre que se valide la longitud de contexto real del modelo base.
- Benchmarking de cuantizacion: comparar BFP4 frente a BFP8 y frente a Q4_K_M en terminos de KL permite decidir el formato segun tolerancia a degradacion, util para equipos que calibran pipelines de compresion.
- Educacion y demostraciones: el repositorio incluye ejemplos de ejecucion en Transformers y en Tensix, lo que facilita talleres sobre cuantizacion y NPU.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 (bfp4/) | 17,596 | 0,02894 | 16.240 |
| BFP8 (bfp8/) | 30,963 | 0,00074 | 4.094 |

La evaluacion BFP4 cubre cuatro textos (articulos de Wikipedia en ingles y coreano, y respuestas del propio modelo a una peticion de articulo enciclopedico) con secuencias de hasta 1.024 tokens por texto. La evaluacion BFP8 cubre WikiText-2 test y Wikipedia en coreano como texto plano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para BFP4 y 30,9 GB para BFP8 en el formato empaquetado; en bf16 el modelo base ronda los 55 GB.
- GPU recomendadas: no aplica de forma nativa, ya que el destino son NPU Tensix (Wormhole, Blackhole). Para ejecucion en GPU via Transformers se requiere al menos una A100 40 GB o H100 para bf16; una RTX 4090 (24 GB) no cabe en bf16 pero podria alojar BFP4 si se adapta el formato.
- Cabe en consumer GPU: BFP4 (17,6 GB) es teoricamente compatible con GPUs de 24 GB, aunque el formato esta pensado para Tensix y no para CUDA.
- Opciones de despliegue: tt-metal v0.81.1 con el demo models/demos/qwen38_27b_qb2; Hugging Face Transformers con device_map auto; la model card del modelo base menciona compatibilidad con vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 (este) | 27,78 B | no disponible | BFP4/BFP8 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | bf16 | Apache 2.0 | GPU/CPU via Transformers, vLLM, SGLang |
| Qwen3.8-27B-Tenstorrent-Tensix-BFP8 | 27,78 B | no disponible | BFP8 | Apache 2.0 | Tensix |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de tareas que permitan contrastar con modelos de otros fabricantes. La diferencia principal entre BFP4 y BFP8 es el tamano (17,6 frente a 30,9 GB) y la fidelidad (KL 0,02894 frente a 0,00074).

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible (KL 0,02894, 1,39 veces la referencia Q4_K_M); para aplicaciones sensibles a la fidelidad conviene usar BFP8.
- El formato esta disenado para Tensix; no es directamente compatible con CUDA, llama.cpp, Ollama ni vLLM sin conversion adicional.
- No se documentan sesgos conocidos, pero al derivar del modelo base Qwen3.8-27B hereda los sesgos de sus datos de entrenamiento, no detallados en la informacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en esta ficha.
- Cobertura idiomatica no confirmada mas alla de ingles y coreano en la evaluacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que los cambios estan listados en NOTICE y que los scripts pack_tensix.py y verify_grid.py son de Xylolabs bajo la misma licencia.
- El repositorio tiene 230 descargas y 0 likes, lo que sugiere adopcion temprana y poca validacion comunitaria.
- La fecha de creacion (2026-11-11) y actualizacion (2026-12-07) indican un proyecto reciente; conviene verificar la compatibilidad con la version actual de tt-metal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3: https://arxiv.org/abs/2505.09388
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix/blob/main/LICENSE
