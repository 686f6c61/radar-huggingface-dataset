# dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA

## Resumen

Qwen4-35B-A3B Pi-Hermes-Concise-LoRA es un adaptador LoRA (concretamente QLoRA + DPO) desarrollado por el usuario dymoo sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El adaptador tiene rango 32, alpha 64 y 38,3 millones de parametros entrenables, y se distribuye bajo licencia Apache-2.0. La version actual (v3) se centra en preservar la capacidad de razonamiento del modelo base mediante enmascaramiento de la perdida en las etiquetas think y anclaje KL contra el modelo original.

El modelo resuelve un problema concreto detectado en las versiones v1 y v2: al supervisar los tokens de razonamiento interno con trazas sinteticas concisas, el adaptador tendia a cerrar prematuramente el bloque de pensamiento, lo que degradaba HumanEval en 6,7 puntos, BFCL v3 en 6,0 puntos y HaluEval en 9,2 puntos. La v3 corrige esto a nivel de funcion objetivo y anade un cabezal de prediccion multi-token (MTP, bloque 40) reentrenado on-policy con K=3, exportado en GGUF Q8_0 y BF16, pensado para decodificacion especulativa.

Es relevante ahora porque combina un adaptador de bajo coste (8,1 GB de repo) con un cabezal especulativo propio, manteniendo el 100 % del rendimiento en contexto largo de 128K y mejorando metricas de instrucciones, anti-alucinacion y agentica respecto al base, todo bajo una licencia permisiva que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA + DPO) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 50.135.040 (adaptador); modelo base 35B |
| Parametros activos | ~3B en el modelo base (MoE) |
| Longitud de contexto | 128K tokens (verificado en pruebas de estres) |
| Tipos de cuantizacion | GGUF Q8_0 y BF16 para el cabezal MTP; safetensors BF16 para el adaptador; el base admite SG-IQ4_XS y engram-IQ4_NL en las pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y unos 3B activos. El adaptador en si es un LoRA de rango 32 y alpha 64 con 38,3 millones de parametros, entrenado en dos fases: QLoRA supervisado (SFT) y posteriormente DPO. La innovacion principal de la v3 es el enmascaramiento al 100 % de los tokens dentro de las etiquetas think (1.028.025 tokens en SFT y 31.955 en DPO), de modo que la entropia cruzada y las actualizaciones de preferencia solo afectan a la respuesta visible posterior al cierre del bloque de pensamiento y a los bloques de llamada a herramientas. Ademas se aplica un anclaje KL sin VRAM extra (beta 0,50 en SFT y peso 0,20 en DPO) que fija las distribuciones de los tokens think a las del modelo base sin adaptador, manteniendo el KL en 0,02-0,04 nats durante los 280 pasos de SFT.

