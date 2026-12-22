# hashable/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parámetros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un modelo multimodal de entrada (texto, imagen y vídeo) y salida textual, construido sobre la arquitectura de Muse Glimmer 1.0, con un codificador de percepción dedicado de tipo ViT-G/14 de unos 1,8B de parámetros.

El modelo está orientado a flujos de trabajo agénticos y generación de código, con especial énfasis en el despliegue local eficiente. Frente a la versión 1.0 mantiene el mismo tamaño pero mejora las capacidades de codificación y agentes, reduce la longitud de las trazas de razonamiento y de las secuencias de llamadas a herramientas, amplía la ventana de contexto hasta más de 1 millón de tokens y acelera la inferencia local mediante destilación con conciencia de cuantización (QAD) y decodificación especulativa con borradores DFlash-2.

Su relevancia actual radica en que combina contexto ultralargo, multimodalidad nativa y esquemas de cuantización de 4 bits (NVFP4 e INT4) entrenados específicamente para hardware de consumo, lo que permite ejecutar un modelo de 30B en GPU Blackwell, Apple M5+ o GPUs AMD/Intel con requisitos de memoria muy reducidos respecto al BF16 completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante 2048, atencion con compuerta) |
| Parametros totales | ~29,6B (29.776.626.688 segun metadatos del Hub), incluyendo el codificador de vision |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (pesos completos), NVFP4 (1x16 bloques, escalas FP8 + escala tensorial FP32) e INT4 asimetrico (grupo 256, escalas y puntos cero FP16); variantes W4A16 para runtimes sin aceleracion nativa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 59,6 GB en BF16); se mencionan formatos GGUF (Q4_1 / Q8_0) para el codificador en el esquema INT4 |

Datos adicionales de arquitectura: dimension oculta 6656, 52 capas, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 aplicado solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen, corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, lo que reduce el coste computacional en contextos largos. La codificacion posicional RoPE (theta 500.000) se aplica unicamente en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y tamano de parche 14, con unos 1,8B de parametros, que procesa imagenes y video (hasta 4.096 tokens visuales por imagen).

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La innovacion tecnica destacada es la destilacion con conciencia de cuantizacion (QAD) aplicada desde el modelo BF16 para producir dos esquemas cuantizados (NVFP4 e INT4), cada uno acompanado de borradores de decodificacion especulativa DFlash-2 de unos 2,8B parametros y 5 capas, y de codificadores de percepcion con PTQ de precision mixta. Segun el autor, NVFP4 presenta una perdida media de precision del 1,3% frente al 2,0% de INT4.

## Capacidades

