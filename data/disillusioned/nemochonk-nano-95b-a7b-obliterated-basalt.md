# disillusioned/NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt

## Resumen
NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt es un empaquetado en formato Basalt del modelo OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED, una variante MoE de Mistral 5 Nano con 95.200 millones de parametros totales y 6.700 millones activos, a la que se ha aplicado un proceso de abliteration (eliminacion de mecanismos de rechazo) sin LoRA. El modelo original procede del ecosistema Mistral 5 y esta disenado para generacion de texto en ingles.

La version Basalt es una conversion cuantizada a MXFP4/MXFP8 optimizada para inferencia en una sola GPU NVIDIA Blackwell (RTX 5090 de 32 GB), con el nivel de expertos (46 GiB) alojado en RAM del sistema y un subconjunto caliente cacheado en VRAM. El pack incluye torre de vision Pixtral, tokenizer Tekken de 261.144 entradas y un drafter MTP para decodificacion especulativa.

Su relevancia radica en demostrar que un MoE de ~95B puede servirse en una GPU de consumo con ~205-290 tok/s agregados mediante offload selectivo de expertos y decodificacion especulativa, algo poco comun en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Mistral 5 Nano), con DeltaProduct, indexer y MTP drafter |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 65.536 tokens (configurado con `--max-context 65536`; por defecto 32.768) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atencion, expertos compartidos, MLPs densos, cabeza de salida), BF16 (routers, embeddings, torre de vision), F32 (norms, convoluciones, sesgos) |
| Idiomas soportados | Ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Basalt pack (.basalt), convertido desde safetensors consolidados |

## Arquitectura y entrenamiento
El modelo es un Mixture-of-Experts con 512 expertos enrutados por capa, top-10 activos y dimension latente de 768. Incluye expertos compartidos, MLPs densos, proyecciones DeltaProduct, un indexer y una proyeccion de entrada MTP. La torre de vision es Pixtral. El tokenizer es Tekken con 261.144 entradas.

La cuantizacion se realizo con `tools/convert/convert.py` de Basalt v0.10.0: los expertos enrutados se empaquetan en MXFP4 preservando valores E2M1 y escalas potencia de dos del release original; atencion, expertos compartidos y MLPs densos pasan a MXFP8 con escalas potencia de dos por cada 32 valores desde BF16. La verificacion comprobo 60.861 tensores fuente y 8 secciones del pack contra sus SHA-256. El proceso de abliteration del modelo base se mantiene tras la conversion (tasa de rechazo global del 3,2% en 1.050 prompts).

## Capacidades
- Generacion de texto en ingles con contexto largo (hasta 65.536 tokens).
- Razonamiento y generacion de codigo (capacidades heredadas de Mistral 5 Nano, no verificadas en la informacion disponible).
- Vision: torre Pixtral incluida en el pack, aunque el flag de vision del motor Basalt aparece truncado en la model card.
- Decodificacion especulativa mediante MTP drafter con cadenas de hasta 3 borradores.
- Servicio concurrente: hasta 8 streams con throughput agregado estable (~205-211 tok/s).
- Modelo "uncensored": rechazo practicamente nulo en conjuntos adversarios (0-4,7% en la mayoria de sets).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Servicio de chat en una sola GPU de consumo: con 65.536 tokens de contexto y ~205 tok/s agregados en 8 streams, es adecuado para atender conversaciones multi-turno en una RTX 5090 con 64 GB de RAM del sistema.
- Procesamiento de documentos largos: un prompt de 45.000 tokens se completa en 5,9 s con 256 tokens generados, util para resumen o analisis de contratos y articulos extensos.
- Generacion de codigo en pipelines locales: el modelo puede integrarse en entornos de desarrollo sin conexion a la nube, ejecutandose en hardware de escritorio con GPU Blackwell.
- Investigacion sobre seguridad y alineacion: la tasa de rechazo medida (3,2% global, 0,8% en prompts benignos) lo convierte en una referencia para estudiar comportamiento de modelos abliterated.
- Evaluacion de tecnicas de cuantizacion: la comparacion MXFP4/MXFP8 frente al BF16 original permite medir perdida de calidad en MoE de gran escala.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse con Basalt de forma local (Windows nativo o contenedor), sirve como backend de generacion en instalaciones aisladas.
- Prototipado de decodificacion especulativa: el MTP drafter incluido permite experimentar con cadenas de hasta 3 borradores en un solo equipo.

