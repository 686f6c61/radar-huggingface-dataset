# eyes-ml/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es la variante cuantizada en NVFP4 del modelo multimodal Muse Glimmer 1.5, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros (incluyendo un encoder de percepcion ViT-G/14 de unos 1,8B) disenado para flujos de trabajo agenticos y generacion de codigo, con enfasis en el despliegue local eficiente. Esta version concreta ha sido cuantizada mediante quantization-aware distillation (QAD) con ModelOpt y esta pensada para GPUs NVIDIA Blackwell con Tensor Cores NVFP4 nativos.

La relevancia de esta ficha radica en que combina tres elementos poco frecuentes en un mismo checkpoint: contexto de mas de 1 millon de tokens, entrada multimodal nativa (texto, imagen y video) y un esquema de cuantizacion de 4 bits con escalas FP8 por bloque que reduce el coste de memoria e inferencia manteniendo una perdida media de precision de aproximadamente el 1,3% frente al modelo BF16. Ademas, el modelo se acompana de un drafter DFlash-2 de unos 2,8B para decodificacion especulativa, lo que acelera la generacion en hardware de consumo compatible.

El checkpoint esta publicado bajo licencia Apache 2.0 en el repositorio eyes-ml/Muse-Glimmer-1.5-30B-NVFP4, con un tamano de repo de 17,4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense Causal Transformer con Perception Encoder (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo encoder de vision de ~1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (1x16 bloques, escalas FP8 por bloque + escala tensorial FP32); activaciones NVFP4 solo en capas FFN; KV cache global NVFP4, local BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt) |

Datos adicionales de arquitectura: hidden dimension 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con gate, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo 4.096 tokens visuales por imagen. Knowledge cutoff: 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con atencion hibrida de ventana deslizante y capas globales intercaladas en patron 3:1, lo que permite manejar contextos de mas de un millon de tokens con coste computacional controlado en las capas locales. La atencion usa GQA con ratio 16:1 (32 cabezas de query frente a 2 de key/value) y gate en la atencion, una tecnica que modula la contribucion de las proyecciones de atencion. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch size 14, integrado como modulo de percepcion dedicado para imagenes y video.

