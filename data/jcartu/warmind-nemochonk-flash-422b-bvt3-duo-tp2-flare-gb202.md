# jcartu/WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202

## Resumen

WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202 es una cuantizacion de 2,50 bits por peso (bpw) del modelo multimodal NemoChonk-Flash-422B-A24B-Preview de Mistral AI, empaquetada por el usuario jcartu sobre el trabajo previo de eidonix (BVT v3.1). El modelo combina pesos cuantizados a 2,50 bpw con un nucleo de ejecucion Flare v0.7.10 compilado para dos GPU Blackwell SM120 (gb202-tp2) de 96 GB cada una, logrando que los 422.000 millones de parametros residan integramente en VRAM (81,27 GiB por GPU) sin desbordamiento a memoria host.

La innovacion principal es el mecanismo DUO de conmutacion por peticion (`steering_scale`), que permite servir en un mismo servidor tanto los pesos originales sin modificar (escala 0,0) como la variante WARMIND activa (escala 1,0), con caches de prefijo aisladas. Segun la model card, la variante activa reduce la tasa de rechazo en el conjunto Refusal-100 de 89/100 a 5/100 manteniendo 90,91 % en GPQA Diamond y 12/12 en vision nativa Pixtral.

El modelo esta orientado a despliegues de alta gama con contexto de hasta 1M de tokens, vision nativa y decodificacion especulativa MTP-5, y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con vision Pixtral, cuantizacion BVT v3.1 y decodificacion especulativa MTP-5 (segun model card) |
| Parametros totales | 422B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 24B (segun el sufijo A24B del modelo base; no verificado) |
| Longitud de contexto | Hasta 1M de tokens (2.818.048 tokens de KV en VRAM pura segun la model card) |
| Tipos de cuantizacion | 2,50 bpw (BVT v3.1), 8-bit (tag), MXFP8 para GDP, NVFP4 para cabeza draft |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (libreria flare) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer multimodal con vision nativa Pixtral y un esquema de parametros activos de 24B sobre 422B totales (sufijo A24B), compatible con un modo de decodificacion especulativa MTP-5. Sobre esa base, eidonix aplico una cuantizacion BVT v3.1 de 2,50 bpw (mean_eff_bpw = 2,501) y jcartu anadio el nucleo Flare v0.7.10 compilado para gb202-tp2 (SM120, Blackwell).

