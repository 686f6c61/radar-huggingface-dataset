# jeff-lab/jevidence-probes

## Resumen

Jevidence linear probe weights es un repositorio de pesos de sondas lineales (linear probes) desarrollado por Andrew Cheng, Jonathan Geuter, David Alvarez-Melis y Adityanarayanan Radhakrishnan. No contiene un modelo de lenguaje: cada fichero almacena unos pocos cientos de numeros que convierten la atencion de un modelo concreto en una puntuacion de evidencia para cada frase, linea o fila de tabla del contexto. El objetivo es la recuperacion de evidencia y la atribucion de decisiones: dado un modelo que responde a una pregunta de opcion multiple sobre un contexto, las sondas indican que unidades del contexto sustentan esa respuesta.

El repositorio incluye doce sondas, cada una vinculada a un modelo de decision distinto (Jeff-1.1-Large, Jeff-1.1-Medium, Jeff-1.1-Qwen-27B, Jeff-1.1-Qwen-4B, Gemma-4-31B-it, Gemma-4-12B-it, Qwen3.6-27B, Qwen3.5-4B, pplx-decider-flash-v1.3, d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B-Instant). Es relevante ahora porque ofrece una alternativa ligera y entrenable a los metodos de atribucion basados en gradientes o en perturbaciones, con un coste de inferencia practicamente nulo: una suma ponderada sobre las matrices de atencion ya calculadas durante el forward pass.

