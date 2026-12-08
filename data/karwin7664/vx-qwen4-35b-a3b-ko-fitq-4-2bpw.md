# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw es una cuantizacion GGUF-nativa del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el paraguas del proyecto VoltaXceed. Se trata de una variante FITQ-128 de 4,2 bits por peso (bpw) sin imatrix de calibracion (zero-imatrix), orientada especificamente a la inferencia en GPUs Tesla V100 mediante el motor VoltaXceed. El modelo base es un transformer MoE con 40 capas, dimension oculta de 2048, 256 expertos enrutados de los cuales 8 estan activos mas 1 experto compartido, y una dimension de feed-forward de 512 por experto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una receta de cuantizacion propietaria (FITQ-128) que emplea tipos de tensor GGUF no estandar (FITQ_T2 a FITQ_T5, IDs 58 a 63), una adaptacion al coreano mediante LoRA con escala m=0.15 que reduce la fuga de tokens extranjeros, y un drafter MTP oficial embebido que permite decodificacion especulativa sin GPUs adicionales. El resultado es un nucleo de 20,52 GB que cabe en una unica V100 de 32 GB, complementado con un shard PLE de 11,52 GB residente en RAM del host.

El modelo conserva los idiomas del base (coreano, ingles y chino) y se distribuye con licencia Apache-2.0. No obstante, su uso esta fuertemente ligado al motor VoltaXceed: no es compatible con llama.cpp estandar debido a los tipos de tensor propietarios, lo que limita su portabilidad frente a cuantizaciones convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512) |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | 8 de 256 expertos enrutados + 1 compartido por token (no se especifica el total activo en la informacion disponible) |
| Longitud de contexto | No disponible (la variante 4.5bpw menciona 128K f16 KV, pero no se confirma para esta variante) |
| Tipos de cuantizacion | FITQ-128: FITQ_T4 en gate/up/down, Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 shards: 00001-of-00003 a 00003-of-00003) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas, dimension oculta de 2048 y 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido adicional. Cada experto tiene una dimension de feed-forward de 512. Esta configuracion busca un equilibrio entre capacidad total (56,4 mil millones de parametros) y coste computacional por token.

La cuantizacion aplicada por karwin7664 emplea la receta FITQ-128 sin imatrix de calibracion: los tensores gate, up y down usan FITQ_T4, las proyecciones densas se cuantizan en Q8_0 con una LoRA coreana de escala m=0.15 integrada, y los routers se mantienen en BF16 con un SQNR declarado de 22,25 dB. El drafter MTP oficial (actualizacion del 7 de diciembre de 2026, commit e45bb95) se incluye embebido con proyecciones densas en Q8_0 y expertos en IQ4_NL, junto con un vocabulario de borrador de 64K que preserva el hangul. Adicionalmente, la model card menciona la posibilidad de emparejar un drafter auxiliar DMTP-v3 de 770 MiB en una V100 secundaria para aceleracion 4+1.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-turno gracias a la arquitectura MoE del modelo base.
- Decodificacion especulativa nativa mediante el drafter MTP embebido, sin necesidad de GPUs adicionales.
- Soporte opcional de un segundo drafter auxiliar (DMTP-v3) para aceleracion adicional en configuraciones multi-GPU.
- Guardia de idioma configurable (--lang-guard auto) que evita fugas de tokens extranjeros en respuestas en coreano.
- Soporte de peticiones estructuradas JSON y GBNF segun la model card.
- Compatibilidad con servidor HTTP estilo OpenAI y Ollama a traves de VoltaXceed.
- Adaptacion al coreano mediante LoRA que reduce la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206% a 0,0219%).

## Casos de uso

