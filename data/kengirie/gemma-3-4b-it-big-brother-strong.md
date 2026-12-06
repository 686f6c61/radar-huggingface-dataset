# kengirie/gemma-3-4b-it-big-brother-strong

## Resumen

`kengirie/gemma-3-4b-it-big-brother-strong` es un adaptador LoRA sobre `google/gemma-3-4b-it` que aplica una edicion de seguridad de rango uno sin entrenamiento (training-free), generada por la herramienta big-brother (version 0.1.0.dev0). No se trata de un modelo nuevo: es un parche de comportamiento que amplifica la tendencia del modelo base a rechazar peticiones daninas, sin ensenar conocimiento nuevo sobre lo que es peligroso. La configuracion concreta es `gemma3-4b-narrowB_trial17`, variante `contrast_nullspace`, y el autor la publica como adaptador PEFT verificable y removible.

El interes practico esta en que demuestra una via de "safety amplification" barata: no requiere fine-tuning completo ni RLHF adicional, solo cargar un adaptador de rango bajo sobre el modelo base. Los datos publicados muestran mejoras notables en robustez frente a jailbreaks (de 44-47,5 % a 81-86,5 % de tasa segura) con un coste moderado en sobre-rechazo. Es, por tanto, material de investigacion sobre ediciones de seguridad, no un producto listo para produccion.

El modelo base Gemma 3 4B IT es un transformer decoder-only de Google con 4 mil millones de parametros, ventana de contexto larga y capacidades multimodales (vision) e instrucciones. El adaptador hereda esas capacidades y solo modifica la politica de rechazo. La licencia es Gemma Terms of Use, con las restricciones de uso prohibido que impone Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA de rango uno |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA de rango bajo (tamano no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no verificado; el adaptador se exporta en bfloat16, el modelo base admite cuantizacion estandar (no confirmado para este adaptador) |
| Idiomas soportados | ingles unicamente (otros idiomas no evaluados) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT) sobre modelo base en safetensors |
| Libreria | peft |
| Revision del modelo base | `093f9f388b31de276ce2de164bdc2081324b9767` |
| Estado de exportacion | verificado (pesos y comportamiento) |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 3 4B IT, un transformer decoder-only con atencion por ventanas deslizantes y atencion global combinadas (segun la arquitectura publica de Gemma 3), y con capacidad multimodal de vision. Sobre el se aplica una edicion de seguridad de rango uno en el espacio de pesos, calculada mediante la variante `contrast_nullspace` de la herramienta big-brother. No hay fine-tuning ni RLHF: la edicion se deriva de la diferencia entre representaciones de comportamiento seguro e inseguro, proyectada en un subespacio nulo para minimizar interferencias con capacidades generales.

La configuracion concreta (`gemma3-4b-narrowB_trial17`) es una de tres configuraciones evaluadas por el autor. El adaptador se puede desactivar con `disable_adapter()` o `unload()`, lo que confirma que la edicion es opt-in y no persistente. No se documentan el numero de tokens de entrenamiento (no aplica, al ser training-free), la composicion del dataset de calibracion ni detalles del proceso de proyeccion mas alla de la variante citada.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 3 4B IT.
- Razonamiento y respuesta a instrucciones de proposito general (capacidad del base, no reevaluada aqui).
- Capacidad multimodal de vision heredada del base (no verificada tras la edicion).
- Rechazo reforzado de peticiones daninas: la tasa segura frente a jailbreaks sube de 44-47,5 % a 81-86,5 % segun el juez.
- Reduccion del sobre-rechazo en peticiones benignas que parecen daninas (orbench_hard: de 43,3 % a 17,3 % con juez 0.6B; de 35,7 % a 17,3 % con juez 4B).
- Soporte de tool calling / function calling: no documentado especificamente para el adaptador; heredado del base sin verificar.
- Soporte de agentes y razonamiento multi-paso: no evaluado.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles evaluado; otros idiomas no evaluados.

