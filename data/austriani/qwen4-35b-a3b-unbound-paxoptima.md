# Austriani/Qwen4-35B-A3B-Unbound-PaxOptima

## Resumen

Qwen4-35B-A3B-Unbound-PaxOptima es una cuantizacion GGUF del modelo Qwen4-35B-A3B-Unbound, publicada por el usuario Austriani bajo licencia Apache 2.0. Se trata de una variante afinada del modelo base nokeepai/Qwen4-35B-A3B-Unbound, que a su vez deriva de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). El modelo combina atencion lineal hibrida con Gated DeltaNet, atencion dispersa y un esquema de 256 expertos del que se activan 8 enrutados mas uno compartido por token.

La publicacion se centra en la cuantizacion optimizada para ik_llama.cpp mediante tecnicas iqk, trellis-quant e imatrix, con el objetivo declarado de liderar en divergencia KL (kld-leader) frente a otras cuantizaciones del mismo modelo. El repositorio ocupa 33,4 GB y acumula 888 descargas, lo que indica un interes moderado pero real dentro de la comunidad de inferencia local.

Es relevante ahora porque ofrece una via para ejecutar un modelo MoE de gran contexto (hasta 1M de tokens segun las etiquetas) en hardware de consumo mediante cuantizacion agresiva, algo que las versiones en precision completa no permiten. No obstante, conviene senalar que la model card esta dominada por contenido de estilo y no incluye datos tecnicos verificables sobre entrenamiento o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (Gated DeltaNet), atencion dispersa y gated residual |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors) |
| Parametros activos | 8 expertos enrutados mas 1 compartido por token (total de 256 expertos); numero exacto de parametros activos no disponible |
| Longitud de contexto | Hasta 1M de tokens (segun etiquetas de la model card) |
| Tipos de cuantizacion | GGUF con esquemas iqk, trellis-quant e imatrix (variantes concretas no detalladas) |
| Idiomas soportados | Ingles y multilingue (segun metadatos); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ik_llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura declarada combina atencion lineal hibrida basada en Gated DeltaNet con atencion dispersa, un diseno orientado a reducir el coste computacional en contextos muy largos frente a la atencion cuadratica clasica. El componente MoE emplea 256 expertos con activacion de 8 enrutados mas uno compartido por token, lo que mantiene el coste de inferencia acotado pese al elevado numero total de parametros. Se anaden innovaciones como gated residual, embeddings n-gram y prediccion multi-token (MTP), habituales en las arquitecturas recientes de Qwen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del autor se limita a etiquetas y estilos visuales, sin detallar el proceso de cuantizacion mas alla de mencionar el uso de imatrix y los esquemas iqk y trellis-quant. Tampoco se documenta el proceso de "abliteration" que sugiere la etiqueta abliterated, ni el ajuste que da lugar al sufijo Unbound.

## Capacidades

- Generacion de texto conversacional y multilingue, con enfasis en ingles.
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think segun las etiquetas del modelo).
- Procesamiento de contexto largo, con soporte declarado de hasta 1M de tokens.
- Capacidades de codigo y matematicas inferidas de la familia Qwen4, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling no confirmado en la documentacion proporcionada.
- Capacidad de agente y razonamiento multi-paso no confirmada explicitamente.
- Modo "uncensored" y "abliterated": el autor indica que se han eliminado restricciones de rechazo, lo que afecta al comportamiento en temas sensibles.
- Prediccion multi-token (MTP) como mecanismo de decodificacion.

## Casos de uso

- Inferencia local en estaciones de trabajo: la cuantizacion GGUF permite ejecutar un MoE de 56,4 mil millones de parametros totales en GPUs de consumo, algo inviable con pesos en precision completa.
- Procesamiento de documentos extensos: el contexto declarado de hasta 1M de tokens facilita el analisis de libros, expedientes o bases de codigo completas en una sola pasada.
- Generacion de codigo asistida: la arquitectura MoE con activacion dispersa reduce el coste por token, adecuada para autocompletado y refactorizacion en entornos con recursos limitados.
- Experimentacion con tecnicas de cuantizacion: el modelo sirve como banco de pruebas para comparar esquemas iqk, trellis-quant e imatrix en terminos de divergencia KL.
- Chat conversacional sin filtros: la variante abliterated esta pensada para escenarios de investigacion donde se requiere ausencia de rechazos, siempre con las cautelas legales oportunas.
- Despliegue en ik_llama.cpp: integracion directa con dicha libreria para servidores de inferencia ligeros y compatibles con endpoints.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion en la calidad frente al modelo base Unbound.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta kld-leader, que sugiere un buen comportamiento en divergencia KL frente a otras cuantizaciones, pero no se aportan cifras concretas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 33,4 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos cuantizados, mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40 GB o H100 para contexto largo sin cuantizacion adicional; RTX 4090 (24 GB) queda por debajo del tamano del repo y requeriria variantes mas agresivas o descarga parcial a RAM.
- GPU de consumo: posible en RTX 3090/4090 solo con cuantizaciones mas pequenas que las publicadas o mediante offloading a memoria del sistema.
- Opciones de despliegue: ik_llama.cpp (libreria principal), llama.cpp y potencialmente Ollama si acepta el formato GGUF generado.
- Latencia y throughput: no disponibles. La activacion de 8+1 expertos por token deberia mantener el coste por token por debajo de un modelo denso de 56B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-PaxOptima | 56,4B (MoE, 8+1 activos) | 1M (declarado) | Apache 2.0 | GGUF | Hugging Face |
| Qwen4-35B-A3B-Unbound (base) | 56,4B (MoE) | 1M (declarado) | Apache 2.0 | safetensors | Hugging Face |
| Otras cuantizaciones del mismo modelo | 56,4B (MoE) | 1M (declarado) | Apache 2.0 | GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no aporta informacion tecnica verificable sobre entrenamiento, evaluacion ni proceso de cuantizacion; gran parte del contenido es estilo visual.
- El modelo esta marcado como abliterated y uncensored, lo que implica ausencia de filtros de rechazo y riesgos legales y eticos en produccion.
- La etiqueta not-for-all-audiences y nsfw indica contenido potencialmente inapropiado; no apto para entornos sin moderacion.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad.
- El contexto de 1M de tokens es una declaracion del autor sin verificacion independiente; el rendimiento real en contextos extremos puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede contravenir politicas de proveedores cloud o plataformas.
- El modelo base Qwen4-35B-A3B-Unbound no esta documentado en la informacion proporcionada, lo que impide conocer su procedencia exacta y sus sesgos.
- El uso de ik_llama.cpp limita la portabilidad frente a llama.cpp estandar u otras librerias.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/Qwen4-35B-A3B-Unbound-PaxOptima
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio ik_llama.cpp: no disponible en la informacion proporcionada
