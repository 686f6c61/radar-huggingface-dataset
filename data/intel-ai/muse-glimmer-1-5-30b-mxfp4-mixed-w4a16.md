# intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16

## Resumen

Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 es una versión cuantizada en precisión mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por intel-ai. La cuantización se ha generado con la herramienta AutoRound de Intel mediante el método RTN (round-to-nearest) y combina capas MXFP4 (W4A4 y W4A16, group_size 32) con capas MXFP8 (W8A8, group_size 32), dejando en BF16 los adaptadores de visión, las proyecciones, los embeddings posicionales, las normalizaciones y los sesgos.

El modelo resuelve el problema de desplegar un modelo de 30.000 millones de parámetros con arquitectura multimodal (pipeline image-text-to-text) en entornos con memoria limitada, reduciendo el tamaño del repositorio a 16,5 GB frente a los pesos en BF16 del modelo base. La asignación de precisión por módulo replica, módulo a módulo, la del modelo meta-models/Muse-Glimmer-1.5-30B-NVFP4: las capas NVFP4 se traducen a MXFP4 W4A4, las W4A16_NVFP4 a MXFP4 W4A16 con activaciones de 16 bits y las MXFP8 se mantienen.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con kernels MXFP4 (backend humming) en vLLM sobre GPUs que no disponen de aceleración NVFP4 nativa, manteniendo la fidelidad del esquema de cuantización del modelo de referencia. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (language model + vision tower + vision adapter), segun los modulos descritos en la model card |
| Parametros totales | 30B (segun el nombre del modelo base; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (group_size 32), MXFP4 W4A4 (group_size 32), MXFP8 W8A8 (group_size 32), BF16 para modulos no cuantizados |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del modelo base meta-models/Muse-Glimmer-1.5-30B, que combina un language model transformer con una vision tower y un vision adapter. La cuantizacion se aplica de forma selectiva: las proyecciones de atencion del language model, la primera proyeccion MLP de la vision tower, el embedding y el lm_head se cuantizan a MXFP4 W4A16 (pesos de 4 bits, activaciones de 16 bits); las proyecciones MLP del language model pasan a MXFP4 W4A4; las proyecciones de atencion de la vision tower y la segunda proyeccion MLP de la vision tower se mantienen en MXFP8 W8A8. Los adaptadores de vision, las proyecciones de vision, el patch embedding, el positional embedding, todas las capas de normalizacion y los sesgos permanecen en BF16.

El metodo de cuantizacion es AutoRound con RTN, descrito en el articulo arXiv:2309.05516 ("Optimize weight rounding via signed gradient descent for the quantization of llms"). El esquema de precision por modulo esta disenado para ser equivalente al del modelo NVFP4 de referencia, lo que facilita la portabilidad de configuraciones de despliegue entre ambos formatos. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline conversational).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Soporte de tool calling / function calling: la configuracion de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser muse_glimmer`.
- Soporte de razonamiento con parser dedicado: `--reasoning-parser muse_glimmer`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de vision mediante vision tower y vision adapter propios.
- No se documentan modos de audio ni otras modalidades.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar imagenes enviadas por el usuario (capturas de pantalla, fotos de productos o documentos) junto con texto en conversaciones multi-turno, gracias a su pipeline image-text-to-text y al soporte de tool calling para consultar sistemas internos.
- Analisis de documentos e imagenes en back office: extraccion de informacion de facturas, formularios o tickets mediante el vision tower, con el language model generando resumenes estructurados y llamadas a herramientas para registrar los datos.
- Asistentes de codigo con contexto visual: integracion en entornos de desarrollo donde el modelo recibe capturas de errores o diagramas de arquitectura y genera explicaciones o parches, usando tool calling para ejecutar comandos o consultar repositorios.
- Agentes multi-paso con razonamiento: el parser de razonamiento de vLLM (`muse_glimmer`) permite separar la traza de razonamiento de la respuesta final, adecuado para pipelines de agentes que planifican tareas y llaman a herramientas en secuencia.
- Despliegue en GPUs sin soporte NVFP4: al usar MXFP4 con el backend humming, el modelo se puede servir en infraestructura que no dispone de aceleracion NVFP4 nativa, manteniendo el mismo esquema de precision por modulo que la variante NVFP4.
- Evaluacion comparativa de cuantizaciones: al replicar modulo a modulo la asignacion del modelo NVFP4, sirve como referencia para medir el impacto de MXFP4 frente a NVFP4 en tareas de vision y lenguaje bajo las mismas condiciones.
- Prototipado de aplicaciones de vision-lenguaje en investigacion: el tamano de 16,5 GB del repositorio y la licencia Apache 2.0 facilitan la experimentacion academica con un modelo de 30B cuantizado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion con la cabecera "Benchmark | MXFP4", pero no contiene ninguna fila con resultados. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos ocupa 16,5 GB, por lo que la carga de pesos requiere al menos esa cantidad de memoria; a ello hay que sumar la cache KV y las activaciones, cuyo tamano depende de la longitud de contexto y del batch, datos no disponibles.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. El backend de kernels MXFP4 utilizado es humming (`--kernel-config '{"linear_backend_per_quant":{"mxfp4":"humming"}}'`), y las dependencias incluyen flashinfer-python 0.7.6.post1.
- Cabe en GPU de consumo: no disponible; no se indica compatibilidad con GPUs consumer concretas.
- Opciones de despliegue: vLLM con un build fijado (`vllm @ git+https://github.com/vllm-project/vllm@250d3d485cbf17ef6c6a530dcb12b19eedef20b4`) y tres parches del repositorio (`vllm_ct_mxfp4_embedding.patch`, `vllm_muse_glimmer_quant_vision.patch`, `vllm_ct_mxfp4_weight_only_w4a16.patch`). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 | 30B (sin verificar) | No disponible | MXFP4 W4A16/W4A4 + MXFP8 W8A8 + BF16 | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (modelo base) | No disponible | NVFP4 + W4A16_NVFP4 + MXFP8 | No disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30B (modelo base) | No disponible | BF16 (presumiblemente) | No disponible | Hugging Face |

