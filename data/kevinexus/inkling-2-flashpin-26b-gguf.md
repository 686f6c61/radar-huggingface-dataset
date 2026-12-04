# kevinexus/Inkling-2-FlashPin-26B-GGUF

## Resumen

Inkling-2-FlashPin-26B es una cuantizacion GGUF de un modelo MoE de 26.070.385.152 parametros derivado de `thinkingmachines/TML-d24-varloop-research`, el hermano de investigacion con bucle variable de Inkling 2. El autor del checkpoint cuantizado es kevinexus, que lo publica bajo licencia Apache-2.0 con un enfoque muy concreto: hacer que un MoE de 26B funcione en un iPhone 15 Pro usando exclusivamente CPU, con Metal desactivado, mediante un esquema de "expert offloading" que mantiene los expertos calientes fijados en RAM y transmite los frios desde el almacenamiento flash.

La arquitectura es un transformer de tipo mezcla de expertos con 128 expertos por capa y 24 bloques. El checkpoint esta destilado y calibrado para una sola pasada de bucle con top-4 expertos (`-passes 1 -k 4`), conservando los 128/128 expertos sin podar. Los expertos se reordenan por capa para que los 40 mas calientes ocupen los indices `0..39` y puedan fijarse permanentemente en RAM (`GGML_MMID_PIN_N=36..40`), mientras que los expertos frios `40..127` se transmiten bajo demanda desde NVMe.

Su relevancia actual es doble: por un lado demuestra que un MoE de 26B puede ejecutarse en hardware movil de gama alta con un consumo de RAM de unos 4,3 GB y velocidades de decodificacion de 19-22 tok/s; por otro, el checkpoint exige un parche opt-in de llama.cpp con kernels NEON/i8mm personalizados, lo que lo convierte en una pieza de investigacion aplicada mas que en un modelo listo para produccion. La model card lo describe explicitamente como "una demo de velocidad, no un asistente completo todavia".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos por capa, 24 bloques), destilado a 1 pasada de bucle con top-4 expertos |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | top-4 expertos por token (no se publica el recuento exacto de parametros activos) |
| Longitud de contexto | 200K cabecera (configuracion `200K` head), KV cache `8K Q8_0` en las pruebas publicadas |
| Tipos de cuantizacion | Mezcla por tensor: `gate_up` 23x Q2_K + L23 Q4_K; `down` 11x Q2_0 + 10x Q4_0 + 3x IQ4_NL; routers Q8_0; attention Q4_K/Q5_K/Q6_K/Q8_0; `output` Q4_K; `token_embd` IQ4_XS |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con parche especifico; tamano de fichero 10.080.548.288 B (9,39 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de bucle variable con 26,4B parametros, 24 bloques y 128 expertos por capa. Este checkpoint concreto es un destilado de una sola pasada con enrutamiento top-4, manteniendo intactos los 128 expertos (cero expertos podados). El autor aplica una reordenacion por capa de los expertos para que los 40 mas utilizados queden en los indices `0..39`, lo que permite fijarlos en RAM de forma permanente y transmitir el resto desde almacenamiento flash. La version v2 incorpora ademas un reentrenamiento con destilacion QAT del conjunto de trabajo (`qat40pareto`, 220 pasos) manteniendo exactamente el mismo layout de tensores.

El checkpoint requiere un parche opt-in de llama.cpp (contra `llama.cpp @ 8a97fa98` / `b12628`) que anade el override de 1 pasada, el pinning de los Hot-40 expertos, solapamiento asincrono de `down` emparejado, el mecanismo CECAR y kernels ARM64 NEON/i8mm personalizados. No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion es una mezcla heterogenea por tensor, no un esquema uniforme, lo que explica el tamano final de 9,39 GiB para un modelo de 26B.

## Capacidades

- Generacion de texto conversacional multi-turno (la demo publica muestra una conversacion de 3 turnos en modo avion).
- Razonamiento aritmetico y matematico basico, evaluado con un prompt especifico de matematicas (`p_math`).
- Tool calling / function calling, evaluado con BFCL (Berkeley Function Calling Leaderboard).
- Seguimiento de instrucciones, evaluado con IFEval.
- Razonamiento logico y de conocimiento general, evaluado con GSM8K-Hard, MATH-500, Logic y GPQA en el conjunto de 236 items.
- Inferencia on-device en iOS (iPhone 15 Pro) y Apple Silicon, solo CPU, con Metal desactivado.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede mantener conversaciones multi-turno en modo avion con un consumo de 4,2-4,3 GB de RAM y unos 19,7 tok/s de media en la demo publicada, lo que lo hace adecuado para aplicaciones de asistente personal sin conexion.
- Pruebas de concepto de LLM on-device: util para investigadores que quieran medir el comportamiento real de un MoE de 26B con expert offloading en hardware movil, con logs crudos y harness iOS publicados en el repositorio `kevindechang/inkling-ios`.
- Evaluacion de tool calling en entornos con recursos limitados: el modelo obtiene 13/20 (65%) en BFCL con CECAR desactivado y 11/20 (55%) en la ruta OPT, lo que permite experimentar con function calling en dispositivo sin depender de la nube.
- Generacion de texto con contexto largo en Apple Silicon: la configuracion de 200K de cabecera y KV cache de 8K Q8_0 permite probar tareas de resumen o QA sobre documentos extensos en un Mac M4 Pro con CPU.
- Investigacion sobre destilacion y cuantizacion de MoE: el layout de cuantizacion mixta (Q2_K, Q2_0, IQ4_NL, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) y el reentrenamiento QAT sirven como caso de estudio reproducible para quienes trabajen en compresion de modelos.
- Benchmarking de kernels ARM64: los kernels NEON/i8mm personalizados y el esquema de pinning permiten medir el impacto del solapamiento asincrono y del offloading de expertos en latencia y throughput en movil.
- Prototipado de asistentes con instrucciones en ingles en entornos sin GPU: el modelo puede desplegarse en CPU pura con llama.cpp parcheado, util para entornos embebidos o de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de 80 items en Mac M4 Pro, CPU-only, no en el telefono; y conjunto de 236 items en Mac):