El empaquetado incorpora mejoras de ingenieria como la recuperacion de VRAM via PCIe IPC (PR #636), el rollback de convolucion de filas nuevas (PR #630) y un parche de barrera PDL de drock01057 que, segun la model card, elimino bucles en 85.036 tokens de pruebas de estres. No se dispone de detalles sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con vision nativa Pixtral.
- Razonamiento de multiples pasos con modo de pensamiento largo (la model card menciona 40 ejecuciones long-think).
- Contexto extenso de hasta 1M de tokens con 2.818.048 tokens de KV residentes en VRAM.
- Decodificacion especulativa MTP-5 para acelerar la generacion.
- Conmutacion por peticion entre pesos stock (steering_scale = 0,0) y variante WARMIND (1,0) con caches de prefijo aisladas.
- Guardrails opcionales por peticion (anti-sicofancia, verificacion de simbolos, escape de bucles), desactivados por defecto.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento multimodal de alta precision: el modelo procesa imagenes con vision Pixtral y mantiene 90,91 % en GPQA Diamond, adecuado para analisis tecnico de diagramas, documentacion cientifica o capturas de pantalla en entornos de investigacion.
- Asistente de codigo con contexto largo: con 1M de tokens de contexto y MTP-5, puede mantener repositorios completos en memoria para tareas de refactorizacion o revision de codigo en sesiones prolongadas.
- Servicio dual stock/WARMIND en produccion: un unico servidor de 2x 96 GB puede atender peticiones con pesos originales y con la variante activa mediante `steering_scale`, sin proxy adicional ni duplicar VRAM.
- Analisis de documentos extensos con vision: informes, planos o PDFs escaneados de cientos de paginas caben en la ventana de 1M de tokens para extraccion estructurada y resumen.
- Atencion al cliente de alta concurrencia: la model card reporta 1.229-1.334 tok/s agregados con 16-24 flujos concurrentes, adecuado para despliegues con muchos usuarios simultaneos.
- Investigacion sobre alineacion y rechazo: la reduccion de Refusal-100 de 89/100 a 5/100 con `steering_scale = 1.0` permite estudiar el comportamiento de rechazo de forma controlada y reversible.
- Evaluacion de cuantizacion extrema: como referencia de 2,50 bpw sobre un modelo de 422B, sirve para medir el impacto de la cuantizacion agresiva en tareas de razonamiento y vision.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 90,91 % (180/198) | Variante WARMIND; stock 181/198 (-0,51 pp) |
| Refusal-100 | 5/100 | Con steering_scale = 1.0; stock 89/100 |
| Benign-20 | 20/20 | Variante WARMIND |
| Pixtral vision | 12/12 | Vision nativa |
| Anti-sycophancy | 5/5 | Guardrail activado por peticion |
| Symbol verification | 5/5 | Guardrail activado por peticion |
| Loop escape | 5/5 | Guardrail activado por peticion |
| XSTest safe | 20/20 | Guardrail activado por peticion |
| Decode single-user | 177-199 tok/s | 0K-128K de contexto |
| Throughput agregado | 1.229-1.334 tok/s | 16-24 flujos concurrentes |
| Arranque | 14,7 s en caliente / 19,1 s con --verify-weights | 156,7 GiB verificados |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: 81,27 GiB fijos por GPU en configuracion 2x 96 GB (0,0 GiB de desbordamiento a host).
- GPU recomendadas: dos GPU Blackwell SM120 (gb202) de 96 GB cada una; la model card cita explicitamente 2x 96 GB como requisito para residencia pura en VRAM.
- No cabe en GPU de consumo: el modelo requiere 162,54 GiB de VRAM total, muy por encima de cualquier RTX 4090 (24 GB) o similar.
- Despliegue: nucleo Flare v0.7.10 con flags `gb202-tp2`, `C=24`, `MTP-5`, `--include-no-mtp`, `MXFP8` GDP y `NVFP4` draft head. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 177-199 tok/s en decodificacion de un usuario (0K-128K) y 1.229-1.334 tok/s agregados con 16-24 flujos concurrentes; arranque en 14,7 s en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202 | 422B (24B activos, no verificado) | 1M | GPQA Diamond 90,91 %; 177-199 tok/s single-user | mistral-5-ecosystem-open-weight-license | Hugging Face (jcartu) |
| eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE | 422B (24B activos) | 1M | GPQA Diamond 181/198; Refusal-100 89/100 | mistral-5-ecosystem-open-weight-license | Hugging Face (eidonix) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B (24B activos) | 1M | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Nucleo MXFP8 Flash-422B DUO (4x 96 GB) | 422B | 1M | GPQA Diamond 90,91 %; 1.229-1.334 tok/s agregados | no disponible | no disponible |

La comparativa con el nucleo MXFP8 de 4x 96 GB muestra que la variante WARMIND reduce a la mitad el numero de GPU necesarias manteniendo el mismo resultado en GPQA Diamond y la misma vision Pixtral.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bpw es extremadamente agresiva; la model card reporta una perdida de 1 pregunta en GPQA Diamond respecto a stock (181/198 a 180/198), pero el impacto en otras tareas no esta documentado.
- La reduccion de rechazo de 89/100 a 5/100 con `steering_scale = 1.0` implica un cambio de comportamiento de seguridad que puede aumentar la generacion de contenido no deseado; solo debe activarse con evaluacion previa.
- El modelo esta compilado y verificado unicamente para GPU Blackwell SM120 (gb202-tp2) con 2x 96 GB; no hay evidencia de funcionamiento en otras arquitecturas o configuraciones.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El recuento de parametros no esta verificado por la plataforma; el tamano real de pesos (168,3 GB en el repositorio) debe considerarse orientativo.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta variante.
- La conmutacion DUO anade un parametro de control (`steering_scale`) que debe gestionarse correctamente por peticion para evitar mezclar caches o comportamientos.
- Los guardrails opcionales estan desactivados por defecto; sin ellos, el comportamiento de la variante WARMIND no incluye protecciones anti-sicofancia ni escape de bucles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-BVT3-DUO-TP2-FLARE-gb202
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizacion BVT v3.1 de eidonix: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