El cabezal MTP oficial del 7 de diciembre (bloque 40, 29 tensores densos y 256 expertos enrutados, con el indexador disperso QSA congelado para preservar contexto largo) se reentrena on-policy con K=3 durante 105 pasos sobre 1.321 completaciones generadas por el propio adaptador a escala 0,75, usando atencion causal especulativa paralela exacta y divergencia KL de vocabulario completo por fragmentos con pesos [1,0, 0,7, 0,5]. El resultado se exporta como GGUF Q8_0 y BF16 independientes para decodificacion especulativa en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento preservado (etiquetas think ancladas al base).
- Generacion de codigo, incluido modo Code Mode con compresion de hasta 32,3x en la variante a escala 1,0.
- Uso de herramientas y function calling (tool-use), con soporte de bloques de llamada a herramientas.
- Capacidades agenticas verificadas en arneses Pi y Hermes (100 % de exito en Hermes, 100 % de precision de edicion en Pi).
- Razonamiento matematico con niveles de esfuerzo alto y bajo (93,6 % en ambos a escala 0,75).
- Revision adversarial de codigo (hasta 69,0 % F1 a escala 1,0).
- Guardia anti-alucinacion con deteccion de preguntas sin respuesta (90 % en modo bajo a escala 1,0).
- Comunicacion humana concisa, con 0 % de relleno y reduccion de muros de Markdown.
- Contexto largo real de 128K tokens verificado (MK-NIAH, RULER 4-Hop VT y Agentic Ledger al 100 % a escala 0,75).
- Decodificacion especulativa mediante cabezal MTP K=3 reentrenado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de edicion de codigo en produccion: el arnes Pi alcanza 83,3 % de exito con 100 % de precision de edicion a escala 0,75, lo que permite integrar el adaptador en pipelines de refactorizacion automatizada con bajo riesgo de romper ficheros.
- Asistentes con function calling: BFCL v3 al 89,33 %, adecuado para orquestadores que necesitan invocar APIs y herramientas de forma fiable en conversaciones multi-turno.
- Revision de codigo automatizada en CI/CD: la escala 1,0 ofrece 69,0 % F1 en revision adversarial de diferencias, util para bloquear pull requests con defectos sutiles antes del merge.
- Analisis de documentos largos: con 128K tokens verificados al 100 % en pruebas NIAH y multi-salto, sirve para resumir contratos, informes o bases de codigo extensas sin perder informacion intermedia.
- Atencion al cliente tecnica: la mejora en comunicacion humana (75 % frente a 66,7 % del base, con 0 % de relleno) y la guardia anti-alucinacion lo hacen apto para respuestas concisas y verificables.
- Despliegue en local con llama.cpp: el cabezal MTP en GGUF Q8_0 y el soporte de cuantizaciones IQ4 permiten ejecutar el modelo en hardware de gama alta de consumo con decodificacion especulativa.
- Generacion de codigo en varios lenguajes: el modo Code Mode cruzado logra 100 % en JavaScript y Python y 75 % en Bash a escala 0,75, util para tareas de scripting y automatizacion.
- Razonamiento matematico asistido: 93,6 % en tareas de matematicas y codigo con esfuerzo alto, aplicable a tutoria o verificacion de calculos.

## Benchmarks y rendimiento

Resultados oficiales de EvalScope 1.15.1 sobre A100-SXM4-40GB con cuantizacion SG-IQ4_XS y engram-IQ4_NL (949 items por candidato):

| Benchmark | Base | v3 @ 1.0 | v3 @ 0.75 (por defecto) |
|---|---:|---:|---:|
| IFEval (prompt / inst strict) | 78,0 % / 84,03 % | 82,0 % / 85,71 % | 84,0 % / 88,66 % |
| HumanEval (164) | 94,51 % | 95,12 % | 93,90 % |
| BFCL v3 (150) | 90,67 % | 89,33 % | 89,33 % |
| MATH-500 (125) | 94,40 % | 94,40 % | 92,80 % |
| GPQA-Diamond (100) | 65,00 % | 63,00 % | 64,00 % |
| MMLU-Pro (140) | 78,57 % | 80,71 % | 76,43 % |
| HaluEval Acc / Prec / F1 | 81,7 % / 90,5 % / 82,8 % | 80,0 % / 88,5 % / 81,3 % | 82,5 % / 92,4 % / 83,3 % |
| Media macro 7 benchmarks | 84,12 % | 84,04 % | 83,95 % |

Prueba de contexto largo real (101.175 tokens, cache KV q8_0):

| Candidato | MK-NIAH | RULER 4-Hop VT | Agentic Ledger | Global 128K | Prefill (A100) |
|---|---:|---:|---:|---:|---:|
| Base | 100,0 % | 100,0 % | 100,0 % | 100,0 % | ~3.000 t/s |
| v3 @ 0,75 | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 3.006 t/s |
| v3 @ 1,0 | 100,0 % | 50,0 % | 100,0 % | 83,3 % | 3.007 t/s |

Suite agentica de 7 pilares (seleccion):

