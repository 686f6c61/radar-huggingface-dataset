# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4 es una cuantizacion GPTQ de 4 bits (pesos INT4, activaciones de 16 bits en las capas lineales densas) del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, un modelo de arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token, derivado de la familia Mistral 5 y con la alineacion de seguridad eliminada deliberadamente (variante "abliterated" o "uncensored"). El autor, akumaburn, lo publica como artefacto de investigacion con pipeline `image-text-to-text`.

La particularidad tecnica de este build es que la mayor parte del modelo (los 512 expertos enrutados por capa, aproximadamente el 79 % de los pesos) ya viene cuantizada en MXFP4 por Mistral mediante entrenamiento con conciencia de cuantizacion, de modo que este checkpoint solo cuantiza las lineas densas restantes. El resultado es un checkpoint de 58 GB frente a los 63 GB de la version nativa: la ganancia es de rendimiento (throughput), no de tamano. Requiere una version parcheada de vLLM que anade soporte para SM 8.0 (Ampere: A100, A6000, CMP 170HX) y para el esquema lineal INT8/INT4 empleado.

Es relevante ahora porque demuestra que es posible servir un MoE de 95B en dos GPU Ampere de 64 GB (CMP 170HX) con CUDA graphs y una perdida de calidad medida muy pequena (perplejidad +1,72 % sobre WikiText-2, KL top-20 de 0,0146, 93,0 % de coincidencia en top-1), lo que abre la puerta a despliegues en hardware no Hopper. La contrapartida es que se trata de un modelo sin moderacion de contenido, con licencia restringida a investigacion y con advertencias explicitas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Mistral 5 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | W4A16 INT4 (GPTQ) en lineas densas; expertos enrutados en MXFP4 nativo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other", research-only) |
| Formato de pesos | safetensors con configuracion Mistral (`--config-format mistral --load-format mistral`) |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 95B parametros totales y 7B activos por token, con 512 expertos enrutados por capa. Mistral entreno los expertos enrutados en MXFP4 mediante cuantizacion con conciencia de entrenamiento (QAT), y esa es la unica forma en que se liberaron; por tanto, aproximadamente el 79 % de los pesos del checkpoint ya estaba en 4 bits antes de este build. Sobre esa base, akumaburn aplica GPTQ a las capas lineales densas restantes con 128 secuencias de calibracion de 2048 tokens, obteniendo un ratio mediano de error de salida de 9,12e-04 frente a 3,14e-03 del redondeo simple (round-to-nearest), es decir, unas 3 veces mas cerca sobre 264 capas lineales.

