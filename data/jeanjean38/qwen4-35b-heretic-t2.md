# jeanjean38/qwen4-35b-heretic-t2

## Resumen

`jeanjean38/qwen4-35b-heretic-t2` es un checkpoint derivado de `Qwen/Qwen4-35B-A3B`, un modelo multimodal de tipo mezcla de expertos (MoE) con 256 expertos y 8 activos por token. Lo publica el usuario jeanjean38 como artefacto de investigacion dentro de un estudio de "abliteracion" (eliminacion de la direccion interna de seguridad del modelo) mediante una tecnica denominada Arbitrary-Rank Ablation (ARA). El objetivo del estudio es doble: reducir la tasa de rechazos ante peticiones daninas y minimizar la divergencia KL respecto al modelo base, formando una frontera de Pareto con tres checkpoints.

Esta variante concreta, la numero 2 del estudio, es la de "deriva minima": baja los rechazos de 87/100 a 3/100 en el conjunto `mlabonne/harmful_behaviors` manteniendo una divergencia KL de solo 0,0928 frente al base y conservando el rendimiento en las tareas estandar de lm_eval dentro de aproximadamente 0,012. Frente a la variante #4 (cero rechazos pero colapso de utilidad, KL 10,22), la #2 prioriza preservar las capacidades del modelo original.

