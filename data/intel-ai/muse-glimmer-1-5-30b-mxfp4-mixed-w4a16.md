# intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16

## Resumen

Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 es una version cuantizada en precision mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por intel-ai. La cuantizacion se ha generado con la herramienta AutoRound de Intel mediante redondeo RTN (round-to-nearest) y combina capas MXFP4 (W4A4 y W4A16, group_size 32) con capas MXFP8 (W8A8, group_size 32). El pipeline declarado es image-text-to-text, por lo que el modelo original integra un tower de vision y un modelo de lenguaje de 30.000 millones de parametros.

La relevancia de esta publicacion radica en que permite ejecutar un VLM de 30B con pesos de 4 bits en GPUs que, de otro modo, no podrian albergar el modelo en BF16, manteniendo una correspondencia modulo a modulo con la variante NVFP4 del modelo base. El repositorio ocupa 16,5 GB en safetensors y se distribuye con licencia Apache 2.0, heredada del modelo original.

Se trata de una publicacion reciente (creada el 21 de diciembre de 2026) con traccion muy limitada (81 descargas, 1 like) y dependiente de un build parcheado de vLLM, lo que condiciona su evaluacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de vision + modelo de lenguaje), segun el modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A4 (group_size 32), MXFP4 W4A16 (group_size 32), MXFP8 W8A8 (group_size 32); capas de normalizacion, biases y adaptadores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato compressed-tensors / llm_compressor) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base meta-models/Muse-Glimmer-1.5-30B, que combina un tower de vision con un modelo de lenguaje. La cuantizacion se ha realizado con AutoRound mediante redondeo RTN, sin reentrenamiento. El conjunto de modulos cuantizados coincide modulo a modulo con meta-models/Muse-Glimmer-1.5-30B-NVFP4: las capas NVFP4 se mapean a MXFP4 W4A4, las capas W4A16_NVFP4 se mapean a MXFP4 W4A16 con activaciones de 16 bits, y las capas MXFP8 se mantienen en MXFP8.

El detalle por modulo es el siguiente: las proyecciones de atencion del modelo de lenguaje, la primera proyeccion del MLP del tower de vision, el embedding y el lm_head se cuantizan en MXFP4 W4A16 (group_size 32); las proyecciones del MLP del modelo de lenguaje en MXFP4 W4A4; y las proyecciones de atencion del tower de vision junto con la segunda proyeccion del MLP del tower de vision en MXFP8 W8A8. Permanecen en BF16 el adaptador de vision, la proyeccion de vision, el patch embedding, el positional embedding, todas las capas de normalizacion y los biases. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de sus datos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational en la model card).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Soporte de razonamiento estructurado mediante el parser muse_glimmer de vLLM (flag --reasoning-parser muse_glimmer).
- Soporte de tool calling / function calling (flags --enable-auto-tool-choice y --tool-call-parser muse_glimmer en vLLM).
- Despliegue en endpoints compatibles (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio o thinking mode: no disponibles.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes junto con texto, lo que permite a un asistente virtual interpretar capturas de pantalla, facturas o fotografias enviadas por el usuario y responder en el mismo hilo conversacional.
- Document processing y extraccion de informacion: al combinar lectura de imagen y generacion de texto, puede transcribir documentos escaneados o formularios y estructurar la salida en JSON o tablas.
- Asistentes de codigo con soporte visual: integrado en vLLM con tool calling activado, puede recibir diagramas de arquitectura o capturas de errores y proponer parches o comandos ejecutables.
- Agentes automatizados con acceso a herramientas: el soporte de tool calling y el parser de razonamiento permiten orquestar pipelines multi-paso donde el modelo decide que herramienta invocar y encadena resultados.
- Control de calidad visual en fabricacion: con un despliegue en vLLM sobre GPU con BF16 o MXFP8 en las capas de vision, puede clasificar imagenes de linea de produccion y generar informes textuales de defectos.
- Investigacion academica en cuantizacion: sirve como referencia reproducible para comparar precision mixta MXFP4/MXFP8 frente a NVFP4 en tareas de vision-lenguaje, dado que el script de generacion con AutoRound esta documentado en la model card.
- Evaluacion de despliegues de bajo bitwidth: adecuado para probar el backend humming de kernels MXFP4 en vLLM antes de mover cargas a produccion, gracias a la configuracion de kernel documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de evaluacion con la columna MXFP4, pero sin valores numericos.

## Requisitos de hardware

- El repositorio ocupa 16,5 GB en safetensors, por lo que la inferencia en MXFP4 requiere al menos ese volumen de memoria para pesos, mas overhead de activaciones y KV cache.
- No se dispone de VRAM exacta ni de datos de latencia o throughput en la informacion proporcionada.
- El despliegue documentado se realiza exclusivamente con vLLM, sobre un build concreto (commit 250d3d485cbf17ef6c6a530dcb12b19eedef20b4) y con parches aplicados al codigo fuente.
- Dependencias requeridas: flashinfer-python==0.7.6.post1 y humming-kernels==0.1.20, lo que sugiere soporte optimizado para hardware NVIDIA moderno; no se detalla compatibilidad con GPUs consumer.
- No se documentan opciones de despliegue alternativas (llama.cpp, Ollama, TGI).
- Compatibilidad con GPU concretas (A100, H100, RTX 4090): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 | 30B | no disponible | MXFP4 W4A4/W4A16 + MXFP8 W8A8 | apache-2.0 | Requiere vLLM parcheado |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 | no disponible | Modelo base sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | no disponible | Variante NVFP4 con mapeo de modulos equivalente |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion veraz.
- Riesgo de sesgos y de generacion de contenido ofensivo o inapropiado heredado del modelo base y de sus datasets de ajuste; se recomienda realizar pruebas de seguridad antes de cualquier despliegue.
- La cuantizacion a 4 bits con RTN puede degradar la calidad en tareas sensibles; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El despliegue exige aplicar cuatro parches sobre el codigo de vLLM y fijar un commit concreto; las actualizaciones de vLLM pueden romper la compatibilidad.
- La seccion de evaluacion de la model card esta vacia, lo que impide validar el rendimiento declarado.
- No se especifican idiomas soportados ni longitud de contexto en la informacion disponible.
- La licencia Apache 2.0 no constituye asesoramiento legal; la propia model card recomienda consultar a un abogado antes de un uso comercial.
- El modelo base remite a la licencia original de meta-models/Muse-Glimmer-1.5-30B, no disponible en la informacion proporcionada; conviene verificarla antes de redistribuir.
- Publicacion con solo 81 descargas y un like: no existe validacion comunitaria extensa.