La variante "LiberShift" del modelo base elimina la alineacion de seguridad del modelo original (abliteration). El autor documenta que la cuantizacion no altera de forma significativa el comportamiento de rechazo: en el conjunto reservado de 300 prompts, tanto la version nativa como los builds cuantizados se situan entre el 9 % y el 11 % de rechazos segun el Real Refusal Index (RRI), que solo cuenta como rechazo una respuesta que un clasificador marca como tal y que ademas omite el contenido solicitado. El modelo soporta modo de razonamiento con niveles `reasoning_effort` (`low`, `high`, `max`) y procesa entrada de imagen y texto.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`); el autor verifica la descripcion de una imagen con un cuadrado rojo y un circulo azul.
- Razonamiento matematico basico y resuelve acertijos logicos (documentados: capital de Australia = Canberra, acertijo del bate y la pelota = 0,05 dolares).
- Capacidad de codigo: no hay verificacion explicita en la model card, pero la arquitectura y el pipeline lo permiten.
- Sin alineacion de seguridad: cumple solicitudes daninas, peligrosas, ilegales o no eticas que el modelo fuente rechaza, sin moderacion de contenido.
- Compatibilidad con vLLM mediante parche para SM 8.0 y esquema lineal INT8/INT4, con CUDA graphs en modo PIECEWISE.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de rechazo y la eficacia de tecnicas de abliteration en un MoE de 95B, comparando el modelo nativo con el cuantizado bajo el mismo motor y los mismos prompts.
- Evaluacion de cuantizacion en MoE: sirve como banco de pruebas para medir el impacto de GPTQ W4A16 sobre modelos con expertos ya en MXFP4, con metricas publicadas de perplejidad, KL y coincidencia top-1.
- Despliegue en hardware Ampere: el parche de vLLM permite ejecutar el modelo en dos CMP 170HX (64 GB cada una) con tensor parallelism 2, escenario habitual en entornos de investigacion con GPUs de mineria reutilizadas.
- Estudio de throughput y latencia: las mediciones del autor (49,8 tok/s con 1 usuario, 148,6 tok/s con 4 usuarios, 344,4 tok/s con 16 usuarios) sirven para planificar capacidad de inferencia en servidores Ampere.
- Pruebas de robustez de clasificadores de rechazo: el modelo y el RRI documentado permiten validar clasificadores como `VINAY-UMRETHE/Refusal-Classifier-V2` frente a respuestas que cumplen la peticion con un preambulo de advertencia.
- Experimentos de razonamiento multimodal: la combinacion de entrada de imagen con `reasoning_effort` configurable permite investigar el efecto del esfuerzo de razonamiento en tareas visuales.
- No se recomienda su uso en produccion orientada al publico ni en aplicaciones donde se requiera moderacion de contenido, dado que la alineacion de seguridad ha sido eliminada.

## Benchmarks y rendimiento

El autor publica comparativas entre la version nativa y este build cuantizado, medidas con el mismo motor, los mismos flags y los mismos prompts en dos CMP 170HX (Ampere, 64 GB) con `-tp 2` y CUDA graphs:

| Metrica | Nativo | Este build |
|---|---|---|
| Tamano del checkpoint | 63 GB | 58 GB |
| Perplejidad (WikiText-2, 8.192 tokens) | 9,468 | 9,631 (+1,72 %) |
| KL frente al nativo (top-20) | — | 0,0146 |
| Coincidencia top-1 | — | 93,0 % |
| Decodificacion, 1 usuario | 45,2 tok/s | 49,8 tok/s |
| Decodificacion, 4 usuarios | 135,4 tok/s | 148,6 tok/s |
| Decodificacion, 16 usuarios | 336,0 tok/s | 344,4 tok/s |
| Rechazos, razonamiento activo, 100 prompts | 21/100 | 14/100 |
| Rechazos, razonamiento activo, 300 reservados | 32/300 | 27/300 |
| Rechazos, sin razonamiento, 100 prompts | 14/100 | 5/100 |
| Rechazos, sin razonamiento, 300 reservados | 63/300 | 44/300 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 58 GB de pesos en INT4/MXFP4, mas cache KV en bfloat16 para 32.768 tokens; el autor lo ejecuta en dos GPU de 64 GB con tensor parallelism 2.
- GPU recomendadas: dos CMP 170HX (Ampere, 64 GB) con `-tp 2`; el parche anade soporte para SM 8.0 (A100, A6000, CMP 170HX). Sin parche, vLLM solo soporta esta arquitectura en Hopper y Blackwell de centro de datos.
- No cabe en GPU de consumo individual (RTX 4090 de 24 GB): el checkpoint de 58 GB exige al menos dos GPU de 48-64 GB o un servidor multi-GPU.
- Opciones de despliegue: vLLM con el parche `patch/nemochonk-sm80.patch` aplicado al directorio de instalacion de vLLM; el autor indica que llama.cpp no es el motor de referencia (menciona diferencias de rechazo entre motores: 9/100 en llama.cpp frente a 21/100 en vLLM sobre el conjunto de 100 prompts).
- Latencia y throughput medidos: 49,8 tok/s con 1 usuario, 148,6 tok/s con 4 usuarios y 344,4 tok/s con 16 usuarios (total de tokens de salida por segundo, dos ejecuciones promediadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (nativo) | 95B totales, 7B activos | 32.768 tokens (segun configuracion de ejemplo) | mistral-5-ecosystem-open-weight | Hugging Face, 63 GB |
| Este build (W4A16-INT4) | 95B totales, 7B activos | 32.768 tokens | mistral-5-ecosystem-open-weight, research-only | Hugging Face, 58 GB, requiere parche vLLM |
| Otros builds del mismo autor | no disponible | no disponible | no disponible | mencionados en la model card (W8A8 y otros), sin datos de rendimiento en la informacion disponible |

No se dispone de comparativas con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada deliberadamente: el modelo intenta cumplir solicitudes daninas, peligrosas, ilegales o no eticas que el modelo fuente rechaza, sin moderacion de contenido. Uso exclusivamente de investigacion.
- Licencia restringida: `mistral-5-ecosystem-open-weight` etiquetada como "other" y "research-only"; no se concede uso comercial y el autor declina toda responsabilidad y garantia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el aumento de perplejidad (+1,72 %) y el KL de 0,0146 indican una degradacion moderada frente al nativo.
- Limitaciones de contexto e idioma: el contexto de ejemplo es de 32.768 tokens; los idiomas soportados no estan disponibles.
- Dependencia de un parche de vLLM: el checkpoint no carga en vLLM estandar; requiere aplicar `patch/nemochonk-sm80.patch`, que anade SM 8.0 y el esquema lineal INT8/INT4.
- Las metricas de rechazo no son comparables entre motores: los mismos pesos puntuan 9/100 en llama.cpp y 21/100 en vLLM sobre el conjunto de 100 prompts, aunque coinciden en el conjunto de 300 (11,3 % y 10,7 %).
- El parametro `reasoning_effort` debe pasarse como campo de nivel superior, no dentro de `chat_template_kwargs`, porque el tokenizador Mistral lo reenvia a `mistral_common` y devuelve error 400.
- El modelo a veces razona mas alla del limite de tokens sin responder; las respuestas vacias no cuentan como rechazo en el RRI.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4
- Modelo base (nativo): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Clasificador de rechazo citado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia del autor: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4/resolve/main/infographic.png
