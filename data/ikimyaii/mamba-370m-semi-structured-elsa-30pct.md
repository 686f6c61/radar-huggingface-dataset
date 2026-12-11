# ikimyaii/Mamba-370M-semi-structured-ELSA-30pct

## Resumen

Mamba-370M-semi-structured-ELSA-30pct es una variante podada del modelo base state-spaces/mamba-370m-hf, un modelo de lenguaje basado en arquitectura Mamba (modelo de espacio de estados selectivo, SSM) desarrollado originalmente por el equipo de state-spaces. Esta version concreta ha sido publicada por el usuario ikimyaii y aplica una poda semi-estructurada del 30 % mediante el codigo oficial de ELSA (paper arXiv:2510.01650), una tecnica de poda basada en ADMM. El resultado es un modelo con 423.003.136 parametros totales (ligeramente por encima de los 370M nominales del base) que mantiene el mismo numero de pesos en cada fila de las capas lineales podadas.

El interes de esta ficha no reside en el modelo como producto final, sino como referencia tecnica: el autor lo presenta explicitamente como baseline para comparar con sus modelos EHWS. Sirve para evaluar el coste real, en perplejidad y en tareas zero-shot, de aplicar una poda semi-estructurada al 30 % sobre un Mamba de 370M sin reentrenamiento posterior. La model card reporta que la perplejidad en WikiText-2 sube de 14,33 a 18,35 y en C4 de 19,40 a 22,72, mientras que la precision media zero-shot apenas cae de 0,4390 a 0,4312.

Es relevante ahora porque la poda semi-estructurada es una via practica para reducir coste de inferencia y memoria en modelos SSM, y porque el ecosistema de Mamba sigue careciendo de recetas reproducibles de compresion. El autor documenta el protocolo completo (pasos ADMM, hiperparametros, tiempo de ejecucion) y publica los pesos en safetensors cargables con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados selectivo, SSM) |
| Parametros totales | 423.003.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base Mamba-370M se entrena con secuencias de 2.048 tokens; la model card no declara contexto maximo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | state-spaces/mamba-370m-hf |
| Tipo de poda | Semi-estructurada, 30 % (se conserva el 70 % superior por fila) |
| Esparsidad medida | 0,2939 en las capas podadas |
| Tamano del repo | 1,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Mamba, un modelo de espacio de estados selectivo que sustituye la atencion por una recurrencia con parametros dependientes de la entrada. Sobre el checkpoint state-spaces/mamba-370m-hf se aplica una poda semi-estructurada mediante el codigo oficial de ELSA, que usa optimizacion ADMM para proyectar los pesos hacia una estructura de esparsidad. En concreto, cada fila de cada capa lineal podada conserva el mismo numero de pesos (el 70 % superior, segun la proyeccion row-wise del codigo de ELSA, opcion `--admm_comparison_group=row`). Se podan `in_proj`, `x_proj` y `out_proj` dentro de los bloques; `dt_proj` (aproximadamente el 2 % de los pesos lineales de cada bloque), `conv1d`, `A_log` y `D` se mantienen densos, igual que los embeddings y el lm_head.

El proceso de poda reutiliza la configuracion del run HGRN-1.3B al 80 % del propio paper de ELSA, sin cambios entre modelos y niveles de esparsidad: 4.096 pasos ADMM, paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 0,01, precision bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del modelo y semilla 0. El run completo tardo 2,68 horas en una A100 de 40 GB. No se reporta reentrenamiento ni ajuste fino posterior a la poda; es una poda pura con calibracion ADMM. La model card advierte que la configuracion row-wise no aparece reportada en el paper de ELSA, y que el codigo de la opcion fue anadido por el autor.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Mamba-370M.
- Modelado de lenguaje y calculo de perplejidad; el autor reporta resultados en WikiText-2 y C4.
- Evaluacion zero-shot en tareas de comprension: arc_challenge, arc_easy, boolq, hellaswag, openbookqa, rte y winogrande.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Carga directa con `AutoModelForCausalLM.from_pretrained(...)` en transformers estandar.
- Inferencia en bf16 recomendada; la model card advierte que Mamba desborda en fp16.

## Casos de uso