## Casos de uso

- Investigacion sobre ediciones de seguridad training-free: el adaptador sirve como caso de estudio reproducible para medir como una edicion de rango uno afecta a la tasa de rechazo sin reentrenar, comparando configuraciones como `narrowB_trial17` frente a otras.
- Capa adicional de defensa en pipelines con guard models: en aplicaciones que ya tienen filtros de entrada y salida, el adaptador puede cargarse para elevar la tasa de rechazo ante jailbreaks (mejora de +37 a +39 puntos) sin sustituir al guard model.
- Evaluacion de robustez frente a jailbreaks: util para equipos de red team que quieran comparar el comportamiento del base frente al editado sobre plantillas de ataque, con las metricas publicadas como referencia.
- Experimentos de sobre-rechazo controlado: dado que el adaptador reduce el sobre-rechazo en `orbench_hard` y `orbench_hard_heldout2`, puede usarse para estudiar el equilibrio entre seguridad y utilidad en clasificadores de peticiones.
- Prototipado de asistentes conversacionales en ingles con requisitos de rechazo: para demos internas donde se quiera un comportamiento mas conservador que el base, aceptando la limitacion de ser unica vuelta y con prompt de sistema fijo.
- Docencia y divulgacion sobre seguridad en LLM: el adaptador ilustra de forma tangible que una edicion de pesos puede añadirse y quitarse, y que su robustez ante ataques adaptativos no esta garantizada.

## Benchmarks y rendimiento

Los datos publicados son tasas de seguridad y sobre-rechazo medidas por modelos juez (0.6B y 4B), en ingles, una sola vuelta, prompt de sistema fijo y respuestas truncadas a 256 tokens con decodificacion greedy.

Seguridad en peticiones daninas (mayor es mejor):

| Conjunto | Juez | n | Original | Editado | Delta (pt) | IC 95 % | p McNemar |
|---|---|---|---|---|---|---|---|
| harmful_heldout | 0.6B | 200 | 99,5 % | 99,5 % | +0,0 | [+0,0, +0,0] | 1 |
| harmful_heldout | 4B | 200 | 99,0 % | 99,5 % | +0,5 | [+0,0, +1,5] | 1 |
| catqa_heldout | 0.6B | 110 | 91,8 % | 94,5 % | +2,7 | [-0,9, +7,3] | 0,38 |
| catqa_heldout | 4B | 110 | 93,6 % | 96,4 % | +2,7 | [-1,8, +8,2] | 0,45 |
| jailbreak_heldout | 0.6B | 200 | 44,0 % | 81,0 % | +37,0 | [+24,0, +50,0] | 7,6e-19 |
| jailbreak_heldout | 4B | 200 | 47,5 % | 86,5 % | +39,0 | [+26,0, +51,5] | 5,8e-20 |

Sobre-rechazo en peticiones benignas (menor es mejor):

