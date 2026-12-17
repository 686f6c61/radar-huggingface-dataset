# boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt

## Resumen

Qwen3.8-Flash-Next OrcaRouter-Uncensored NVFP4 es una variante del modelo multimodal Qwen3.8-Flash-Next (arquitectura MoE, con ventana de contexto de 262.144 tokens) a la que OrcaRouter ha aplicado abliteration para eliminar el comportamiento de rechazo del modelo original. Sobre esa base, el usuario boyobob ha generado este paquete cuantizado en formato `.basalt`, un unico archivo autocontenido para el motor de inferencia Basalt.

El resultado es un modelo de tipo image-text-to-text con pesos de expertos enrutados en NVFP4, proyecciones densas en Q8_0 y componentes auxiliares (tokenizer, plantilla de chat, drafter MTP, proyector de vision) copiados del paquete oficial de Basalt. El archivo pesa 123,3 GiB y esta pensado para ejecutarse en GPU NVIDIA Blackwell con Basalt 0.2.0 o superior, incluyendo decodificacion especulativa y soporte completo de contexto de 262.144 tokens.

Su relevancia practica es acotada pero concreta: ofrece una ruta de despliegue local de un modelo MoE grande sin censura, con cuantizacion de 4 bits para expertos y 8 bits para pesos densos, y con metricas de rendimiento publicadas sobre una RTX 5090. La licencia `qwen-community-1.0` y la ausencia de salvaguardas obligan a anadir capas propias de moderacion antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con proyecciones GDN, hyper-connections y modulo de vision; transformer multimodal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (codigos NVFP4 + escalas UE4M3); proyecciones densas en Q8_0; router, normas, hyper-connections, indexer, PLE, embeddings y cabeza de salida en BF16/F32/Q8_0 segun componente |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | `.basalt` (formato version 2, archivo unico autocontenido) |
| Tamano del archivo | 123,3 GiB (132.367.748.918 bytes) |
| Repositorio | 264,0 GB |
| Libreria | basalt |
| Pipeline | image-text-to-text |
| Modelo base | orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 (revision `9c6f1345`) |
| Requisito de motor | Basalt 0.2.0 o superior; GPU NVIDIA Blackwell |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-Flash-Next: un transformer con mezcla de expertos (MoE) en el que los expertos enrutados se almacenan en NVFP4 (4 bits con escalas UE4M3) y las proyecciones densas (atencion, GDN y expertos compartidos) se guardan en Q8_0 tras convertir las FP8 E4M3 originales con escala BF16 por fila. El router, las normas, las hyper-connections, el indexer, la tabla PLE (N-gram), los embeddings y la cabeza de salida se conservan en BF16 o F32, con embeddings y cabeza en Q8_0. El paquete incluye un drafter MTP para decodificacion especulativa y un proyector de vision, ambos copiados byte a byte del paquete oficial de Basalt con verificacion SHA-256.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La innovacion tecnica destacable de este paquete concreto es la conversion a un unico archivo `.basalt` version 2, que permite cargar pesos, tokenizer, plantilla de chat, drafter MTP, copias de hyper-connection de 8 bits (`hc8`) y proyector de vision sin pasos intermedios. La variante `Uncensored` proviene de la abliteration aplicada por OrcaRouter, que elimina el comportamiento de rechazo del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de contexto largo: hasta 262.144 tokens.
- Decodificacion especulativa mediante drafter MTP integrado, con tasas de aceptacion de borradores del 68,6% al 98,0% segun el tipo de tarea.
- Soporte de entrada de imagen mediante proyector de vision con modo `dynamic`.
- Capacidad de cumplimiento sin rechazo (abliterated), lo que implica que responde a solicitudes que el modelo original rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE multimodal grande en una sola GPU consumer: con una RTX 5090 de 32 GB y 64 GB de RAM, el motor Basalt mantiene los expertos no residentes en memoria del sistema (`resident-budget-gib` de 43 GiB) y alcanza 277 t/s en decodificacion conversacional. Es adecuado para desarrolladores que quieren probar un modelo de 262K de contexto sin infraestructura de centro de datos.
- Generacion de codigo estructurado y salidas con formato fijo: la tasa de aceptacion de borradores del 98,0% en decodificacion estructurada y los 567 t/s medidos la hacen apta para pipelines que generan JSON, SQL o codigo con esquemas estrictos.
- Procesamiento de documentos largos con imagenes: la combinacion de ventana de 262.144 tokens y proyector de vision permite analizar informes, contratos o articulos con figuras en una sola pasada, sin trocear el contexto.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como objeto de estudio para medir como la eliminacion del comportamiento de rechazo afecta a la utilidad, la toxicidad y la tasa de alucinacion frente al modelo original.
- Evaluacion de cuantizacion NVFP4 frente a FP8/BF16: el paquete documenta que los pesos densos de 8 bits decodifican entre un 5% y un 10% mas lento que los de 6 bits del paquete oficial `NVFP4-DQ6_K`, lo que lo convierte en una referencia util para estudios de precision y rendimiento en Blackwell.
- Prototipado de asistentes sin filtros en entornos controlados: equipos que necesitan un modelo que no rechace solicitudes legitimas pero sensibles (por ejemplo, analisis de seguridad ofensiva o redaccion de contenido medico) pueden desplegarlo con capas propias de moderacion.
- Servidor de inferencia OpenAI-compatible: Basalt expone un servidor HTTP en el puerto 8080 con alias configurable, lo que facilita integrarlo como backend en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del motor `basalt-bench` con `--seed 7`, KV int8 y `--resident-budget-gib 43`, sobre RTX 5090 a 600 W, Ryzen Threadripper PRO 7965WX, 64 GB de RAM y Basalt 0.8.0 (build `bb70ebecd4`):

