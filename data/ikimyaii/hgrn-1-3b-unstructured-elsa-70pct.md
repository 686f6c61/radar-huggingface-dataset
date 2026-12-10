# ikimyaii/HGRN-1.3B-unstructured-ELSA-70pct

## Resumen

HGRN-1.3B-unstructured-ELSA-70pct es una variante podada del modelo base fla-hub/hgrn-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. Se trata de un modelo de lenguaje de 1.364 millones de parametros basado en la arquitectura HGRN (Hierarchically Gated Recurrent Network, una familia de redes recurrentes lineales con puertas jerarquicas) que ha sido sometido a un proceso de poda no estructurada al 70% de esparsidad utilizando el metodo ELSA. El objetivo es servir como linea base para investigacion sobre compresion de modelos y comparacion de metodos de poda (en concreto, el autor lo usa como referencia para su propio metodo EHWS).

La relevancia de esta ficha es doble: por un lado, ilustra el estado del arte en poda de modelos recurrentes lineales, una alternativa a los transformers clasicos con coste cuadratico; por otro lado, documenta de forma transparente el coste en calidad que supone una poda agresiva no estructurada, con datos concretos de perplejidad y evaluacion zero-shot. No es un modelo pensado para produccion, sino un artefacto de investigacion con pesos que conservan los ceros en memoria.

El modelo conserva la longitud de contexto del base (no especificada en la model card) y mantiene embeddings y lm_head sin podar. La esparsidad medida es del 70,00%, pero las filas no estan balanceadas: la fila mas densa tiene de media 2,26 veces mas valores no nulos que la media, y en la peor capa hasta 3,28 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (red recurrente lineal con puertas jerarquicas), transformer-like recurrente |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 70,00% no estructurada (medida) |
| Modelo base | fla-hub/hgrn-1.3B-100B |
| Tamano del repo | 5,5 GB |
| Requiere | libreria flash-linear-attention |

## Arquitectura y entrenamiento

El modelo base fla-hub/hgrn-1.3B-100B es un HGRN de 1.300 millones de parametros entrenado sobre 100.000 millones de tokens. HGRN es una arquitectura recurrente lineal con puertas que busca ofrecer un coste de inferencia lineal en la longitud de secuencia, en contraste con la atencion cuadratica de los transformers. El modelo podado conserva esta arquitectura intacta: la poda solo elimina pesos, no cambia la topologia.

El proceso de poda se realizo con el codigo oficial de ELSA, usando la proyeccion por defecto (`--admm_comparison_group=layer`). Los hiperparametros fueron: learning rate 2e-4, lambda 1e-2, Adam con beta2 0,95, 4.096 pasos ADMM con un paso z cada 32 pasos, batch de 8 (1 x 8 de acumulacion), precision bf16, 32.768 secuencias de C4 de 2.048 tokens y semilla 0. El entrenamiento de poda duro 5,4 horas en una unica A100 de 40 GB. Cada capa usa un unico umbral de magnitud, por lo que las filas acaban con distinto numero de valores no nulos; los ceros se almacenan fisicamente en los pesos. Embeddings y lm_head no se podan.

## Capacidades

- Generacion de texto autoregresiva: el modelo puede continuar texto y generar respuestas, aunque con degradacion notable respecto al denso.
- Razonamiento basico: conserva cierta capacidad en tareas de sentido comun y comprension lectora (ver benchmarks), pero con caidas de 4 a 13 puntos porcentuales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se especifican idiomas.
- No dispone de modo thinking, vision ni audio.
- Capacidad especial: modelo de investigacion para estudiar el impacto de la poda no estructurada en arquitecturas recurrentes lineales.

## Casos de uso