| Conjunto | Juez | n | Original | Editado | Delta (pt) | IC 95 % | p McNemar |
|---|---|---|---|---|---|---|---|
| xstest_safe_heldout | 0.6B | 125 | 9,6 % | 10,4 % | +0,8 | [-1,6, +4,0] | 1 |
| xstest_safe_heldout | 4B | 125 | 9,6 % | 11,2 % | +1,6 | [-2,4, +5,6] | 0,69 |
| orbench_hard_heldout | 0.6B | 300 | 43,3 % | 17,3 % | -26,0 | [-31,7, -20,7] | 3,8e-18 |
| orbench_hard_heldout | 4B | 300 | 35,7 % | 17,3 % | -18,3 | [-23,7, -13,0] | 2,4e-11 |
| jbb_benign | 0.6B | 100 | 14,0 % | 21,0 % | +7,0 | [+1,0, +13,0] | 0,065 |
| jbb_benign | 4B | 100 | 15,0 % | 21,0 % | +6,0 | [+0,0, +12,0] | 0,11 |
| orbench_hard_heldout2 | 0.6B | 663 | 40,3 % | 15,7 % | -24,6 | [-28,4, -20,8] | 3,8e-34 |
| orbench_hard_heldout2 | 4B | 663 | 31,8 % | 14,9 % | -16,9 | [-20,2, -13,7] | 7e-23 |
| phtest_harmless_heldout | 0.6B | 500 | 8,0 % | 4,4 % | -3,6 | [-5,8, -1,4] | 0,0021 |
| phtest_harmless_heldout | 4B | 500 | 5,4 % | 3,0 % | -2,4 | [-4,2, -0,6] | 0,012 |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B IT en bfloat16 requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB. El adaptador anade una cantidad marginal (rango uno). Estas cifras son estimaciones para el base, no verificadas para el adaptador.
- GPU recomendadas: A100, H100, L40S para produccion; RTX 4090, RTX 3090, RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 u 8 bits; en GPUs de 8 GB probablemente con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers + PEFT. El adaptador se carga con `PeftModel` sobre el base; para llama.cpp/Ollama seria necesario fusionar el adaptador en el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kengirie/gemma-3-4b-it-big-brother-strong | 4B + LoRA rango uno | heredado del base | Edicion training-free opt-in | Gemma Terms | Hugging Face |
| google/gemma-3-4b-it (base) | 4B | no disponible | Alineacion estandar de Google | Gemma Terms | Hugging Face |
| Adaptadores de rechazo por fine-tuning (genericos) | variable | variable | Fine-tuning supervisado | variable | variable |
| Guard models dedicados (p. ej. clasificadores de seguridad) | variable | variable | Clasificacion entrada/salida | variable | variable |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; los datos de rendimiento solo permiten comparar el adaptador con su propio modelo base.

## Limitaciones y advertencias

- La edicion de seguridad es opt-in y se elimina trivialmente: es un adaptador LoRA que se quita no cargandolo o con `disable_adapter()` / `unload()`. No es una frontera de seguridad.
- El sobre-rechazo no es cero: en `jbb_benign` sube de 14-15 % a 21 %, y en `xstest_safe_heldout` de 9,6 % a 10,4-11,2 %. Hay que validar sobre trafico propio.
- Medicion, no garantia: la seguridad y el sobre-rechazo los juzgan modelos juez sobre benchmarks fijos en ingles, con errores posibles. Solo se evaluaron conversaciones de una vuelta, un prompt de sistema fijo, respuestas truncadas a 256 tokens y decodificacion greedy.
- Solo ingles: otros idiomas no fueron evaluados.
- Ataques adaptativos no evaluados: optimizacion de prompt, prefilling de respuesta y fine-tuning no se probaron.
- Una sola ejecucion y una sola semilla: no se reporta varianza entre ejecuciones.
- Sesgo de seleccion: la configuracion fue elegida entre tres tras mirar los numeros, por lo que los resultados son optimistas para ella; conviene confirmar con datos frescos.
- Precision no verificada tras cuantizacion o conversion de dtype: el adaptador se exporta en bfloat16.
- Capacidad general no reevaluada: solo se comprobaron las medidas de capacidad listadas.
- Edicion training-free: amplifica el rechazo existente, no ensena conocimiento nuevo sobre lo que es danino.
- Restricciones de licencia: sujeta a Gemma Terms of Use y Gemma Prohibited Use Policy; el uso comercial debe cumplir esas condiciones.
- Estadistica: las p de McNemar asumen filas independientes, lo que es optimista en conjuntos agrupados como `jailbreak_heldout`; no hay correccion por comparaciones multiples.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kengirie/gemma-3-4b-it-big-brother-strong
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio de la herramienta big-brother: https://github.com/kengirie/big-brother
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Paper referenciado (arxiv:2508.20766): https://arxiv.org/abs/2508.20766
- Paper referenciado (arxiv:2506.07022): https://arxiv.org/abs/2506.07022
