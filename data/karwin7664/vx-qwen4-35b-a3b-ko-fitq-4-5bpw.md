# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw es una cuantizacion GGUF-nativa de tipo FITQ-128 (4,5 bits por peso) del modelo Qwen/Qwen4-35B-A3B, un transformer disperso de tipo mixture-of-experts (MoE) con 40 capas, dimension oculta de 2048 y 256 expertos enrutados de los que se activan 8 mas 1 compartido. La publica el usuario karwin7664 bajo licencia Apache 2.0, con adaptacion especifica al coreano y un borrador MTP (multi-token prediction) integrado para decodificacion especulativa.

El modelo resuelve un problema muy concreto: servir un MoE de gran tamano en hardware Volta (Tesla V100) con calidad cercana al modelo de referencia cuantizado en 8 bits. Para ello emplea una receta de cuantizacion sin calibracion (zero-imatrix) que combina tipos FITQ_T4 para las proyecciones gate/up, FITQ_T5 para down, Q8_0 para las proyecciones densas y BF16 para los routers, con un LoRA coreano (m=0,15) embebido en las proyecciones densas.

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 56.376 millones de parametros totales en 4x V100-16GB con 128K de contexto en KV f16, alcanzando velocidades de generacion de 223 a 286 tok/s segun la configuracion de decodificacion especulativa, y un throughput de prefill de hasta 7.938 tok/s con la opcion pf_hi. Requiere el motor VoltaXceed (no es compatible con llama.cpp estandar) por el uso de tipos de tensor GGUF propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion estandar y capa MTP integrada |
| Parametros totales | 56.376.690.560 (56,38 B) |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 totales (por capa) |
| Longitud de contexto | 128K (KV en f16) |
| Tipos de cuantizacion | FITQ-128 a 4,5 bpw: FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (expertos del MTP) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, ids 58..63) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con H=2048, 256 expertos enrutados de los que se activan 8 por token, mas 1 experto compartido, y dimension de feed-forward de 512 por experto. La cuantizacion FITQ-128 se aplica sin matriz de importancia (zero-imatrix), lo que simplifica el pipeline de produccion al eliminar la fase de calibracion con datos. Los routers se mantienen en BF16 para preservar la calidad de enrutamiento, con un SQNR medido de 22,25 dB y 27,95 dB.

La innovacion principal es la capa MTP oficial del 7 de diciembre de 2026 (blk.40), extraida del checkpoint Qwen/Qwen4-35B-A3B@e45bb95, que actua como borrador para decodificacion especulativa sin consumir GPUs adicionales. Se complementa con un vocabulario borrador de 64K que preserva el Hangul (qwen4_ko_vocab64k_ids.txt). Opcionalmente se puede emparejar con un borrador auxiliar DMTP-v3 (770 MiB, con taps attn_mix en las capas L20/24/28/32/36) en una V100 adicional. El LoRA coreano (m=0,15) se incorpora en las proyecciones densas Q8_0 y reduce la probabilidad de fuga de tokens extranjeros de 1,9206% a 0,0219% (factor 87,7x).

## Capacidades

- Generacion de texto conversacional multi-turno en coreano, ingles y chino.
- Razonamiento y generacion de codigo (heredados del modelo base Qwen4-35B-A3B).
- Decodificacion especulativa con MTP integrado (modos Strict y Relax) y borrador auxiliar opcional DMTP-v3.
- Guardia de idioma (--lang-guard auto) que evita fugas de tokens CJK no deseados sin bloquear peticiones legitimas en chino o japones.
- Soporte de peticiones estructuradas JSON y GBNF a traves del motor VoltaXceed.
- Capacidad multilingue limitada a ko/en/zh; no se documentan otros idiomas.
- Modo de prefill troceado (chunked prefill) con opcion pf_hi para mayor throughput.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno con hasta 128K tokens de contexto, adecuado para historiales largos de soporte, con la guardia de idioma activa para evitar respuestas en idiomas no deseados.
- Generacion de codigo en produccion: al heredar las capacidades del Qwen4-35B-A3B, puede integrarse en pipelines de revision o autocompletado, con throughput de hasta 286 tok/s en 4x V100-16GB.
- Procesamiento de documentos largos en coreano: el prefill de hasta 7.938 tok/s con pf_hi permite indexar o resumir contratos, informes o expedientes de decenas de miles de tokens.
- Servicio de inferencia de bajo coste en infraestructura Volta heredada: permite reutilizar V100-16GB existentes en lugar de migrar a A100/H100, con 21,86 GB de nucleo en GPU y 11,52 GB de PLE en RAM del host.
- Traduccion y adaptacion ko-en-zh: adecuado para flujos de localizacion donde se requiere mantener terminologia y formato, con salida estructurada JSON.
- Despliegue con decodificacion especulativa en produccion: el MTP integrado ofrece un incremento medido de aceptacion del 26,7% (Strict) y 26,6% (Relax), util para reducir latencia en servicios interactivos.
- Evaluacion comparativa de cuantizaciones: la escalera de 7 niveles FITQ-128 permite elegir el compromiso calidad/memoria (KL_mean de 0,51530 a 0,04593) segun el hardware disponible.

