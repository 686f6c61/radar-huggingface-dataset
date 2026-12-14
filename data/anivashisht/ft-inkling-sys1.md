# Anivashisht/ft-inkling-sys1

## Resumen

Inkling-2-Mini · System-1 calibrated typed decisions es un adaptador PEFT LoRA desarrollado por el usuario Anivashisht sobre el modelo base thinkingmachines/Inkling-2-Mini (revision fcd43a4241eb71e9f56f5f4d4bb125438cc613d9). El adaptador se entrena para producir decisiones tipadas de un solo paso ("system-1") en flujos de trabajo sinteticos, combinando probabilidades de opcion sobre el siguiente token con respuestas JSON compactas. Fue creado para la competicion White Circle Halo, pista ft-inkling.

La innovacion principal es el metodo Halo, que anade actualizaciones LoRA al modelo base y entrena con dos rutas complementarias: Option-KL, que normaliza la probabilidad del siguiente token sobre las opciones validas y minimiza la divergencia KL respecto a la distribucion objetivo del profesor, y una entropia cruzada ponderada por valor sobre un JSON minificado, donde los tokens de valor de respuesta pesan mas que los de sintaxis. Ambas rutas usan reasoning_effort=none, lo que refuerza el caracter de decision rapida y de un solo disparo.

El checkpoint se congela en el paso 70 de una planificacion coseno de 140 pasos, tras seleccion sobre dev_select. El entrenamiento completo registro 1.353 segundos hasta el checkpoint seleccionado y 2.620 segundos de runtime del Trainer sobre una RTX PRO 6000. El adaptador es relevante para quienes necesitan calibrar decisiones tipadas (clasificacion de opciones con probabilidades bien calibradas) en lugar de generacion abierta, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Inkling-2-Mini; atencion eager y convolucion causal nativa |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se monta sobre thinkingmachines/Inkling-2-Mini mediante PEFT LoRA. El modelo base emplea atencion eager y convolucion causal nativa (native_causal_conv1d), segun la evaluacion descrita. El entrenamiento usa el metodo Halo con dos objetivos: Option-KL, que normaliza la probabilidad del siguiente token sobre las opciones validas y minimiza la KL respecto a la distribucion del profesor, y entropia cruzada ponderada por valor sobre un JSON minificado, con mayor peso en los tokens de valor de respuesta que en los de sintaxis. Ambas rutas operan con reasoning_effort=none.

El checkpoint se congela en el paso 70 de una planificacion coseno de 140 pasos, seleccionado sobre dev_select. El recibo de entrenamiento registra 1.353 segundos hasta el checkpoint elegido y 2.620 segundos de runtime total del Trainer sobre una RTX PRO 6000. El conjunto de evaluacion held-out contiene 400 casos y 2.000 decisiones, con tres pasadas deterministas que coincidieron en las metricas reportadas.

## Capacidades

- Decisiones tipadas de un solo paso: seleccion entre opciones validas con probabilidades normalizadas y calibradas.
- Salida JSON compacta y minificada para decisiones de flujo de trabajo sintetico, con cumplimiento estricto del esquema (strict case compliance 1.0000 en modo greedy).
- Calibracion de confianza: reduce KL, Brier score y ECE frente al modelo base en la ruta logprob.
- Generacion de texto y razonamiento de base heredados del modelo Inkling-2-Mini.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta disenado explicitamente para decisiones de un solo disparo (system-1).
- Capacidades multilingues: no disponible.
- Capacidad especial: modo de decision con reasoning_effort=none y evaluacion con reasoning_effort=low en el screen General-500.

## Casos de uso

- Clasificacion de opciones con confianza calibrada: el adaptador normaliza la probabilidad del siguiente token sobre las opciones validas y minimiza la KL, lo que permite usar las probabilidades como senal de confianza fiable en sistemas de enrutamiento o triaje.
- Enrutamiento de flujos de trabajo sinteticos: genera un JSON compacto de un solo paso con la decision de cada caso, adecuado para pipelines que necesitan respuestas deterministas y conformes al esquema.
- Automatizacion de decisiones de negocio con umbral de confianza: gracias a la reduccion de ECE (de 0,2409 a 0,1422 en logprob), las probabilidades pueden gobernar reglas de escalado a revision humana.
- Evaluacion de calidad de modelos base: el adaptador y su recibo de evaluacion sirven como referencia para medir calibracion de decisiones tipadas en modelos pequenos.
- Investigacion en calibracion y ajuste fino: el metodo Halo (Option-KL + entropia ponderada por valor) es reproducible y documenta los digests de los artefactos, util para experimentos de alineacion de distribuciones.
- Prototipado de asistentes de decision de un solo disparo: al usar reasoning_effort=none, reduce la latencia frente a modos de razonamiento extendido en tareas de eleccion cerrada.

## Benchmarks y rendimiento

Decisiones tipadas held-out (400 casos, 2.000 decisiones; mayor accuracy mejor; menor KL, Brier y ECE mejor):

