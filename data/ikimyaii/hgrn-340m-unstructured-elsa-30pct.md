# ikimyaii/HGRN-340M-unstructured-ELSA-30pct

## Resumen

HGRN-340M-unstructured-ELSA-30pct es un modelo de lenguaje de 341 millones de parametros obtenido al podar el modelo base m-a-p/340M-20B-HGRN-pure-baseline con un 30% de esparsidad no estructurada mediante ELSA, la tecnica descrita en el paper arXiv:2510.01650. Lo publica el usuario ikimyaii como referencia (baseline) para una familia de modelos EHWS del mismo autor. No es un modelo entrenado desde cero, sino un checkpoint derivado: la poda se aplica sobre los pesos ya entrenados del HGRN base, que a su vez se entreno con 20.000 millones de tokens.

La arquitectura subyacente es HGRN (Hierarchically Gated Recurrent Network), una red recurrente con compuertas jerarquicas que se presenta como alternativa a los transformers clasicos para modelado de lenguaje. El modelo tiene 341.148.672 parametros reales segun los pesos en safetensors y un repositorio de 1,4 GB. La poda afecta a las capas lineales internas de los bloques; los embeddings y la cabeza de salida (lm_head) permanecen densos.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion publicado en diciembre de 2026, con cero descargas y sin licencia declarada, cuyo interes esta en servir de punto de comparacion para metodos de poda y para evaluar el impacto de la esparsidad no estructurada en modelos recurrentes pequenos. No esta pensado como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network), red recurrente con compuertas jerarquicas |
| Parametros totales | 341.148.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento de poda uso secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el proceso de poda se hizo en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 30% no estructurada en las capas lineales de los bloques (168 capas podadas) |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HGRN del checkpoint base, entrenado por el equipo m-a-p con 20.000 millones de tokens (de ahi el sufijo 20B en el nombre del modelo original). HGRN sustituye la atencion por una recurrencia lineal con compuertas jerarquicas, lo que da una complejidad lineal en la longitud de secuencia. Sobre ese checkpoint, el autor aplica el codigo oficial de ELSA (main.py) con la configuracion exacta del experimento de ELSA sobre HGRN-1.3B al 80% de esparsidad: 4.096 pasos ADMM, paso z cada 32 pasos, batch 1 con 8 acumulaciones, learning rate 2e-4, lambda 0,01, precision bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del propio modelo y semilla 0. La poda completa tardo 2,26 horas en una unica A100 de 40 GB.

La poda es no estructurada: se aplica un unico umbral de magnitud por capa, de modo que las filas acaban con distinto numero de ceros. Se podan todas las capas lineales dentro de los bloques (168 capas), mientras que embeddings y lm_head se mantienen densos. La esparsidad medida sobre los pesos finales es exactamente 0,3000, pero las filas no estan balanceadas: en promedio, la fila mas densa de cada capa tiene 1,22 veces los no-ceros de la fila media, y en la peor capa la relacion llega a 1,37. El modelo se carga con `flash-linear-attention` instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje, heredadas del checkpoint HGRN base.
- Razonamiento basico y respuesta a preguntas de conocimiento general, segun los resultados de lm-evaluation-harness reportados.
- Capacidad de continuacion de texto y calculo de perplejidad sobre corpus como WikiText-2 y C4.
- No hay evidencia de soporte de tool calling ni function calling en la informacion disponible.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento de poda uso exclusivamente C4 en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Referencia academica para investigacion en poda: sirve como baseline denso-podado para comparar metodos de esparsidad no estructurada sobre arquitecturas recurrentes, dado que el autor lo publica explicitamente con ese proposito.
- Estudio del compromiso precision-esparsidad: permite medir como afecta un 30% de ceros no estructurados a la perplejidad (de 21,96 a 24,22 en WikiText-2) y al rendimiento zero-shot en tareas como ARC o HellaSwag.
- Validacion de herramientas de compresion: util para probar pipelines de despliegue que exploten esparsidad no estructurada, ya que las filas tienen distinto numero de no-ceros y ponen a prueba el soporte de kernels dispersos.
- Experimentos de destilacion o recuperacion: punto de partida para estudiar si un modelo podado al 30% puede recuperar rendimiento con un fine-tuning posterior.
- Evaluacion de infraestructura de inferencia: modelo pequeno (341M) para medir latencia y throughput de HGRN con `flash-linear-attention` en GPUs de gama consumer.
- Docencia y reproduccion: el proceso completo de poda cabe en 2,26 horas en una A100 40GB, lo que lo hace viable como ejercicio reproducible en cursos de compresion de modelos.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4, fp16, ejecucion unica):

