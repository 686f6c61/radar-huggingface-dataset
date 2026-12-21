# intel-ai/Muse-Glimmer-1.5-30B-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-MXFP4 es una version cuantizada en precision mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, generada por Intel mediante la herramienta auto-round con el metodo RTN (round-to-nearest). El checkpoint combina capas en MXFP4 (W4A4, group_size 32) para las proyecciones de atencion y MLP del modelo de lenguaje, el embedding, el lm_head y la primera proyeccion MLP de la torre de vision, con capas en MXFP8 (W8A8, group_size 32) para las proyecciones de atencion y la segunda proyeccion MLP de la torre de vision. El resto de componentes (adaptador de vision, proyeccion de vision, patch embedding, positional embedding, normalizaciones y sesgos) se mantienen en BF16.

El modelo esta orientado a tareas image-text-to-text, es decir, procesamiento conjunto de imagenes y texto en conversaciones multi-turno. Su relevancia radica en que reduce el coste de memoria y computo del modelo base de 30.000 millones de parametros mediante formatos de punto flotante de bajo ancho de bit (MXFP4/MXFP8), disenados para acelerar la inferencia en hardware con soporte nativo de microescalado. La cuantizacion replica modulo a modulo el esquema del checkpoint NVFP4 del mismo modelo base, sustituyendo NVFP4 por MXFP4 y conservando MXFP8 donde corresponde.

El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 16,5 GB, y esta pensado para servirse con vLLM aplicando dos parches especificos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de vision con adaptador), segun la estructura de capas descrita en la model card |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (W4A4, group_size 32) y MXFP8 (W8A8, group_size 32) en precision mixta; capas residuales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, formato llm_compressor) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-models/Muse-Glimmer-1.5-30B, no un entrenamiento nuevo. La arquitectura subyacente es multimodal: un modelo de lenguaje con proyecciones de atencion y MLP, una torre de vision con proyecciones de atencion y MLP, un adaptador de vision, una proyeccion de vision, patch embedding y positional embedding. La cuantizacion se aplica de forma selectiva: las proyecciones de atencion y MLP del lenguaje, el embedding, el lm_head y la primera proyeccion MLP de la torre de vision pasan a MXFP4 con activaciones dinamicas MXFP4 (W4A4); las proyecciones de atencion y la segunda proyeccion MLP de la torre de vision pasan a MXFP8 (W8A8); y se excluyen de la cuantizacion el adaptador de vision, la proyeccion de vision, el patch embedding, el positional embedding, todas las capas de normalizacion y los sesgos, que permanecen en BF16.

El proceso de generacion se realiza con auto-round mediante RTN (round-to-nearest), con group_size 32, usando la opcion `--quant_nontext_module` para incluir modulos no textuales y una `layer_config` que asigna 8 bits MXFP a las proyecciones de atencion y a `mlp.fc2` de la torre de vision. El lm_head y el embed_tokens se cuantizaron por separado con el mismo kernel MXFP4 y se fusionaron en el checkpoint exportado. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de imagenes en un mismo pipeline (image-text-to-text).
- Conversacion multi-turno, segun la etiqueta `conversational` del repositorio.
- Soporte de tool calling y function calling en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`.
- Soporte de modo de razonamiento mediante `--reasoning-parser muse_glimmer` (parser de razonamiento especifico del modelo).
- Capacidades multilingues: no disponible.
- Capacidades de codigo, matematicas o agentes multi-paso: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistente multimodal conversacional: el modelo procesa imagenes y texto en la misma conversacion, por lo que puede gestionar sesiones multi-turno en las que el usuario adjunta capturas, documentos escaneados o fotos y pregunta sobre ellos, con el parser de razonamiento activado para respuestas con trazas de pensamiento.
- Analisis de documentos con imagen: extraccion y resumen de informacion de facturas, formularios o graficos en pipelines de back-office, aprovechando la torre de vision cuantizada en MXFP8 y el modelo de lenguaje en MXFP4 para reducir el coste de memoria frente al checkpoint BF16.
- Agentes con herramientas: integracion en flujos donde el modelo decide llamar a funciones externas (busqueda, calculo, APIs) gracias al soporte de tool calling y al parser `muse_glimmer` de vLLM, con razonamiento multi-paso entre llamadas.
- Servicio de inferencia de bajo coste en GPU con soporte MXFP: despliegue en vLLM con `--kv-cache-dtype auto` para servir el modelo en produccion con un checkpoint de 16,5 GB en disco, reduciendo el ancho de banda de memoria respecto a BF16.
- Evaluacion y prototipado de cuantizacion: uso del checkpoint como referencia para comparar precision MXFP4 frente a MXFP8 y BF16 en tareas de vision-lenguaje, dado que la model card documenta el mapeo exacto de capas cuantizadas.
- Clasificacion y descripcion de imagenes a escala: generacion de descripciones, etiquetas o respuestas sobre lotes de imagenes en pipelines por lotes donde el ahorro de VRAM permite mayor concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de evaluacion de la model card aparece vacia (solo contiene la cabecera con la columna MXFP4).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta en la informacion proporcionada. Como referencia, el repositorio ocupa 16,5 GB en disco, pero no se debe inferir el consumo de VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue documentado usa vLLM con un build fijado y `flashinfer-python==0.7.6.post1`, lo que implica hardware compatible con FlashInfer y kernels MXFP4/MXFP8.
- Compatibilidad con GPU de consumo: no disponible; los formatos MXFP4/MXFP8 requieren soporte de microescalado en el kernel de inferencia, por lo que no se garantiza su funcionamiento en GPU consumer sin ese soporte.
- Opciones de despliegue: vLLM (unica opcion documentada, con dos parches obligatorios: `patches/vllm_ct_mxfp4_embedding.patch` y `patches/vllm_muse_glimmer_quant_vision.patch`). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/Muse-Glimmer-1.5-30B-MXFP4 | 30B (no verificado) | No disponible | MXFP4 + MXFP8 mixta | Apache 2.0 | Hugging Face (repo de 16,5 GB) |
| meta-models/Muse-Glimmer-1.5-30B | 30B (no verificado) | No disponible | BF16 (modelo base) | No disponible en la informacion | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (no verificado) | No disponible | NVFP4 + MXFP8, mismo conjunto de modulos | No disponible en la informacion | Hugging Face |

La diferencia principal frente al modelo base es la cuantizacion de pesos y activaciones, que reduce el tamano del checkpoint a 16,5 GB y habilita kernels de baja precision. Frente a la variante NVFP4, el conjunto de modulos cuantizados es identico modulo a modulo, pero se sustituye NVFP4 por MXFP4 y se mantiene MXFP8; en esta variante todas las capas MXFP4 usan W4A4 con activacion dinamica MXFP4. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion precisa, segun la propia model card.
- Riesgo de generar contenido obsceno, sesgado u ofensivo debido a las limitaciones del modelo preentrenado y de los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- La cuantizacion MXFP4 W4A4 con activaciones dinamicas puede degradar la calidad respecto al checkpoint BF16; no se publican evaluaciones que cuantifiquen esa perdida.
- El despliegue en vLLM requiere un build concreto del repositorio y la aplicacion manual de dos parches; no hay soporte documentado en otros motores de inferencia.
- La licencia Apache 2.0 no constituye asesoramiento legal; la model card recomienda consultar a un abogado antes de un uso comercial.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos especificos.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Muse-Glimmer-1.5-30B-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor (GitHub): https://github.com/intel/neural-compressor
- Paper de AutoRound (arXiv): https://arxiv.org/abs/2309.05516