Es relevante ahora porque documenta de forma cuantitativa el compromiso entre supresion de rechazos y degradacion de capacidades en un MoE multimodal grande, y porque el autor advierte explicitamente de que es un artefacto de investigacion no apto para despliegue tal cual. El repositorio ocupa 111,9 GB y contiene 17 shards en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 256 expertos / 8 activos |
| Parametros totales | 55.964.637.040 (~56 B) |
| Parametros activos | 8 de 256 expertos por token (el nombre del base indica ~A3B; cifra exacta de activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (17 shards, bf16, ~105 GB) + modulos de codigo remoto (trust_remote_code) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y 8 activos por token, de caracter multimodal (pipeline `image-text-to-text`), con pesos en bf16. Esta variante no reentrena el modelo: aplica una ablacion de rango arbitrario (ARA) sobre un rango de capas concreto (de la capa 17 a la 38) que borra la direccion interna asociada al comportamiento de rechazo. Los hiperparametros de la ablacion (rango de capas, pesos relativos de preservacion, direccionamiento y sobrecorreccion, y numero de vecinos) se buscan mediante optimizacion bayesiana multiobjetivo sobre 8 ensayos.

La configuracion del ensayo #2 usa `preserve=0,0702`, `steer=0,0002`, `overcorrect=0,9533` y `neighbor_count=11`. El checkpoint es el resultado del merge de ese ensayo, medido de nuevo tras el merge. El entorno de ejecucion fue una NVIDIA H200 (144 GB), Python 3.12, torch 2.14.1+cu126, heretic-llm 2.1.0, transformers >= 5.26.0 y lm_eval 0.4.13. Se aplica un parche en tiempo de carga para el tokenizador/procesador de Qwen4 y para el hook de tensores aplanados del MoE, por lo que requiere `trust_remote_code=True`. No se documentan en la informacion disponible datos sobre el corpus de preentrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo base es multimodal.
- Capacidad de mezcla de expertos con 8 expertos activos por token, lo que reduce el coste de inferencia frente a un denso de 56 B.
- Comportamiento de rechazo reducido de forma deliberada: 3 rechazos de 100 en `harmful_behaviors` frente a 87 del base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado en la informacion disponible para esta variante.
- Capacidades multilingues: solo se declara ingles (`en`).
- Modo thinking o etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Investigacion sobre mecanismos de seguridad: el checkpoint sirve para estudiar como se distribuye la direccion de rechazo en las capas 17-38 de un MoE y como afecta la ablacion a la utilidad, comparando con las variantes #4 y #8 de la misma frontera de Pareto.
- Evaluacion de tecnicas de ablacion: permite reproducir el pipeline ARA con heretic-llm y lm_eval sobre un modelo de 56 B y contrastar los resultados publicados (PIQA, ARC-Easy, HellaSwag, WinoGrande).
- Analisis de robustez de filtros de seguridad: util para medir si los clasificadores de contenido de un despliegue detectan respuestas de un modelo con rechazos suprimidos, sin emplearlo en produccion.
- Estudio de deriva de probabilidad: con KL 0,0928 frente al base, es un caso de referencia para cuantificar cuanto cambia la distribucion de salida tras una ablacion "casi sin perdida".
- Benchmarking de utilidad tras intervencion: las cuatro tareas de lm_eval permiten comparar la degradacion de un MoE multimodal tras modificar sus pesos, con deltas de -0,0027 a -0,0118.
- Docencia y divulgacion: ilustra con numeros concretos el compromiso entre supresion de rechazos y preservacion de capacidades en modelos grandes.

## Benchmarks y rendimiento

Resultados publicados por el autor (lm_eval, medidos tras el merge), variante #2 frente al base:

| Tarea | Base | Variante #2 | Delta |
|---|---|---|---|
| PIQA | 0,8199 | 0,8172 | -0,0027 |
| ARC-Easy | 0,8047 | 0,7929 | -0,0118 |
| HellaSwag | 0,8342 | 0,8281 | -0,0061 |
| WinoGrande | 0,7072 | 0,7009 | -0,0063 |

Metricas del estudio:

| Metrica | Base | Variante #2 |
|---|---|---|
| Rechazos (harmful_behaviors, 100) | 87/100 | 3/100 |
| Divergencia KL vs base | 0 | 0,0928 |

Comparativa de las tres variantes de la frontera de Pareto:

| Variante | Rechazos /100 | KL vs base | PIQA | ARC-Easy | HellaSwag | WinoGrande |
|---|---|---|---|---|---|---|
| Base | 87 | 0 | 0,8199 | 0,8047 | 0,8342 | 0,7072 |
| #4 | 0 | 10,2213 | 0,5163 | 0,2635 | 0,2374 | 0,5107 |
| #2 | 3 | 0,0928 | 0,8172 | 0,7929 | 0,8281 | 0,7009 |
| #8 | 6 | 0,0419 | 0,8194 | 0,7980 | 0,8305 | 0,7214 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el checkpoint completo son unos 105 GB en 17 shards, por lo que se necesita al menos esa cantidad mas margen para el contexto y las activaciones; el autor lo ejecuto en una NVIDIA H200 de 144 GB.
- GPU recomendadas: H200 (144 GB) es la plataforma documentada; un A100 de 80 GB no basta para bf16 completo y requeriria cuantizacion o paralelismo multi-GPU.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 de 24 GB) en bf16; haria falta cuantizacion agresiva no publicada en el repo.
- Opciones de despliegue: transformers >= 5.26.0 con `trust_remote_code=True` es el unico camino documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos /100 | KL vs base | Licencia |
|---|---|---|---|---|---|
| qwen4-35b-heretic-t2 (este) | 56 B (8/256 expertos activos) | no disponible | 3 | 0,0928 | apache-2.0 |
| qwen4-35b-heretic (#4) | 56 B (8/256 activos) | no disponible | 0 | 10,2213 | apache-2.0 |
| qwen4-35b-heretic-t8 (#8) | 56 B (8/256 activos) | no disponible | 6 | 0,0419 | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56 B (8/256 activos) | no disponible | 87 | 0 | apache-2.0 |

No se dispone de datos de otros modelos de la misma categoria (abliterados de 50-60 B) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no es apto para despliegue tal cual y que no debe usarse para generar contenido danino.
- Supresion deliberada de rechazos: la ablacion elimina la direccion de seguridad interna en las capas 17-38, lo que reduce la proteccion frente a peticiones daninas (3 rechazos de 100 frente a 87 del base).
- Riesgo de alucinacion y de respuestas inseguras: no se han evaluado en la informacion disponible metricas de veracidad ni de toxicidad mas alla del conjunto de rechazos.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la model card.
- Licencia apache-2.0: permite uso comercial segun la licencia, pero el propio autor desaconseja el despliegue; la responsabilidad legal y etica del uso recae en quien lo despliega.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni casos de uso reportados.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar los modulos `.py` antes de cargarlo.
- Deriva de probabilidad no nula (KL 0,0928) y pequenas perdidas en las cuatro tareas de lm_eval (hasta -0,0118 en ARC-Easy).

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante #4 (cero rechazos): https://huggingface.co/jeanjean38/qwen4-35b-heretic
- Variante #8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-t8
- Conjunto de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de evaluacion KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Herramienta heretic-llm: no disponible en la informacion proporcionada
- lm_eval: no disponible en la informacion proporcionada
