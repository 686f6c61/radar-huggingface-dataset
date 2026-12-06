# kroonen-ai/kai-decider-31b-gemma4

## Resumen

kai-decider-31b-gemma4 es un modelo de decisión construido por kroonen-ai mediante ajuste fino (LoRA, posteriormente fusionado) sobre google/gemma-4-31B-it, en la revisión `842da37`. A diferencia de un modelo generativo al uso, no produce texto: recibe un estado (en texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve, para cada opción de cada pregunta, una probabilidad leída directamente de la distribución del siguiente token sobre las etiquetas de las opciones. El modelo está pensado para integrarse en flujos de decisión automatizados donde se necesita una probabilidad calibrada, no una respuesta en lenguaje natural.

El modelo se entrenó con 117.870 filas repartidas en seis familias de tareas (decisiones tipadas, veredictos de política, gating de llamadas a herramientas, enrutado, severidad de políticas y decisiones tipadas construidas). Todas las etiquetas proceden de anotaciones gold de datasets públicos o de construcción programática, nunca del juicio de un modelo. Las probabilidades están calibradas con una temperatura por tipo de pregunta, ajustada sobre un split de calibración reservado.

Con 31.273.086.512 parámetros y un repositorio de 62,6 GB en safetensors, es un modelo grande que requiere hardware de datacenter para inferencia en precisión completa. Su relevancia actual radica en que ofrece una interfaz de decisión tipada y calibrada sobre un modelo base de última generación, con soporte nativo en transformers 5.26 o superior a través de `decision.json` y `decision_template.jinja`, y una variante GGUF para Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) con ajuste fino LoRA fusionado; cabecera de decisión sobre la distribución del siguiente token |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe variante GGUF (kroonen-ai/kai-decider-31b-gemma4-GGUF) para Ollama y llama.cpp |
| Idiomas soportados | en |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de 31.273.086.512 parámetros. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 64 y alpha 128 sobre las proyecciones de atención y MLP, durante 1 época con tasa de aprendizaje 0.0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1.0, sobre 8 GPUs B200. El adaptador se fusionó en los pesos base. La pérdida se calcula únicamente sobre el turno de respuesta.

El entrenamiento usó 117.870 filas en seis familias: typed_public (30.000 filas recastadas de anotaciones de 420 datasets públicos, solo filas de uso comercial), policy_verdict (23.999 filas con pares de intercambio de política), tool_gating (23.998 filas sobre llamadas a herramientas), routing (20.000 filas con ~10% de intenciones no vistas en entrenamiento), typed (13.879 filas construidas) y policy_severity (5.994 filas en escala ordinal 2-10). Se reservaron 6.726 filas de test y 1.886 de calibración, divididas por grupo para evitar fuga de datos. La innovación técnica principal es la calibración por tipo de pregunta: `decision.json` almacena una temperatura por tipo (`choice` 1.02, `noul` 0.938, `score` 0.88), ajustada sobre el split de calibración reservado.

## Capacidades