- Generacion de texto, razonamiento y codificacion, con mejora explicita en tareas de codigo complejas y flujos agenticos de multiples pasos.
- Razonamiento mas eficiente: trazas de razonamiento mas cortas y secuencias de llamadas a herramientas mas concisas que reducen el coste computacional.
- Soporte de tool calling / function calling, incluido en el motor muse-inference con soporte de multiples sesiones.
- Capacidades agénticas y de razonamiento multi-paso para tareas largas de programacion y automatizacion.
- Multimodalidad nativa de entrada: texto, imagen y video; salida exclusivamente textual.
- Contexto ultralargo de mas de 1M de tokens, reforzado con entrenamiento en contexto extendido.
- Inferencia local acelerada mediante decodificacion especulativa (DFlash-2) y cuantizacion de 4 bits.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en un IDE o CLI para completar, refactorizar y depurar codigo en repositorios grandes gracias a su ventana de 1M+ tokens, que permite cargar archivos y contexto de proyecto extensos sin truncar.
- Agentes de automatizacion multi-paso: con soporte de tool calling y trazas de razonamiento reducidas, es adecuado para pipelines que encadenan llamadas a APIs, ejecucion de comandos y verificacion de resultados con menor coste por tarea.
- Analisis de documentacion tecnica con imagenes: la entrada multimodal permite procesar diagramas de arquitectura, capturas de pantalla de errores o planos junto con texto para generar explicaciones o parches.
- Revision de codigo en CI/CD: puede desplegarse como servicio HTTP local (muse-inference) y conectarse a un pipeline para revisar diffs, detectar regresiones y sugerir correcciones antes del merge.
- Procesamiento de video para extraccion de informacion: la entrada de video con hasta 4.096 tokens visuales por imagen permite resumir tutoriales, registrar incidencias en grabaciones o generar descripciones estructuradas.
- Despliegue en estaciones de trabajo sin GPU de datacenter: gracias a las variantes NVFP4 e INT4 W4A16, puede ejecutarse en GPU Blackwell de consumo, Apple M5+ o GPUs AMD/Intel, habilitando asistentes privados con datos que no salen del equipo.
- Atencion al cliente tecnica multi-turno: el contexto de 1M+ tokens permite mantener historiales largos de conversacion y documentacion de producto simultaneamente en una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo informa de la perdida media de precision relativa de los esquemas cuantizados frente al BF16: 1,3% para NVFP4 y 2,0% para INT4.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 59,6 GB, por lo que la inferencia en precision completa requiere del orden de 60 GB o mas de memoria (pesos mas cache KV). No se proporciona una cifra oficial de VRAM.
- VRAM estimada en cuantizacion de 4 bits: no se proporciona cifra exacta; el autor indica que NVFP4 e INT4 tienen un consumo de memoria similar y que ambos esquemas estan pensados para despliegue local, lo que situa la huella de pesos en torno a una cuarta parte del BF16.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para el esquema NVFP4; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel y CPUs) para el esquema INT4. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun el autor, mediante las variantes cuantizadas y el motor muse-inference; no se especifica que modelos exactos de GPU de consumo.
- Opciones de despliegue: motor muse-inference (PyTorch, ExecuTorch y Helion, con servidor HTTP local, tool calling y multi-sesion); la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun no estaba disponible en el momento de publicacion y remite a una guia de inicio. Se mencionan formatos GGUF para el codificador en el esquema INT4. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El autor afirma aceleracion mediante decodificacion especulativa con DFlash-2 y mayor utilizacion de computo por fusion de kernels, sin cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el propio autor indica que Muse Glimmer 1.5 mantiene el tamano de Muse Glimmer 1.0 (30B) sin incrementarlo, mejorando capacidades agenticas, contexto y velocidad de inferencia local.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B | 1M+ | Texto, imagen, video (entrada) | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.0 | ~30B (segun el autor, mismo tamano) | No disponible | No disponible | No disponible | Coleccion Muse Glimmer 1.5 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al entrenarse con datos publicos, de terceros y de productos de Meta, cabe esperar sesgos derivados de esas fuentes.
- Riesgo de alucinacion: no se cuantifica; como en cualquier modelo generativo, existe riesgo en tareas de codigo y agentes, por lo que se recomienda verificacion de salidas en produccion.
- Limitaciones de contexto e idioma: la lista de idiomas soportados no esta disponible, lo que impide garantizar calidad multilingue fuera de los idiomas no especificados. Aunque el contexto supera 1M de tokens, el patron de atencion local con ventana de 2048 puede degradar la recuperacion de informacion muy distante en capas locales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se indican restricciones adicionales.
- Caveats para produccion: el soporte nativo en motores upstream no estaba disponible en el momento de publicacion, por lo que el despliegue depende de la guia y el motor muse-inference del autor. Los esquemas cuantizados introducen perdidas de precision medias del 1,3% (NVFP4) y 2,0% (INT4) frente al BF16, que pueden afectar a tareas sensibles. El codificador de percepcion en los esquemas cuantizados usa PTQ de precision mixta, distinto del QAD aplicado al LLM. El repo tiene solo 20 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hashable/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio (GETTING_STARTED.md): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
