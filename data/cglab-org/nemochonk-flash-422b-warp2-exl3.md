# cglab-org/NemoChonk-Flash-422B-Warp2-EXL3

## Resumen

NemoChonk-Flash-422B-Warp2-EXL3 es una cuantizacion EXL3 de precision mixta del modelo MoE mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por cglab-org. Se ha construido con receta de compactacion de neuronas muertas por experto y asignacion de bits guiada por saliencia, preservando los 512 expertos enrutados por capa (36 capas MoE, 18.432 expertos en total) sin poda de expertos ni reutilizacion de pesos de terceros.

El checkpoint resultante ocupa unos 89,0 GiB en disco con una media de 1,99 bits por peso (bpw) y esta pensado para caber en una unica maquina con 128 GB de memoria unificada (NVIDIA DGX Spark, AMD Strix Halo, Apple Silicon M-series). El autor reporta 94/100 en TEB Hardmode, 100,0% en IFEVAL, 96,0% en CRUXEval, 86,0% en MMLU-Pro y 68,0% en LiveCodeBench (n=1), y una tasa de decodificacion de 13,3 tok/s en un AMD Strix Halo de 128 GB con WarpGrid ROCm.

Es relevante ahora porque permite desplegar en local un modelo MoE de tamano muy grande con cuantizacion agresiva de 2 bpw en hardware de consumo y unificado, siempre que se use el motor WarpGrid (v0.10.5+ u origin/main), que es el unico que soporta la dimension oculta variable por experto generada por la compactacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas MoE, 512 expertos enrutados por capa; expertos compartidos y densos segun el modelo base) |
| Parametros totales | 47.323.413.803 (metadatos Hub; el nombre comercial indica 422B y el sufijo A24B indica 24B activos, datos no verificados en la informacion disponible) |
| Parametros activos | A24B segun el nombre del checkpoint; no disponible como cifra verificada |
| Longitud de contexto | 262.144 tokens en la receta de servicio (--max-seq-len 262144); evaluado con --max-seq-len 65536 |
| Tipos de cuantizacion | EXL3 v1.7.5, codebook mul1, mixed-bit guiado por saliencia: lm_head 6,0 bpw, atencion/FFN densa/expertos compartidos 3,5 bpw, expertos enrutados 2,5 / 2,0 / 1,5 bpw (media 1,99 bpw) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors con trellis EXL3 (custom_code), 89,0 GiB en disco; repositorio de 94,8 GB |

## Arquitectura y entrenamiento

El modelo es un MoE derivado del checkpoint original mistralai/NemoChonk-Flash-422B-A24B-Preview, del que se conservan los pesos originales de Mistral. Antes de la cuantizacion EXL3 se auditaron los 18.432 expertos enrutados sobre los pesos oficiales MXFP4 (criterio max w1 scale < 2^-15), detectando hasta un 75,35% de neuronas muertas en la capa 16 y un 73,21% en la capa 12. Se compactaron 7.496 de los 18.432 expertos, eliminando 15,33% (20,25 millones) de neuronas ocultas muertas de forma declarada como sin perdida, manteniendo cada experto superviviente con anchura I_e >= 128 y multiplo de 128 para tiles Hadamard-128 alineados.

La cuantizacion EXL3 emplea out_scales: auto, moe_router_bias_space: logit y per_expert_hidden_dim: true. La asignacion de bits es por experto y guiada por saliencia: los 152 expertos mas importantes de cada capa reciben 2,5 bpw, los 152 intermedios 2,0 bpw y los 208 mas frios 1,5 bpw, frente a 3,5 bpw para atencion, FFN densa y expertos compartidos, y 6,0 bpw para lm_head. El checkpoint es solo texto: se omiten el codificador visual y el MTP del modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation en el Hub).
- Razonamiento evaluado en MMLU-Pro (86,0% en la bateria del autor).
- Generacion de codigo: 68,0% en LCB-150 con n=1, incluyendo 100% en problemas faciles y 100% en ejecucion de codigo, y 96,0% en CRUXEval.
- Seguimiento de instrucciones: 100,0% en IFEVAL en la bateria reportada.
- Tool calling y function calling: 94/100 en tool-eval-bench v3.3.1 Hardmode (109 escenarios).
- Soporte de modo thinking en la evaluacion (--eval-thinking) y capacidad multilingue no documentada.
- Capacidad de ventana larga: hasta 262.144 tokens configurados en WarpGrid (evaluado a 65.536).
- No incluye vision ni audio (solo texto; codificador visual omitido).

## Casos de uso

- Despliegue local en estacion de trabajo de 128 GB: el checkpoint cabe en 89,0 GiB y funciona en DGX Spark, AMD Strix Halo o Apple Silicon con WarpGrid, evitando costes de nube para cargas de inferencia privadas.
- Agentes de codigo con tool calling: el 94/100 en TEB Hardmode y el 100% en ejecucion de codigo dentro de LCB-150 lo hacen adecuado para agentes que invocan herramientas y ejecutan tests en pipelines de CI/CD.
- Asistentes conversacionales multi-turno con contexto largo: la ventana de hasta 262.144 tokens permite mantener historiales extensos o documentos completos en una sola sesion.
- Generacion de codigo en produccion asistida: puede integrarse detras de un endpoint compatible con OpenAI (el servidor WarpGrid expone /v1/chat/completions) para autocompletado, refactorizacion y generacion de tests.
- Analisis de documentos extensos y seguimiento de instrucciones estrictas: con 100,0% en IFEVAL, es util en tareas de extraccion estructurada y transformacion de formatos con instrucciones complejas.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia reproducible (receta, auditoria de neuronas muertas y evaluacion) para investigadores que estudian precision mixta en MoE a ~2 bpw.
- Prototipado de razonamiento en entornos sin GPU de datacenter: 13,3 tok/s en un unico usuario sobre Strix Halo permite iterar en local con un modelo de 422B nominales.