| Benchmark | Configuracion | Resultado |
|---|---|---|
| BFCL | v2, CECAR off, ruta OPT, 20 items | 13/20 (65%) |
| BFCL | v2, ruta OPT, 20 items | 11/20 (55%) |
| BFCL | v2, 236 items, ruta telefono 2.700 MB / 36 pin, run 1 | 60,5% / 76 |
| BFCL | v2, 236 items, routing off | 78,9% |
| IFEval | v2, 236 items, ruta telefono 2.700 MB / 36 pin, run 1 | 47,5% / 40 |
| IFEval | v2, 236 items, routing off | 65,0% |
| Razonamiento (GSM8K-Hard 15 + MATH-500 10 + Logic 10 + GPQA 10) | v2, 236 items, ruta telefono, run 1 | 44,2% / 120 |
| Media de 3 categorias (razonamiento, tool calling, IFEval) | v2, CECAR off | 56,5% |

Rendimiento en iPhone 15 Pro (v2, `v35d`, desenchufado, termica nominal):

| Metrica | Valor |
|---|---|
| Decodificacion mediana (prompt `p_math` de 66 tokens, 200 generados) | 22,46 tok/s (3 runs, 20,79-22,83) |
| Decodificacion mediana (prompt `v34_mix` de 127 tokens, 200 generados) | 20,86 tok/s (20,64-23,03) |
| Prefill en caliente + primer logit | ~0,7 s (segundo turno en caliente de 40 tokens, no TTFT extremo a extremo) |
| RAM pico | 4.315 MB |
| Ruta corta posterior (cache 2.700 MB, 36 expertos fijados, CECAR bonus 1.0) | 19,6 tok/s (math), 19,2 tok/s (mix), pico 3,74 GB |
| Decodificacion mas larga publicada (v2) | 285 tokens a 19,26 tok/s (~15 s) |
| Decodificacion mas larga publicada (v1) | 400 tokens a 18,36 tok/s (~22 s) |

