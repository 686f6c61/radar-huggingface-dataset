# mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo base Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, publicado por el usuario mr-andrey-isachenko. Se trata de un derivado de la familia Qwen con arquitectura de mezcla de expertos (MoE), tal como indica el sufijo A3B (aproximadamente 3 mil millones de parametros activos por token) y la cifra 35B en el nombre. El modelo base ha sido sometido a un proceso de "abliteracion" (eliminacion de direcciones de rechazo) y de "unslop" (limpieza de respuestas genericas), tecnicas habituales en la comunidad para modificar el comportamiento de rechazo y el estilo de salida.

Este repositorio concreto no contiene los pesos originales, sino un conjunto de ficheros GGUF cuantizados con imatrix y pesos ponderados, orientados a inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles. El listado de cuantizaciones incluye desde IQ1_S e IQ2_XXS hasta Q6_K, pasando por Q2_K, Q3_K, Q4_K, Q5_K e IQ4_XS, lo que permite desplegar el modelo en un rango amplio de presupuestos de memoria.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantizacion practico para quien quiera ejecutar un MoE de gran tamano en hardware limitado; por otro, advierte de que los metadatos publicos del repositorio son incompletos (sin licencia declarada, sin idiomas, sin pipeline y sin descargas), por lo que cualquier uso en produccion exige verificar la procedencia y los terminos del modelo base antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A3B del nombre; detalles no disponibles |
| Parametros totales | 97.310.637 (dato del campo safetensors del repo; no coincide con el "35B" del nombre, ver advertencias) |
| Parametros activos | Aproximadamente 3B por token (inferido del sufijo A3B); no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix y pesos ponderados) |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo base. La unica informacion tecnica disponible es la relativa a la cuantizacion: se han generado cuantizaciones GGUF con imatrix (matriz de importancia) y pesos ponderados, con `quantize_version: 2` y `output_tensor_quantised: 1`, y con `convert_type: hf`, lo que indica que la conversion partio de pesos en formato Hugging Face. El etiquetado interno incluye la etiqueta `nicoboss`, probablemente asociada a la herramienta o al flujo de cuantizacion empleado.

El nombre del modelo sugiere una base Qwen de cuarta generacion con arquitectura MoE de aproximadamente 35B parametros totales y 3B activos, sometida a abliteracion (modificacion de pesos para reducir rechazos) y a un proceso "unslop" de limpieza de estilo. No obstante, no se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Todo ello debe considerarse no disponible a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen; sin confirmacion explicita en la model card.
- Razonamiento y conocimiento general, presumiblemente en linea con la familia Qwen; no verificado.
- Generacion de codigo y matematicas: capacidad esperable en un modelo de esta familia, pero no documentada en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking: no disponible.
- Vision o audio: no disponible; el repositorio solo contiene ficheros GGUF de texto segun los tags.
- Efecto de la abliteracion y el "unslop": se espera una reduccion de rechazos y un estilo menos generico, aunque el alcance exacto no esta documentado.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ2_XXS, IQ2_XS e IQ3_XXS permiten cargar el modelo en RAM del sistema con llama.cpp, util para prototipado y pruebas offline.
- Despliegue en GPU de consumo: las variantes Q4_K_M e IQ4_XS son las candidatas habituales para tarjetas con 8-16 GB de VRAM, siempre que el numero real de parametros activos y el contexto lo permitan.
- Experimentacion con alineacion y rechazo: al ser un modelo abliterado, sirve para estudiar como cambia el comportamiento ante prompts sensibles en comparacion con el modelo original, en entornos de investigacion controlados.
- Generacion de texto creativo y roleplay: el proceso "unslop" busca reducir respuestas genericas, lo que encaja en tareas de escritura asistida donde se quiere un estilo menos acartonado.
- Evaluacion de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir la degradacion de calidad entre IQ1_S y Q6_K en una misma tarea.
- Pipeline de cuantizacion reproducible: sirve como referencia para quien quiera replicar el flujo imatrix + weighted quants sobre otros modelos de la familia Qwen.
- Chat de asistencia tecnica offline: con contexto suficiente y una cuantizacion Q5_K_M o Q6_K, puede usarse en entornos aislados donde no se permite enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: depende de la cuantizacion. Con el dato de 97,3 millones de parametros del campo safetensors, las variantes Q4 rondarian los 60-80 MB, lo que contradice el nombre "35B"; con 35B parametros totales, Q4_K_M rondaria los 20-22 GB y Q6_K los 28-30 GB. No es posible dar cifras fiables sin resolver esta discrepancia.
- GPU recomendadas: para un MoE de 35B totales y 3B activos, una RTX 4090 (24 GB) podria alojar Q4_K_M completo; una A100 40/80 GB o H100 permitirian Q6_K y contextos largos. Para las variantes IQ2/IQ3 basta con 8-12 GB de VRAM o RAM del sistema.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones Q2-Q4, en tarjetas de 8 GB o mas, siempre que el offload de expertos a RAM sea aceptable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles. En un MoE con 3B activos, el throughput por token suele ser alto en comparacion con modelos densos del mismo tamano total, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF | 35B totales / ~3B activos (segun nombre); 97,3M segun safetensors | No disponible | No disponible | GGUF | Hugging Face, 0 descargas |
| Modelo base Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 35B totales / ~3B activos (segun nombre) | No disponible | No disponible | Safetensors (presumiblemente) | Hugging Face, autor mr-andrey-isachenko |
| Qwen3-30B-A3B (referencia de la familia) | 30,5B totales / 3,3B activos | 32K nativo, extensible | Apache 2.0 | Safetensors, GGUF | Amplia disponibilidad |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Safetensors, GGUF | Amplia disponibilidad |

La comparativa con Qwen3-30B-A3B y Mixtral 8x7B es orientativa: no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. La licencia del modelo base no esta declarada en el repositorio, lo que impide confirmar si permite uso comercial.

## Limitaciones y advertencias

- Discrepancia critica de parametros: el nombre indica 35B, pero el campo safetensors del repositorio declara 97.310.637 parametros. Es imprescindible verificar el modelo base antes de planificar el despliegue.
- Licencia no declarada: no se puede asumir uso comercial permitido. Hay que consultar el repositorio del modelo base de mr-andrey-isachenko.
- Modelo abliterado: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de respuestas a prompts sensibles o daninos; requiere filtros adicionales en produccion.
- Proceso "unslop" no documentado: no hay detalle sobre que comportamientos se han modificado ni como afecta a la fidelidad factual.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva (IQ1, IQ2) puede incrementarlo.
- Idiomas no declarados: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Contexto no disponible: no se conoce la ventana maxima ni si las cuantizaciones la preservan.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Procedencia: es una cuantizacion de terceros sobre un modelo ya modificado, lo que acumula dos capas de transformacion no auditadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Perfil del cuantizador: https://huggingface.co/mradermacher