| Metrica | Denso | Este modelo |
|---|---|---|
| Perplejidad WikiText-2 | 21,96 | 24,22 |
| Perplejidad C4 | 21,94 | 23,26 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2619 |
| arc_easy | 0,6153 | 0,5955 |
| boolq | 0,6028 | 0,6147 |
| hellaswag | 0,3423 | 0,3443 |
| openbookqa | 0,2380 | 0,2400 |
| rte | 0,5126 | 0,5126 |
| winogrande | 0,5059 | 0,5114 |
| Media | 0,4400 | 0,4401 |

El resultado central es que la media zero-shot se mantiene practicamente identica (0,4400 frente a 0,4401) pese a la perdida de perplejidad, con una unica ejecucion y sin intervalos de confianza reportados.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 0,7 GB solo para pesos (341M parametros x 2 bytes), mas overhead de activaciones y cache; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- VRAM en cuantizacion de 8 bits: alrededor de 0,35 GB de pesos; en 4 bits, unos 0,2 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para el proceso de poda se uso una A100 40GB, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer sin problema, e incluso en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: al ser una arquitectura HGRN, requiere `flash-linear-attention`; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible. La via documentada es `AutoModelForCausalLM.from_pretrained` con `import fla`.
- Latencia y throughput: no disponibles. La ventaja teorica de HGRN es la complejidad lineal en la longitud de secuencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HGRN-340M-unstructured-ELSA-30pct | 341M | no disponible | 24,22 | no disponible | Hugging Face, 0 descargas |
| m-a-p/340M-20B-HGRN-pure-baseline (denso) | 340M aprox. | no disponible | 21,96 | no disponible | Hugging Face |
| HGRN-1.3B (referencia del paper ELSA) | 1.300M aprox. | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

La comparacion mas directa es con su propio modelo base denso: misma arquitectura y mismo numero de parametros, pero con un 30% de ceros no estructurados. Frente al HGRN-1.3B usado como referencia en el paper de ELSA, este checkpoint es aproximadamente cuatro veces mas pequeno y se podo con la configuracion de aquel experimento. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay base legal explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Modelo de investigacion con cero descargas y cero likes: no ha sido validado por la comunidad ni sometido a evaluacion independiente.
- Los benchmarks proceden de una unica ejecucion y sin intervalos de confianza; las diferencias en tareas individuales (por ejemplo, la caida de 0,6153 a 0,5955 en arc_easy) pueden no ser estadisticamente significativas.
- La poda no estructurada produce filas desbalanceadas (hasta 1,37 veces la media en la peor capa), lo que complica el aprovechamiento real de la esparsidad en hardware convencional y puede degradar el rendimiento si se ignoran los ceros.
- La perplejidad empeora de forma clara (de 21,96 a 24,22 en WikiText-2, un 10,3% relativo), aunque la media zero-shot se mantenga; esto sugiere que el modelo puede ser menos fiable en generacion libre de texto largo.
- Riesgo de alucinacion propio de un modelo de 341M entrenado con 20.000 millones de tokens; no se han publicado evaluaciones de veracidad.
- Idiomas: el entrenamiento de poda uso solo C4 en ingles; el soporte de otros idiomas, incluido el castellano, no esta documentado.
- Requiere la libreria `flash-linear-attention`; no es un transformer estandar y no funciona con herramientas de inferencia que asuman arquitectura transformer.
- Longitud de contexto no documentada; el proceso de poda uso secuencias de 2.048 tokens, por lo que no hay garantia de comportamiento correcto mas alla de esa longitud.
- Sesgos conocidos: no documentados, pero al derivar de un corpus C4 en ingles hereda los sesgos de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-unstructured-ELSA-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Paper de ELSA: https://arxiv.org/abs/2510.01650
