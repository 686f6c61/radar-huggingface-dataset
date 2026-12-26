# keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1

## Resumen
DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 es una cuantizacion comunitaria en formato GGUF y Basalt del modelo DeepSeek-V4.1-Flash-1214, desarrollada por el usuario keneth-arias a partir del overlay "Unbound" de nokeep y de los tensores pre-cuantizados GSQ-RCO de ISTA-DASLab. El modelo emplea una arquitectura Mixture-of-Experts (MoE) con vision integrada y un drafter especulativo DSpark, y esta pensado para despliegue local en dos GPU Blackwell de 16 GB con 64 GB de RAM de sistema y almacenamiento NVMe.

La variante IQ1 combina tensores pre-cuantizados con ediciones nativas codificadas por separado, reduciendo el peso total hasta 237 GB aproximadamente (frente a los 748.494 millones de parametros del checkpoint original). El autor advierte explicitamente de que la cuantizacion IQ es con perdida y de que el overlay Unbound modifica el comportamiento de rechazo (refusal behavior), por lo que debe evaluarse antes de exponerlo a usuarios. Su relevancia actual radica en que demuestra que un modelo MoE de casi 750.000 millones de parametros puede servirse en hardware de consumo dual-GPU con decodificacion especulativa verificada y contexto configurado de hasta 262.144 tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con rama de vision y drafter especulativo DSpark |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado en el servidor de referencia) |
| Tipos de cuantizacion | IQ1 (GSQ-RCO), IQ4_NL (tabla Engram), MXFP4/BF16 (drafter), BF16 (vision), FP8/FP4 en KV cache |
| Idiomas soportados | no disponible |
| Licencia | mit-and-apache-2-0 (tag license: other) |
| Formato de pesos | GGUF (6 shards + 2 companions) y Basalt (2 packs de 237,20 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion derivada, no un entrenamiento nuevo. Parte de deepseek-ai/DeepSeek-V4.1-Flash-1214, pasa por el overlay nokeepai/DeepSeek-V4.1-Flash-1214-Unbound y los tensores ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF, y el autor combina tensores pre-cuantizados con ediciones nativas codificadas por separado. La arquitectura subyacente es Mixture-of-Experts con atencion sliding-window (filas FP8 nativas) y filas comprimidas FP4 para la KV cache, ademas de una tabla Engram separada de aproximadamente 103 GiB y un drafter DSpark que actua como modelo borrador para decodificacion especulativa verificada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable del empaquetado es la gestion hibrida de memoria: en el modo peer verificado, cada capa coloca 53 expertos en GPU 1, 172 en RAM y 159 en SSD, mientras GPU 0 retiene copias en cache adicionales; de los 102,44 GiB de pesos de expertos, 42,4 GiB permanecen respaldados en SSD junto con la tabla Engram de 103 GiB. El engine mantiene trafico de SSD durante la generacion.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto configurado de hasta 262.144 tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; sin benchmarks publicados en la informacion disponible).
- Vision por imagen: pipeline image-text-to-text con modulo mmproj en BF16 y modo `--vision dynamic` en el servidor Basalt.
- Decodificacion especulativa mediante drafter DSpark (MXFP4/BF16), con `--spec 6` y 32 expertos asignados al borrador.
- Modo de razonamiento desactivable (`--reasoning off` en llama-server).
- Compatible con endpoints (`endpoints_compatible`) y etiqueta `conversational`.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso
- Despliegue local en estacion de trabajo con dos RTX 5070 Ti de 16 GB: el pack Basalt con drafter MXFP8 permite chat interactivo a 43,5-45,8 tokens/s a 300 W por tarjeta, adecuado para asistencia de codigo y analisis de documentos sin salida a la nube.
- Analisis de imagenes en local: la rama de vision en BF16 permite procesar capturas, diagramas o documentos escaneados dentro del mismo endpoint image-text-to-text.
- Conversaciones largas con cache de conversacion: la configuracion de cache en disco (hasta 16.384 MiB) y reanudacion tras interrupcion (primer token en 0,47 s reutilizando 16.554 tokens) lo hace apto para sesiones de depuracion prolongadas.
- Prototipado de agentes con contexto masivo: los 262.144 tokens configurados facilitan tareas de resumen de repositorios o analisis de logs extensos sin truncado agresivo.
- Evaluacion de comportamiento de refusal: al incorporar el overlay Unbound, sirve para estudiar el efecto de ediciones de alineacion en modelos MoE antes de llevar cambios a produccion.
- Servidor de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` permite exponerlo tras una API local para integrarlo en herramientas de desarrollo internas.
- Comparacion de formatos de cuantizacion: el repositorio publica tanto GGUF como Basalt, util para medir throughput y perplejidad entre IQ1 GSQ-RCO y UD IQ1 en un mismo banco de pruebas.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Throughput en chat (Basalt, 2x RTX 5070 Ti, 300 W) | 43,5 y 45,8 tokens/s en dos ejecuciones |
| Primer token tras prompt de 16.384 tokens | 12,58 s (MXFP8) / 13,07 s (chat de 16.525 tokens) |
| Prefill sin cache de 15.435 tokens | 1.263 y 1.275 tokens/s |
| Reanudacion tras interrupcion (16.554 tokens reutilizados) | 0,47 s hasta primer token |
| Perplejidad WikiText-2 | UD IQ1 inferior a GSQ-RCO IQ1 (valor numerico no disponible) |
| Comparativa DSpark (MXFP8 vs Q8_0) | Throughput cercano; MXFP8 con menor uso de GPU |
| MMLU, HumanEval, GSM8K | no disponible |

## Requisitos de hardware
- VRAM: dos GPU de 16 GB (RTX 5070 Ti) en modo peer; GPU 0 ejecuta la ruta densa y la atencion, GPU 1 aloja 53 expertos por capa.
- RAM de sistema: 64 GB recomendados; `--resident-budget-gib 46` y `--ram-reserve-mib 3072` en la configuracion verificada, con al menos 4,27 GiB libres medidos.
- Almacenamiento: SSD NVMe rapido obligatorio; 237,20 GB en Basalt o 237,28 GB en GGUF, con trafico de SSD continuo durante la generacion.
- No cabe en una unica GPU de consumo ni en GPU de 24 GB; requiere el esquema de offload hibrido GPU+RAM+SSD.
- Despliegue: Basalt en modo peer (`bin/basalt serve --gpu 0,1 --gpu-mode peer`) o llama.cpp `llama-server` con `--model-draft`, `--mmproj` y `--spec-type draft-dspark`.
- Ajuste de memoria verificado: reserva peer de 640 MiB deja al menos 515 MiB libres en GPU 1; con 320 MiB, GPU 1 cae a 41 MiB libres en conversaciones largas.
- Swap desactivado durante las pruebas; sin OOM kills registrados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Throughput | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1 | 748.494 M (MoE, IQ1) | 262.144 tokens | 43,5-45,8 tokens/s (2x16 GB) | mit-and-apache-2-0 | Hugging Face (este repo) |
| DeepSeek-V4.1-Flash-1214-Unbound (UD IQ1) | misma base | no disponible | inferior a GSQ-RCO en 6 pruebas estandar | no disponible | Hugging Face (nokeepai) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | misma base | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Cuantizacion IQ con perdida: el autor advierte que la cuantizacion IQ degrada la calidad y que UD IQ1 obtuvo menor perplejidad en WikiText-2.
- Overlay Unbound: modifica el comportamiento de rechazo del modelo; debe evaluarse antes de exponerlo a usuarios finales.
- El modelo no ha sido entrenado desde cero por este autor; se trata de una cuantizacion y empaquetado comunitario.
- Rendimiento medido en pruebas cortas con secuencias diferentes; no garantiza resultados en otros prompts o unidades SSD.
- Dependencia critica de almacenamiento NVMe: el trafico de SSD continua durante la generacion y afecta a la latencia.
- Licencia "other" con nombre mit-and-apache-2-0: revisar el fichero LICENSE antes de uso comercial, ya que las condiciones de la licencia del modelo base pueden aplicar en cascada.
- Idiomas soportados y capacidades de tool calling sin documentar.
- Sesgo y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/keneth-arias/DeepSeek-V4.1-Flash-1214-Unbound-GSQ-RCO-IQ1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Tensores GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Repositorio Basalt (commit de referencia): https://github.com/jesdga95/basalt/tree/cf65943e99c8f5b2316f374c3ab88b12bdcaf0d5
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cbe12fcefd4a7380bc3fafce8b91f6309e0f79f4
- Sitio de nokeep: https://nokeep.ai
