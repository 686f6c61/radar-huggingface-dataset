# h2oai/h2o-lightning-4b-nemotron-nano

## Resumen

H2O-Lightning-4B-Nemotron-Nano es un modelo de decisión de 4.000 millones de parámetros desarrollado por H2O.ai sobre la base de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. No es un modelo conversacional al uso: responde a preguntas de decisión tipadas sobre un registro (un documento, un ticket, una política o una conversación) y devuelve una distribución de probabilidad sobre las opciones posibles, ya sea eligiendo entre opciones nombradas (choice), estimando la veracidad de una afirmación (yes/no) o asignando un nivel ordinal en una escala (score).

La propuesta diferencial es económica y operativa: cada decisión se resuelve con un único forward pass y un único token de salida, de modo que el coste computacional depende solo de los tokens de entrada. Según la model card, el modelo se sirve sobre vLLM 0.30.0 sin modificaciones con un pequeño shim delante, y las mediciones publicadas en una NVIDIA L40S reportan una latencia p50 de 0,027 s en el nivel estándar de JevBench.

El modelo forma parte de la familia H2O Lightning de modelos de decisión; existe un hermano construido sobre Qwen3.5-4B con su propia ficha. Está pensado para despliegues donde se necesita una probabilidad calibrada por opción y la posibilidad de enrutar las decisiones inciertas a un modelo mayor o a una persona, en lugar de una respuesta en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Nemotron-H), con cabeza de decisión en float32; requiere custom_code |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en la configuración servida (vLLM `--max-model-len 40960`); presupuesto de estado de 12.000 tokens con recorte cabeza-cola |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repo ocupa 15,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como `other`) |
| Formato de pesos | safetensors, librería transformers, compatible con endpoints |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA-Nemotron-3-Nano-4B-BF16 y añade una cabeza de decisión que se computa en float32 (`"head_dtype": "float32"` en `config.json`), lo que permite obtener logits y probabilidades calibradas por opción. La arquitectura base es de tipo Nemotron-H, con código personalizado (`custom_code`) que debe respetarse al cargar el modelo. El diseño de inferencia está optimizado para producir una única salida por decisión: el prompt contiene el registro y las opciones, y el modelo emite la distribución sobre ellas.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO; esa información no está disponible. Sí se documenta que el modelo se evaluó con umbrales de enrutamiento fijados antes del análisis sobre 3.474 preguntas retenidas de dos conjuntos públicos de terceros sin solapamiento con los datos de entrenamiento, lo que sugiere un cuidado explícito por evitar contaminación en la evaluación.

Una innovación operativa destacable es el tratamiento de registros largos: un estado de más de 12.000 tokens nunca se rechaza por longitud, sino que conserva su cabeza y su cola alrededor de una línea de elipsis. Además, el shim `lightning_nemo4b_shim.py` es Python de biblioteca estándar salvo por el paquete `tokenizers`, lo que simplifica el despliegue.

## Capacidades