No se ha medido una generacion continua de 10 minutos ni existe una referencia de 3 pasadas a plena precision para este modelo. La model card advierte que el tamano de muestra es pequeno.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 9,39 GiB; en iPhone 15 Pro el pico medido es de 4.315 MB con la ruta `v35d` y 3,74 GB con la ruta corta de 2.700 MB de cache.
- GPU recomendadas: no aplica en el caso documentado; la inferencia se ejecuta solo en CPU con Metal desactivado. En Apple Silicon (Mac M4 Pro) se han ejecutado las evaluaciones de calidad en CPU-only.
- Cabe en consumer GPU: el modelo esta pensado para CPU y almacenamiento flash; no se documenta despliegue en GPU de consumo. El tamano de 9,39 GiB permitiria en teoria cargarlo en GPUs con 12 GB o mas, pero no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-inkling-ios.patch` (contra `llama.cpp @ 8a97fa98` / `b12628`); harness iOS en `kevindechang/inkling-ios`. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 22,46 tok/s de decodificacion mediana en iPhone 15 Pro en la ruta `v35d`, 19,6 tok/s en la ruta corta; prefill en caliente de ~0,7 s para 40 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-FlashPin-26B (este) | 26,4B MoE, top-4 | 200K cabecera, KV 8K Q8_0 | On-device iPhone, CPU, expert offloading | Apache-2.0 | GGUF en HF + parche llama.cpp |
| thinkingmachines/TML-d24-varloop-research (base) | 26,4B MoE, bucle variable | no disponible | Investigacion, bucle variable | Apache-2.0 | HF |
| Inkling 2 Mini (mencionado) | no disponible | no disponible | Checkpoint de 3 pasadas fijas | no disponible | no disponible |

No se dispone de datos publicados de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere un parche especifico de llama.cpp; no funciona con llama.cpp estandar ni con otros motores de inferencia sin adaptacion.
- La model card lo describe como "una demo de velocidad, no un asistente completo todavia"; los benchmarks tienen tamano de muestra pequeno (20, 40, 76, 80 y 120 items segun la prueba).
- No existe una referencia de 3 pasadas a plena precision para medir la perdida de calidad por la destilacion a 1 pasada y la cuantizacion mixta.
- El rendimiento depende fuertemente de la ruta de ejecucion: con routing off el BFCL sube a 78,9% y el IFEval a 65,0%, frente a 60,5% y 47,5% con la ruta de telefono con pinning.
- No se ha medido generacion continua de 10 minutos; la decodificacion mas larga publicada es de 285 tokens (v2) y 400 tokens (v1).
- El modelo esta calibrado para top-4 expertos y 1 pasada; usarlo con otra configuracion puede degradar la calidad de forma no documentada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de razonamiento (44,2% en la ruta de telefono) sugieren margen de mejora.
- Aunque la licencia es Apache-2.0, el uso comercial en produccion requeriria validar el parche de llama.cpp y el harness iOS, que son contribuciones del autor y no forman parte del modelo base.
- Los ficheros bajo `candidates/` no son la release recomendada; la model card indica que v2 es el fichero recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/kevinexus/Inkling-2-FlashPin-26B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio del proyecto (codigo, parche llama.cpp, harness iOS, logs): https://github.com/kevindechang/inkling-ios
- Parche de llama.cpp: https://github.com/kevindechang/inkling-ios/blob/main/patches/llama.cpp-inkling-ios.patch
- Documentacion v3: https://github.com/kevindechang/inkling-ios/blob/main/docs/V3.md
- Logs de evaluacion iPhone 15 Pro v36 v2: https://github.com/kevindechang/inkling-ios/tree/main/eval/results/iphone15pro_v36_v2
- Demo en X (32 s, modo avion, 3 turnos): https://x.com/kev1nchang/status/2127389645881405585