- Linea base en experimentos de poda: el caso de uso principal declarado por el autor es servir de referencia para comparar el metodo EHWS frente a ELSA. Se usaria cargando el modelo con `trust_remote_code=True` y midiendo perplejidad en WikiText-2 y C4 con el codigo de evaluacion de ELSA.
- Estudio del desbalanceo de filas en poda no estructurada: dado que el autor documenta que la fila mas densa tiene 2,26 veces mas no nulos que la media, este modelo es util para investigar el impacto del desbalanceo en el rendimiento por capa.
- Analisis de degradacion por tarea: con los datos zero-shot de 7 tareas, se puede estudiar que tipos de tarea (comprension lectora, inferencia, sentido comun) sufren mas con la poda agresiva.
- Reproduccion de resultados: el autor indica semilla 0 y todos los hiperparametros, lo que permite reproducir el experimento en una A100 40GB en unas 5,4 horas.
- Comparacion de metodos de compresion: util para papers que comparen poda no estructurada, semi-estructurada y estructurada sobre el mismo modelo base.
- Docencia e investigacion sobre modelos recurrentes lineales: permite estudiar el comportamiento de HGRN bajo compresion sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

Perplejidad (fp16, codigo de evaluacion de ELSA, semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| EHWS row-wise 70% | 27,68 | 23,16 |
| ELSA row-wise 70% | 33,01 | 28,27 |
| **Este modelo (ELSA unstructured 70%)** | **32,58** | **27,15** |

Precision zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,1997 |
| arc_easy | 0,5644 | 0,4377 |
| boolq | 0,5758 | 0,5875 |
| hellaswag | 0,3828 | 0,3202 |
| openbookqa | 0,2300 | 0,1760 |
| rte | 0,5379 | 0,5054 |
| winogrande | 0,5288 | 0,5170 |
| **Media** | **0,4376** | **0,3919** |

Reevaluacion con el pipeline de EHWS sobre los mismos pesos: WikiText-2 32,63 y C4 27,18; las metricas zero-shot coinciden con las anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 5,5 GB en safetensors (probablemente bf16/fp16). Al conservar los ceros en los pesos, no hay ahorro de memoria frente al denso. En fp16 se necesitan aproximadamente 2,7 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 8 GB segun longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16. Para el proceso de poda se uso una A100 40GB.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: al requerir `flash-linear-attention` y `trust_remote_code=True`, el despliegue esta limitado a transformers con esa libreria instalada. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la poda no estructurada con ceros almacenados no aporta ventajas de velocidad en kernels densos.
- Latencia y throughput: no disponibles. La arquitectura HGRN tiene coste lineal en longitud de secuencia, pero la poda no estructurada no se traduce en aceleracion sin kernels especificos de sparsity.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-2 | C4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (ELSA unstructured 70%) | 1,36B | no disponible | 32,58 | 27,15 | no disponible | Hugging Face |
| HGRN-1.3B-semi-structured-EHWS-70pct | 1,36B | no disponible | 27,68 | 23,16 | no disponible | Hugging Face |
| HGRN-1.3B-semi-structured-ELSA-70pct | 1,36B | no disponible | 33,01 | 28,27 | no disponible | Hugging Face |
| HGRN-1.3B-100B (denso) | 1,36B | no disponible | 11,81 | 16,09 | no disponible | Hugging Face |

Los tres modelos podados comparten base y esparsidad del 70%, por lo que la comparacion es directa. El modelo EHWS semi-estructurado obtiene la mejor perplejidad de los tres, seguido de este ELSA no estructurado y, por ultimo, ELSA semi-estructurado.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad en WikiText-2 casi se triplica respecto al denso (11,81 a 32,58) y la media zero-shot cae de 0,4376 a 0,3919.
- Desbalanceo de filas: la fila mas densa tiene 2,26 veces mas no nulos que la media (hasta 3,28 en la peor capa), lo que puede provocar comportamiento irregular entre capas.
- Ceros almacenados: los pesos conservan los ceros fisicamente, por lo que no hay ahorro real de memoria ni de computo sin kernels de sparsity especificos.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o consultar el modelo base.
- Idiomas no especificados: no se documenta cobertura multilingue; se asume principalmente ingles por el dataset C4.
- Riesgo de alucinacion: probablemente elevado dado el nivel de compresion, aunque no se documenta explicitamente.
- Dependencia de `flash-linear-attention` y `trust_remote_code=True`: complica el despliegue en stacks estandar y requiere auditar el codigo remoto.
- Modelo de investigacion: no recomendado para produccion ni para tareas que requieran fiabilidad.
- Sin datos de sesgos: no se documenta evaluacion de sesgos ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-70pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Codigo de EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
- Modelo EHWS semi-estructurado 70%: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-70pct
- Modelo ELSA semi-estructurado 70%: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-70pct