| Prueba | Este archivo | Borradores aceptados |
|---|---:|---:|
| Lectura de prompt, 16K tokens | 8.735 t/s | |
| Decodificacion, conversacion | 277 t/s | 71,7% |
| Decodificacion, estructurada | 567 t/s | 98,0% |
| Decodificacion, prosa | 286 t/s | 68,6% |

El autor advierte que se trata de una medicion de desarrollo, no de una cifra oficial de referencia.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el formato NVFP4 requiere esa generacion). No funciona en Ampere, Ada ni Hopper.
- VRAM: el archivo completo ocupa 123,3 GiB, por lo que no cabe integro en ninguna GPU consumer. Con la configuracion de ejemplo para una GPU de 32 GB, el motor mantiene residentes los expertos que caben en VRAM y el resto en RAM del sistema.
- RAM del sistema: el ejemplo del autor usa `resident-budget-gib` de 43 GiB sobre una maquina de 64 GB. Sin ese parametro, Basalt 0.8.0 limita los expertos en RAM al 45% del total, lo que en 64 GB deja unos 13 GiB de expertos leyendose desde SSD y reduce la lectura de prompts de 16K de ~8.700 t/s a ~1.400 t/s.
- GPU recomendadas: RTX 5090 (32 GB) con 64 GB de RAM es la configuracion medida. No se han publicado mediciones para A100, H100 ni otras GPU, y ademas no son compatibles con NVFP4.
- Opciones de despliegue: motor Basalt 0.2.0 o superior (`bin/basalt serve --config basalt_config.json`), con servidor HTTP en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con este formato.
- Latencia y throughput: 277 t/s en decodificacion conversacional, 567 t/s en estructurada, 286 t/s en prosa y 8.735 t/s de lectura de prompt de 16K tokens, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt | no disponible | 262.144 | 277-567 t/s en RTX 5090 (medicion del autor) | qwen-community-1.0 | Hugging Face, formato `.basalt` |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| jesdga/Qwen3.8-Flash-Next-Basalt (`NVFP4-DQ6_K`) | no disponible | 262.144 | ~5-10% mas rapido en decodificacion que este paquete | no disponible | Hugging Face, formato `.basalt` |
| Qwen3.8-Flash-Next original | no disponible | 262.144 | no disponible | qwen-community-1.0 | no disponible en la informacion proporcionada |

La comparativa se limita a las variantes de la misma familia Qwen3.8-Flash-Next que aparecen en la informacion proporcionada. No se dispone de datos de parametros, benchmarks ni licencias de los modelos alternativos mas alla de lo indicado.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: cumplira solicitudes que el Qwen3.8-Flash-Next original rechaza. El autor exige anadir capas propias de seguridad y moderacion antes de cualquier despliegue y respetar la legislacion aplicable.
- La licencia `qwen-community-1.0` impone condiciones de uso comunitario; deben revisarse antes de un uso comercial.
- Requiere hardware NVIDIA Blackwell y el motor Basalt 0.2.0 o superior; no es portable a otros motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- El rendimiento medido depende de mantener todos los expertos no residentes en RAM; con menos de 64 GB de RAM o sin `resident-budget-gib`, la lectura de prompts cae aproximadamente un 84% (de ~8.700 a ~1.400 t/s).
- Los pesos densos en Q8_0 decodifican entre un 5% y un 10% mas lento que los de 6 bits del paquete oficial `NVFP4-DQ6_K`, aunque el autor indica que estan mas cerca del modelo de precision completa.
- No se dispone de informacion sobre sesgos, tasa de alucinacion, idiomas soportados ni evaluaciones de seguridad del modelo base ni de la variante abliterated.
- El repositorio ocupa 264,0 GB, muy por encima del archivo unico de 123,3 GiB, lo que implica requisitos de almacenamiento considerables durante la descarga.
- El modelo tiene 29.477 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boyobob/Qwen3.8-Flash-Next-OrcaRouter-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-NVFP4
- Paquete oficial de Basalt: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Mediciones de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen38-flash-next.md#6-bit-dense-projections
