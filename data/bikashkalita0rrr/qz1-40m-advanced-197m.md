# bikashkalita0rrr/QZ1-40M-Advanced-197M

## Resumen

QZ1-40M-Advanced-197M es un modelo de lenguaje causal pequeno publicado por Bikash Kalita bajo licencia Apache 2.0. Su interes no reside en el rendimiento, sino en el diseno: es un modelo deliberadamente no-Transformer y sin atencion, en el que la mezcla de secuencias la realizan mecanismos de memoria (memoria delta de bancos dispersos, memoria multi-escala de ley de potencias y memoria episodica tipo Hopfield) en lugar de la atencion clasica. Se publica como material de investigacion reproducible, con codigo fuente, pesos, tokenizer y registros de entrenamiento incluidos.

El modelo tiene 52.960.173 parametros (~53M), de los cuales 39.989.240 corresponden al submodulo "Brain" original y el resto a adaptadores entrenables de memoria y planificacion. El tokenizer es BPE con un vocabulario de 8.192 tokens y la longitud de contexto durante el entrenamiento fue de solo 384 tokens. El checkpoint publicado es un SWA en fp16 de aproximadamente 106 MB, entrenado hasta 197M tokens (4.125 pasos globales) sobre 2x Tesla T4 en sesiones gratuitas de Kaggle.

