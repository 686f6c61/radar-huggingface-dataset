# ikimyaii/Mamba-370M-semi-structured-ELSA-90pct

## Resumen

Mamba-370M-semi-structured-ELSA-90pct es un checkpoint derivado de state-spaces/mamba-370m-hf, el modelo de espacio de estados (SSM) de 370 millones de parametros publicado por el equipo de Mamba. Lo desarrolla el usuario ikimyaii y consiste en una version podada al 90 % de esparsidad semiestructurada mediante ELSA, una tecnica de poda basada en ADMM descrita en el paper arXiv:2510.01650. El modelo no se ha reentrenado para recuperar calidad: es un baseline que documenta el efecto de la poda agresiva sobre un SSM.

La relevancia es metodologica mas que practica. Sirve como referencia para investigacion en compresion de modelos, comparacion de tecnicas de poda (ADMM, semi-estructurada por filas) y estudio de como se degradan las capacidades de un SSM cuando se elimina el 90 % de los pesos de las capas lineales internas de cada bloque. El autor lo presenta explicitamente como baseline frente a los modelos EHWS de su misma cuenta.

El resultado es un modelo con perplexity muy degradada (292,67 en WikiText-2 frente a 14,33 del denso) y precision zero-shot media de 0,3557 frente a 0,4390. Es util para analisis de robustez y para validar pipelines de poda, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (SSM selectivo, state-space model) |
| Parametros totales | 423.003.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor solo menciona bf16 para evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | state-spaces/mamba-370m-hf |
| Esparsidad medida | 0,8818 en las capas podadas |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por recurrencia lineal con parametros dependientes de la entrada. El checkpoint parte de los pesos densos de state-spaces/mamba-370m-hf y aplica poda semi-estructurada: cada fila de cada capa lineal podada conserva exactamente el mismo numero de pesos (el top 10 %), mediante la proyeccion por filas del codigo oficial de ELSA (`--admm_comparison_group=row`). Se podan `in_proj`, `x_proj` y `out_proj` de cada bloque; `dt_proj` se mantiene denso (aproximadamente el 2 % de los pesos lineales de cada bloque), igual que `conv1d`, `A_log` y `D`. Embeddings y `lm_head` permanecen densos.

El procedimiento de poda sigue la configuracion del run HGRN-1.3B al 80 % del paper de ELSA, sin cambios: 4096 pasos de ADMM, paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 0,01, precision bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del propio modelo, semilla 0. El run completo tardo 2,89 horas en una A100 de 40 GB. No hay fase de reentrenamiento ni destilacion posterior a la poda; el modelo resultante es el checkpoint podado directamente.

## Capacidades

- Generacion de texto autoregresiva basica, aunque con calidad muy degradada respecto al modelo denso.
- Razonamiento de sentido comun limitado: la precision zero-shot cae en todas las tareas evaluadas salvo boolq y rte, donde se mantiene practicamente igual.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento de poda usa C4, predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.
- Sirve como referencia de investigacion para estudiar el impacto de la poda semi-estructurada en SSM.

## Casos de uso

- Baseline de investigacion en compresion de modelos: util para comparar tecnicas de poda (ADMM frente a magnitud, estructurada frente a semi-estructurada) sobre una misma arquitectura SSM y medir la degradacion con perplexity y tareas zero-shot.
- Validacion de pipelines de poda: permite reproducir el flujo de ELSA (ADMM, proyeccion por filas) y verificar que la esparsidad medida coincide con la esperada en cada capa.
- Estudio de robustez de SSM: analizar que tareas (boolq, rte) toleran mejor la poda agresiva y cuales (arc_easy, hellaswag) se degradan mas, para informar decisiones de compresion en produccion.
- Docencia y experimentacion: ejemplo reproducible de poda semi-estructurada en un modelo pequeno que cabe en una sola GPU consumer para experimentos de laboratorio.
- Analisis de eficiencia energetica: comparar el coste de inferencia de un SSM denso frente a uno podado al 90 % en hardware con soporte de esparsidad.
- Generacion de texto de baja exigencia en entornos controlados donde la calidad no es critica y se prioriza el estudio del comportamiento del modelo podado.

## Benchmarks y rendimiento

Perplexity con el protocolo de evaluacion de ELSA, en bf16 (Mamba desborda en fp16), ejecucion unica:

| Metrica | Denso | Este modelo |
|---|---|---|
| WikiText-2 | 14,33 | 292,67 |
| C4 | 19,40 | 149,22 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,1689 |
| arc_easy | 0,5484 | 0,2963 |
| boolq | 0,6150 | 0,6009 |
| hellaswag | 0,3722 | 0,2663 |
| openbookqa | 0,1960 | 0,1340 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,4964 |
| Media | 0,4390 | 0,3557 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (423 M de parametros), mas overhead de activaciones y cache; el repo ocupa 1,7 GB en disco.
- GPU recomendadas: cualquier GPU con soporte bf16; el autor entreno la poda en una A100 de 40 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(...)` segun indica el autor; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M podado 90 %) | 423 M | no disponible | 292,67 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | 370 M aprox. | no disponible | 14,33 | no disponible | Hugging Face |
| Otros modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (cuenta ikimyaii) |

La comparativa directa con alternativas de poda de otras familias (por ejemplo, variantes podadas de transformers pequenos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad muy degradada: la perplexity en WikiText-2 se multiplica por mas de 20 respecto al denso y la precision media zero-shot cae unos 8 puntos.
- El autor lo declara explicitamente como baseline, no como modelo para uso practico.
- La poda no incluye reentrenamiento ni recuperacion, por lo que las capacidades generativas son limitadas.
- Sesgos conocidos: no documentados; al derivar de un modelo entrenado en C4, hereda los sesgos de ese corpus.
- Riesgo de alucinacion elevado dada la degradacion del modelado del lenguaje.
- Limitaciones de contexto e idioma no documentadas; el entrenamiento de poda usa C4, predominantemente en ingles.
- Licencia no disponible: no se puede confirmar si se permite uso comercial. Conviene contactar con el autor antes de cualquier uso en produccion.
- La esparsidad es semi-estructurada por filas, lo que puede no aprovechar aceleradores de esparsidad 2:4 en hardware que solo soporte ese patron.
- El checkpoint se evaluo en una unica ejecucion; no hay intervalos de confianza ni replicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-ELSA-90pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Cuenta del autor: https://huggingface.co/ikimyaii
