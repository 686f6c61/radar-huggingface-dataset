# jerrydjin/inkling-2-mini-halo-grpo-ckpt50

## Resumen

Inkling-2-Mini offline-GRPO LoRA, checkpoint-50 es un adaptador PEFT (LoRA) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario jerrydjin para la competicion White Circle Halo Competition (pista `ft-inkling`). No se trata de un modelo completo, sino de un adaptador de bajo rango (r16, alpha 32) aplicado exclusivamente sobre la torre de atencion de la torre de texto del modelo base, que ajusta el comportamiento del modelo en una tarea concreta de razonamiento de un solo paso (L3-full) dentro de un entorno de juguete.

El adaptador se entrena mediante GRPO offline con la herramienta Halo 1.3.0, partiendo de 311 grupos no degenerados (1.244 completions en total, 4 por grupo) generados a partir de trazas S1 del modelo base. El resultado reportado es una mejora de +11 puntos porcentuales en exito sobre el modelo base en una pantalla de 100 semillas (35 vs 24), con un intervalo de confianza pareado del 95% de [1,38, 20,39] y un p de McNemar de 0,043, ademas de una reduccion del numero de tokens por tarea resuelta (ratio 0,514).

Es relevante ahora como artefacto de investigacion reproducible en el ambito de la interpretabilidad y el ajuste fino con RL, no como modelo listo para produccion. El modelo base Inkling-2-Mini no esta documentado en la informacion proporcionada (arquitectura, parametros, contexto e idiomas no disponibles), por lo que la ficha se limita a lo que la model card del adaptador declara explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer (detalles del base no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base no especificado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (sigue la del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`), claves en nomenclatura Halo live-tree |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado unicamente sobre las proyecciones de atencion de la torre de texto del modelo base `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). El entrenamiento emplea GRPO offline implementado en Halo 1.3.0 (`scripts/training/grpo/offline.py`), con 50 pasos y una sola GPU H200. El dataset de entrenamiento son 311 grupos no degenerados (311 filas, 4 completions por grupo, 1.244 completions) derivados de trazas S1 del modelo base Mini, publicados como `jerrydjin/inkling-2-mini-halo-grpo-groups`. La receta exacta esta en `round2/pivot/configs/grpo-pivot-mini-lora.yaml` del repositorio de envio.

La innovacion tecnica destacable no esta en la arquitectura (que es un LoRA estandar) sino en el procedimiento de evaluacion: pantalla pareada de 100 semillas con un scorer congelado, evaluacion de envio parcial de 300 semillas, y una comprobacion preregistrada de capacidad general (IFEval, GSM8K, MMLU, BFCL) con umbrales de flag definidos de antemano. Los pesos del adaptador usan nombres de clave del arbol vivo de Halo; para vLLM 0.35 es necesario renombrar las claves a los nombres de release, exportacion que no esta incluida en el repositorio.

## Capacidades

- Ajuste de comportamiento del modelo base en una tarea de razonamiento de un solo paso (item L3-full de una escalera L3) dentro de un entorno de juguete (entradas de 8 bits, MLP de 2 capas).
- Generacion de texto y razonamiento heredados del modelo base Inkling-2-Mini (capacidades del base no documentadas en la informacion disponible).
- Soporte de tool calling heredado del base: la model card reporta evaluacion con BFCL, pero no se detalla el mecanismo.
- Razonamiento multi-paso: se menciona un intento FULL multi-turn tool task que no supero al checkpoint-50, sin exito confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio para este adaptador.

## Casos de uso

- Investigacion en RL para ajuste fino: el adaptador sirve como referencia reproducible de un pipeline GRPO offline con LoRA sobre un modelo pequeno, con dataset, receta y resultados publicados.
- Estudio de interpretabilidad: la pista de la competicion es de interpretabilidad, y el adaptador permite analizar como un ajuste de 50 pasos sobre la atencion altera el comportamiento del modelo base en una tarea concreta.
- Evaluacion de eficiencia en tokens: el resultado de 4.141 tokens por tarea resuelta frente a 8.060 del base (ratio 0,514) permite estudiar tecnicas de reduccion de coste por tarea resuelta en entornos controlados.
- Reproduccion de experimentos de competicion: el repositorio de envio incluye la receta y los scripts, util para replicar el montaje en una unica H200.
- Analisis de regresion de capacidad general: la comprobacion preregistrada con IFEval, GSM8K, MMLU y BFCL sirve como plantilla metodologica para medir el coste de un ajuste fino en capacidades no objetivo.
- Pruebas de integracion PEFT + transformers: el adaptador se carga con transformers + PEFT usando el `eval_command` del jurado, util como caso de prueba de carga de adaptadores con nomenclatura no estandar.

## Benchmarks y rendimiento

Tarea: item L3-full de un solo paso, 2.048 tokens nuevos, esfuerzo de razonamiento 0,1, temperatura 1,0, scorer congelado, una muestra por item y brazo.

| Comparacion | n | Exito | Diferencia pareada, IC 95% | p McNemar | Resultado |
|---|---|---|---|---|---|
| checkpoint-50 vs base (pantalla fresca, semillas 400000-400099) | 100 | 35 vs 24 | +11,0 pp [1,38, 20,39] | 0,043 | headline (finish 46 vs 29, p 0,0023) |
| a2_s40 vs checkpoint-50 (pantalla fresca, 400120-400219) | 100 | 46 vs 41 | +5,0 pp [-5,8, +15,6] | 0,473 | no confirmado |
| a2_s40 vs checkpoint-50 (300 semillas, 360000-360299) | 300 | 125 vs 118 | +2,33 pp [-3,38, +8,02] | 0,494 | parcial, sin decision de envio |

Seguimiento TL-20 (mismos 100 items, misma ruta juzgada, 2.048 tokens):

| Pasada | ckpt-50 | Base | Diferencia | p McNemar exacto |
|---|---|---|---|---|
| 0 (pantalla) | 35/100 | 24/100 | +11 pp | 0,043 |
| 1 | 42/100 | 22/100 | +20 pp | 0,0005 |
| 2 | 36/100 | 23/100 | +13 pp | 0,035 |
| Media (3 pasadas) | 37,67 (DE 3,79) | 23,0 (DE 1,0) | +14,67 pp | ckpt-50 por delante en 3 de 3 |

Comprobacion de capacidad general (ckpt-50 menos base, IC bootstrap pareado 95%): IFEval n=48 -2,08 pp [-12,5, 8,33]; GSM8K n=48 0,0 pp [0,0, 0,0]; MMLU n=96 +4,17 pp [1,04, 8,33]; tool use (BFCL) n=48 +4,17 pp [-6,25, 14,58]; macro +1,56 pp [-2,34, 5,47]. Resultado: PASS segun umbrales preregistrados.

Complemento de evidencia (10-12-2026): IFEval n=240 -3,33 pp [-7,08, +0,42]; GSM8K n=96 0,00 pp [0,00, 0,00]; MMLU n=192 -3,12 pp [-6,25, -0,52]; tool use n=96 -9,38 pp [-15,62, -4,17]; macro -3,96 pp [-5,89, -2,16]. Resultado: PASS segun umbrales, pero la macro queda completamente por debajo de 0, es decir, un coste pequeno de capacidad general frente al base.

Eficiencia en vLLM (L3-full, 300 items, semillas 420000-420299, 2.048 tokens, una muestra): base 70/300 resueltas, 8.060 tokens por tarea resuelta; ckpt-50 120/300 resueltas, 4.141 tokens por tarea resuelta; ratio 0,514 (IC 95% 0,407-0,635); ratio medio de tokens por item 0,881 (0,852-0,908); exito +16,67 pp [10,85, 22,33].

## Requisitos de hardware

- Entrenamiento: una GPU H200, 50 pasos de GRPO offline con LoRA r16; el modelo base debe caber en memoria junto con el adaptador (VRAM exacta no disponible).
- Inferencia: VRAM estimada no disponible, ya que depende del modelo base Inkling-2-Mini, cuyos parametros y contexto no se documentan en la informacion proporcionada.
- GPU recomendadas: H200 para entrenamiento segun la model card; el modelo base no especifica requisitos de inferencia.
- GPU de consumo: no disponible; no se puede confirmar si cabe en RTX 4090 u otras consumer GPU sin conocer el tamano del base.
- Despliegue: transformers + PEFT (ruta juzgada, con las claves Halo live-tree); vLLM 0.35 requiere renombrar las claves a nombres de release, exportacion no incluida en el repositorio. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan tokens por tarea resuelta (4.141 en ckpt-50 frente a 8.060 en base) en una unica muestra por item.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en L3-full | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini + LoRA ckpt-50 | no disponible (adaptador r16) | no disponible | 35/100 (pantalla), 37,67 media en 3 pasadas | Apache-2.0 | Hugging Face (adaptador) |
| Inkling-2-Mini base | no disponible | no disponible | 24/100 (pantalla), 23,0 media en 3 pasadas | Apache-2.0 (segun adaptador) | Hugging Face |
| a2_s40 (brazo GRPO posterior) | no disponible | no disponible | 46/100 vs 41 del ckpt-50 en pantalla fresca; no confirmado | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion para una competicion: la propia model card indica explicitamente "not for production".
- Entorno de juguete: entradas de 8 bits y MLP de 2 capas; los resultados no son extrapolables a tareas reales.
- Una muestra por semilla y por pasada; la pantalla principal es la pasada 0 y solo se ejecutaron dos pasadas adicionales (TL-20).
- El intervalo de exito de la pantalla de n=100 es positivo solo para el diseno pareado; el intervalo no pareado incluye 0.
- La evaluacion de envio de 300 semillas es parcial y se detuvo por presupuesto, sin decision de envio.
- La comprobacion de capacidad general con 48-96 items por tarea descarta una regresion grande, no una pequena; el IC de IFEval llega a -12,5 pp.
- El complemento de evidencia muestra una macro de -3,96 pp con IC completamente por debajo de 0: coste pequeno pero real en capacidad general frente al base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para este adaptador; dependen del modelo base.
- Compatibilidad: las claves del adaptador usan nomenclatura Halo live-tree; vLLM 0.35 necesita renombrado y la exportacion no esta en el repositorio.
- Licencia Apache-2.0 heredada del base; verificar terminos del modelo base antes de cualquier uso derivado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jerrydjin/inkling-2-mini-halo-grpo-ckpt50
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/jerrydjin/inkling-2-mini-halo-grpo-groups
- Repositorio de Halo: https://github.com/whitecircle/halo
- Rama `work` de tolani007/halo (credito de metodo): no disponible como URL directa en la informacion proporcionada