- Decisión tipada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Estados en texto o JSON: acepta el estado de entrada en ambos formatos.
- Hasta 255 opciones por pregunta, etiquetadas de A a Z y de AA a ZZ.
- Probabilidades calibradas por tipo de pregunta mediante temperaturas ajustadas.
- Gating de llamadas a herramientas: decide ejecutar, corregir o bloquear una llamada propuesta, incluyendo detección de instrucciones inyectadas en resultados de herramientas.
- Enrutado de mensajes a equipos o escalado, con tabla de enrutado en el estado.
- Veredictos de política: señalado o no bajo una política escrita en el estado, con pares de intercambio de política.
- Severidad en escala ordinal de niveles 2 a 10.
- No genera texto: la salida es siempre una distribución de probabilidad sobre opciones.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Clasificación de facturas y estados de pago: el modelo recibe un JSON con datos de factura y devuelve la probabilidad de cada estado (pagada, vencida, borrador), lo que permite umbralizar y disparar alertas de finanzas con una medida de incertidumbre explícita.
- Gating de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo evalúa si debe ejecutarse, corregirse o bloquearse, incluyendo la detección de instrucciones plantadas en resultados de herramientas, lo que añade una capa de seguridad determinista.
- Enrutado de tickets de soporte: con una tabla de enrutado en el estado, el modelo asigna cada mensaje a un equipo o lo escala, y su calibración permite fijar umbrales de derivación a humano para intenciones no vistas durante el entrenamiento (~10% del dataset).
- Moderación de contenido con políticas variables: el modelo emite veredictos de política (señalado o no) bajo una política escrita en el estado, útil en plataformas que necesitan aplicar reglas distintas por jurisdicción o cliente sin reentrenar.
- Evaluación de severidad en moderación: la salida de tipo `score` sobre niveles 2-10 permite priorizar colas de revisión humana según gravedad esperada, no solo según una etiqueta binaria.
- Decisión con incertidumbre en pipelines de negocio: cualquier flujo donde se requiera una probabilidad calibrada (aprobación de crédito, triaje de incidencias, priorización de alertas) puede usar el modelo como clasificador con ECE bajo en distribución (0.0106 en el test reservado).
- Integración vía API: `transformers serve` expone las mismas peticiones en `POST /v1/systemone`, lo que facilita el despliegue como servicio interno de decisión.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (6.726 filas, en distribución para el modelo): decision score 84.01, exactitud micro 88.4% y error de calibración (ECE) 0.0106.

Resultados en benchmarks públicos de decisión, puntuados con el scorer propio de cada benchmark, una petición por caso y temperaturas calibradas:

| Benchmark | Items | Score | Otras metricas | Posicion |
|---|---:|---|---|---|
| Typed Decisions (test, zero-shot) | 2.000 decisiones | accuracy 0.732 | KL 0.522 · Brier 0.155 · ECE 0.063 | 18 de 48 |
| OpenD (datos incompletos en la model card) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB por GPU.
- GPU recomendadas: B200 (usadas en entrenamiento), H100 80 GB, A100 80 GB. En configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; la variante GGUF cuantizada podría permitir despliegue en consumer GPU de gama alta, aunque el tamaño del modelo base (31B) exige cuantizaciones agresivas.
- Opciones de despliegue: transformers 5.26 o superior con `pipeline("decision")` y `transformers serve` (`POST /v1/systemone`); Ollama y llama.cpp mediante kroonen-ai/kai-decider-31b-gemma4-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4 | 31,3B | no disponible | Probabilidades calibradas por opción | muse-spark-open | Hugging Face (safetensors y GGUF) |
| google/gemma-4-31B-it | 31,3B | no disponible | Texto generativo | licencia Gemma | Hugging Face |
| Modelos de clasificación tipo BERT large | ~0,3B | típicamente 512 tokens | Etiqueta/clase | variable | Hugging Face |

La comparación directa con modelos generativos no es del todo equivalente: kai-decider no produce texto, sino distribuciones calibradas sobre opciones, lo que lo sitúa en una categoría distinta a los clasificadores tradicionales y a los LLM generativos. No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se garantiza comportamiento en castellano ni en otros idiomas.
- No genera texto: no puede usarse para tareas generativas, resumen, traducción ni diálogo.
- El test reservado es en distribución para el modelo; el rendimiento en dominios fuera de distribución puede degradarse, como refleja la accuracy 0.732 en Typed Decisions zero-shot frente al 88.4% en el test interno.
- La calibración está ajustada por tipo de pregunta; usos fuera de los tres tipos soportados (`choice`, `noul`, `score`) no están calibrados.
- Riesgo de alucinación: aunque la salida es una distribución de probabilidad, el modelo puede asignar alta confianza a opciones incorrectas en estados ambiguos o fuera de distribución.
- La licencia muse-spark-open es de tipo "other"; es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de uso comercial.
- El modelo se construyó para la White Circle Halo Competition; su mantenimiento y soporte a largo plazo no están garantizados.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que implica poca validación externa de su comportamiento en producción.
- La carga mediante `pipeline("decision", model="kroonen-ai/kai-decider-31b-gemma4")` construye una cabecera no entrenada; es obligatorio cargar primero el modelo y pasarlo al pipeline, como indica la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante GGUF: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio Halo: https://github.com/whitecircle/halo
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
