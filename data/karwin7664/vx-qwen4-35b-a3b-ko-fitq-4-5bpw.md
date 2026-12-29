# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw es una cuantización GGUF de tipo FITQ-128 a 4,5 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 bajo el ecosistema CUDAXceed/VoltaXceed. La cuantización es calibración libre (sin imatrix) y está orientada a GPUs Volta (Tesla V100), con un reparto híbrido entre memoria de GPU y memoria RAM del sistema para el shard PLE.

El modelo hereda la arquitectura MoE del base (`qwen4exp`: 40 capas, dimensión oculta H = 2048, 256 expertos enrutados con 8 activos más 1 experto compartido, dimensión de feed-forward d.ff = 512), con 56.376.690.560 parámetros totales según los metadatos del Hub y 3,5 mil millones de parámetros activos por token (nomenclatura A3B). Incluye una fase de adaptación al coreano mediante una LoRA fusionada en las proyecciones densas cuantizadas a Q8_0, además del drafter MTP oficial embebido para decodificación especulativa.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35,5B parámetros en hardware Volta con 16 o 32 GB de VRAM, algo que las cuantizaciones estándar de `llama.cpp` no cubren de forma nativa, y en que aporta un mecanismo de guarda de idioma que reduce las fugas de tokens foráneos en un 87,7× respecto a la variante sin adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia qwen4exp), 40 capas, H = 2048, 256 expertos enrutados, 8 activos + 1 experto compartido, d.ff = 512 |
| Parametros totales | 56.376.690.560 (56,4B) |
| Parametros activos | Aproximadamente 3,5B (denominacion A3B; no se detalla el conteo exacto en la model card) |
| Longitud de contexto | No disponible (la model card menciona KV f16 de 128K en la configuracion recomendada de 4× V100-16GB) |
| Tipos de cuantizacion | FITQ-128 a 4,5 bpw: FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter y en el shard PLE; tipos de tensor GGUF nativos FITQ_T2..FITQ_T5 (IDs 58..63) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (33,4 GB de repositorio; 21,86 GB de nucleo en GPU + 11,52 GB de shard PLE residente en RAM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion pura del checkpoint Qwen/Qwen4-35B-A3B: no hay preentrenamiento ni ajuste supervisado adicional en esta publicacion, sino una receta de cuantizacion sin calibracion (zero-imatrix) que combina FITQ_T4 para las proyecciones gate/up de los expertos, FITQ_T5 para las proyecciones down, Q8_0 para las proyecciones densas y BF16 para los routers (SQNR de 22,25 y 27,95 dB segun la model card). Sobre las proyecciones densas Q8_0 se fusiona una LoRA coreana con magnitud m = 0,15, que segun el autor reduce la probabilidad de fuga de tokens foraneos no controlada de 1,9206% a 0,0219%, un factor de 87,7×.

Incluye el drafter MTP oficial actualizado el 7 de diciembre de 2026 (capa `blk.40`, Q8_0 denso + expertos IQ4_NL) embebido en el propio archivo y un vocabulario de borrador de 64K que preserva caracteres Hangul (`qwen4_ko_vocab64k_ids.txt`), de modo que la decodificacion especulativa no requiere GPUs adicionales. Opcionalmente puede combinarse con un drafter auxiliar de 4 capas mas 1 de mezcla (`karwin7664/Qwen4-35B-A3B-KO-DMTP-v3`, 770 MiB) con tomas `attn_mix` en las capas L20/24/28/32/36 sobre una segunda Tesla V100. La model card tambien documenta una guarda de idioma en el motor VoltaXceed (`--lang-guard auto`) que, segun el autor, lleva las fugas de tokens CJK a 0/15 en el conjunto `komix15` sin bloquear peticiones en chino o japones ni solicitudes estructuradas en JSON/GBNF.

## Capacidades

- Generacion de texto en coreano, ingles y chino, con adaptacion especifica al coreano mediante LoRA fusionada.
- Razonamiento multi-paso y modo conversacional (`conversational` en los metadatos del Hub).
- Instrucciones en formato conversacional y generacion estructurada compatible con JSON y GBNF.
- Decodificacion especulativa mediante el drafter MTP oficial embebido.
- Compatibilidad opcional con un drafter auxiliar de capas `attn_mix` para acelerar aun mas la generacion.
- Guarda de idioma configurable en el motor de ejecucion para reducir fugas entre idiomas.
- Compatibilidad declarada con `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional en coreano sobre V100: el reparto 21,86 GB en GPU y 11,52 GB en RAM permite ejecutar el modelo en 4× V100-16GB con KV f16 de 128K, lo que lo hace apto para agentes con historial largo en entornos con hardware Volta ya amortizado.
- Generacion de texto estructurado (JSON, GBNF): la guarda de idioma del autor indica que las solicitudes JSON/GBNF pasan sin alteraciones, tal y como se documenta en la model card para el motor VoltaXceed.
- Traduccion y redaccion tecnica coreano-ingles-chino: la LoRA coreana y el vocabulario de borrador Hangul de 64K reducen las fugas de tokens entre idiomas en un factor de 87,7× respecto a la variante sin adaptacion.
- Servicio de inferencia acelerado con decodificacion especulativa: el drafter MTP embebido no consume GPUs adicionales; si se dispone de otra V100, el drafter auxiliar DMTP-v3 de 770 MiB puede acelerar la generacion en tareas de alta concurrencia.
- Evaluacion comparativa de cuantizaciones MoE: el repo publica SQNR de routers (22,25 / 27,95 dB) y tipos FITQ T2..T5 nativos en GGUF, lo que permite comparar calidad frente a Q8_0 y otras recetas en la misma familia de modelos.
- Investigacion en decodificacion especulativa sobre arquitecturas MoE: el modelo sirve como banco de pruebas para medir aceptacion de borradores MTP y DMTP en GPU Volta o Ampere con una base reproducible.
- Integracion en motores CUDAXceed/VoltaXceed: el modelo esta pensado para el hub unificado y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed), lo que facilita desplegarlo en distintos parques de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas de cuantizacion (SQNR de routers de 22,25 y 27,95 dB) y de la guarda de idioma (fugas de tokens foraneos de 1,9206% a 0,0219%, y 0/15 en `komix15`), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Memoria en GPU: 21,86 GB para el nucleo del modelo, mas 11,52 GB de shard PLE residente en RAM del host (total aproximado de 33,4 GB entre GPU y RAM).
- Configuracion recomendada por el autor: 4× V100-16GB con KV f16 de 128K, 1× V100-32GB o, como opcion "Flagship", 2× V100-16GB con cero fallos de memoria.
- GPUs objetivo: Volta (Tesla V100, Titan V) con VoltaXceed como build principal; tambien compatible con Ampere (A100, CMP 170HX, RTX 30), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Hopper (H100 SXM5/PCIe/NVL, H200, GH200), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark), segun los forks listados en la model card.
- Cabe en GPU de consumo: si, por ejemplo en RTX 3090/4090, siempre que se respeten los 21,86 GB de nucleo mas el shard en RAM; no hay datos de pruebas concretas en esas tarjetas en la informacion disponible.
- Opciones de despliegue: VoltaXceed o CUDAXceed (el motor requiere los tipos de tensor FITQ_T2..FITQ_T5, IDs 58..63, con las PR #7 / PR #8+). Para una variante 8 bits compatible con `llama.cpp` estandar, el autor remite a `karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0`. TGI, vLLM y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56,4B totales (aprox. 3,5B activos) | No disponible (KV f16 de 128K en la config recomendada) | Benchmarks no disponibles; SQNR de routers 22,25 / 27,95 dB | Apache 2.0 | GGUF en Hugging Face (2.172 descargas), motor VoltaXceed/CUDAXceed |
| VX-Qwen4-35B-A3B-KO-Q8_0 (mismo autor) | 56,4B totales (aprox. 3,5B activos) | No disponible | No disponible | Apache 2.0 | Variante 8 bits compatible con `llama.cpp` estandar |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (aprox. 3,5B activos) | No disponible | No disponible | Apache 2.0 | Checkpoint original en Hugging Face |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar) | 770 MiB, 4+1 capas | No aplica | No disponible | No disponible | Hugging Face, para completar FITQ-4.5bpw en una segunda V100 |

## Limitaciones y advertencias

- La cuantizacion a 4,5 bpw con receta sin imatrix puede degradar la calidad frente al Q8_0 o al modelo original; la model card solo reporta SQNR de routers y de la guarda de idioma, no evaluaciones de tarea.
- Requiere un motor no estandar: los tipos FITQ_T2..FITQ_T5 (IDs 58..63) solo son compatibles con VoltaXceed / CUDAXceed, lo que impide usar inferidores generalistas como `llama.cpp` sin recurrir a la variante Q8_0 del mismo autor.
- El reparto de memoria exige 11,52 GB de RAM del host para el shard PLE, ademas de los 21,86 GB en GPU; en configuraciones con poca RAM la latencia puede degradarse de forma notable.
- La adaptacion al coreano (LoRA m = 0,15) esta fusionada en las proyecciones densas Q8_0; podria introducir sesgos hacia coreano en prompts ambiguos, aunque el autor documenta que las peticiones en chino, japones y las solicitudes JSON/GBNF pasan sin cambios.
- La guarda de idioma `--lang-guard auto` es una opcion del motor y no una capacidad del modelo: sin ella, el riesgo de fugas de tokens foraneos vuelve a los valores medidos sin guarda.
- Licencia Apache 2.0 en el modelo base y en esta cuantizacion; no se detallan restricciones adicionales para uso comercial, pero la responsabilidad del uso del drafter auxiliar DMTP-v3 queda fuera del apache-2.0 declarado en esta ficha.
- No se han publicado cifras de MMLU, HumanEval, GSM8K ni latencias, por lo que cualquier decision de produccion deberia basarse en mediciones propias.
- El autor describe el motor CUDAXceed y sus forks con enlaces externos; la ficha no certifica el estado ni la seguridad de esos repositorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Red social: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion FITQ: https://github.com/wjsghk7664/fitq-Volta