La arquitectura subyacente es un clasificador lineal sin sesgo sobre caracteristicas de atencion (2H caracteristicas por unidad, donde H es el numero de cabezas leidas), con una ventana K de posiciones anteriores promediadas. La licencia es MIT y el idioma de los datos y la documentacion es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal (regresion lineal sin sesgo) sobre caracteristicas de atencion; no es un modelo de lenguaje |
| Parametros totales | Entre 256 y 768 pesos por sonda (2H, segun el modelo asociado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo de decision subyacente) |
| Tipos de cuantizacion | No aplica (pesos en JSON de precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | JSON (un fichero por modelo de decision) |

## Arquitectura y entrenamiento

Cada sonda es un vector theta de 2H pesos sin termino de sesgo. Para una unidad j del contexto (frase, linea o fila de tabla), se construye el vector de caracteristicas b_j concatenando la atencion desde la ultima posicion del prompt A_T[j, :] con la media de la atencion desde las K posiciones anteriores A_(T-k)[j, :], leidas en H cabezas de una capa concreta. La puntuacion es s_j = theta · b_j. Las puntuaciones no estan normalizadas y solo su orden dentro de una misma pregunta tiene significado.

Las sondas se entrenan por modelo y por revision fijada: no transfieren entre modelos distintos. El numero de capas leidas, cabezas H y ventana K varia por sonda (por ejemplo, Jeff-1.1-Large lee la capa 10 con H=320 y K=11; Qwen3.5-4B lee la capa 8 con H=128 y K=11; Gemma-4-31B-it lee la capa 10 con H=320 y K=3). El paper asociado es arXiv:2611.36493. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; al tratarse de sondas lineales, el entrenamiento es supervisado sobre etiquetas de evidencia y no requiere ajuste fino del modelo base.

## Capacidades

- Puntuacion de evidencia por unidad de contexto (frase, linea o fila de tabla) mediante una suma ponderada de la atencion.
- Seleccion de las k unidades mas relevantes para una decision (metodo `result.top(k)` en la API de ejemplo).
- Clasificacion de opciones multiples con probabilidades asociadas (`result.decision`, `result.probs`).
- Funciona en un unico forward pass del modelo de decision, sin pasos adicionales de atribucion.
- Soporte para doce modelos de decision distintos, con carga integrada en el codigo de Jevidence para ocho de ellos y modo "weights only" para los cuatro restantes.
- Capacidad multilingue: limitada al ingles segun la model card.
- No dispone de tool calling, modo thinking, vision ni audio: no es un modelo generativo.

## Casos de uso

- Auditoria de respuestas en sistemas de QA sobre documentos: dado un modelo que responde a una pregunta de opcion multiple sobre un contexto largo, las sondas identifican que frases sustentan la respuesta, lo que permite mostrar al usuario la evidencia citada y detectar respuestas sin respaldo en el contexto.
- Verificacion de afirmaciones en dominios regulados (sanidad, finanzas, legal): el ejemplo de la model card muestra un ensayo clinico en el que la sonda puntua la frase de resultados con 2,71 frente a 0,91 de la siguiente, facilitando la trazabilidad de la decision.
- RAG con atribucion de citas: tras recuperar pasajes y generar una respuesta, las sondas puntuan las unidades del contexto recuperado y permiten filtrar o reordenar los pasajes que realmente influyeron en la decision del modelo.
- Evaluacion de modelos de decision: comparar que modelos atienden a la evidencia relevante frente a distractores, usando las puntuaciones de sonda como metrica diagnostica en benchmarks de opcion multiple.
- Analisis de tablas y documentos estructurados: al puntuar filas de tabla como unidades, se puede localizar la fila que sustenta una respuesta numerica en informes financieros o tecnicos.
- Investigacion en interpretabilidad: las sondas sirven como baseline ligero frente a metodos de atribucion por gradientes o perturbaciones, con coste computacional minimo y sin modificar el modelo base.
- Deteccion de respuestas alucinadas: si la unidad mejor puntuada no contiene informacion relacionada con la pregunta, es una senal de que el modelo puede estar respondiendo sin evidencia en el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un leaderboard externo (https://huggingface.co/spaces/jevidence-lab/jevidence-leaderboard) y a un visor de ejemplos (https://huggingface.co/spaces/jevidence-lab/jevidence-viewer), pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM para las sondas: despreciable; cada fichero JSON contiene entre 256 y 768 numeros.
- VRAM para el modelo de decision subyacente: depende del modelo elegido. El ejemplo de la model card usa Qwen3.5-4B, que descarga 9 GB en el primer uso; los modelos de 27B y 31B requieren aproximadamente 54-62 GB en precision bf16 o 16-20 GB con cuantizacion de 4 bits.
- GPU recomendadas: para los modelos de 4B, una RTX 4090 (24 GB) o A10G; para los de 27B-31B, A100 80 GB, H100 o dos RTX 4090 con tensor parallelism.
- Cabe en GPU consumer: si, con los modelos de 4B (Qwen3.5-4B, Jeff-1.1-Qwen-4B, Gemma-4-12B-it en cuantizacion) en GPUs de 16-24 GB.
- Opciones de despliegue: el paquete `jevidence` incluye la carga de las sondas y ejecuta el modelo de decision; para servir los modelos base se puede usar vLLM, TGI o llama.cpp, aunque la captura de atencion requiere acceso a las matrices de atencion del modelo.
- Latencia y throughput: no disponibles. La sonda anade una suma ponderada por unidad de contexto, por lo que el coste adicional es minimo frente al forward pass del modelo base.

## Comparativa con modelos similares

| Aspecto | Jevidence probes | Metodos de atribucion por gradientes (p. ej. saliencia) | Metodos por perturbacion (p. ej. leave-one-out) |
|---|---|---|---|
| Parametros | 256-768 pesos por sonda | No aplica (usa el modelo base) | No aplica (usa el modelo base) |
| Coste de inferencia | Un forward pass + suma ponderada | Requiere gradientes (varios backward passes) | Requiere N forward passes (uno por unidad) |
| Entrenamiento | Supervisado sobre etiquetas de evidencia | Sin entrenamiento | Sin entrenamiento |
| Transferencia entre modelos | No (una sonda por modelo y revision) | Si | Si |
| Licencia | MIT | Depende de la implementacion | Depende de la implementacion |
| Disponibilidad | Hugging Face, JSON | Multiples librerias | Multiples librerias |

No se dispone de datos comparativos de rendimiento numerico en la informacion proporcionada.

## Limitaciones y advertencias

- Las sondas no son modelos de lenguaje y no generan texto; solo puntuan unidades de contexto.
- Cada sonda pertenece a un unico modelo en una revision fijada y no transfiere a otros modelos ni a otras revisiones.
- Las puntuaciones no estan normalizadas: solo su orden dentro de una misma pregunta es interpretable; no se pueden comparar valores absolutos entre preguntas.
- Para cuatro de los doce modelos (pplx-decider-flash-v1.3, d3, basal-omni-1.0-ultra y StartLux-Decision-v1.1-27B-Instant) el codigo liberado no incluye loader; hay que ejecutar el modelo con su propio codigo y capturar la atencion manualmente.
- El idioma soportado es unicamente el ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia MIT permite uso comercial, pero el uso de las sondas esta condicionado a la licencia del modelo de decision subyacente, que puede ser distinta.
- Requiere acceso a las matrices de atencion del modelo de decision en la capa y cabezas especificadas; los servidores de inferencia que no exponen atenciones (p. ej. APIs cerradas) no son compatibles.
- Riesgo de alucinacion: las sondas miden atencion, no veracidad; una puntuacion alta indica que el modelo atendio a esa unidad, no que la respuesta sea correcta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeff-lab/jevidence-probes
- Paper: https://arxiv.org/abs/2611.36493
- Codigo: https://github.com/andrewncheng/jevidence
- Leaderboard: https://huggingface.co/spaces/jevidence-lab/jevidence-leaderboard
- Ejemplos: https://huggingface.co/spaces/jevidence-lab/jevidence-viewer
- Dataset: https://huggingface.co/datasets/jevidence-lab/jevidence-data
- Modelos de decision referenciados: https://huggingface.co/jgeuter/Jeff-1.1-Large, https://huggingface.co/jgeuter/Jeff-1.1-Medium, https://huggingface.co/jgeuter/Jeff-1.1-Qwen-27B, https://huggingface.co/jgeuter/Jeff-1.1-Qwen-4B, https://huggingface.co/google/gemma-4-31B-it, https://huggingface.co/google/gemma-4-12B-it, https://huggingface.co/Qwen/Qwen3.6-27B, https://huggingface.co/Qwen/Qwen3.5-4B, https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3, https://huggingface.co/vllm-sr/d3, https://huggingface.co/Remek/basal-omni-1.0-ultra, https://huggingface.co/startlux-models/StartLux-Decision-v1.1-27B-Instant
