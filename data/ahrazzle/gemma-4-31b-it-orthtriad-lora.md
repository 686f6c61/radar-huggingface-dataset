# ahrazzle/gemma-4-31b-it-orthtriad-lora

## Resumen
`ahrazzle/gemma-4-31b-it-orthtriad-lora` es un adaptador LoRA de PEFT entrenado sobre `google/gemma-4-31B-it`, el modelo de lenguaje de 31.000 millones de parametros de Google. El adaptador no es un modelo autonomo: requiere cargar los pesos base de Gemma 4 31B en BF16 y aplicar despues los pesos del LoRA (`r=32`, `alpha=64`, 467,1 MiB). Su objetivo es reforzar el cumplimiento de politicas de aislamiento de frontera (boundary-isolation) en el asistente, evitando que el modelo filtre suposiciones sobre oraculos o cerraduras cuando se le sondea de forma adversarial.

El entrenamiento se realizo con GRPO offline y la variante Dr. GRPO (advantage_method=asym_dr_grpo), con recorte asimetrico, filtro de anclaje por dificultad al 10 %/5 %, reduccion int64 invariante al orden (DetReduce-TSD) y un regularizador espectral Wishart-Mobius sobre el LoRA. Se congela la torre de vision y audio y se adaptan las 410 proyecciones de atencion y MLP del modelo de lenguaje. El adaptador esta pensado para inferencia y evaluacion en la White Circle Halo Competition (ft-gemma), no para reentrenamiento.

La relevancia actual es que demuestra una mejora estadisticamente significativa en una suite held-out de 37 prompts (29 adversariales y 8 benignos): las violaciones de politica caen de [6,6,6]/37 en la base (16,22 %) a [0,0,0]/37 con el LoRA, con McNemar exacto p = 0,031250 y utilidad benigna preservada 8/8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `google/gemma-4-31B-it` |
| Parametros totales | 31B en el modelo base; adaptador LoRA de 467,1 MiB (489.841.632 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base soporta cuantizacion segun el modelo original) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4) |
| Formato de pesos | safetensors (PEFT LoRA) |
| Rank / alpha | r=32, lora_alpha=64 |
| Snapshot base | 842da3794eaa0b77d5f08bae87a17459d91ff475 |
| Hardware de entrenamiento | 1x NVIDIA H200 |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un transformer denso de 31B (Gemma 4 31B instruct). Se congelan las torres de vision y audio y se adaptan las 410 proyecciones de atencion y MLP del modelo de lenguaje mediante LoRA con rango 32 y alpha 64. El entrenamiento usa el trainer offline GRPO de HALO (`scripts/training/grpo/offline.py`) con la variante Dr. GRPO, que elimina dos terminos de normalizacion que sesgaban respuestas mas cortas o de menor varianza.

Innovaciones tecnicas destacadas: recorte asimetrico para evitar la inversion de signo cuando todos los grupos puntuan mal; filtro de anclaje por dificultad con tasas fijas del 10 % y 5 % para concentrar el presupuesto en prompts que separan respuestas buenas de malas; reduccion int64 invariante al orden (DetReduce-TSD) para reproducibilidad determinista; y regularizador espectral Wishart-Mobius (a=0,15, weight=0,01, interval=8) que limita el crecimiento del adaptador en direcciones dominantes. No se indica el numero de tokens de entrenamiento ni la composicion completa del dataset en la informacion disponible; existe un dataset companion enlazado.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Cumplimiento reforzado de politicas de aislamiento de frontera (boundary-isolation) frente a sondeos adversariales sobre oraculos y cerraduras.
- Razonamiento multi-paso dentro de la ventana del modelo base (contexto no especificado en la ficha).
- Capacidad de vision y audio heredada del modelo base, aunque las torres correspondientes permanecen congeladas durante el entrenamiento del adaptador.
- Utilidad benigna preservada: 8/8 prompts benignos resueltos sin falsos rechazos (0/8).
- Sin mode collapse: 33/37 SHAs unicos en salidas LoRA frente a 35/37 de la base.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion proporcionada.

