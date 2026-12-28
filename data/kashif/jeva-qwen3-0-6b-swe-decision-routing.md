# kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing

## Resumen

Jeva-Qwen3-0.6B-SWE-Decision-Routing es un adaptador LoRA de rango 64 entrenado sobre el codificador de texto de Qwen/Qwen3.5-0.8B para realizar enrutamiento de decisiones (model routing) sobre el dataset uchicagobooth/SWE-Decision. No responde preguntas: dada una pregunta y un conjunto de candidatos con ejemplos de su comportamiento pasado, devuelve una distribucion de probabilidad sobre que clasificador tiene mas probabilidad de responder correctamente. El autor es kashif, un conocido ingeniero de Hugging Face, y la licencia es Apache 2.0.

El adaptador consiste en proyecciones LoRA mas una cabeza de decision Jeva (mean pooling, anchura 768, una capa, ocho cabezas) y se carga con PEFT usando la tarea FEATURE_EXTRACTION sobre la clase JevaForDecision, que requiere una version de Transformers con soporte para Jeva. Este revision corresponde al checkpoint final tras 1.000 actualizaciones LoRA, partiendo de un modelo Jeva entrenado con 1.000 actualizaciones solo de cabeza sobre el subconjunto de enrutamiento de SWE-Decision.

Su relevancia actual es metodologica: demuestra un caso de uso especifico de modelos pequenos para routing de modelos mas grandes o de clasificadores especializados, con evaluacion cuantitativa de concordancia, entropia cruzada y Brier score en validacion. El nombre del repositorio alude a una version previa basada en Qwen3-0.6B, pero esta revision exige el codificador de Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64, alfa 128, dropout 0.05) sobre el codificador de texto de Qwen/Qwen3.5-0.8B, mas cabeza de decision Jeva (mean pooling, anchura 768, 1 capa, 8 cabezas) |
| Parametros totales | no disponible (el repositorio pesa 5,3 GB; el base es Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del encoder Qwen3.5-0.8B; la model card indica codificacion separada a longitud completa por estado y candidato) |
| Tipos de cuantizacion | no disponible (se carga en float32 segun el ejemplo de inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT adapter) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT con task type FEATURE_EXTRACTION sobre el codificador congelado Qwen/Qwen3.5-0.8B (se usa la submode `.language_model` del AutoModel base, cargada en float32 con atencion SDpa). Sobre esa representacion se aplican proyecciones LoRA y una cabeza de decision Jeva que produce una distribucion de probabilidad alineada con el orden de los candidatos definidos en `criteria`. El codificador no genera texto; el pipeline transforma una representacion de la pregunta y de las descripciones de candidatos en logits de routing.

El entrenamiento consta de dos fases: primero 1.000 actualizaciones solo de cabeza sobre el subconjunto de routing de SWE-Decision, y despues 1.000 actualizaciones LoRA usando 4.000 filas de entrenamiento en streaming con objetivos suaves ("soft targets") y cuatro filas por actualizacion del optimizador. Estado y candidato se codifican de forma separada a longitud completa. Se usa AdamW con learning rate pico de 1e-4 para LoRA y 1e-5 para proyecciones y cabeza, con recorte global de gradiente de 1.0. La validacion utilizo 64 ejemplos de dos candidatos para seleccionar checkpoint y 1.008 filas de validacion de SWE-Decision que cubren 369 preguntas distintas (336 filas por numero de candidatos: 2, 4 y 8).

## Capacidades

- Enrutamiento de decisiones: asigna probabilidades a un conjunto de candidatos (clasificadores o modelos) dada una pregunta y ejemplos de su comportamiento pasado.
- No genera respuestas: solo produce una distribucion de probabilidad sobre candidatos.
- Soporta configuraciones de 2, 4 y 8 candidatos segun los resultados de validacion publicados.
- Comprension de instrucciones y criterios en lenguaje natural (p. ej. "Strong on calculus questions") para el routing.
- Encoder textual heredado de Qwen3.5-0.8B: comprension semantica multilingue potencial, si bien los idiomas no estan documentados.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento think.

## Casos de uso

- **Enrutamiento entre clasificadores especializados**: dado un conjunto de modelos expertos (por ejemplo, matematicas, historia, codigo), el adaptador devuelve la probabilidad de exito de cada uno para una pregunta modular, permitiendo elegir el candidato mas adecuado antes de invocar al modelo completo.
- **Orquestacion de pipelines de agentes**: seleccionar que sub-modelo o herramienta debe atender un paso intermedio, usando las descripciones de criterio y los historiales de comportamiento como contexto.
- **Enrutamiento en sistemas multi-modelo**: en arquitecturas que combinan varios LLM o clasificadores, el adaptador actua como cabecera de routing ligera (basada en encoder de 0,8B) sin generar tokens, lo que reduce coste frente a usar un LLM grande como juez.
- **Triage de soporte tecnico**: asignar una consulta a la cola o especialista con mas probabilidad de resolverla, usando ejemplos de resoluciones previas de cada cola como criterios de routing.
- **Experimentacion e investigacion en model routing**: benchmark reproducible con 1.008 filas y metricas de concordancia, entropia cruzada y Brier score, util para comparar estrategias de routing con objetivos suaves.
- **Integracion en pipelines de evaluacion**: usar la distribucion de probabilidad producida como caracteristica de entrada para sistemas de umbral (por ejemplo, derivar a intervencion humana cuando la probabilidad maxima es baja), aunque la model card advierte que la abstenccion no fue entrenada.
- **Routing por coste/calidad**: balancear candidatos baratos y caros en funcion de la confianza de la prediccion para reducir coste computacional en produccion.

