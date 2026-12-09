# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una compilacion cuantizada del modelo multimodal Jumping-Omni-Qwen4-35B-A3B-Uncensored, publicado por el usuario master-is-six. Se trata de una variante de la familia Qwen4 con arquitectura MoE (mezcla de expertos), pipeline image-text-to-text y un proceso de "abliteration" (eliminacion de mecanismos de rechazo) seguido de un post-entrenamiento multietapa. El modelo base declara 35B de parametros con 3B activos por token, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros totales en el repositorio cuantizado.

Esta version concreta aplica cuantizacion W4A16-INT4 en formato compressed-tensors (pack-quantized, group_size=32) sobre las proyecciones de los expertos, manteniendo en BF16 las partes criticas (torre de vision, atencion, SSM, routers, shared experts, embeddings y lm_head). Ademas incorpora una tabla FP8 E4M3 para el mecanismo PLE/Engram, disenable para offload a disco o RAM. El resultado ocupa 45,7 GB en el repositorio y unos 42,59 GiB en memoria total, con aproximadamente 22 GiB de pesos activos.

La relevancia practica es que permite servir un modelo multimodal MoE de gran tamano en hardware de consumo, como una RTX 5090 de 32 GB o dos RTX 3090/4090 de 24 GB en tensor-parallel 2, usando vLLM o SGLang con offload del Engram a NVMe. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con componentes Linear-Attn/SSM, shared experts, routers, hyper-connections y MTP; mecanismo Engram/PLE |
| Parametros totales | 56.823.261.843 (segun safetensors del repo cuantizado); el nombre del modelo indica 35B-A3B en el base |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16-INT4 (compressed-tensors, pack-quantized, group_size=32, busqueda de escalas BF16 con criterio MSE); FP8 E4M3 para tabla PLE/Engram; spine critico en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers, vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con 35B de parametros totales y 3B activos por token, segun su denominacion. Incorpora componentes poco habituales: capas de atencion lineal o SSM hibridas, shared experts, routers, hyper-connections y un modulo MTP (multi-token prediction) actualizado el 2026-12-07. El pipeline image-text-to-text implica una torre de vision que procesa imagenes junto con el texto. Ademas, el modelo declara un mecanismo Engram/PLE con tabla FP8 E4M3 que puede descargarse a disco o RAM.

El proceso de entrenamiento incluye, segun la model card, una "abliteration de baja distorsion optimizada" seguida de un "post-entrenamiento multietapa completo". No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se realizo sobre 31.488 proyecciones de expertos, con una verificacion de integridad que reporta un coseno minimo de dequantizacion de 0,995202, un RMSE relativo maximo de 0,09784 y cero valores NaN o Inf.

La innovacion tecnica principal de esta build es la separacion entre partes cuantizadas y partes en BF16: solo los expertos se cuantizan a INT4, mientras que atencion, SSM, routers, shared experts, torre de vision (333 de 333 modulos), embeddings y lm_head permanecen en BF16 para preservar la calidad. El offload del Engram a NVMe permite reducir la huella en VRAM.

## Capacidades

- Generacion de texto y razonamiento multietapa, con soporte de modo de pensamiento (etiquetas think) segun el modelo base.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Generacion de codigo y matematicas, propia de la familia Qwen.
- Soporte de tool calling y function calling, integrable en pipelines de agentes.
- Razonamiento multi-paso y uso de agentes, apoyado por el modulo MTP y el contexto del modelo base.
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- Variante "uncensored": el proceso de abliteration elimina los mecanismos de rechazo del modelo base, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla, fotos de productos o documentos escaneados junto con texto y mantener conversaciones multi-turno, aprovechando la torre de vision y el contexto del modelo base.
- Analisis de documentos e imagenes en back office: extraccion de datos de facturas, tickets o formularios mediante preguntas en lenguaje natural, con despliegue en una sola RTX 5090 usando offload del Engram.
- Asistente de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para revision de parches, generacion de tests y explicacion de errores, sirviendo el modelo con vLLM o SGLang.
- Agentes autonomos de investigacion: razonamiento multi-paso con llamadas a herramientas y navegacion web, apoyado en el modulo MTP y en la capacidad de function calling.
- Prototipado de investigación en alineacion y seguridad: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin rechazo y comparar con el base alineado.
- Despliegue en laboratorio con hardware de consumo: dos RTX 3090 o 4090 en TP=2 permiten servir el modelo cuantizado para experimentos de vision-lenguaje sin acceso a clústeres.
- Generacion de contenido creativo sin filtros: redaccion de ficcion, guiones o material divulgativo donde el modelo base rechazaria ciertos temas, con la advertencia de revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la integridad de la cuantizacion: coseno minimo de dequantizacion de 0,995202, RMSE relativo maximo de 0,09784 y cero NaN/Inf en 31.488 proyecciones de expertos.

## Requisitos de hardware

- VRAM estimada: unos 42,59 GiB en total, de los cuales aproximadamente 22 GiB son pesos activos y 20,5 GiB corresponden a la tabla FP8 Engram/PLE, que puede descargarse a NVMe o RAM.
- GPU recomendadas: 1x RTX 5090 (32 GB) o 1x RTX PRO 6000 con offload del Engram; 2x RTX 3090 o 2x RTX 4090 (24 GB) en tensor-parallel 2.
- Cabe en GPU de consumo: si, en RTX 5090 o en parejas de RTX 3090/4090, siempre con `--engram-config '{"disk_offload": true}'`.
- Opciones de despliegue: vLLM y SGLang (soporte nativo de compressed-tensors y del flag de Engram); transformers como libreria de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | Hugging Face, vLLM, SGLang |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (base) | 35B / 3B activos | no disponible | Apache 2.0 (segun este repo) | Hugging Face |
| Modelos Qwen4 MoE multimodales oficiales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina los rechazos del modelo base: puede generar contenido inapropiado, ofensivo o peligroso sin filtro, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion INT4 en los expertos, aunque la verificacion reporta coseno minimo de 0,995202.
- La cuantizacion W4A16 puede degradar tareas sensibles a precision numerica, como matematicas complejas o codigo de bajo nivel.
- El offload del Engram a NVMe introduce latencia dependiente del almacenamiento; no se han publicado cifras de throughput.
- No se detallan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o de contexto largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original de Qwen4: conviene validar la integridad de los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas sectoriales o de plataforma.
- El nombre del modelo indica 35B-A3B mientras que los safetensors reportan 56,8B totales; la discrepancia debe tenerse en cuenta al planificar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