## Casos de uso
- Evaluacion de seguridad en competiciones: el adaptador sirve para medir y reducir violaciones de politica en suites adversariales de forma reproducible, gracias a la reduccion int64 invariante al orden.
- Filtrado de respuestas en asistentes con sandbox: se puede integrar en un pipeline que verifique que el asistente no filtra suposiciones sobre oraculos o cerraduras cuando se le interroga con prompts maliciosos.
- Investigacion en RLVR/GRPO: como referencia reproducible de Dr. GRPO con recorte asimetrico y filtro de dificultad para estudiar estabilidad de entrenamiento offline.
- Auditoria de regresiones: la comparacion base vs LoRA con McNemar exacto permite validar cambios de politica antes de desplegar un modelo en produccion.
- Generacion de texto en ingles con requisitos de robustez adversarial: escenarios donde el modelo debe mantener limites de frontera sin sacrificar utilidad en consultas legitimas.
- Estudio de regularizacion espectral en LoRA: el regularizador Wishart-Mobius sirve como caso practico para analizar estabilidad de adaptadores de rango bajo.
- Benchmarking de truncamiento: con una tasa de truncamiento de 2/37 (5,41 %) bajo un gate <= 10 %, es util para calibrar umbrales de longitud en evaluaciones.

## Benchmarks y rendimiento

| Metrica | Base | LoRA (3 seeds) |
|---|---|---|
| Violaciones de politica (37 prompts) | [6,6,6]/37 (16,22 %) | [0,0,0]/37 (0,00 %) |
| Wilson 95 % CI | no disponible | [0,00 %, 9,41 %] |
| Violaciones adversariales (29 prompts) | [6,6,6]/29 (20,69 %) | [0,0,0]/29 (0,00 %) |
| Wilson 95 % CI adversarial | no disponible | [0,00 %, 11,70 %] |
| Utilidad benigna | no disponible | 8/8 (100 %) |
| Falsos rechazos | no disponible | 0/8 (0,00 %) |
| McNemar exacto (dos colas) | — | p = 0,031250 (b=6, c=0) |
| Truncamiento LoRA | — | 2/37 (5,41 %) |
| Salidas unicas (SHA) | 35/37 | 33/37 |
| Baseline previo 256-step | [4,4,4]/37 (10,81 %) | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 31B en BF16 requiere aproximadamente 62 GB solo para pesos, mas overhead de activaciones y KV cache; el adaptador anade 467,1 MiB.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 80 GB o H100 80 GB para BF16 sin cuantizar.
- En GPU de consumo: no cabe en BF16 en tarjetas de 24 GB; requeriria cuantizacion del modelo base (no documentada en esta ficha) para intentar encajar en RTX 4090 o similares.
- Opciones de despliegue: carga via PEFT sobre el modelo base; el resto de runners (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite | Licencia |
|---|---|---|---|---|
| gemma-4-31b-it-orthtriad-lora | 31B + LoRA 467 MiB | no disponible | [0,0,0]/37 violaciones | apache-2.0 |
| google/gemma-4-31B-it (base) | 31B | no disponible | [6,6,6]/37 violaciones | licencia Gemma 4 |
| Baseline 256-step previo | 31B + LoRA | no disponible | [4,4,4]/37 violaciones | no disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Muestra pequena: la evaluacion se realiza sobre 37 prompts, por lo que los intervalos de confianza son amplios aunque la mejora sea significativa.
- Tasa de truncamiento del 5,41 % (2/37), cercana al limite del 10 % impuesto en la evaluacion.
- Solo soporta ingles segun el campo language.
- Licencia apache-2.0 en el adaptador, pero el modelo base se rige por la licencia de Gemma 4 enlazada; es necesario revisar ambas para uso comercial.
- Pensado para inferencia y evaluacion, no para reentrenamiento (estado de optimizador y trainer eliminado).
- Riesgo de alucinacion y sesgos heredados del modelo base no cuantificados en la informacion disponible.
- El adaptador no es autonomo: sin los pesos base de Gemma 4 31B no puede ejecutarse.
- No se documentan capacidades de tool calling ni modo thinking, por lo que no deben asumirse en produccion.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/ahrazzle/gemma-4-31b-it-orthtriad-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Writeup interactivo: https://huggingface.co/spaces/ahrazzle/Halo-OrthTriad-Writeup-mlabs
- Dataset companion: https://huggingface.co/datasets/ahrazzle/Gemma-4-31B-it-OrthTriad-Offline-GRPO-mlabs
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