- Decisión de tipo choice: selecciona una entre un conjunto de opciones nombradas y devuelve la probabilidad de cada una.
- Decisión de tipo yes/no (denominada `noul`): estima la probabilidad de que una afirmación sea verdadera.
- Decisión de tipo score: asigna un nivel ordinal en una escala definida, con su distribución de probabilidad completa.
- Calibración de confianza: las probabilidades permiten aplicar umbrales de enrutamiento y escalar decisiones inciertas.
- Procesamiento de registros largos: documentos, tickets, políticas o conversaciones, con recorte cabeza-cola más allá de 12.000 tokens.
- Entrada exclusivamente de texto: no procesa imágenes ni audio.
- Inferencia de bajo coste: un forward pass y un token de salida por decisión.
- Sin capacidades de generación libre, tool calling ni razonamiento multi-paso documentadas en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el ticket como registro y devuelve la probabilidad de cada categoría de enrutamiento (facturación, técnico, cancelación); con un umbral de 0,8, el 43,6 % de las decisiones de tipo choice se escalan y la precisión sobre el resto sube al 94,3 %.
- Moderación de contenido con escala ordinal: se define una escala de gravedad y el modelo devuelve la distribución sobre los niveles, permitiendo fijar políticas de revisión humana en los casos de confianza baja (con umbral 0,9 se escalan el 77,5 % de las decisiones de tipo score y la precisión sobre el resto es del 96,5 %).
- Verificación de afirmaciones en documentación: usando el tipo yes/no, el modelo estima si una afirmación sobre una política o un contrato es verdadera, con una precisión del 79,4 % sin umbral y del 98,2 % sobre las decisiones no escaladas con umbral 0,9.
- Clasificación de cumplimiento normativo: dado un fragmento de política y una regla, el modelo decide si se cumple y con qué confianza, integrándose en pipelines de auditoría donde las decisiones dudosas se derivan a revisores.
- Enrutamiento de conversaciones en atención al cliente: el modelo lee el historial completo (hasta 40.960 tokens de contexto servido) y decide la siguiente acción del flujo, con latencias p50 de 0,028 s medidas en L40S.
- Evaluación automática de respuestas: dado un par pregunta-respuesta como registro, el modelo asigna un nivel de calidad en una escala ordinal, útil para construir conjuntos de evaluación con puntuaciones calibradas.
- Detección de riesgo en reclamaciones: el modelo estima la probabilidad de que una reclamación sea procedente, y el umbral de enrutamiento permite derivar a un humano solo el porcentaje deseado de casos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una NVIDIA L40S con `serve.sh` tal cual se distribuye (vLLM 0.30.0, temperatura 0,75):

| Benchmark | Resultado |
|---|---|
| JevBench, conjunto público (231 ítems) | 192/231 correctas (83,1 %) |
| JevBench por nivel: easy / standard / hard | 48/48 · 71/72 · 73/111 |
| JevBench, respuestas válidas | 231/231 |
| JevBench, respuestas yes/no con P(yes) estrictamente entre 0,2 y 0,8 | 0 de 74 |
| JevBench, tokens de entrada medios por decisión | 699 |
| Latencia p50/p95, nivel estándar, serial | 0,027 s / 0,027 s |
| Latencia p50/p95, los 231 ítems, serial | 0,028 s / 0,124 s |
| Decision Index 0.3, suite pública de texto (configuración servida) | índice DI 53,20; índice bruto 65,46 |
| Decision Index 0.3, sin recorte de estado (MAX_LEN=131072) | índice DI 53,22; índice bruto 65,47 |

Rendimiento por umbral de enrutamiento (3.474 preguntas retenidas de dos conjuntos públicos de terceros, modo routing):

| Tipo de pregunta (n) | Umbral | Escaladas | Precisión sobre el resto | Confiadamente erróneas |
|---|---|---|---|---|
| choice (1.854) | 0,8 | 43,6 % | 94,3 % | 3,2 % |
| choice | 0,9 | 56,9 % | 96,9 % | 1,3 % |
| yes/no (1.367) | 0,8 | 47,3 % | 93,5 % | 3,4 % |
| yes/no | 0,9 | 64,3 % | 98,2 % | 0,7 % |
| score (253) | 0,8 | 54,9 % | 89,5 % | 4,7 % |
| score | 0,9 | 77,5 % | 96,5 % | 0,8 % |
| all (3.474) | 0,8 | 45,9 % | 93,7 % | 3,4 % |
| all (3.474) | 0,9 | 61,3 % | 97,3 % | 1,0 % |

Sin umbral, la precisión es del 75,4 % (choice), 79,4 % (yes/no) y 68,4 % (score). Los resultados de Decision Index son ejecuciones propias del autor, no un resultado de leaderboard; las pruebas privadas del leaderboard no se ejecutaron.

## Requisitos de hardware

