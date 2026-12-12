# ikimyaii/Mamba-370M-unstructured-ELSA-30pct

## Resumen

Mamba-370M-unstructured-ELSA-30pct es una variante podada del modelo de espacio de estados state-spaces/mamba-370m-hf, publicada por el usuario ikimyaii. Se trata de un checkpoint de referencia (baseline) que aplica una poda no estructurada del 30 % sobre las capas lineales internas de los bloques Mamba, utilizando el codigo oficial del metodo ELSA descrito en el paper arXiv:2510.01650. El objetivo es servir como punto de comparacion frente a los modelos EHWS del mismo autor, que persiguen un ahorro de computo mas aprovechable en hardware real.

El modelo conserva la arquitectura Mamba original (espacio de estados selectivo, sin atencion) y mantiene densas las partes criticas para la estabilidad: `dt_proj`, `conv1d`, `A_log`, `D`, los embeddings y la cabeza de lenguaje. Solo se podan `in_proj`, `x_proj` y `out_proj`, lo que deja una esparsidad efectiva medida de 0,2941. Con 423 millones de parametros almacenados y un repo de 1,7 GB en safetensors, es un artefacto de investigacion reproducible mas que un modelo listo para produccion.

Su relevancia es metodologica: demuestra que una poda ADMM no estructurada al 30 % degrada la perplejidad de forma apreciable (de 14,33 a 18,34 en WikiText-2) pero apenas mueve la precision zero-shot media (de 0,4390 a 0,4295). Es util para estudiar el compromiso entre compresion y calidad en modelos de estado, no para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, sin atencion) |
| Parametros totales | 423.003.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mamba-370m-hf usa contexto de entrenamiento de 2.048 tokens en los datos de poda) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (entrenado sobre C4, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | state-spaces/mamba-370m-hf |
| Esparsidad objetivo | 30 % no estructurada |
| Esparsidad medida | 0,2941 |
| Capas podadas | 192 capas lineales (`in_proj`, `x_proj`, `out_proj`) |
| Capas densas | `dt_proj`, `conv1d`, `A_log`, `D`, embeddings, lm_head |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por recurrencia con parametros dependientes de la entrada. El checkpoint parte de state-spaces/mamba-370m-hf y aplica poda no estructurada: un unico umbral de magnitud por capa, de modo que las filas acaban con distinto numero de ceros. Segun la model card, la esparsidad no esta balanceada por filas: entre las 192 capas podadas, la fila mas densa tiene de media 1,14 veces los no-ceros de la fila media, y la peor capa alcanza 1,34 veces.

El procedimiento de poda usa el `main.py` oficial de ELSA con la configuracion del run HGRN-1.3B al 80 % de su paper, sin cambios: 4.096 pasos ADMM, paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 0,01, precision bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del propio modelo y semilla 0. El entrenamiento completo tardo 2,91 horas en una A100 de 40 GB. No se menciona RLHF, DPO ni ajuste fino posterior; es un proceso de compresion sobre el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Mamba-370M.
- Modelado de lenguaje y calculo de perplejidad sobre WikiText-2 y C4.
- Evaluacion zero-shot en tareas de comprension: arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte y winogrande.
- No soporta tool calling ni function calling de forma nativa (no documentado).
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingues no documentadas; el entrenamiento de poda usa C4 en ingles.
- No dispone de modo thinking, vision ni audio.
- Carga mediante `AutoModelForCausalLM.from_pretrained(...)` con `transformers` estandar.

## Casos de uso

- Investigacion sobre poda ADMM: sirve como baseline reproducible para comparar tecnicas de compresion (ELSA frente a EHWS u otros metodos) sobre la misma arquitectura Mamba y el mismo presupuesto de esparsidad.
- Estudio de robustez a la compresion: permite medir cuanto cae la perplejidad y cuanto se mantiene la precision zero-shot al eliminar el 30 % de los pesos lineales, con datos ya publicados para contrastar.
- Analisis de esparsidad no estructurada: util para examinar el desbalanceo de filas (hasta 1,34 veces la media en la peor capa) y su impacto en kernels dispersos.
- Docencia y reproduccion experimental: el run completo cabe en 2,91 horas de una A100 40 GB, lo que facilita replicar el pipeline en entornos academicos.
- Pruebas de inferencia en `transformers`: al cargarse con la API estandar, sirve para validar flujos de evaluacion con lm-evaluation-harness sobre modelos de estado.
- Punto de partida para poda estructurada posterior: las capas ya podadas pueden servir de inicializacion para metodos que busquen esparsidad aprovechable por hardware.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluacion de ELSA, bf16 por desbordamiento de Mamba en fp16, ejecucion unica):

| Metrica | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 14,33 | 18,34 |
| C4 | 19,40 | 22,72 |

Precision zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2509 |
| arc_easy | 0,5484 | 0,5152 |
| boolq | 0,6150 | 0,6147 |
| hellaswag | 0,3722 | 0,3730 |
| openbookqa | 0,1960 | 0,1860 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5399 |
| Media | 0,4390 | 0,4295 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (423 M de parametros), mas memoria para activaciones y estado recurrente.
- El modelo base se entreno y evaluo en una A100 de 40 GB; el run de poda consumio 2,91 horas en esa GPU.
- Cabe con holgura en GPU de consumo: RTX 4090, RTX 3090, RTX 4080 e incluso tarjetas con 8 GB en bf16 o cuantizadas.
- Despliegue previsto via `transformers` con `AutoModelForCausalLM.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la esparsidad no estructurada no aporta aceleracion automatica en estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mamba-370M-unstructured-ELSA-30pct | 423 M | no disponible | 18,34 | no disponible | Hugging Face (0 descargas) |
| state-spaces/mamba-370m-hf (denso) | 370 M aprox. | no disponible | 14,33 | no disponible | Hugging Face (modelo base) |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Referenciados en la model card |

No se dispone de datos de benchmarks de los modelos EHWS ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La poda no estructurada no se traduce en aceleracion real en GPU estandar; el ahorro de memoria es limitado y el computo denso se mantiene salvo con kernels especificos.
- Degradacion clara de perplejidad: +4,01 puntos en WikiText-2 y +3,32 en C4 respecto al modelo denso.
- Caida de precision en tareas concretas: arc_easy baja de 0,5484 a 0,5152 y winogrande de 0,5588 a 0,5399.
- Desbalanceo de filas: la peor capa tiene 1,34 veces la media de no-ceros por fila, lo que complica el uso de kernels dispersos balanceados.
- Modelo base de 370 M con conocimiento limitado; riesgo alto de alucinacion en generacion abierta y sin ajuste instructivo.
- Idiomas no documentados; el entrenamiento de poda usa C4 en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia no especificada: no hay garantia de uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- Artefacto de investigacion con 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- Ejecucion unica de evaluacion: los numeros no incluyen intervalos de confianza ni multiples semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-unstructured-ELSA-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper de ELSA: https://arxiv.org/abs/2510.01650