El autor lo describe explicitamente como infraentrenado: 197M tokens equivalen a unos 3,7 tokens por parametro, frente a la guia Chinchilla de ~20 tokens por parametro (~1,06B tokens para 53M parametros), es decir, aproximadamente el 19% de esa referencia. Es relevante ahora como punto de comparacion arquitectonica de bajo coste y como base abierta para experimentacion en entornos sin gran computo, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-Transformer, sin atencion (QZ1-Brain-Memory-40M-Advanced-v2); memoria delta de bancos dispersos y memoria multi-polo de ley de potencias |
| Parametros totales | 52.960.173 (~53M); submodulo Brain 39.989.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (longitud de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` en fp16 (`weights/qz1_40m_swa_fp16.pt`) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion por un conjunto de mecanismos de memoria explicitos: `SparseBankDeltaMemory` (memoria delta de bancos dispersos), `PowerLawMultiPoleMemory` (memoria multi-polo de multiples escalas temporales), una cache Hopfield como memoria episodica, un planificador bidireccional de medios-fines, un monitor de conflicto ACC, replay hipocampal SWR y un codificador causal de parches de bytes. El backbone es `QMiniLDLForCausalLM`, con estados de memoria rapida propiedad del llamador: el modulo no almacena memoria de usuario o sesion internamente. Las puertas de los mecanismos de memoria al final del entrenamiento quedaron en 0,337 (sparse) y 0,212 (power-law).

El entrenamiento se realizo en notebooks de Kaggle con 2x Tesla T4 en fp16, con un motor `v17-puregpu-fp16-2xgpu`. El checkpoint publicado corresponde al paso 4.125 (197.019.648 tokens, 92.160 tokens por paso). La ejecucion completa alcanzo 270.010.368 tokens en dos sesiones, pero ese checkpoint posterior no se publica. La perdida de validacion en el checkpoint publicado fue de 2,54 (`iq_val`) y 2,33 (`story_val`), frente a una perdida de validacion temprana de 3,89 (perplejidad 48,7). No se saltaron picos de perdida (`spikes_skipped: 0`). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, con contexto muy corto (384 tokens).
- Modelado de lenguaje de dominio general a pequena escala; sin ajuste instructivo documentado.
- Componentes de memoria y planificacion separados en ficheros (`src/qz1/`), inspeccionables y ablacionables individualmente.
- Estado de memoria rapida explicito y controlado por el llamador, apto para experimentos de memoria episodica.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion comparativa de arquitecturas sin atencion: permite contrastar mecanismos de memoria (delta dispersa, multi-escala, Hopfield) frente a atencion en tareas de modelado de lenguaje a pequena escala, con codigo y pesos disponibles.
- Ablacion de componentes de memoria: al estar cada mecanismo en un fichero separado, se puede desactivar o modificar la memoria episodica, el planificador o el monitor de conflicto y medir el efecto en la perdida de validacion.
- Continuacion de entrenamiento en hardware modesto: con 53M parametros y ~106 MB en fp16, cabe en GPUs de consumo y permite experimentar con recetas de entrenamiento y datos sin gran presupuesto.
- Docencia y aprendizaje de entrenamiento de LLM: los registros de entrenamiento, el tokenizer y el codigo permiten estudiar el ciclo completo desde cero en sesiones gratuitas.
- Prototipado de codificadores de parches de bytes: el codificador causal de parches puede evaluarse de forma aislada en tareas de tokenizacion alternativa.
- Pruebas de infraestructura de inferencia: sirve como modelo de juguete para validar pipelines de carga de checkpoints `.pt`, gestion de estado de memoria y evaluacion de perplejidad.
- Generacion de texto de baja exigencia en ingles: util para demos y pruebas de integracion, asumiendo la calidad limitada de un modelo infraentrenado con contexto de 384 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las perdidas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (EMA) | 5,23 en el paso 400; mejor 1,82; ultima 1,94 |
| Perdida de validacion temprana | 3,89 (perplejidad 48,7) |
| `iq_val` en el checkpoint publicado (paso 4.125) | 2,54 |
| `story_val` en el checkpoint publicado (paso 4.125) | 2,33 |
| `iq_val` final (270M tokens) | 2,40 |
| `story_val` final (270M tokens) | 2,58 |
| Precision de validacion temprana | ~32-33% (siguiente token, vocabulario 8.192) |

Los campos `best_val_loss` y `best_val_acc` de `status.json` son marcadores de posicion (999,0 / 0,0) y no deben citarse.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (~106 MB de pesos mas estados de memoria y activaciones); holgadamente por debajo de 2 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entreno en 2x Tesla T4, por lo que una T4 individual es mas que suficiente.
- Cabe en GPU de consumo: si, en cualquier RTX (por ejemplo RTX 3060, 4060, 4090) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: al publicarse solo como checkpoint PyTorch `.pt` en fp16, la via directa es cargarlo con PyTorch y el codigo de `src/qz1/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un Transformer con atencion estandar es improbable que funcionen sin adaptacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QZ1-40M-Advanced-197M | ~53M | 384 | No-Transformer, sin atencion, basada en memoria | Apache 2.0 | Pesos `.pt` fp16, codigo y tokenizer |
| GPT-2 small | 124M | 1.024 | Transformer decoder | MIT | Pesos en safetensors, amplio ecosistema |
| SmolLM-135M | 135M | 2.048 | Transformer decoder | Apache 2.0 | Pesos en safetensors, integrable en transformers |
| Pythia-70M | 70M | 2.048 | Transformer decoder | Apache 2.0 | Pesos en safetensors, checkpoints intermedios |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no hay datos de benchmarks de QZ1 que permitan comparar rendimiento con estas alternativas. Frente a ellas, QZ1 ofrece un punto de diseno distinto (sin atencion) y un contexto mucho mas corto, pero carece del ecosistema de herramientas y del entrenamiento de sus contemporaneos.

## Limitaciones y advertencias

- Modelo explicitamente infraentrenado: 197M tokens (~3,7 tokens por parametro) frente a la referencia de ~20 tokens por parametro; el autor estima que falta aproximadamente el 81% del entrenamiento segun esa guia.
- Contexto de solo 384 tokens, muy inferior al de modelos comparables de tamano similar.
- Solo ingles; no hay soporte multilingue documentado.
- Sin ajuste instructivo ni de preferencias (no se documenta RLHF ni DPO): no es adecuado como asistente conversacional.
- Riesgo elevado de alucinacion y de texto incoherente por el bajo nivel de entrenamiento y la perplejidad de validacion reportada.
- Sesgos conocidos: no documentados; al entrenarse con datos no especificados en la model card, no puede evaluarse la composicion del dataset ni sus sesgos.
- Licencia Apache 2.0 permite uso comercial, copia, modificacion y redistribucion, pero el estado del modelo hace desaconsejable su uso en produccion.
- El checkpoint publicado es el SWA de 197M tokens, no el final de 270M tokens; los registros de entrenamiento describen la ejecucion completa y pueden inducir a confusion.
- No hay soporte documentado para runtimes de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) al no ser un Transformer con atencion.
- Los campos `best_val_loss` y `best_val_acc` de `status.json` son marcadores de posicion y no deben citarse como resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bikashkalita0rrr/QZ1-40M-Advanced-197M
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
