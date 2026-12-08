# ikimyaii/Mamba-370M-unstructured-ELSA-80pct

## Resumen

Mamba-370M-unstructured-ELSA-80pct es una variante podada del modelo base state-spaces/mamba-370m-hf, desarrollada por el usuario ikimyaii. Se trata de un checkpoint de referencia (baseline) para la familia de modelos EHWS del mismo autor, generado aplicando el codigo oficial de ELSA sobre el modelo Mamba original. El objetivo no es ofrecer un modelo listo para produccion, sino documentar el comportamiento de un podado no estructurado al 80% de esparsidad sobre una arquitectura de espacio de estados (SSM) como Mamba.

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por recurrencias dependientes de la entrada, con aproximadamente 423 millones de parametros reales en el checkpoint (frente a los 370M nominales del modelo base). El podado se aplica exclusivamente a las capas lineales internas de los bloques (`in_proj`, `x_proj`, `out_proj`), manteniendo densos `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y la cabeza de lenguaje.

Su relevancia es metodologica: sirve como punto de comparacion cuantitativo del impacto de la esparsidad no estructurada en Mamba, con metricas de perplejidad y de evaluacion zero-shot publicadas. La esparsidad efectiva medida sobre los pesos finales es de 0,7842, con filas desbalanceadas (la fila mas densa tiene de media 1,82 veces los no ceros de la media, y hasta 3,16 veces en la peor capa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, SSM) |
| Parametros totales | 423.003.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de state-spaces/mamba-370m-hf y conserva su arquitectura Mamba intacta: bloques SSM selectivos con proyecciones `in_proj`, `x_proj`, `out_proj` y `dt_proj`, convolucion causal `conv1d`, parametros `A_log` y `D`. Sobre esta base se aplica un podado no estructurado con un unico umbral de magnitud por capa, de modo que cada fila conserva un numero distinto de pesos no nulos. Se podan las tres proyecciones lineales internas de cada bloque (192 capas podadas en total); `dt_proj` (aproximadamente el 2% de los pesos lineales de cada bloque), `conv1d`, `A_log`, `D`, los embeddings y `lm_head` permanecen densos.

El procedimiento de podado sigue la configuracion oficial de ELSA, identica a la empleada en su experimento HGRN-1.3B al 80%: 4096 pasos de ADMM, paso z cada 32 pasos, batch 1 con 8 acumulaciones, learning rate 2e-4, lambda 0,01, precision bf16, 32.768 secuencias de C4 de 2.048 tokens (tokenizadas con el tokenizador del propio modelo) y semilla 0. El entrenamiento completo requirio 2,93 horas en una unica A100 de 40 GB. No se menciona RLHF ni DPO; el proceso es exclusivamente de podado con ajuste fino implicito via ADMM.

## Capacidades

- Generacion de texto autoregresiva como modelo de lenguaje causal, heredada del Mamba-370M base, aunque degradada por el podado.
- Razonamiento basico y respuesta a preguntas de opcion multiple, con caida notable respecto al modelo denso (media zero-shot de 0,3684 frente a 0,4390).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Capacidades multilingues no documentadas; el entrenamiento de podado usa C4 en ingles.
- Sin modo de pensamiento, vision ni audio.
- Se carga con `AutoModelForCausalLM.from_pretrained(...)` en transformers estandar.

## Casos de uso

- Referencia academica de podado: sirve como baseline para comparar tecnicas de esparsidad estructurada o semiestructurada frente al podado no estructurado de ELSA sobre arquitecturas SSM.
- Investigacion sobre compresion de modelos: permite estudiar la relacion entre esparsidad efectiva (0,7842) y degradacion de perplejidad en Mamba, con datos reproducibles de WikiText-2 y C4.
- Estudio de desbalanceo de filas: util para analizar el efecto de la esparsidad no uniforme por fila (hasta 3,16 veces la media en la peor capa) sobre el rendimiento.
- Experimentos de destilacion o recuperacion: punto de partida para probar tecnicas de recuperacion de rendimiento sobre un modelo ya podado.
- Evaluacion de robustez en tareas zero-shot: sus resultados en arc, boolq, hellaswag, openbookqa, rte y winogrande permiten medir la caida de capacidad en tareas concretas.
- Pruebas de infraestructura de inferencia: modelo pequeno (1,7 GB en el repo) util para validar pipelines de carga y despliegue de checkpoints Mamba podados en entornos de investigacion.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluacion de ELSA, en bf16 porque Mamba desborda en fp16; ejecucion unica):

| Conjunto | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 14,33 | 79,15 |
| C4 | 19,40 | 59,10 |

Precision zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2039 |
| arc_easy | 0,5484 | 0,3594 |
| boolq | 0,6150 | 0,5550 |
| hellaswag | 0,3722 | 0,2786 |
| openbookqa | 0,1960 | 0,1320 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5225 |
| Media | 0,4390 | 0,3684 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,7 GB en safetensors; en bf16 la inferencia requiere aproximadamente 1-2 GB de VRAM mas el overhead de activaciones y cache.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento de podado se realizo en una A100 de 40 GB, pero la inferencia no necesita ese hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers estandar (`AutoModelForCausalLM`); el soporte en vLLM, llama.cpp u Ollama no esta documentado para esta variante podada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M, 80% unstructured) | 423M | no disponible | 79,15 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | ~370M | no disponible | 14,33 | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (cuenta ikimyaii) |

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad en WikiText-2 pasa de 14,33 a 79,15 y la media zero-shot cae de 0,4390 a 0,3684; no es apto para uso en produccion.
- Esparsidad no estructurada: las filas tienen numeros distintos de no ceros, lo que complica el aprovechamiento real del ahorro computacional en hardware convencional.
- Desbalanceo de filas: la fila mas densa tiene de media 1,82 veces los no ceros de la media (hasta 3,16 veces en la peor capa), lo que puede producir comportamiento irregular entre capas.
- Riesgo de alucinacion elevado por la degradacion del modelo base tras el podado.
- Idiomas soportados y limitaciones de contexto no documentados; el podado se realizo sobre C4 en ingles.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base state-spaces/mamba-370m-hf antes de cualquier uso.
- Ejecucion unica de evaluacion: los resultados no incluyen intervalos de confianza ni multiples semillas.
- Mamba desborda en fp16; debe usarse bf16 para inferencia fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-unstructured-ELSA-80pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper de ELSA: https://arxiv.org/abs/2510.01650