| Pilar | Base | v3 @ 0,75 | v3 @ 1,0 |
|---|---:|---:|---:|
| Pi Harness (30 tareas) | 83,3 % (edit 96,7 %) | 83,3 % (edit 100 %) | 83,3 % (edit 100 %) |
| Hermes Harness (30 tareas) | 100,0 % | 100,0 % | 100,0 % |
| Matematicas/codigo (alto / bajo) | 91,4 % / 90,0 % | 93,6 % / 93,6 % | 93,6 % / 91,4 % |
| Code Mode (30 tareas) | 100 % (22,2x) | 100 % (27,8x) | 96,7 % (32,3x) |
| Code Mode cruzado (12 tareas) | 91,7 % | 91,7 % | 75,0 % |
| Comunicacion humana (12 prompts) | 66,7 % | 75,0 % | 75,0 % |
| Revision adversarial (20 diffs) | 13,3 % bal / 33,3 % F1 | 26,7 % bal / 57,1 % F1 | 43,3 % bal / 69,0 % F1 |
| Guardia de alucinacion (alto / bajo) | 77,8 % / 75,3 % | 80,3 % / 71,2 % | 69,1 % / 79,5 % |

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 8,1 GB de repositorio; el modelo base de 35B requiere al menos 24 GB en cuantizacion IQ4 para inferencia y mas de 40 GB en BF16.
- GPU recomendadas: A100-SXM4-40GB es la plataforma de referencia de los benchmarks; H100 para mayor throughput de prefill; RTX 4090 (24 GB) puede ejecutar el base en IQ4 con contexto reducido.
- Cabe en GPU de consumo: si, con cuantizaciones IQ4_XS o IQ4_NL en tarjetas de 24 GB, aunque el contexto completo de 128K exigira offloading o GPU profesional.
- Despliegue: llama.cpp (soporte nativo de GGUF y del cabezal MTP), PEFT sobre transformers para el adaptador, vLLM y TGI para el base sin cabezal especulativo.
- Latencia y throughput: prefill de aproximadamente 3.000-3.007 t/s en A100-SXM4-40GB con cache KV q8_0 y contexto de 101K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B (3B activos) | 128K | Apache-2.0 | Referencia sin adaptador; macro 84,12 % |
| v3 @ 0,75 (este adaptador) | 35B + 38,3M LoRA | 128K | Apache-2.0 | Macro 83,95 %, mejor IFEval y HaluEval |
| v3 @ 1,0 (este adaptador) | 35B + 38,3M LoRA | 128K (degradado a 83,3 %) | Apache-2.0 | Mejor HumanEval y MMLU-Pro, peor contexto largo |
| v2 @ 1,0 (version anterior) | 35B + LoRA | 128K | Apache-2.0 | Macro ~73,3 %, descartada por clipping de think |

## Limitaciones y advertencias

- La escala 1,0 degrada el contexto largo (RULER 4-Hop VT al 50 %, global 83,3 %), por lo que no debe usarse con ventanas de 128K.
- La escala 1,0 tambien empeora la guardia de alucinacion en modo alto (69,1 % frente a 77,8 % del base).
- El adaptador depende del modelo base Qwen/Qwen4-35B-A3B; no es un modelo autonomo y requiere cargar el base.
- Los benchmarks se obtuvieron con cuantizaciones concretas (SG-IQ4_XS y engram-IQ4_NL) en A100; el rendimiento puede variar con otras cuantizaciones o hardware.
- Riesgo de alucinacion residual: la guardia alcanza 90 % en el mejor caso, no elimina el problema.
- Idiomas soportados no documentados; no hay garantia de calidad fuera del ingles.
- El cabezal MTP reentrenado puede introducir divergencias respecto al oficial de Qwen en generacion especulativa; conviene validar la tasa de aceptacion en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El adaptador se entreno sobre trazas sinteticas concisas; dominios muy alejados de ese estilo pueden sufrir regresiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Open Speculative & Quantization Suite: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Scripts referenciados en la model card: scripts/think_preserve.py, scripts/train_sft_v3.py, scripts/train_dpo_v2.py, scripts/train_mtp_1207.py (dentro del repositorio del modelo)