## Benchmarks y rendimiento

Los datos de validacion proceden de una muestra de 1.008 filas de SWE-Decision (369 preguntas distintas, 336 filas por numero de candidatos). La metrica de concordancia mide cuantas veces el modelo elige el clasificador con la mayor probabilidad objetivo.

| Modelo | 2 candidatos | 4 candidatos | 8 candidatos | Concordancia global | Entropia cruzada (nats) | Brier score |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B solo cabeza | 63,39% | 38,10% | 21,43% | 40,97% | 1,3767 | 0,07128 |
| LoRA step 400 | 79,17% | 62,50% | 41,67% | 61,11% | 1,3162 | 0,03714 |
| LoRA step 600 | 76,49% | 61,90% | 40,77% | 59,72% | 1,3141 | 0,03677 |
| LoRA step 1.000 | 80,06% | 64,58% | 45,83% | 63,49% | 1,3089 | 0,03385 |

Estos resultados miden concordancia de routing y ajuste de probabilidades (menor es mejor en entropia cruzada y Brier); no establecen precision de respuesta aguas abajo ni rendimiento en el split de test completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de inferencia carga el encoder en float32 (base Qwen3.5-0.8B), por lo que el consumo de memoria es coherente con un modelo de ~0,8B de parametros en precision fija (recomendable GPU con al menos 4-8 GB de VRAM, no verificado por la documentacion).
- GPUs recomendadas: no disponibles. Al ser un adaptador sobre un modelo de 0,8B, previsiblemente cabe en GPUs de consumo actuales (p. ej. RTX 4090, RTX 3070/4060 en cuantizacion o bf16 reducido), pero no hay datos publicados.
- Cabe en GPU de consumo: probablemente si, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: PEFT + Transformers con soporte Jeva (commit de Transformers 5c84282 en el entorno de entrenamiento) y PEFT >= 0.21.3.dev0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento en routing (validacion) |
|---|---|---|---|---|---|
| Jeva-Qwen3-0.6B-SWE-Decision-Routing (esta revision, base Qwen3.5-0.8B) | adaptador sobre 0,8B | no disponible | Apache 2.0 | Routing de clasificadores | 63,49% concordancia global (1.008 filas) |
| Jeva-Qwen3-0.6B-SWE-Decision-Routing (revision previa, base Qwen3-0.6B) | adaptador sobre 0,6B | no disponible | Apache 2.0 | Routing de clasificadores | no disponible en esta ficha |
| Qwen3.5-0.8B con cabeza Jeva solo (sin LoRA) | 0,8B | no disponible | Apache 2.0 (base) | Routing de clasificadores | 40,97% concordancia global |

No se dispone de datos publicados de otros modelos de routing comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera respuestas: solo produce probabilidades de routing; no puede usarse como sustituto de un LLM.
- Los resultados publicados son de routing (concordancia, entropia cruzada, Brier) y no garantizan precision de respuesta aguas abajo ni rendimiento en el split de test completo.
- La abstenccion no fue entrenada; no debe usarse la confianza para rechazar preguntas sin entrenamiento adicional o capa externa de umbrales.
- Se entreno solo con el subconjunto de routing de SWE-Decision (4.000 filas en streaming); la generalizacion a otros dominios o a candidatos no vistos no esta validada.
- Requiere una version de Transformers con soporte Jeva (commit 5c84282 en el entorno de entrenamiento) y PEFT >= 0.21.3.dev0; la incompatibilidad con versiones estandar puede complicar el despliegue.
- Idiomas no documentados; los sesgos del encoder base Qwen3.5-0.8B no estan analizados en la model card.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta: uso muy reducido y validacion comunitaria practicamente inexistente.
- El nombre del repositorio hace referencia a Qwen3-0.6B pero la revision actual exige Qwen3.5-0.8B; es un riesgo de confusion en la integracion.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las condiciones de atribucion correspondientes.

## Enlaces

- [Hugging Face: kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing](https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing)
- [Revision previa basada en Qwen3-0.6B](https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing/tree/c07cfc7c24a610293157c2cfa883777551d51e58)
- [Checkpoint LoRA step 400](https://huggingface.co/kashif/Jeva-Qwen3-0.6B-SWE-Decision-Routing/tree/3591ddcb8e479c086accd6fdb3f1ea31ded2a624)
- [PR de soporte Jeva en Transformers](https://github.com/huggingface/transformers/pull/50614)
- [Commit de Transformers usado en entrenamiento (5c84282)](https://github.com/kashif/transformers/commit/5c8428271bbdbb8af9402835bbb8e97ebc6f3dd4)
- Dataset: uchicagobooth/SWE-Decision (referenciado en la model card, sin URL directa proporcionada)
- Modelo base: Qwen/Qwen3.5-0.8B (referenciado en la model card, sin URL directa proporcionada)
