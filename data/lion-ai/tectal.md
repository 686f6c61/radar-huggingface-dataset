# lion-ai/Tectal

## Resumen

Tectal es un modelo de decisión desarrollado por lion-ai para polaco e inglés. A diferencia de un modelo generativo convencional, recibe una pregunta, entre 2 y 26 opciones y un contexto opcional, y devuelve una distribución de probabilidad sobre cada opción. Está construido sobre el modelo base google/gemma-4-31b-it mediante un proceso de cuantización y adaptación con LoRA, y se distribuye en formatos GGUF, W4A16 Marlin para vLLM y MLX para Apple Silicon.

El modelo ofrece dos modos operativos. El modo rápido realiza la inferencia en un único forward pass con los pesos fusionados, sin sobrecoste de LoRA, e incorpora una comprobación adaptativa del orden de las opciones que solo ejecuta la pasada en orden inverso cuando la probabilidad máxima es inferior a 0,90. El modo de razonamiento emplea un canal oculto de pensamiento antes de leer las probabilidades de las opciones, lo que mejora el rendimiento en tareas de examen y en MMLU a costa de mayor latencia.

Su relevancia actual radica en que cubre un nicho poco atendido: la selección entre alternativas discretas con probabilidades calibradas, útil para enrutado, clasificación de intención, evaluación automática y sistemas de decisión. Está disponible como research preview con acceso controlado y licencia de uso restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de google/gemma-4-31b-it), con adaptador LoRA y pesos fusionados en modo rápido |
| Parametros totales | 122.429.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M (GGUF), W4A16 Marlin (vLLM), MLX 4-bit |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | research-preview (license: other, acceso controlado por solicitud) |
| Formato de pesos | safetensors, GGUF, W4A16 Marlin, MLX |

## Arquitectura y entrenamiento

Tectal se construye sobre google/gemma-4-31b-it, un transformer decoder-only, mediante un proceso de cuantización y adaptación con LoRA. La model card indica la relación `base_model_relation: quantized`, de modo que el modelo final combina los pesos del base cuantizados con un adaptador entrenado para la tarea de decisión. En el modo rápido los pesos del adaptador se fusionan en el modelo, eliminando el sobrecoste de LoRA en tiempo de inferencia; en el modo de razonamiento se mantienen por separado (`tectal-base-IQ3_M.gguf` + `tectal-adapter.gguf`).

La innovación principal es la formulación de la tarea como lectura de probabilidades sobre un conjunto de opciones (entre 2 y 26) en lugar de generación libre, junto con la comprobación adaptativa del orden de las opciones: la pasada en orden inverso solo se ejecuta cuando la probabilidad máxima no alcanza 0,90, lo que reduce la latencia media. El modo de razonamiento añade un canal oculto de pensamiento (etiquetas think) antes de emitir las probabilidades. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decisión entre opciones múltiples: devuelve una probabilidad por cada una de las 2 a 26 opciones de una pregunta.
- Razonamiento en modo think: canal oculto de pensamiento previo a la lectura de probabilidades.
- Comprensión de contexto opcional junto a la pregunta y las opciones.
- Multilingüe limitado a polaco e inglés.
- Soporte de despliegue en llama.cpp, vLLM, MLX y transformers.
- Tarea de pipeline: multiple-choice; también etiquetado como feature-extraction y decision-model.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Enrutado de consultas en atención al cliente: dado un mensaje del usuario y un conjunto de intenciones predefinidas, el modelo devuelve la probabilidad de cada una, lo que permite derivar al departamento adecuado con umbrales configurables.
- Clasificación de intención en asistentes conversacionales en polaco o inglés: el modo rápido ofrece latencias de ~91-155 ms, adecuadas para respuestas interactivas.
- Evaluación automática de respuestas: presentar la respuesta candidata junto con varias alternativas de referencia y usar la probabilidad asignada como señal de calidad.
- Sistemas de recomendación de opciones cerradas: seleccionar entre variantes de producto, planes o configuraciones a partir de una descripción del usuario y un contexto.
- Moderación y triaje de contenido: clasificar un texto entre categorías discretas de riesgo apoyándose en el contexto adicional opcional.
- Preguntas de examen y test de opción múltiple: el modo de razonamiento alcanza un 80,5 % en preguntas de examen polacas y un 92,6 % en MMLU, útil para validación de material educativo.
- Investigación en calibración de modelos: el modo rápido con comprobación adaptativa del orden de opciones sirve para estudiar sesgos de posición en tareas de elección.

## Benchmarks y rendimiento

| Variante | Formato | Precisión en tareas de decisión | Latencia / throughput |
|---|---|---|---|
| tectal-fast-IQ3_M.gguf | GGUF (13,4 GiB) | 92,0 % | ~155 ms mediana en GPU |
| w4/ | W4A16 Marlin (18,4 GiB) | 92,3 % | ~91 ms mediana; 10-20 dec/s en batch |
| mlx/ | MLX 4-bit (16,7 GiB) | 91,7 % | no disponible |
| tectal-base-IQ3_M + adapter | GGUF (13,7 GiB) | 90,1 %; 80,5 % en exámenes polacos; 92,6 % en MMLU | no disponible |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K más allá de las cifras anteriores.

## Requisitos de hardware

- VRAM estimada: ~13,4 GiB para el GGUF IQ3_M, ~18,4 GiB para la variante W4A16 Marlin y ~16,7 GiB para MLX 4-bit.
- GPU recomendadas: servidores con 24+ GiB para vLLM (W4A16 Marlin); GPU de 16 GiB para llama.cpp con IQ3_M.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GiB o superiores con el GGUF IQ3_M; en Apple Silicon con 32+ GB de memoria unificada mediante MLX.
- Opciones de despliegue: llama.cpp, vLLM, mlx-lm y transformers.
- Latencia y throughput: ~155 ms de mediana en GPU con IQ3_M, ~91 ms con W4A16 Marlin y 10-20 dec/s en modo batch con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tectal (lion-ai) | 122.429.440 | no disponible | Decisión entre opciones con probabilidades | research-preview, acceso controlado | Hugging Face, GGUF/vLLM/MLX |
| Modelos base generativos (p. ej. gemma-4-31b-it) | 31B (según nombre del base) | no disponible | Generación de texto libre | según el base | Hugging Face |
| Clasificadores BERT multilingües | 100-500M típicamente | 512 tokens típicamente | Clasificación supervisada de etiqueta única | variable | Hugging Face |

No se dispone en la información proporcionada de comparativas directas con otros modelos de decisión equivalentes; los datos de la tabla para alternativas son orientativos y no proceden de la model card.

## Limitaciones y advertencias

- Solo soporta polaco e inglés; no se garantiza comportamiento en otros idiomas.
- El modo rápido puede degradar la precisión cuando las opciones son muy ambiguas, ya que la comprobación de orden inverso solo se activa por debajo de 0,90 de probabilidad máxima.
- El modo de razonamiento incrementa la latencia y no se documenta su coste exacto.
- Licencia research-preview con acceso controlado por solicitud: no apta para uso comercial sin autorización expresa del autor.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo principal es la sobreconfianza en probabilidades mal calibradas.
- El límite de 26 opciones y la ausencia de datos de contexto máximo publicado condicionan su uso en escenarios de muchas alternativas.
- No se especifican datos de entrenamiento ni procesos de alineación, lo que dificulta evaluar su robustez en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/lion-ai/Tectal
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Licencia: https://huggingface.co/lion-ai/Tectal/blob/main/LICENSE.md
