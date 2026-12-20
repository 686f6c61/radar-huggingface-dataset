# IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored es una cuantizacion planificada del checkpoint preview mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de Mistral con 95,2B parametros totales y 6,7B activos. El autor, IndrasMirror, publica este repositorio como anuncio de una cuantizacion XQ-EXL3 destinada a ejecutar el modelo en GPUs de consumo (24 GB, o 12 GB con mas RAM del sistema). A fecha de actualizacion del repositorio (20 de diciembre de 2026) no hay pesos publicados: el repositorio solo contiene la model card y el aviso de que la cuantizacion se lanzara cuando se libere la GPU ocupada por otra ejecucion.

El modelo base combina atencion lineal GDP hibrida, atencion dispersa DSA, un MoE de 512 expertos y un cabezal MTP (multi-token prediction) para decodificacion especulativa, ademas de vision Pixtral. La cuantizacion propuesta mide cada tensor frente al original y elige entre formato XQ o EXL3 trellis segun la perdida de fidelidad, con un ajuste especifico del cabezal MTP (~1,75 GiB en BF16) para reducir su huella en VRAM. El motor de ejecucion es Xolotl (xolotl-mistral), no compatible con llama.cpp, Ollama ni LM Studio.

La relevancia de esta ficha es limitada por el momento: no existen pesos descargables ni resultados de benchmarks del modelo cuantizado. Los unicos datos de rendimiento disponibles provienen del motor Xolotl ejecutando el preview en BF16/MXFP4 sobre una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: atencion lineal GDP + atencion dispersa DSA + MTP; vision Pixtral |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | XQ-EXL3 (mixed-precision: XQ o EXL3 trellis por tensor); cuantizacion independiente del cabezal MTP |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (MIT modificada) |
| Formato de pesos | XQ-EXL3 para motor Xolotl (no GGUF); pesos no publicados aun |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros totales con 6,7B activos. Su arquitectura combina atencion lineal GDP (hybrid GDP linear attention) con atencion dispersa DSA (sparse attention), un bloque MoE de 512 expertos y un cabezal MTP (multi-token prediction) para decodificacion especulativa. Incluye vision mediante Pixtral. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion XQ-EXL3 aplica un pipeline de precision mixta: cada tensor se compara frente al original y se le asigna el formato (XQ o EXL3 trellis) que menos fidelidad pierde para su tamano, con ajuste de tamanos en las capas mas sensibles. El criterio de evaluacion es la fidelidad al modelo original, no solo la perplejidad. El cabezal MTP (una capa MoE de 512 expertos, ~1,75 GiB en BF16) se cuantiza por separado y se evalua por tasa de aceptacion de drafts, liberando VRAM para los expertos principales. La variante "Uncensored" se implementa como un sidecar en tiempo de ejecucion que aplica el motor; sin flag, el comportamiento es el del modelo original, y los pesos no se modifican.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base; sin benchmarks publicados del cuantizado).
- Vision mediante Pixtral (capacidad del modelo base).
- Decodificacion especulativa con cabezal MTP integrado (tasa de aceptacion de drafts del 69-80 % medida en BF16/MXFP4 sobre RTX 4090).
- Modo "uncensored" opcional mediante sidecar en tiempo de ejecucion (sin flag, modelo stock).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el objetivo declarado es ejecutar un MoE de 95,2B en una tarjeta de 24 GB con el resto de expertos en RAM, o en 12 GB con mas RAM del sistema mediante el instalador de Xolotl. Apropiado para desarrolladores que quieren probar modelos de gran escala sin infraestructura de datacenter.
- Decodificacion especulativa con MTP: el cabezal MTP cuantizado permite acelerar la generacion (14,6-15,8 tok/s frente a 9,5-10 tok/s sin MTP en la medicion del preview en RTX 4090), util en aplicaciones interactivas con requisitos de latencia.
- Procesamiento de prompts largos: el motor reporta 102 tok/s leyendo un prompt de 4K y 277 tok/s a 32K en RTX 4090 con pesos originales, adecuado para tareas de lectura y resumen de documentos extensos.
- Evaluacion de tecnicas de cuantizacion: el pipeline XQ-EXL3 con criterio de fidelidad por tensor es un caso de estudio para investigadores que comparan metodos de cuantizacion de MoE.
- Despliegue experimental con motor propio: para equipos que ya usan Xolotl y quieren integrar un MoE grande en flujos locales; no es compatible con llama.cpp, Ollama ni LM Studio.
- Investigacion sobre comportamiento "uncensored": el sidecar en tiempo de ejecucion permite comparar el modelo stock y la variante sin censura sobre los mismos pesos, util para estudios de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. Los unicos datos de rendimiento corresponden al motor Xolotl ejecutando el preview en BF16/MXFP4 sobre una RTX 4090 (la mayoria de expertos en RAM):

| Metrica | Valor |
|---|---|
| Lectura de prompt 4K | 102 tok/s |
| Lectura de prompt 32K | 277 tok/s |
| Decodificacion sin MTP | 9,5-10 tok/s |
| Decodificacion con MTP | 14,6-15,8 tok/s |
| Aceptacion de drafts MTP | 69-80 % |

El cuello de botella declarado es la decodificacion limitada por los expertos que se ejecutan en CPU, que es precisamente lo que la cuantizacion XQ-EXL3 pretende mitigar.

## Requisitos de hardware

- VRAM objetivo: 24 GB en una sola tarjeta con el resto de expertos en RAM; 12 GB con mas RAM del sistema mediante el instalador de Xolotl.
- GPU recomendadas: RTX 4090 (mediciones del preview en BF16/MXFP4); no se especifican otras GPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB y de 12 GB con RAM adicional.
- Opciones de despliegue: exclusivamente Xolotl (xolotl-mistral). No compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: 9,5-10 tok/s de decodificacion sin MTP y 14,6-15,8 tok/s con MTP en RTX 4090 con pesos originales; no hay mediciones del cuantizado XQ-EXL3 porque los pesos no estan publicados.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (MoE de ~95B con ~7B activos) ni resultados de benchmarks que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Repositorio sin pesos: a fecha de la model card (20 de diciembre de 2026) no hay archivos de pesos; el contenido es solo un anuncio.
- Cuantizacion de un checkpoint preview: si Mistral publica una version final del modelo base, esta cuantizacion quedara obsoleta.
- Compatibilidad restringida: los archivos XQ-EXL3 solo funcionan con el motor Xolotl; no son GGUF y no se pueden usar en llama.cpp, Ollama ni LM Studio.
- Licencia: Mistral 5 Ecosystem Open-Weight License (MIT modificada) con requisito de licencia comercial para negocios de Model-as-a-Service y empresas con ingresos superiores a 1000 millones de USD; revisar antes de desplegar.
- Rendimiento en decodificacion limitado por los expertos ejecutados en CPU; el throughput medido (9,5-15,8 tok/s) es bajo para cargas de produccion de alta concurrencia.
- La variante "uncensored" elimina controles de seguridad en tiempo de ejecucion; riesgo de generar contenido inapropiado y de alucinaciones sin filtrado.
- Sin datos de idiomas soportados, contexto maximo, sesgos conocidos ni benchmarks; no se puede evaluar su idoneidad en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IndrasMirror/NemoChonk-Nano-95B-A7B-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Instalador de Xolotl: https://indrasmirror.au/xolotl