La diferencia principal frente a la variante NVFP4 es el formato de cuantizacion: MXFP4 con backend humming frente a NVFP4, con asignacion de precision equivalente por modulo. No se dispone de datos de rendimiento para comparar ninguna de las variantes.

## Limitaciones y advertencias

- La model card advierte de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion fiable.
- Riesgo de generar contenido obsceno, sesgado u ofensivo debido a las limitaciones del modelo preentrenado y de los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar cualquier aplicacion.
- No se dispone de informacion sobre sesgos especificos, idiomas soportados ni longitud de contexto maxima.
- La cuantizacion a 4 bits (W4A4 y W4A16) puede degradar la calidad respecto al modelo base en BF16; no hay datos de evaluacion publicados en la model card para cuantificar esta perdida.
- Restricciones de licencia: Apache 2.0, pero la model card indica que se debe seguir la licencia del modelo original y que la licencia no constituye asesoramiento legal; se recomienda consultar a un abogado antes de uso comercial.
- El despliegue en vLLM requiere aplicar tres parches al codigo de vLLM y usar versiones fijadas de vLLM, flashinfer-python y humming-kernels, lo que anade fragilidad operativa en produccion.
- El recuento de parametros de 30B procede del nombre del modelo y no esta verificado; no se debe inferir VRAM a partir de el.
- No se documentan opciones de despliegue fuera de vLLM, lo que limita la portabilidad a otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio AutoRound: https://github.com/intel/auto-round
- Repositorio Intel Neural Compressor: https://github.com/intel/neural-compressor
- Articulo arXiv de AutoRound: https://arxiv.org/abs/2309.05516