- VRAM para pesos: vLLM carga los pesos en 7,47 GiB de memoria GPU (los pesos en disco son 7,95 GB).
- Configuración medida: una NVIDIA L40S con `--gpu-memory-utilization 0.90`, lo que deja 31,64 GiB de caché KV, equivalente a 1.611.093 tokens o 39,33 peticiones simultáneas de los 40.960 tokens completos.
- GPU recomendadas: L40S (medida oficialmente); por tamaño de pesos, cualquier GPU con al menos 16 GB de VRAM en BF16 debería poder alojar el modelo, aunque no se publican mediciones en otras tarjetas.
- GPU de consumo: no se publican mediciones en RTX 4090 u otras tarjetas consumer; el tamaño de pesos sugiere que es viable en tarjetas de 16-24 GB, pero no está confirmado por el autor.
- Despliegue: vLLM 0.30.0 (instalación con `pip install "vllm==0.30.0+cu129"`) más el shim `lightning_nemo4b_shim.py` en el mismo entorno. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia: p50 de 0,027 s en el nivel estándar de JevBench y p95 de 0,124 s sobre los 231 ítems, en ejecución serial sobre L40S.
- Throughput: no disponible como métrica agregada; el autor reporta capacidad de 39,33 peticiones concurrentes de contexto completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H2O-Lightning-4B-Nemotron-Nano | ~4B | 40.960 tokens (servido) | Modelo de decisión tipada | nvidia-nemotron-open-model-license | Hugging Face, vLLM 0.30.0 + shim |
| H2O-Lightning-4B | ~4B (base Qwen3.5-4B) | no disponible | Modelo de decisión tipada | no disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | Modelo base generativo | nvidia-nemotron-open-model-license | Hugging Face |

La comparación con modelos generativos de propósito general no es directa, ya que H2O-Lightning-4B-Nemotron-Nano no genera texto libre sino distribuciones de probabilidad sobre opciones. El competidor más cercano es su modelo hermano H2O-Lightning-4B, del que la model card no ofrece métricas comparativas; los datos de benchmarks de modelos comparables de la misma categoría no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa texto: no admite imágenes, audio ni otras modalidades; la mitad de visión de Decision Index 0.3 no aplica.
- No es un modelo generativo: no produce respuestas en lenguaje natural ni soporta tool calling o razonamiento multi-paso.
- Riesgo de decisión confiadamente errónea: con umbral 0,8, el 3,4 % de las decisiones quedan por debajo del umbral pero son incorrectas; sin umbral, la precisión cae al 75,4 % en choice y al 68,4 % en score.
- En la configuración servida, las respuestas yes/no se reportan con probabilidad mínima de 0,801, por lo que ninguna se escala con umbrales inferiores a 0,8; el enrutamiento útil requiere el modo routing.
- Los registros de más de 12.000 tokens se recortan conservando cabeza y cola, lo que puede eliminar información relevante del centro del documento.
- Los resultados de Decision Index 0.3 son ejecuciones propias del autor y no un resultado de leaderboard; las pruebas privadas no se ejecutaron.
- La licencia nvidia-nemotron-open-model-license debe revisarse antes de uso comercial; no es una licencia permisiva estándar y la información disponible no detalla sus restricciones concretas.
- No se documentan sesgos conocidos ni cobertura de idiomas; ambas cuestiones figuran como no disponibles.
- El despliegue requiere la versión exacta de vLLM (0.30.0) y el shim proporcionado; no se garantiza compatibilidad con otras versiones o backends.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h2oai/h2o-lightning-4b-nemotron-nano
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Modelo hermano H2O-Lightning-4B: https://huggingface.co/h2oai/h2o-lightning-4b
- Wheels de vLLM 0.30.0: https://wheels.vllm.ai/0.30.0/cu129
- Índice de PyTorch CUDA 12.9: https://download.pytorch.org/whl/cu129
- Repositorio de JevBench: no disponible como URL directa en la información proporcionada (commit `bb05a33`, dataset hash `dc3995d8…`)
- Kit Decision Index 0.3: no disponible como URL directa en la información proporcionada (commit `f8552a1`, edición 0.3)
