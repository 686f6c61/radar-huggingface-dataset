# bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion mixta en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario bleugreen. Se trata de un checkpoint de 50,49 GiB (54,21 GB) pensado para ejecutarse en Apple Silicon mediante el runtime oMLX 0.8.7 o superior, con soporte para vision, decodificacion especulativa MTP y un conmutador opcional de ahorro de memoria (vision-skip).

El modelo base es un MoE de Mistral con 100,162B parametros logicos totales y una arquitectura de expertos enrutados que emplea ReLU al cuadrado (ReLU(x)^2) y pesos nativos en MXFP4. La cuantizacion oQ3.5e aplica una politica diferenciada por tipo de tensor: mantiene las proyecciones ascendentes (w1) en MXFP4 sin perdida, cuantiza las proyecciones descendentes (w2) a 3 bits afines con refinamiento Hessiano oQe, protege el tronco a 8 bits y deja el codificador de vision en BF16.

Su relevancia radica en que permite servir un modelo de ~100B parametros con vision y decodificacion especulativa en equipos de 64 GB de memoria unificada, algo inviable con el checkpoint original en BF16. La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone restricciones adicionales respecto a licencias permisivas como Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con expertos enrutados (ReLU al cuadrado), vision encoder y MTP draft head |
| Parametros totales | 100,162B logicos (segun la model card del checkpoint cuantizado) |
| Parametros activos | A7B (aproximadamente 7B activos, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 4-bit g32 (w1), afin 3-bit g64 con oQe (w2), afin 8-bit g64 (tronco), BF16 (vision encoder y normas) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 54,2 GB (50,485 GiB en pesos) |
| Bits efectivos por peso | 4,330 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con expertos enrutados que usan activacion ReLU al cuadrado (ReLU(x)^2) y pesos nativos en MXFP4. El checkpoint cuantizado conserva esa estructura y distribuye los 100,162B parametros logicos en cuatro regimenes de precision: 48,318B en MXFP4 4-bit g32 (proyecciones w1 de los expertos enrutados, 23,906 GiB, sin perdida frente al release), 45,097B en afin 3-bit g64 con refinamiento Hessiano oQe (proyecciones w2, 18,375 GiB, con una reduccion del error Hessiano por capa del 8,4% en las 28 capas MoE), 4,997B en afin 8-bit g64 (atencion, embeddings, lm_head, expertos compartidos y MTP draft, 4,945 GiB) y 1,750B en BF16 sin cuantizar (codificador de vision, normas y convoluciones, 3,259 GiB).

La cuantizacion se realizo con oMLX 0.8.7 (commit jundot/omlx@21b25c408) usando el metodo oQ3.5e, que combina imatrix oQe con refinamiento de codigo Hessiano. El checkpoint incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa y un conmutador de vision-skip en oMLX 0.8.7 que permite omitir el codificador de vision y reducir la RAM activa a aproximadamente 47,2 GiB. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision en BF16.
- Razonamiento y generacion de codigo, heredados del modelo base (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la generacion.
- Conmutador de vision-skip para reducir el consumo de memoria cuando no se necesita entrada visual.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagen y texto y puede gestionar conversaciones multi-turno en un Mac de 64 GB con el conmutador de vision-skip activado, manteniendo la RAM activa en torno a 47,2 GiB.
- Analisis de documentos con imagenes en estaciones de trabajo Apple Silicon: al conservar el codificador de vision en BF16, puede procesar capturas, diagramas o paginas escaneadas sin degradacion adicional por cuantizacion en esa rama.
- Generacion de codigo asistida en local: el checkpoint mantiene el tronco (atencion, embeddings, lm_head y expertos compartidos) a 8 bits, lo que preserva la calidad de las capas criticas para tareas de codigo y razonamiento.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion en flujos de varios pasos, reduciendo la latencia por token en comparacion con decodificacion autoregresiva estandar.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint documenta con detalle la distribucion de bits por tipo de tensor y el error Hessiano, por lo que sirve como referencia reproducible para estudiar el impacto de oQ3.5e en modelos MoE con ReLU al cuadrado.
- Despliegue en equipos con memoria unificada limitada: para usuarios que no pueden cargar el modelo base en BF16, esta version de 50,49 GiB ofrece una alternativa viable en Mac de 64 GB mediante oMLX.
- Servicio de inferencia local con oMLX: el comando `omlx serve --model-dir` permite exponer el modelo como servidor local para integraciones con aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de una prueba de humo (smoke verification) en un M5 Ultra con oMLX 0.8.7 y mlx 0.32.5:

| Metrica | Valor |
|---|---|
| Tiempo de carga (vision completa + MTP) | 4,53 s |
| Memoria GPU activa | 50,49 GiB (pico de 50,81 GiB durante generacion) |
| Memoria activa con vision-skip | ~47,2 GiB |
| Decodificacion single-stream sin MTP | 67,2 tok/s |

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 50,49 GiB en carga completa; aproximadamente 47,2 GiB con vision-skip activado.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de al menos 64 GB (la prueba de humo se realizo en un M5 Ultra). No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no hay informacion sobre GPU de consumo NVIDIA; en Apple Silicon requiere 64 GB de memoria unificada.
- Opciones de despliegue: oMLX 0.8.7 o superior es el runtime requerido para servir mistral_large5 con vision, MTP y vision-skip. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 67,2 tok/s en decodificacion single-stream sin MTP en M5 Ultra; no se proporcionan datos con MTP activado.
- Tiempo de carga: 4,53 s en M5 Ultra con vision completa y MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 100,162B logicos (~7B activos) | no disponible | MLX safetensors, 50,49 GiB | Mistral 5 Ecosystem Open-Weight License | Hugging Face (bleugreen) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,162B logicos (~7B activos) | no disponible | safetensors (BF16/MXFP4) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La unica comparativa posible es frente al modelo base, del que este checkpoint es una cuantizacion: reduce el almacenamiento a 50,49 GiB con 4,330 bits efectivos por peso, manteniendo las proyecciones w1 en MXFP4 sin perdida y el codificador de vision en BF16.

## Limitaciones y advertencias

- La cuantizacion a 3 bits en las proyecciones w2 introduce perdida de precision, aunque el refinamiento Hessiano oQe reduce el error por capa un 8,4% en las 28 capas MoE; no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen el impacto final.
- Requiere oMLX 0.8.7 o superior; no es compatible con runtimes MLX genericos ni con vLLM, llama.cpp u Ollama segun la informacion disponible.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones adicionales para uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- El modelo esta etiquetado como "Preview" en el nombre del base, lo que sugiere que puede no ser una version final estable.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto maxima.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado por la plataforma.
- El uso de vision-skip desactiva el procesamiento de imagenes; si se necesita entrada visual, la memoria activa sube a 50,49 GiB.
- El pipeline image-text-to-text implica que el modelo puede generar contenido a partir de imagenes; no se documentan filtros de seguridad ni moderacion.

## Enlaces

- Hugging Face: https://huggingface.co/bleugreen/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado para la cuantizacion: https://github.com/jundot/omlx/commit/21b25c408c4c80660c5c684c5ee526a8c6e5c8c3
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