- Baseline de investigacion en compresion de modelos SSM: sirve como referencia cuantitativa para comparar tecnicas de poda (ELSA, EHWS u otras) sobre Mamba-370M, ya que el autor publica perplejidad y zero-shot con protocolo fijo.
- Estudio del compromiso precision-esparsidad: util para medir cuanto degrada una poda semi-estructurada al 30 % sin reentrenamiento, con datos de WikiText-2 (14,33 a 18,35) y C4 (19,40 a 22,72).
- Prototipado de inferencia con menor huella de memoria: al conservar solo el 70 % de los pesos en las capas lineales podadas, permite experimentar con kernels de esparsidad semi-estructurada y comparar throughput frente al modelo denso.
- Docencia y divulgacion sobre poda ADMM: el run esta completamente documentado (pasos, hiperparametros, tiempo en A100 40 GB), lo que lo hace reproducible como ejemplo practico de poda con proyeccion por filas.
- Evaluacion de robustez de tareas zero-shot tras compresion: los resultados por tarea (hellaswag practicamente identico, arc_easy con mayor caida) permiten analizar que tipos de tarea toleran mejor la poda.
- Generacion de texto de baja exigencia en entornos de investigacion: con la calidad degradada documentada, puede usarse para tareas de generacion donde la perplejidad no sea critica y se priorice reducir el coste de computo.
- Punto de partida para reentrenamiento o destilacion: el checkpoint podado puede servir como inicializacion para recuperar calidad mediante ajuste fino posterior.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4, en bf16):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Mamba-370M denso | 14,33 | 19,40 |
| Este modelo (30 % semi-estructurado) | 18,35 | 22,72 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2517 | 0,2585 |
| arc_easy | 0,5484 | 0,5126 |
| boolq | 0,6150 | 0,6217 |
| hellaswag | 0,3722 | 0,3720 |
| openbookqa | 0,1960 | 0,1880 |
| rte | 0,5307 | 0,5271 |
| winogrande | 0,5588 | 0,5383 |
| Media | 0,4390 | 0,4312 |

Nota: el autor indica que es una unica ejecucion y que la esparsidad medida sobre estos pesos es 0,2939. La fila mas densa respecto a la media de fila difiere como maximo 1,00024x en la peor capa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,7 GB en safetensors; en bf16 el modelo requiere aproximadamente 0,85 GB de pesos mas overhead de activaciones y estado recurrente. Cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: el autor entreno/podo en una A100 de 40 GB (2,68 horas), pero para inferencia basta una RTX 3060, RTX 4060, RTX 4090 o similar. Tambien es viable en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: transformers estandar con `AutoModelForCausalLM.from_pretrained(...)`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo Mamba y no un transformer, el soporte en esos motores puede ser limitado o inexistente.
- Latencia y throughput estimados: no disponibles. La esparsidad semi-estructurada solo aporta aceleracion real si el motor de inferencia dispone de kernels que la exploten; transformers estandar no la aprovecha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Mamba-370M, 30 % ELSA) | 423.003.136 | no disponible | 18,35 | no disponible | Hugging Face |
| state-spaces/mamba-370m-hf (denso) | ~370M | no disponible | 14,33 | no disponible en esta ficha | Hugging Face |
| Otros modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (cuenta ikimyaii) |

El unico comparable directo con datos es el modelo base denso, del que este deriva. Frente a el, sacrifica 4,02 puntos de perplejidad en WikiText-2 y 3,32 en C4, con una caida media zero-shot de 0,0078. No se dispone de datos de otros modelos podados de Mamba en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad documentada: la perplejidad sube de forma notable (de 14,33 a 18,35 en WikiText-2) pese a que la media zero-shot apenas cambia; no debe asumirse equivalencia con el modelo denso.
- Sin reentrenamiento posterior: la poda es pura con calibracion ADMM; no hay ajuste fino que recupere capacidad, lo que limita su uso en produccion exigente.
- La configuracion row-wise no esta reportada en el paper de ELSA; el autor anadio el codigo que habilita la opcion, por lo que la reproducibilidad depende de ese codigo no publicado en el paper.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe contactarse con el autor o el modelo base antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingue real; el base Mamba-370M se entrena mayoritariamente con datos en ingles (no confirmado en la model card).
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo pequeno y podado, la generacion factualmente fiable es limitada.
- Contexto maximo no declarado; el entrenamiento del base usa secuencias de 2.048 tokens, por lo que no debe asumirse ventanas largas.
- Desbordamiento en fp16: la model card advierte que Mamba desborda en fp16; usar bf16.
- Una unica ejecucion de poda y evaluacion (semilla 0); no hay intervalos de confianza ni replicas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- La esparsidad solo acelera si el motor de inferencia soporta kernels semi-estructurados; en transformers estandar el beneficio es principalmente de memoria, no de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-370M-semi-structured-ELSA-30pct
- Modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Cuenta del autor (modelos EHWS): https://huggingface.co/ikimyaii