El entrenamiento combina datos multimodales de fuentes publicas, datos de terceros e informacion de productos de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La cuantizacion NVFP4 se obtiene mediante quantization-aware distillation (QAD) desde el modelo BF16, un proceso que recupera precision en baja precision durante el entrenamiento en lugar de aplicar solo post-training quantization. El checkpoint incluye ademas un drafter DFlash-2 de ~2,8B, 5 capas y QAT W4A16 para decodificacion especulativa, y un encoder de percepcion PTQ en precision mixta (W4A16 NVFP4 en la proyeccion up del MLP y MXFP8 en atencion y proyeccion down). El modelo se distribuye junto al motor muse-inference, basado en PyTorch, ExecuTorch y Helion, que expone un servidor HTTP local.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas, con trazas de razonamiento mas cortas que la version 1.0.
- Generacion y edicion de codigo, con soporte para tareas de programacion multi-paso.
- Razonamiento agentico multi-paso y uso de herramientas (tool calling / function calling), con secuencias de llamadas mas concisas.
- Entrada multimodal nativa: imagen y video (hasta 4.096 tokens visuales por imagen), salida solo texto.
- Contexto largo de mas de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido, para acelerar la inferencia local.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de programacion en local: el modelo puede integrarse en un IDE o CLI para autocompletar, refactorizar y explicar codigo en repositorios grandes gracias a su contexto de 1M+ tokens, que permite cargar varios ficheros y el historial de conversacion en una sola ventana.
- Agentes autonomos de desarrollo: con tool calling y razonamiento multi-paso, el modelo puede ejecutar bucles de planificacion, escritura de codigo, ejecucion de tests y correccion de errores en pipelines de CI/CD, reduciendo el numero de pasos intermedios gracias a sus trazas de razonamiento mas concisas.
- Analisis de imagenes y video en flujos de trabajo tecnicos: la entrada multimodal nativa permite procesar capturas de pantalla, diagramas de arquitectura o grabaciones de video para extraer informacion estructurada, diagnosticar errores visuales o resumir contenido audiovisual.
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto largo y adjuntos de imagen (capturas de error, fotos de producto), manteniendo el hilo de la conversacion durante sesiones extensas.
- Procesamiento de documentacion tecnica extensa: con 1M+ tokens de contexto, es adecuado para resumir, buscar y responder preguntas sobre manuales, especificaciones o bases de codigo completas sin fragmentacion adicional.
- Despliegue en estaciones de trabajo con GPU Blackwell: la cuantizacion NVFP4 y el drafter DFlash-2 permiten servir el modelo en local con menor huella de memoria y mayor velocidad de generacion, lo que lo hace viable para equipos de desarrollo que no quieren depender de APIs en la nube.
- Generacion asistida en entornos con requisitos de privacidad: al ejecutarse en local con el motor muse-inference, los datos no salen de la maquina, lo que encaja en sectores regulados que necesitan procesar codigo o imagenes confidenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la perdida media de precision declarada por el autor: aproximadamente 1,3% para el esquema NVFP4 frente al modelo BF16, comparada con el 2,0% del esquema INT4 alternativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,4 GB en safetensors; con pesos NVFP4 de 4 bits y KV cache global tambien en NVFP4, la huella en GPU es sustancialmente menor que la del modelo BF16, aunque no se proporciona una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: NVIDIA Blackwell (Tensor Cores NVFP4 nativos) para aprovechar la aceleracion del esquema. En hardware sin NVFP4 nativo se puede servir en W4A16 con activaciones BF16/FP16, con menor rendimiento.
- Cabe en GPU de consumo: si, en GPUs NVIDIA Blackwell de gama alta; para GPUs de consumo anteriores (pre-Blackwell) seria necesario usar el esquema INT4 alternativo o W4A16.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch, Helion) con servidor HTTP local; el modelo tambien se distribuye en variantes INT4 y GGUF (Q4_1/Q8_0 para el encoder), lo que abre la puerta a llama.cpp y Ollama. vLLM y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible; el autor indica que la decodificacion especulativa con DFlash-2 acelera la inferencia en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Cuantizacion destacada |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B | 1M+ | Texto + imagen + video | Apache 2.0 | NVFP4 (QAD), drafter DFlash-2 |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Texto + imagen + video | Apache 2.0 | BF16 sin cuantizar |
| Muse-Glimmer-1.5-30B INT4 | ~29,6B | 1M+ | Texto + imagen + video | Apache 2.0 | INT4w/INT8a, perdida ~2,0% |

No se dispone de datos de benchmarks ni de comparativas frente a modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida media de precision de aproximadamente el 1,3% frente al modelo BF16; en tareas sensibles a la precision puede ser necesario validar el comportamiento antes de pasar a produccion.
- El esquema NVFP4 esta optimizado para GPUs NVIDIA Blackwell; en hardware sin Tensor Cores NVFP4 nativos se degrada a W4A16 con menor rendimiento.
- El modelo puede alucinar contenido, especialmente en tareas de razonamiento largo o con entradas visuales ambiguas; no se han publicado tasas de alucinacion.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar el rendimiento multilingue.
- El knowledge cutoff es 2026-02-28; el conocimiento sobre eventos posteriores es inexistente.
- El modelo solo genera texto como salida; no produce imagenes ni audio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de terceros citados en la model card.
- El soporte nativo en motores upstream (vLLM, TGI, llama.cpp) es temporalmente limitado segun la guia de inicio del autor; hasta que llegue el soporte nativo puede requerirse el motor muse-inference.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eyes-ml/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre KV cache NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
- Blog sobre quantization-aware training de NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
