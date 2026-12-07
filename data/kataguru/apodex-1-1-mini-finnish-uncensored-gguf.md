# kataguru/Apodex-1.1-mini-Finnish-Uncensored-GGUF

## Resumen

Apodex-1.1-mini-Finnish-Uncensored-GGUF es una distribucion en formato GGUF del modelo base apodex/Apodex-1.1-mini, publicada por el usuario kataguru en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con 35.505.251.456 parametros totales, orientado a tareas de generacion de texto e interpretacion de imagenes, con soporte para fines y ingles. La model card lo marca explicitamente como obsoleto (deprecated) y sus pesos han sido retirados del Hub para centrar el catalogo del autor en su arquitectura insignia mas reciente.

El modelo se presenta como una variante "uncensored" del base, es decir, sin los filtros de rechazo habituales, y esta empaquetado en cuantizaciones GGUF para su uso con llama.cpp, LM Studio u Ollama. El repositorio ocupa 223,8 GB, lo que refleja la presencia de multiples niveles de cuantizacion para un modelo de ~35,5 mil millones de parametros. La licencia declarada es Apache 2.0.

Su relevancia actual es limitada: el propio autor lo sustituye por Kataguru Qwen4-35B-A3B Protective-ATLAS-Uncensored, un MoE multimodal de 2026 con decodificacion especulativa MTP y Vision mmproj. Aun asi, la ficha se conserva por su valor de referencia y por las casi 10.000 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el base apodex/Apodex-1.1-mini no detalla arquitectura en la informacion proporcionada) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | fines (fi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado); pesos originales del modelo base en formato no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base apodex/Apodex-1.1-mini en la documentacion proporcionada. El pipeline declarado es image-text-to-text, lo que implica un componente de vision acoplado a un decoder de lenguaje, pero no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion.

Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF/DPO o tecnicas de alineacion. La unica innovacion mencionada en la model card es la del modelo sucesor (MTP speculative decoding y Vision mmproj), no la de este release. La etiqueta "uncensored" sugiere un ajuste fino orientado a eliminar rechazos, pero no se documenta el procedimiento.

## Capacidades

- Generacion de texto en fines e ingles.
- Comprension de imagenes y respuesta multimodal (pipeline image-text-to-text).
- Conversacion multi-turno (inferido del pipeline, sin confirmacion explicita).
- Modo "uncensored": ausencia declarada de filtros de rechazo, sin detalle tecnico del ajuste.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en fines: el modelo permite generar respuestas en fines e ingles, util para validar flujos de chat antes de migrar a un modelo mas reciente.
- Procesamiento de documentos con imagenes en fines: al aceptar entrada image-text, puede emplearse para extraer y describir contenido de capturas o formularios en entornos de investigacion.
- Generacion de texto sin restricciones para investigacion sobre alineacion: su naturaleza "uncensored" lo hace util para estudiar comportamiento de modelos sin filtros, siempre en entornos controlados.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, permite ejecucion en estaciones de trabajo sin infraestructura de servidor dedicada.
- Evaluacion comparativa de cuantizaciones: el repo de 223,8 GB incluye varios niveles GGUF, util para medir perdida de calidad frente a tamano.
- Base para experimentos de vision-lenguaje en fines: investigacion academica sobre modelos multimodales de tamano medio en un idioma de bajos recursos.
- Referencia historica: comparar el salto entre este modelo y el sucesor Qwen4-35B-A3B en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 35,5 mil millones de parametros, una cuantizacion Q4 requiere aproximadamente 20-22 GB, Q5 en torno a 25 GB, Q8 cerca de 38 GB y FP16 unos 71 GB (estimaciones estandar, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para precision completa; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4.
- Cabe en GPU de consumo: si, en cuantizaciones Q4/Q5 con GPUs de 24 GB, con posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (mencionados por el autor para el sucesor; aplicables a este GGUF). vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Apodex-1.1-mini-Finnish-Uncensored-GGUF | 35,5 B | no disponible | Apache 2.0 | Obsoleto (deprecated) |
| Kataguru Qwen4-35B-A3B-Protective-ATLAS-Uncensored | 35 B (MoE, A3B) | no disponible | no disponible | Activo (sucesor recomendado) |
| apodex/Apodex-1.1-mini (base) | 35,5 B | no disponible | no disponible | Base del release |

## Limitaciones y advertencias

- Modelo marcado como obsoleto: el autor ha retirado los pesos y recomienda migrar al sucesor Qwen4-35B-A3B.
- Riesgo de contenido inapropiado: la variante "uncensored" elimina filtros de rechazo, lo que puede producir contenido ofensivo, ilegal o danino sin salvaguardas.
- Alucinacion: sin datos de benchmarks ni evaluaciones publicadas, no hay evidencia de fiabilidad factual.
- Cobertura linguistica limitada a fines e ingles; sin soporte documentado para castellano.
- Contexto y arquitectura no documentados, lo que dificulta planificar despliegues en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros traslada al integrador toda la responsabilidad legal y de moderacion.
- Repositorio de 223,8 GB: requiere almacenamiento considerable y descarga lenta.
- Cero likes y estado deprecated sugieren baja validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Apodex-1.1-mini-Finnish-Uncensored-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Sucesor GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Sucesor NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-NVFP4
- Perfil del autor: https://huggingface.co/kataguru
- DOI del sucesor: 10.5281/zenodo.24850888