## Benchmarks y rendimiento

Calidad frente a la referencia KO-Q8_0 (N=27 prompts, n_pos=4.946, bootstrap de 10.000 remuestreos, IC 95%):

| Metrica | Valor |
|---|---|
| KL_mean | 0,07574 [0,0626, 0,0899] |
| KL_med | 0,01422 |
| p95 KL | 0,29241 |
| argmax | 90,17% (4.460/4.946) |

Rendimiento en 4x V100-16GB NVLink (877,5 MHz, 0 misses, bench12, --lang-guard auto):

| Configuracion | tok/s |
|---|---|
| Sin MTP | 141,46 |
| @embedded Strict (--no-relax) | 223,38 |
| @embedded Relax | 235,53 |
| 4+1 DMTP-v3 Strict | 254,27 (1,80x) |
| 4+1 DMTP-v3 Relax | 269,60 (1,91x, chain7) |
| calib4 Strict | 286,69 |
| R=8 steady | 703,30 |

Prefill troceado S4 (4x V100-16GB NVLink):

| Contexto | def hi+lo (tok/s) | --opt-in pf_hi (tok/s) |
|---|---|---|
| 4K | 4.540 | 6.190 |
| 16K | 5.204 | 7.823 |
| 32K | 5.070 | 7.938 |
| 64K | 4.742 | 7.241 |
| 128K | 4.273 | 6.354 |

Tras la actualizacion PR #8 + MTP oficial del 7 de diciembre: la aceptacion media de @embedded subio un 26,7% en Strict (tau de 2,025 a 2,565) y un 26,6% en Relax (tau de 2,149 a 2,720, 255,83 tok/s, pico p02 de 354,86 tok/s). El servicio 4+1 DMTP-v3 Strict alcanzo 353,89 tok/s con N=2 y 421,60 tok/s con N=4 (446,04 tok/s con solapamiento de decodificacion).

## Requisitos de hardware

- VRAM estimada: 21,86 GB de nucleo en GPU mas 11,52 GB de shard PLE IQ4_NL en RAM del host.
- GPU recomendadas: 4x Tesla V100-16GB con NVLink (128K KV f16, configuracion Flagship con 0 misses), 1x V100-32GB o 2x V100-16GB.
- No cabe en GPUs de consumo con menos de 16 GB; requiere Volta o superior con soporte de los tipos FITQ.
- Motor de despliegue obligatorio: VoltaXceed (PR #7 / PR #8+); no es compatible con llama.cpp estandar. Para una variante compatible con llama.cpp en 8 bits, el autor remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: 141,46 tok/s sin MTP, hasta 286,69 tok/s con calib4 Strict y 703,30 tok/s en regimen R=8; prefill de 4.273 a 7.938 tok/s segun contexto y opcion.
- Borrador auxiliar opcional DMTP-v3 (770 MiB) en una V100 adicional para el modo 4+1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL_mean vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw (este) | 56,38 B totales, MoE | 128K | 0,07574 | Apache 2.0 | 672 descargas |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,38 B totales, MoE | 128K | 0,04593 | Apache 2.0 | mismo autor |
| VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw | 56,38 B totales, MoE | 128K | 0,08303 | Apache 2.0 | mismo autor |
| VX-Qwen4-35B-A3B-KO-Q8_0 (referencia) | 56,38 B totales, MoE | 128K | 0,00000 | Apache 2.0 | mismo autor, 38,13 GB |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Requiere el motor VoltaXceed: no funciona en llama.cpp estandar ni en la mayoria de runtimes GGUF convencionales.
- Idiomas limitados a coreano, ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- El LoRA coreano esta optimizado para evitar fugas de tokens extranjeros, pero puede introducir sesgos hacia el coreano en contextos multilingues.
- Riesgo de alucinacion inherente al modelo base y agravado por la cuantizacion a 4,5 bpw (KL_mean de 0,07574 frente a Q8_0).
- La calidad depende del hardware: las cifras de throughput y aceptacion se midieron en V100 con NVLink y reloj fijo; en otras configuraciones pueden variar.
- El modo 4+1 DMTP-v3 consume una GPU adicional para el borrador auxiliar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- La fecha de creacion (2026-12-08) y las referencias a una actualizacion oficial de diciembre de 2026 deben tratarse con cautela si el modelo base no esta disponible publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Borrador auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante compatible con llama.cpp (Q8_0): https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Nivel 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Nivel 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Nivel 3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Nivel 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Nivel 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Nivel 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
