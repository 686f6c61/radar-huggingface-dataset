# j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ8e-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8e-MTP es una cuantizacion mixta de precision en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. La publica el usuario j4n4 en Hugging Face y esta pensada para ejecucion en hardware Apple Silicon mediante la libreria MLX y la herramienta oMLX. El checkpoint conserva el backbone de lenguaje de 35B parametros totales con 3B activos en arquitectura MoE, la tabla de embeddings n-gram PLE, el codificador de vision y la cabeza de prediccion multi-token (MTP).

El modelo resuelve el problema de desplegar un modelo multimodal de gran tamano en equipos con memoria unificada limitada, aplicando una cuantizacion por capas con busqueda de recorte ponderada e imatrix. El resultado es un checkpoint de 56,823B parametros logicos con un coste efectivo de 8,736 bits por peso, que ocupa 62,05 GB en disco y puede reducirse a 39,01 GB con la funcion SSD N-gram Offload de oMLX.

Es relevante ahora porque combina tres tendencias: cuantizacion avanzada para Apple Silicon, modelos MoE con atencion eficiente y variantes "abliterated/uncensored" que eliminan el alineamiento de rechazo. La licencia Apache 2.0 heredada del modelo original facilita su uso comercial, aunque la naturaleza sin censura introduce riesgos que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision, tabla n-gram PLE y cabeza MTP |
| Parametros totales | 56,823B logicos (35,038B backbone + 20,480B n-gram + 0,447B vision + 0,859B MTP) |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e mixta: Affine 8-bit grupo 64, Affine 8-bit grupo 32 (n-gram), Affine 8-bit grupo 128, BF16; bpw efectivo 8,736 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere trust_remote_code |
| Tamano del repo | 20,2 GB (pesos en memoria: 62,05 GB; con SSD offload: 39,01 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, a la que se anaden tres componentes: un codificador de vision de 0,447B parametros que habilita la modalidad image-text-to-text, una tabla de embeddings n-gram PLE de 20,480B parametros y una cabeza de prediccion multi-token (MTP) de 0,859B. Esta ultima permite decodificacion especulativa nativa, acelerando la generacion al predecir varios tokens por paso.

La cuantizacion oQ8e se realizo con oMLX v0.8.5 mediante cuantizacion en streaming con `preserve_mtp=True`. El proceso mide la sensibilidad de cada capa sobre los pesos BF16 originales y asigna bits por capa, aplicando una matriz de importancia (1024 muestras x 512 tokens, `oqe_code_multilingual`) con busqueda de recorte ponderada y refit por minimos cuadrados ponderados. Los tensores no cuantizados, escalas y sesgos se almacenan en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el backbone MoE de 35B/3B activos.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Generacion de codigo y matematicas (heredadas del modelo Qwen base, sin datos de benchmark disponibles).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Multilingue: no disponible.
- Variante sin censura (abliterated/uncensored): responde sin los rechazos tipicos del alineamiento original.
- Requiere trust_remote_code para el tokenizador y el procesador de chat.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint esta disenado para MLX y oMLX, de modo que un Mac Studio con 64 GB o mas puede cargar los pesos en memoria (62,05 GB) o reducir la huella a 39,01 GB activando SSD N-gram Offload.
- Analisis de documentos con imagenes: el codificador de vision permite procesar capturas, diagramas o formularios junto con texto en un mismo prompt, util para extraccion de datos de facturas o tickets.
- Generacion de codigo asistida en local: con 3B parametros activos por token, la latencia es contenida y permite integrar el modelo en editores o pipelines de CI/CD sin depender de la nube.
- Prototipado de agentes conversacionales sin restricciones de contenido: la variante uncensored es adecuada para investigacion sobre seguridad, red teaming y analisis de respuestas del modelo sin filtros.
- Investigacion sobre cuantizacion: sirve como referencia practica de la tecnica oQ8e e imatrix para estudiar el impacto de la cuantizacion mixta en calidad y memoria.
- Traduccion y redaccion multimodal: combinando texto e imagenes en el prompt se pueden generar descripciones, resumenes o traducciones de contenido visual.
- Despliegue en entornos air-gapped: al ser un checkpoint local con licencia Apache 2.0, puede ejecutarse en infraestructura sin conexion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 62,05 GB con la tabla n-gram en memoria; 39,01 GB con SSD N-gram Offload activado; la cache KV y los buffers de ejecucion se suman a estas cifras.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 64 GB para el modo completo; 48 GB podria ser insuficiente sin offload.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta (M2/M3/M4 Max y Ultra); no esta pensado para GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: MLX y oMLX (con ajuste `qwen4_ple_ssd_offload`); requiere trust_remote_code activado.
- Latencia y throughput: no disponibles; la cabeza MTP deberia mejorar la velocidad de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ8e-MTP | 56,8B logicos / 3B activos | no disponible | Apache 2.0 | MLX safetensors | Cuantizacion oQ8e, MTP, vision, uncensored |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, uncensored |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original alineado |

## Limitaciones y advertencias

- Al estar "abliterated/uncensored", se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion a 8 bits puede agravar ligeramente las perdidas de precision.
- Requiere trust_remote_code, lo que implica ejecutar codigo Python del repositorio (tokenizador y procesador); conviene auditar los ficheros `tokenization_qwen4.py`, `processing_qwen4.py` y `encoding_qwen4.py` antes de cargarlo.
- La huella de memoria es elevada (62 GB) y depende de hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin censura.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ8e-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