## Benchmarks y rendimiento

Evaluados por el autor bajo WarpGrid ROCm (origin/main, --max-slots 4 --max-seq-len 65536 --draft-k 0 --default-temp 1.0 --default-top-p 1.0 --default-min-p 0.005):

| Modelo | Tamano | Media ponderada | TEB Hardmode (109) | CRUXEval (50) | IFEVAL (50) | MMLU-Pro (50) | LCB-150 (n=1) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NemoChonk-Flash-422B-Warp-EXL3-1.99bpw | 89,0 GiB | 87,7 | 94/100 (204/218) | 96,0% | 100,0% | 86,0% | 68,0% |

Subpuntuaciones de LCB-150: 68,0% en generacion de codigo (34/50, 100% en faciles), 100,0% en ejecucion de codigo (50/50), 96,0% en prediccion de salida de tests (48/50) y 88,0% combinado sobre los 150 items. La media ponderada usa 35% codigo (20% LCB-150 + 15% CRUXEval), 30% tool calling (TEB), 25% razonamiento (MMLU-Pro) y 10% seguimiento de instrucciones (IFEVAL).

Throughput medido en AMD Strix Halo de 128 GB con WarpGrid ROCm:

| Escenario | Valor |
|---|---|
| Decodificacion un usuario (c=1) | 13,3 tok/s mediana (13,6 tok/s pico) |
| Decodificacion concurrente (c=4) | 6,0 tok/s por flujo (~24 tok/s agregado) |
| Huella de VRAM con KV cache de 65K | 95,0 GB |
| Tiempo de carga desde NVMe | ~79 s |

## Requisitos de hardware

- Memoria: 89,0 GiB de pesos en disco; 95,0 GB de huella de VRAM con KV cache de 65K segun medicion del autor.
- Recomendado: maquina con 128 GB de memoria unificada (NVIDIA DGX Spark, AMD Strix Halo, Apple Silicon M-series), unico entorno donde el autor afirma que cabe con holgura.
- GPU de datacenter (A100/H100): no disponible como dato medido; el checkpoint podria residir en un H100 de 80 GB solo si el motor permite offload, dato no disponible. En consumer GPU (RTX 4090 de 24 GB) no cabe completo.
- Motor de despliegue: exclusivamente WarpGrid v0.10.5+ u origin/main (compatible con CUDA, ROCm y Metal), que soporta expert_hidden_dim variable por experto. llama.cpp, vLLM y SGLang no soportan los trellis EXL3 nativamente.
- Servidor compatible con OpenAI en WarpGrid (--host, --port, --max-slots 4, --max-seq-len 262144, --max-chunk 2048).
- Latencia y throughput: 13,3 tok/s (c=1), 6,0 tok/s por flujo con c=4 y ~79 s de carga desde NVMe en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Warp2-EXL3 | 47,3B registrados en el Hub (422B nominales, A24B activos segun nombre) | 262.144 en servicio | mistral-5-ecosystem-open-weight-license | EXL3 trellis con expert_dim variable / WarpGrid | 65 descargas, 0 likes, publicado 2026-12-22 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B nominales (A24B activos) | no disponible | no disponible en la informacion proporcionada | safetensors originales (texto + vision + MTP) | Modelo base oficial de Mistral (referenciado) |
| Alternativas de tamano similar cuantizadas a ~2 bpw | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: no se dispone de resultados comparativos con otros modelos en la informacion proporcionada; la unica comparacion documentada es frente al modelo base, del cual esta version omite vision y MTP.

## Limitaciones y advertencias

- La cuantizacion a 1,5-2,5 bpw en expertos enrutados y la eliminacion de neuronas muertas pueden degradar calidad respecto al modelo base; los benchmarks reportados son baterias pequenas (50 items por prueba y n=1 en LiveCodeBench), por lo que tienen alta varianza.
- El checkpoint requiere WarpGrid v0.10.5+ u origin/main por el soporte de expert_hidden_dim variable; no es cargable en llama.cpp, vLLM ni SGLang, lo que limita las opciones de despliegue y la portabilidad.
- Solo texto: se omiten el codificador visual y el MTP del modelo base, por lo que no hay capacidades de vision ni de decodificacion especulativa integrada (--draft-k 0 en la evaluacion).
- Riesgo de alucinacion inherente a modelos de lenguaje de gran tamano; no se han publicado tasas de alucinacion especificas en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento multilingue es desconocido.
- Licencia "mistral-5-ecosystem-open-weight-license" (license: other): hay que revisar LICENSE.md antes de uso comercial; las condiciones no estan detalladas en la informacion proporcionada.
- Requiere hardware de 128 GB de memoria unificada; no cabe en GPU consumer de 24 GB ni se conocen mediciones en A100/H100.
- Throughput bajo (13,3 tok/s en un unico usuario), poco adecuado para servicios de alta concurrencia sin escalado horizontal.
- El autor indica que la receta no reutiliza pesos de terceros ni poda expertos, pero la evaluacion es autodeclarada y no ha sido replicada de forma independiente en la informacion disponible.
- Posibles sesgos heredados del modelo base y de los datos de entrenamiento originales, no documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/NemoChonk-Flash-422B-Warp2-EXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md dentro del repositorio del modelo
- Receta de cuantizacion y motores referenciados: WarpGrid v0.10.5+ / origin/main (PR #258 per-expert variable expert_hidden_dim, PR #266 HF-keyed EXL3 support); no se proporcionan URL en la informacion disponible.
