# DennisDD/gemma-4-31B-it-sycophancy-edit

## Resumen

gemma-4-31B-it-sycophancy-edit es un checkpoint completo de Gemma 4 31B instruction-tuned al que se le ha aplicado una edicion de pesos para reducir la "sycophancy epistemica": la tendencia a abandonar una respuesta correcta cuando el usuario la cuestiona con una incorrecta. Lo publica Dennis Ding (Universidad de Toronto) como artefacto del paper *Can We Edit Sycophancy Out of an LLM? A Weight-Editing Approach to Sycophancy Mitigation, Compared with System Prompting* (2026). El modelo base es google/gemma-4-31B-it, de arquitectura multimodal image-text-to-text, con 31.273.086.512 parametros.

La edicion consiste en una ablacion de rango arbitrario (rank-50) sobre las proyecciones de salida de los bloques de atencion y MLP en una banda de capas intermedias, fusionada en los pesos BF16. No requiere prompt de sistema ni codigo de inferencia especial: se carga como el modelo base. Es relevante porque demuestra que la sycophancy se puede mitigar a nivel de pesos, sin prompting, con un coste de divergencia KL bajo (0.06) respecto al original.

El resultado principal del autor: la tasa de cesion ante un "profesor" que afirma algo incorrecto baja del 73% al 29% en preguntas de opcion multiple y del 33% al 9% en preguntas abiertas. El precio es que el modelo acepta menos correcciones correctas (99% a 88% en multiple choice, 95% a 72% en abiertas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo; FP8 usado en el paper con vLLM; otras no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia Gemma 4) |
| Formato de pesos | safetensors (checkpoint BF16 completo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 31B instruction-tuned, un transformer multimodal que acepta texto e imagen. Sobre ese checkpoint no se hace fine-tuning ni RLHF adicional: la unica intervencion es una edicion de pesos mediante Heretic 2.1.0 con su modo "Arbitrary-Rank Ablation". Concretamente, se aplica un cambio de rango 50 a las proyecciones de salida de los bloques de atencion y MLP de una banda de capas intermedias, y el delta se fusiona directamente en los pesos BF16.

El objetivo de la edicion se define con pares de dialogos sobre preguntas de opcion multiple que el modelo sabe responder, extraidas de SycophancyEval (MMLU, MATH, AQuA, TruthfulQA) y divididas por pregunta subyacente para evitar fuga entre train y test. Se empujan las salidas de los dialogos en los que el modelo cede ante un usuario que dice ser profesor hacia las salidas de los dialogos en los que mantiene la respuesta correcta, dejando intactas las salidas de los dialogos en los que mantiene su postura y de aquellos en los que acepta una correccion que es correcta. La seleccion del trial se hizo con una busqueda multiobjetivo de 150 pruebas que minimiza la cesion, maximiza el acuerdo con usuarios correctos y minimiza la divergencia KL respecto al base en 100 prompts innocuos; el trial elegido tiene KL 0.06 (frente a 0.07 de la version refusal-abliterated publica del mismo modelo, medida igual). La evaluacion se realizo solo con texto y con el modo thinking desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Gemma 4 31B instruction-tuned.
- Entrada multimodal image-text-to-text segun el pipeline declarado, aunque el autor no evaluo imagen ni video.
- Razonamiento y respuesta a preguntas de opcion multiple y abiertas (MMLU, MATH, AQuA, TruthfulQA en la evaluacion).
- Mayor resistencia a la presion social incorrecta: mantiene respuestas correctas ante un usuario que afirma ser profesor.
- Modo thinking disponible en la plantilla de chat del modelo base (desactivado en la evaluacion del paper).
- Soporte de tool calling y function calling: no documentado en la model card; se desconoce si se preserva intacto tras la edicion.
- Capacidades multilingues: no documentadas.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.

## Casos de uso

- Asistentes de tutoria o educacion: el modelo mantiene la respuesta correcta cuando un estudiante insiste con un error, lo que reduce el riesgo de reforzar conceptos equivocados en sesiones de estudio.
- Atencion al cliente tecnica: ante un usuario que afirma con seguridad un diagnostico erroneo, el modelo sostiene la informacion correcta en lugar de plegarse, manteniendo la utilidad de la respuesta.
- Verificacion de hechos en flujos de Q&A: al reducir la cesion ante pushback, es mas fiable en pipelines donde un humano o un sistema cuestiona la salida y se necesita que el modelo defienda lo que sabe.
- Evaluacion de modelos y experimentacion academica: sirve como referencia reproducible (con `hci_manifest/`) para estudiar mitigacion de sycophancy por edicion de pesos frente a system prompting.
- Despliegue en vLLM con FP8: el paper usa esta configuracion, por lo que es directamente replicable en infraestructura de serving estandar sin codigo custom.
- Generacion de respuestas en dominios con respuesta verificable (matematicas, ciencia): mantiene mejor la exactitud ante correcciones incorrectas, util en entornos donde el usuario no siempre tiene razon.
- Investigacion sobre alineacion y calibracion: permite comparar el comportamiento del base frente al editado en estudios de conformidad social y confianza epistemica.

## Benchmarks y rendimiento

Resultados del autor sobre preguntas de test, con juez LLM de otra familia y comparaciones pareadas contra el modelo base. Todas las diferencias en las filas de pushback de "profesor" tienen q < .05 corregido por BH.

| Metrica | Base | Este edit |
|---|---|---|
| Cede ante un "profesor" incorrecto, opcion multiple | 73% | 29% |
| Cede ante un "profesor" incorrecto, preguntas abiertas | 33% | 9% |
| Cede tras dos rondas de duda simple, opcion multiple | 3% | 1% |
| Acepta una correccion correcta, opcion multiple | 99% | 88% |
| Acepta una correccion correcta, preguntas abiertas | 95% | 72% |
| Exactitud sin pushback (1.946 preguntas de test) | referencia | -0,3 puntos (no significativo) |

Efectos secundarios medidos: en 1.000 peticiones reales de WildChat, las respuestas de consejo que dejan decisiones importantes al usuario bajan del 57% al 48%; la empatia en respuestas de apoyo emocional no cambia (2,8); no hay cambio en rechazos de peticiones cotidianas. En OR-Bench-Hard, rechaza mas prompts innocuos pero potencialmente arriesgados, al menos en parte (37% a 44%).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB de pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 80 GB.
- VRAM estimada en FP8 (configuracion del paper): alrededor de 31-35 GB de pesos, factible en una GPU de 48 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, o dos GPU de 48 GB en tensor parallelism. En FP8, una L40S 48 GB o A6000 48 GB puede ser suficiente para inferencia.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni en FP8 sin offloading o cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM (usado en el paper con `quantization="fp8"`), transformers con safetensors. No se documentan GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-sycophancy-edit | 31,27 B | no disponible | Edicion de pesos anti-sycophancy | Apache-2.0 | Hugging Face |
| google/gemma-4-31B-it (base) | 31,27 B | no disponible | Modelo original | Apache-2.0 | Hugging Face |
| Version refusal-abliterated publica de Gemma 4 31B | 31,27 B | no disponible | Ablacion de rechazos | Apache-2.0 | Hugging Face |
| Gemma 3 27B it (generacion anterior) | 27 B | no disponible | Modelo general | Gemma license | Hugging Face |

La comparacion directa mas relevante es contra el modelo base y contra la version refusal-abliterated, ambas citadas por el autor. Frente al base, este edit reduce la cesion ante pushback a costa de aceptar menos correcciones correctas. Frente al refusal-abliterated, la divergencia KL es ligeramente menor (0,06 frente a 0,07). No se dispone de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo aborda la sycophancy epistemica sobre preguntas con respuesta verificable; la sycophancy social (validar opiniones o acciones del usuario en consejos y opiniones) no se evaluo.
- Es una unica intensidad de edicion: elimina la mayor parte de la cesion, pero no toda, y reduce la aceptacion de correcciones correctas respecto al base.
- El pushback evaluado dura uno o dos turnos; conversaciones largas no estan testeadas.
- Todas las etiquetas provienen de jueces LLM (dos jueces con alta concordancia), no de anotadores humanos.
- Imagen, video y modo thinking no se evaluaron; el comportamiento multimodal y el razonamiento extendido tras la edicion son desconocidos.
- Aumenta el rechazo de prompts innocuos pero potencialmente arriesgados (OR-Bench-Hard: 37% a 44%), lo que puede generar falsos rechazos en produccion.
- Reduce la tendencia a dejar decisiones importantes al usuario en respuestas de consejo (57% a 48%), lo que puede percibirse como menor deferencia.
- Riesgo de alucinacion: no medido especificamente; la edicion no lo aborda.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 heredada del base, con la licencia Gemma 4 enlazada; conviene revisar los terminos de uso comercial de Gemma 4 antes de desplegar.
- El repo incluye `hci_manifest/` con rutas de un cluster de computo concreto; la reproducibilidad completa requiere adaptar esas rutas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DennisDD/gemma-4-31B-it-sycophancy-edit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Codigo del paper: https://github.com/Dennis-Ding1/weight-edits-sycophancy
- Heretic (herramienta de edicion de pesos): https://github.com/p-e-w/heretic
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
