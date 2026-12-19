# empiriolabsai/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse Glimmer 1.5 30B NVFP4 es la variante cuantizada en NVFP4 del modelo multimodal Muse Glimmer 1.5, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. Se trata de un transformer causal denso de aproximadamente 29.600 millones de parámetros (incluyendo un codificador de percepción ViT-G/14 de unos 1.800 millones) con soporte nativo de entradas de texto, imagen y vídeo y salida de texto. Esta ficha corresponde a un espejo no modificado (mirror) publicado por empiriolabsai del repositorio original `meta-models/Muse-Glimmer-1.5-30B-NVFP4`.

El modelo está orientado a flujos de trabajo agénticos y generación de código, con énfasis en despliegue local eficiente. Frente a la versión 1.0 mantiene el mismo tamaño, pero mejora las capacidades de agente y código, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, y amplía el contexto hasta más de 1 millón de tokens. La cuantización NVFP4 se obtiene mediante destilación con conciencia de cuantización (QAD) desde el modelo BF16, e incluye un encoder de percepción con cuantización post-entrenamiento (PTQ) en precisión mixta y un drafter DFlash-2 para decodificación especulativa.

La relevancia de esta variante concreta es que reduce el peso del modelo a un formato de 4 bits con bloques de 16 elementos y escalas FP8, pensado para los Tensor Cores NVFP4 nativos de las GPU NVIDIA Blackwell, lo que facilita la inferencia local de un modelo de 30B con contexto muy largo y capacidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (QAD) para pesos del LLM; encoder de percepcion en PTQ mixto W4A16 NVFP4 + MXFP8; drafter DFlash-2 en W4A16 NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint ModelOpt), etiqueta 8-bit en metadatos |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), hasta 4.096 tokens visuales por imagen, corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un encoder de percepcion dedicado. El LLM utiliza un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 y una capa global, lo que reduce el coste computacional del contexto largo; la codificacion posicional RoPE (theta = 500.000) se aplica solo en las capas locales. La atencion con compuerta y la relacion GQA 16:1 (32 cabezas Q, 2 KV) son las innovaciones estructurales principales del bloque de atencion. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536, con patch de 14, que procesa imagen y video.

El entrenamiento parte de datos multimodales de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La cuantizacion NVFP4 se obtiene mediante destilacion con conciencia de cuantizacion (QAD) desde el modelo BF16, con pesos en bloques 1x16, escalas de bloque FP8 y escala tensorial FP32; las activaciones NVFP4 se aplican solo en capas FFN, mientras que las proyecciones de atencion y el lm_head permanecen en BF16. La cache KV global usa NVFP4 sin escala global y la local permanece en BF16. Se acompaña de un drafter DFlash-2 de ~2,8B y 5 capas para decodificacion especulativa.

## Capacidades

- Generacion de texto con razonamiento y modo de traza de pensamiento (etiquetas think).
- Generacion de codigo y tareas de programacion complejas, con enfasis en flujos agénticos.
- Soporte de tool calling y function calling con secuencias de llamadas mas concisas que la version 1.0.
- Razonamiento multi-paso y ejecucion de tareas agénticas de largo alcance.
- Comprension multimodal: entrada de texto, imagen y video; salida de texto.
- Manejo de contexto muy largo (1M+ tokens) para sesiones prolongadas de codigo y agentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante el drafter DFlash-2 para acelerar la inferencia local.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede mantener sesiones de refactorizacion o depuracion sobre repositorios completos gracias a su contexto de 1M+ tokens y su soporte de tool calling, lo que permite leer, editar y verificar multiples archivos en una sola traza.
- Asistentes de desarrollo integrados en IDE: con 29,6B de parametros y cuantizacion NVFP4, puede ejecutarse en estaciones de trabajo con GPU Blackwell, ofreciendo autocompletado, explicacion de codigo y generacion de tests con latencia local.
- Automatizacion de pipelines CI/CD: el modelo puede analizar logs, proponer parches y ejecutar llamadas a herramientas de build o test dentro de un bucle agéntico con contexto largo para trazas de error extensas.
- Analisis de documentos tecnicos con imagenes: la entrada multimodal permite extraer informacion de diagramas de arquitectura, capturas de pantalla de errores o documentacion escaneada y combinarla con texto para responder preguntas.
- Procesamiento de video para soporte tecnico: el encoder ViT-G/14 admite video como entrada, util para resumir grabaciones de sesiones, tutoriales o demos de producto y generar documentacion a partir de ellas.
- Atencion al cliente tecnica multi-turno: la ventana de 1M+ tokens permite conservar historiales largos de conversacion y tickets previos sin truncar, manteniendo coherencia en interacciones prolongadas.
- Generacion de codigo en produccion con verificacion: el soporte de tool calling permite integrar el modelo en pipelines que compilan, ejecutan tests y corrigen errores de forma iterativa antes de abrir un pull request.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la variante NVFP4 presenta una perdida media de precision del 1,3% frente al modelo de precision completa, mientras que la variante INT4 presenta un 2,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB en disco con pesos NVFP4; se requiere ademas memoria para cache KV (global en NVFP4, local en BF16) y para el encoder de percepcion, por lo que el consumo real de VRAM sera superior al tamano de los pesos.
- GPU recomendadas: NVIDIA Blackwell (serie B200/GB200 y similares) con Tensor Cores NVFP4 nativos para aprovechar la aceleracion; en hardware sin NVFP4 nativo puede servirse en W4A16 con activaciones BF16/FP16.
- Cabe en GPU de consumo: si, en GPU Blackwell de gama alta; en GPU pre-Blackwell el rendimiento sera menor al no disponer de aceleracion NVFP4 nativa.
- Opciones de despliegue: la model card remite a una guia de inicio temporal (GETTING_STARTED.md) hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa; no se detallan motores concretos como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible; la model card menciona aceleracion mediante decodificacion especulativa con el drafter DFlash-2, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face (espejo de meta-models) |
| Muse Glimmer 1.5 30B INT4 | ~29,6B | 1M+ | Texto, imagen, video | Apache 2.0 | Hugging Face (coleccion Muse Glimmer 1.5) |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada. La unica comparacion documentada es interna a la familia: NVFP4 frente a INT4, con una perdida media de precision de 1,3% frente a 2,0% respectivamente respecto al modelo BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos de productos y servicios de Meta y de terceros, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM de 30B, puede generar contenido incorrecto, especialmente en tareas de codigo o hechos recientes posteriores al corte de conocimiento (2026-02-28).
- Limitaciones de contexto o idioma: el contexto es de 1M+ tokens, pero el rendimiento en el extremo superior de la ventana no esta cuantificado; los idiomas soportados no estan listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el espejo conserva la licencia original.
- Caveat de produccion: esta variante NVFP4 esta pensada para GPU NVIDIA Blackwell con Tensor Cores NVFP4; en hardware sin esa aceleracion se sirve en W4A16 con posible degradacion de rendimiento. Ademas, el soporte nativo en motores upstream es temporalmente limitado y requiere seguir la guia de inicio del repositorio original.
- Este repositorio es un espejo no modificado de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`; cualquier actualizacion o correccion debe buscarse en el repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/empiriolabsai/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Articulo sobre el encoder de percepcion: https://arxiv.org/abs/2504.13181
- Articulo sobre cuantizacion de cache KV: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
