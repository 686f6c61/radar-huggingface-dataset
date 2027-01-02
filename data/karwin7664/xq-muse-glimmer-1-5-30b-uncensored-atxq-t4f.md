# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F es un checkpoint cuantizado en formato GGUF v3 de tipo denso, derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y publicado por el usuario karwin7664 el 1 de enero de 2027. El modelo emplea la arquitectura de cuantizacion XQ v4.0 en su variante ATXQ_T4F, una cuantizacion uniforme calibrada de 4,125 bits por peso (bpw) disenada para GPUs NVIDIA desde Turing (T4, RTX 20) hasta Blackwell, con un fichero de 14,078 GiB.

El checkpoint conserva el pipeline de text-generation conversacional, con soporte de cuatro idiomas (ingles, coreano, chino y japones) y sin censura aplicada por el autor del modelo base. Se ejecuta mediante el runtime CUDAXceed, que ofrece builds especificos por arquitectura (TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) con kernels nativos de Tensor Core y la herramienta XQ/VTQ para conversion.

Su relevancia radica en que permite desplegar un modelo de casi 27,9 mil millones de parametros en GPUs de 16 GB o mas mediante cuantizacion agresiva a 4 bits con calibracion GPTAQ + LA-4, manteniendo el embedding de tokens (Q8_0, ~1,33 GiB) en RAM del host mediante una operacion de row gather O(1) que libera VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 27.854.794.240 (27,85 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ATXQ_T4F (4,125 bpw, uniforme calibrada, Q2 1-IMAD AdaPair-S8, GPTAQ + LA-4); embedding de tokens en Q8_0 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (quantizer XQ v4.0 / VTQ 1.0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,85 mil millones de parametros, cuantizado desde el checkpoint base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO; la model card disponible se centra exclusivamente en el proceso de cuantizacion y en el runtime de despliegue.

La innovacion tecnica principal es el esquema de cuantizacion XQ v4.0, concretamente la trayectoria ATXQ_T4F a 4,125 bpw con cuantizacion Q2 de 1-IMAD sobre pares Ada (AdaPair-S8), calibracion GPTAQ y la variante LA-4. El autor la describe como casi sin perdida ("near-lossless") para el rango de GPUs de 16 GB en adelante, desde Turing hasta Blackwell. El fichero resultante ocupa 14,078 GiB y deja el tensor token_embd.weight (Q8_0, ~1,33 GiB) en RAM del host mediante un row gather O(1), de modo que no consume VRAM. La ejecucion requiere el runtime CUDAXceed o alguna de sus bifurcaciones (TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense), con compilacion nativa por arquitectura (sm_75, sm_80/86, sm_89, sm_90a, sm_100a/103a/120a/121a).

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a casos de uso sin filtros de censura.
- Razonamiento y seguimiento de instrucciones en conversaciones (pipeline text-generation, tag conversational).
- Multilingue en cuatro idiomas: ingles, coreano, chino simplificado y japones.
- Modelo denso, por lo que mantiene el mismo regimen de computo por token que el checkpoint base en todas las capas.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling o modo de razonamiento extendido; deben verificarse contra la model card del modelo base.

## Casos de uso

- Atencion al cliente multilingue: el modelo atiende conversaciones multi-turno en ingles, coreano, chino y japones, cubriendo los mercados asiatico-orientales en un unico despliegue sin modelos por idioma.
- Despliegue en infraestructura limitada: al ocupar 14,078 GiB con embeddings en RAM del host, encaja en una GPU de 16 GB (T4, RTX 4060 Ti 16 GB, RTX A4000) para tareas de chat y generacion de texto en produccion.
- Generacion de contenido editorial sin censura: util en aplicaciones creativas o de investigacion donde se requiera menor filtrado de temas, bajo responsabilidad del operador.
- Asistentes conversacionales on-premise: la ejecucion con CUDAXceed en GPUs preexistentes (Turing en adelante) permite montar asistentes internos sin depender de la nube.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia experimental para comparar la perdida de calidad de ATXQ_T4F (4,125 bpw) frente al modelo base de 27,85 B en tareas determinadas por el investigador.
- Prototipado rapido con runtime especializado: los builds nativos por arquitectura (TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) permiten benchmarks de latencia y memoria por familia de GPU.
- Evaluacion de seguridad de modelos sin censura: equipos de red teaming pueden analizar los patrones de salida del modelo en los cuatro idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el esquema de cuantizacion y el runtime, sin tablas de MMLU, HumanEval, GSM8K ni medidas de perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,1 GiB para los pesos ATXQ_T4F en GPU, mas la reserva para KV cache y activaciones; el tensor token_embd.weight (Q8_0, ~1,33 GiB) permanece en RAM del host, segun indica el autor.
- GPUs recomendadas: cualquier NVIDIA desde Turing (T4, RTX 2060, Quadro RTX 6000/8000) hasta Blackwell (B200, B300, RTX PRO 6000) mediante los builds nativos correspondientes; arquitecturas Volta (V100) figuran como compatibles via VoltaXceed-Dense.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En GPUs de 12 GB o menos exigiria descarga parcial de capas (no documentado en esta ficha).
- Opciones de despliegue: runtime CUDAXceed v1.1.0 y sus bifurcaciones nativas por arquitectura; tambien se anuncia despliegue en la nube mediante plantilla de Vast.ai y RunPod. No se documenta explicitamente compatibilidad con vLLM, llama.cpp, Ollama o TGI; el tag gguf indica formato GGUF v3, pero la ejecucion verificada es con CUDAXceed.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F | 27,85 B (denso) | no disponible | no disponible | Apache-2.0 | Hugging Face, runtime CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | ~30 B (tag del nombre; metadatos no detallados) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de ~30 B densos cuantizados a 4 bits | no disponible en la informacion proporcionada | no disponible | no disponible | variable | variable |

Solo se ha identificado el modelo base como referencia directa. No hay datos de benchmarks en la informacion disponible para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored", lo que implica menor filtrado de contenido; el operador asume la responsabilidad de la moderacion legal y etica en produccion.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad, perplejidad ni benchmarks que permitan estimar el efecto de la cuantizacion a 4,125 bpw frente al modelo base.
- La cuantizacion agresiva a ~4 bpw puede degradar el rendimiento en tareas delicadas (matematicas, codigo estricto, idiomas con menos representacion) aunque el autor la describa como "near-lossless".
- Longitud de contexto no documentada en la informacion disponible, lo que impide garantizar conversaciones de larga duracion.
- Cobertura idiomatica limitada a en, ko, zh y ja; sin soporte documentado para castellano ni otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones con atribucion y conservacion del aviso; el fichero LICENSE se preserva verbatim, pero conviene revisar si el modelo base impone condiciones adicionales.
- Dependencia de un runtime propietario o especializado (CUDAXceed v1.1.0 y bifurcaciones); la portabilidad hacia llama.cpp, vLLM u otros motores no esta garantizada por el autor en la informacion disponible.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria sobre la calidad del checkpoint.
- La model card contiene enlaces promocionales a Vast.ai y RunPod con codigos de referido; no son requisitos funcionales del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (repositorio principal): https://github.com/wjsghk7664/CUDAXceed
- Herramienta de cuantizacion XQ / VTQ: https://github.com/wjsghk7664/XQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla y gate de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Patrocinio de los forks: https://github.com/sponsors/wjsghk7664
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Forks completos MoE + Dense: VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed, en https://github.com/wjsghk7664/ (patron de URL comun)
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FXQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
- Datos del Hub (27.854.794.240 parametros de pesos completos): https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-ATXQ-T4F