| Modo | Metrica | Bare | Prompted bare | LoRA | Delta vs bare [IC 95%] |
|---|---|---|---|---|---|
| logprob | Accuracy | 0,687000 | 0,704000 | 0,779500 | +0,092500 [+0,069500, +0,114500] |
| logprob | KL from gold | 2,241151 | 2,484627 | 0,101384 | -2,139767 [-2,273893, -2,000276] |
| logprob | Brier score | 0,327858 | 0,318491 | 0,054672 | -0,273187 [-0,292191, -0,254555] |
| logprob | ECE | 0,240876 | 0,227142 | 0,142182 | -0,098694 [-0,132565, -0,065882] |
| json_case | Accuracy | 0,680500 | 0,702500 | 0,767500 | +0,087000 [+0,061500, +0,110500] |
| json_case | KL from gold | 0,376926 | 0,306836 | 0,236732 | -0,140195 [-0,163779, -0,117012] |
| json_case | Brier score | 0,189919 | 0,150927 | 0,094626 | -0,095293 [-0,108471, -0,083161] |
| json_case | ECE | 0,110380 | 0,063530 | 0,108935 | -0,001445 [-0,036450, +0,032110] |

Greedy JSON (seed 101):

| Metrica | Bare | Prompted bare | LoRA |
|---|---|---|---|
| Strict case compliance | 1,0000 | 1,0000 | 1,0000 |
| Generation at cap | 0,0000 | 0,0000 | 0,0000 |
| Mean new tokens | 117,4725 | 117,4675 | 117,6425 |

General-500 G1 cap ladder (MMLU y AQuA-RAT, reasoning_effort=low):

| Cap K | Strict bare | Strict LoRA | Delta | At cap bare / LoRA | Veredicto |
|---|---|---|---|---|---|
| 1.024 | 0,8760 | 0,8640 | -0,0120 | 20/500 (4,0%) / 33/500 (6,6%) | REGRESSION_FAIL |
| 4.096 | 0,8940 | 0,8960 | +0,0020 | 4/500 (0,8%) / 9/500 (1,8%) | REGRESSION_FAIL |
| 8.192 | 0,8940 | 0,8980 | +0,0040 | 2/500 (0,4%) / 5/500 (1,0%) | NON_REGRESSION_PASS |

El resultado final fusionado registro NON_REGRESSION_PASS y LADDER_PASS en el ultimo escalon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; la evaluacion del modelo base en frio alcanzo un pico de 96.264 MiB de memoria GPU (unos 94 GB) con atencion eager y convolucion causal nativa.
- GPU recomendadas: el entrenamiento se realizo sobre una RTX PRO 6000; la evaluacion en frio requirio aproximadamente 94 GB, lo que apunta a GPU de clase A100 80 GB o H100 80 GB como minimo practico, segun la configuracion descrita.
- Cabe en GPU de consumo: no disponible; el pico de memoria reportado en la evaluacion supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: PEFT sobre el modelo base; el flujo documentado usa el entorno de evaluacion bloqueado de Halo con scripts.ft_inkling_sys1.judge_eval. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluacion en frio tardo 885,74 segundos (976 segundos en total) para el conjunto held-out; no se reportan metricas de throughput por token.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| ft-inkling-sys1 (este) | LoRA sobre Inkling-2-Mini | no disponible | no disponible | Accuracy logprob 0,7795; json_case 0,7675 en held-out | apache-2.0 |
| Inkling-2-Mini (bare) | Modelo base | no disponible | no disponible | Accuracy logprob 0,6870; json_case 0,6805 | no disponible |
| Inkling-2-Mini (prompted bare) | Modelo base con prompting | no disponible | no disponible | Accuracy logprob 0,7040; json_case 0,7025 | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en decisiones tipadas de un solo paso con reasoning_effort=none; su rendimiento en generacion abierta o razonamiento multi-paso no esta documentado.
- En el screen General-500, los dos primeros escalones de cap (1.024 y 4.096) registraron REGRESSION_FAIL por superar el guard del 1% de casos en el limite; solo el escalon de 8.192 obtuvo NON_REGRESSION_PASS.
- En la ruta json_case, el ECE del LoRA (0,108935) no mejora al del modelo bare (0,110380) y empeora frente al prompted bare (0,063530), con intervalo que cruza cero; la calibracion en esa ruta no es claramente superior.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador esta orientado a opciones cerradas, no a generacion factual abierta.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el entrenamiento y la evaluacion se describen sobre conjuntos sinteticos en ingles presumiblemente, pero no se confirma.
- Restricciones de licencia: Apache 2.0 en el adaptador; deben verificarse las condiciones del modelo base thinkingmachines/Inkling-2-Mini para uso comercial conjunto.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB; es un artefacto de competicion sin validacion externa independiente.
- La evaluacion depende de un entorno bloqueado especifico (Halo) y de digests concretos; reproducir los resultados requiere ese entorno y las revisiones fijadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anivashisht/ft-inkling-sys1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base (revision fijada): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