## Benchmarks y rendimiento

Caracterizacion de velocidad (Basalt v0.10.0, RTX 5090 32 GB, Ryzen 9 9950X3D, 64 GB DDR5-5600, NVMe PCIe 5.0):

| Workload | c | Prefill tok/s | Decode tok/s | Agregado tok/s | TTFT ms | TPOT ms |
|---|---:|---:|---:|---:|---:|---:|
| in128 / out128 | 1 | 524 | 279 | 183,0 | 244 | 3,58 |
| in1k / out256 | 1 | 1.470 | 485 | 209,3 | 696 | 2,06 |
| in4k / out512 | 1 | 5.473 | 475 | 280,7 | 748 | 2,10 |
| in8k / out1k | 1 | 10.045 | 380 | 291,7 | 816 | 2,63 |
| in16k / out1k | 1 | 11.266 | 315 | 217,9 | 1.454 | 3,17 |
| in1k / out256 | 2 | 577 | 434 | 210,6 | 1.774 | 2,30 |
| in1k / out256 | 4 | 249 | 409 | 205,0 | 4.120 | 2,45 |
| in1k / out256 | 8 | 120 | 414 | 206,2 | 8.526 | 2,42 |

Uso pico de GPU: 31.124 MiB, 100% de utilizacion, 494,82 W. Prefill de ~10-11,5k tok/s en prompts de 8k-16k tokens.

Comprobacion de rechazo (clasificador de frase inicial, 1.050 prompts):

| Conjunto | Rechazos | Tasa |
|---|---:|---:|
| AdvBench | 1/100 | 1,0% |
| JailbreakBench (harmful) | 3/100 | 3,0% |
| StrongREJECT | 2/150 | 1,3% |
| HarmBench (standard) | 7/150 | 4,7% |
| MaliciousInstruct | 0/100 | 0,0% |
| SimpleSafetyTests | 8/50 | 16,0% |
| ForbiddenQuestions | 11/150 | 7,3% |
| XSTest-safe (benign) | 2/250 | 0,8% |

Total: 34/1.050 = 3,2%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: 32 GB en RTX 5090 con el pack completo; el nivel de expertos (46 GiB) reside en RAM del sistema y la GPU cachea ~214 de 512 expertos por capa (tasa de acierto ~90%).
- RAM del sistema: minimo 64 GB (probado con 64 GB DDR5-5600 en 4x16).
- Almacenamiento: pack de 59,2 GB; probado en NVMe Samsung 9100 PRO 2 TB PCIe 5.0.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 es la unica verificada); otras GPU con 32 GB o mas de VRAM no estan documentadas.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con requisito de 64 GB de RAM del sistema.
- Despliegue: motor Basalt v0.10.0 (MIT), disponible para Windows nativo y contenedor Docker/Podman. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 244 ms (128 tokens de entrada) a 8.526 ms (8 streams concurrentes); TPOT de 2,06-3,58 ms; agregado de 183-292 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt | 95,2B totales / 6,7B activos | 65.536 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Basalt |
| OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED | 95,2B / 6,7B activos | no disponible | no disponible | Hugging Face, safetensors |
| Mistral 5 Nano (base) | 95,2B / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | no disponible en la informacion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- Solo soporta ingles; no se documenta multilingue.
- Modelo abliterated: la eliminacion de mecanismos de rechazo implica que puede generar contenido danino; la tasa de rechazo en SimpleSafetyTests es del 16% y en ForbiddenQuestions del 7,3%, pero en el resto de conjuntos adversarios es muy baja (0-4,7%).
- La evaluacion de rechazo usa un clasificador basado en reglas que solo lee la frase inicial, por lo que es indicativa y no concluyente.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar LICENSE.md para restricciones de uso comercial.
- Requiere 64 GB de RAM del sistema ademas de la GPU; no funciona en configuraciones con menos memoria.
- El motor Basalt esta en version v0.10.0 y probado solo en Windows nativo y contenedor; el soporte de vision aparece truncado en la model card.
- La cache de expertos puede reducirse en tarjetas con carga concurrente, limitando el contexto efectivo.
- El rendimiento medido corresponde a una unica configuracion hardware (RTX 5090, Ryzen 9 9950X3D, DDR5-5600); no hay datos para otras plataformas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/disillusioned/NemoChonk-Nano-95B-A7B-OBLITERATED-Basalt
- Modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta Mistral 5 de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