- Atencion al cliente en coreano: el modelo incorpora una LoRA especifica y una guardia de idioma que reducen la fuga de tokens extranjeros, lo que lo hace adecuado para conversaciones multi-turno con usuarios coreanos donde la coherencia linguistica es critica.
- Generacion de codigo y respuestas estructuradas: el soporte de JSON y GBNF permite integrar el modelo en pipelines que requieren salidas parseables, como extraccion de datos o generacion de configuraciones.
- Despliegue en infraestructura V100 existente: al caber en una unica V100 de 32 GB (o en configuraciones de 2 o 4 V100 de 16 GB), permite reutilizar hardware Volta que de otro modo quedaria infrautilizado para modelos de este tamano.
- Asistentes conversacionales multilingues (coreano-ingles-chino): util en entornos corporativos con equipos distribuidos en esos tres idiomas.
- Prototipado e investigacion en cuantizacion: la publicacion incluye una escalera completa de 7 niveles (2,2 a 5,1 bpw) con metricas KL, lo que facilita estudios comparativos sobre el impacto de la cuantizacion en calidad.
- Servicio HTTP compatible con OpenAI: el comando `vx serve` expone una API compatible, lo que permite sustituir endpoints de OpenAI en aplicaciones existentes sin cambios de codigo.
- Aceleracion de inferencia con decodificacion especulativa: el drafter MTP embebido reduce la latencia en generacion autoregresiva sin coste adicional de VRAM.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente a la referencia KO-Q8_0, calculadas sobre 27 prompts (bench12 + komix15) con 4.946 posiciones y bootstrap de 10.000 remuestreos por cluster de prompt:

| Metrica | Valor |
|---|---|
| KL_mean vs KO-Q8_0 | 0,08303 [0,0680, 0,0997] |
| KL_med | 0,01742 |
| p95 KL | 0,31039 |
| argmax (acierto) | 90,50% (4.476/4.946) |
| Tamano del nucleo | 20,52 GB |

Comparativa dentro de la escalera FITQ-128 del mismo autor:

| Variante | Tamano nucleo | KL_mean | KL_med | argmax |
|---|---:|---:|---:|---:|
| FITQ-2.2bpw | 12,46 GB | 0,51530 | 0,20507 | 74,20% |
| FITQ-2.8bpw | 15,15 GB | 0,28141 | 0,08513 | 81,58% |
| FITQ-3.4bpw | 17,16 GB | 0,17944 | 0,04414 | 85,83% |
| FITQ-3.7bpw | 18,50 GB | 0,12514 | 0,02938 | 88,52% |
| FITQ-4.2bpw | 20,52 GB | 0,08303 | 0,01742 | 90,50% |
| FITQ-4.5bpw | 21,86 GB | 0,07574 | 0,01422 | 90,17% |
| FITQ-5.1bpw | 24,54 GB | 0,04593 | 0,00822 | 92,82% |
| KO-Q8_0 (ref) | 38,13 GB | 0,00000 | 0,00000 | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,52 GB para el nucleo del modelo, mas 11,52 GB de shard PLE residente en RAM del host (no en VRAM).
- GPU recomendadas: 1x Tesla V100-32GB, 2x V100-16GB o 4x V100-16GB (configuracion declarada con 0 fallos de asignacion).
- Cabe en GPU de consumo: no se menciona soporte para GPUs consumer (RTX 4090, etc.) en la informacion disponible; el motor VoltaXceed esta orientado a arquitectura Volta.
- Opciones de despliegue: exclusivamente VoltaXceed (comandos `vx chat` y `vx serve`). No es compatible con llama.cpp estandar debido a los tipos de tensor FITQ propietarios. Para una variante compatible con llama.cpp, el autor remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: no disponibles. La model card menciona decodificacion especulativa mediante drafter MTP embebido y un modo opcional 4+1 con drafter auxiliar, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | 56,4 B (MoE) | no disponible | GGUF FITQ | Apache-2.0 | Solo VoltaXceed |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4 B (MoE) | no disponible | GGUF Q8_0 | Apache-2.0 | llama.cpp compatible |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,4 B (MoE) | no disponible | GGUF FITQ | Apache-2.0 | Solo VoltaXceed |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B (MoE) | no disponible | safetensors | Apache-2.0 | Generico |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor VoltaXceed: los tipos de tensor FITQ (IDs 58-63) no son estandar y no funcionan en llama.cpp ni en la mayoria de runtimes de inferencia.
- Orientado a hardware Volta (V100); no se documenta compatibilidad con arquitecturas Ampere, Hopper o Ada Lovelace.
- La adaptacion al coreano se realizo mediante LoRA sobre proyecciones densas; el rendimiento en ingles y chino puede verse afectado por esta especializacion, aunque la model card afirma que las peticiones en chino y japones pasan sin alteracion.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- No se publican resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de divergencia KL frente a la referencia Q8_0.
- El shard PLE de 11,52 GB debe residir en RAM del host, lo que impone un requisito adicional de memoria del sistema no siempre disponible en entornos de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de un motor propietario (VoltaXceed, tambien Apache-2.0) condiciona el despliegue en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Variante 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Variante 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Variante 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Variante 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Variante 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
