# komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8

## Resumen

Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8 es una cuantizacion EXL3 (ExLlamaV3) realizada por el usuario komeijishiki sobre el modelo base nokeepai/Qwen4-35B-A3B-Unbound v1.4, que a su vez es un fine-tune completo de Qwen/Qwen4-35B-A3B. El modelo original es un Mixture of Experts (MoE) multimodal de 35B parametros totales con 3B activos, complementado con una tabla N-gram de 20B parametros, orientado a generacion texto-imagen-a-texto.

La variante "Unbound" elimina los rechazos (refusals) directamente en los pesos, de modo que el modelo no aplica politicas de negacion aprendidas durante el alineamiento. Esta cuantizacion conserva ese comportamiento y reduce el peso de los expertos enrutados a una media de 4,55 bits por peso (bpw), manteniendo atencion, expertos compartidos, embeddings, lm_head y torre de vision en 8 bits.

Es relevante para desarrolladores que quieran desplegar un MoE multimodal de gran tamano en GPUs de consumo o servidores con VRAM limitada, con una reduccion de tamano significativa respecto a los pesos originales y sin perder la capacidad de vision. El repositorio ocupa 43,3 GB e incluye la tabla N-gram completa en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con atencion GDN / QSA / indexer y tabla N-gram |
| Parametros totales | 35B (MoE) + 20B (N-gram); 11.220.776.576 parametros en los pesos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: expertos enrutados a 4,55 bpw (16 capas a 5 bits, resto a 4 bits), atencion/shared experts/embeddings/lm_head/vision a 8 bits, MTP a 6 bits, N-gram a 8 bits |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con 35B parametros totales y 3B activos por token. Incorpora mecanismos de atencion GDN (Gated Delta Network), QSA (Query-Selective Attention) y un indexer, ademas de una tabla N-gram de 20B parametros que actua como memoria estadistica de secuencias. La variante Unbound es un fine-tune completo del modelo original que elimina los refusals en los pesos.

La cuantizacion EXL3 se ha realizado con calibracion sobre 384 conversaciones generadas por el propio Unbound v1.4 y Hessians por experto ponderados por afinidad MoE (`-mae 0.01`). Las 16 capas de expertos mas sensibles a la cuantizacion se almacenan a 5 bits y el resto a 4 bits, logrando una media de 4,55 bpw en los expertos enrutados. Se incluye la tabla N-gram completa en 8 bits (19,37 GiB) y el modulo MTP (Multi-Token Prediction) a 6 bits.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text) con torre de vision en 8 bits.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4).
- Soporte de conversaciones multi-turno.
- Modo "Unbound": sin rechazos aprendidos en los pesos, responde a solicitudes que el modelo base rechazaria.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Tabla N-gram de 20B parametros para modelado estadistico de secuencias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en GPU de consumo: la cuantizacion a 4,55 bpw reduce el peso de los expertos lo suficiente para ejecutar el modelo en GPUs de 24-48 GB con ExLlamaV3, manteniendo la torre de vision operativa para tareas de imagen-a-texto.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en ingles y chino, con la ventaja de un modelo de 35B parametros totales pero solo 3B activos por token.
- Generacion de codigo sin restricciones: para entornos de investigacion donde se necesita que el modelo no aplique rechazos, por ejemplo en generacion de exploits, analisis de seguridad o codigo ofensivo controlado.
- Chat multi-turno en ingles y chino: conversaciones largas con contexto gestionado por la atencion GDN/QSA y la tabla N-gram.
- Investigacion sobre alineamiento y seguridad: el modelo Unbound sirve como referencia para estudiar el efecto de eliminar refusals en los pesos y comparar con el modelo base alineado.
- Inferencia de alta velocidad en servidores: gracias a los 3B parametros activos y a la decodificacion especulativa con MTP, es adecuado para servicios con requisitos de latencia estrictos.
- Prototipado de aplicaciones multimodales: integracion en pipelines de vision-lenguaje con ExLlamaV3 como backend de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,3 GB en disco; en inferencia EXL3 el consumo de VRAM es aproximadamente el tamano de los pesos mas overhead, por lo que se estima en torno a 44-48 GB para cargar el modelo completo con la tabla N-gram.
- GPU recomendadas: A100 80GB, H100 80GB, RTX A6000 48GB, o configuraciones multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma completa; requeriria offloading o descartar la tabla N-gram.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3); no es compatible directamente con llama.cpp, Ollama ni vLLM sin conversion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-N20B-A3B-Unbound v1.4 (base) | 35B MoE + 20B N-gram, 3B activos | no disponible | Apache 2.0 | safetensors (full precision) | Modelo original sin cuantizar; mayor VRAM |
| Qwen4-35B-A3B (original) | 35B MoE, 3B activos | no disponible | Apache 2.0 | safetensors | Version alineada con refusals |
| Esta cuantizacion EXL3 | 35B MoE + 20B N-gram, 3B activos | no disponible | Apache 2.0 | safetensors EXL3 | 4,55 bpw en expertos, 8 bits en vision/atencion |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina los refusals en los pesos (variante Unbound), por lo que puede generar contenido que modelos alineados rechazarian; requiere supervision y filtros externos en produccion.
- Solo soporta ingles y chino; no hay soporte declarado de espanol.
- La cuantizacion a 4,55 bpw introduce perdida de precision respecto al modelo base en precision completa; el impacto exacto en calidad no esta cuantificado en la informacion disponible.
- Requiere ExLlamaV3 para la inferencia; no es portable a otros runtimes sin conversion.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin refusals puede implicar responsabilidades legales segun la jurisdiccion y el caso de uso.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay validacion comunitaria publica de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
