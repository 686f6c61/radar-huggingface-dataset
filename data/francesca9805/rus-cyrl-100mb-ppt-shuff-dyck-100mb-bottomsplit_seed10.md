# francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10

## Resumen

Este modelo es un ajuste fino supervisado (SFT) del modelo base goldfish-models/rus_cyrl_100mb, desarrollado por el usuario francesca9805. Se trata de un modelo de lenguaje de tipo GPT-2 con 124,7 millones de parametros, entrenado mediante la libreria TRL de Hugging Face sobre el modelo base de la familia Goldfish, que corresponde a modelos pequenos entrenados para lenguas de bajos recursos, en este caso el ruso en escritura cirilica.

El nombre del modelo sugiere que el ajuste fino se ha realizado sobre una tarea sintetica de tipo Dyck (lenguajes de parentesis balanceados) con un presupuesto de 100 MB, probablemente como parte de un experimento academico sobre tokenizacion y aprendizaje de estructuras formales. El autor aparece vinculado a la Universidad de Groningen segun la URL del proyecto en Weights & Biases.

Es relevante en el contexto de investigacion sobre capacidades estructurales de modelos pequenos y sobre el impacto de la tokenizacion en lenguas no latinas. No obstante, su utilidad practica en produccion es muy limitada: no hay descargas, no hay likes, no se declara licencia y no se publican resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.770.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponibles (modelo base orientado a ruso en cirilico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-2 del modelo base goldfish-models/rus_cyrl_100mb, un transformer decoder-only de aproximadamente 124 millones de parametros. El ajuste fino se realizo con SFT (supervised fine-tuning) mediante TRL 0.23.0, sobre Transformers 4.56.2, PyTorch 2.5.1+cu121 y Datasets 4.8.4.

El nombre del modelo indica que el conjunto de entrenamiento combina un corpus de 100 MB con una tarea de tipo Dyck de 100 MB, con un esquema de "ppt-shuff" (probablemente permutacion o barajado de tokens) y una variante "bottomsplit" con semilla 10. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El registro de entrenamiento esta disponible en Weights & Biases.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano del modelo (124 M de parametros).
- Aprendizaje de estructuras formales de tipo Dyck (parentesis balanceados), segun el nombre del ajuste.
- Procesamiento de texto en escritura cirilica heredado del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre aprendizaje de lenguajes formales: el modelo puede emplearse para estudiar hasta que punto un transformer pequeno internaliza reglas de balanceo de parentesis tras el ajuste SFT.
- Experimentos de tokenizacion en cirilico: sirve como banco de pruebas para comparar tokenizadores sobre ruso y su efecto en tareas estructurales.
- Reproducibilidad academica: el enlace a Weights & Biases y la semilla fija (seed10) permiten replicar el experimento en entornos de investigacion.
- Baseline en trabajos de interpretabilidad: al ser un modelo pequeno, es adecuado para analisis de activaciones y circuitos en tareas sinteticas.
- Docencia: ejemplo didactico de ajuste fino con TRL sobre un modelo base de Hugging Face.
- Pruebas de pipelines de generacion: util para validar integraciones con transformers y text-generation-inference en entornos de desarrollo, dado su reducido tamano (0,3 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB; en fp16/bf16: aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU.
- Despliegue posible con transformers, text-generation-inference (el modelo declara endpoints_compatible) y, previsiblemente, llama.cpp u Ollama tras conversion a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles; por el tamano, se espera muy baja latencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10 | 124,7 M | no disponible | no disponible | Hugging Face, 0 descargas |
| goldfish-models/rus_cyrl_100mb (modelo base) | ~124 M | no disponible | no disponible en esta ficha | Hugging Face, familia Goldfish |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |

La comparacion con GPT-2 small es la mas directa por tamano y arquitectura; el modelo aqui descrito se diferencia por el ajuste SFT sobre datos sinteticos y por el enfoque en cirilico. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso ni validacion externa.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No se declaran idiomas soportados ni evaluaciones de calidad; el comportamiento fuera de la tarea sintetica es incierto.
- Riesgo alto de alucinacion y de generacion incoherente por el reducido tamano y el ajuste sobre datos sinteticos.
- No apto para produccion en atencion al cliente, generacion de codigo ni tareas que requieran fiabilidad.
- La model card no documenta sesgos, filtros de seguridad ni limitaciones de contexto.
- El nombre sugiere un experimento controlado; no debe interpretarse como un modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-shuff-dyck-100mb-bottomsplit_seed10
- Modelo base: https://huggingface.co/goldfish-models/rus_cyrl_100mb
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new-tokenizers/runs/5rm55d6p
- Repositorio TRL: https://github.com/huggingface/trl
