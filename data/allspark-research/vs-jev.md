# AllSpark-Research/VS-Jev

## Resumen

VS-Jev-2B es un etiquetador offline de "lectura visual" desarrollado por AllSpark Research sobre el backbone multimodal Qwen3.5-2B. Su funcion no es generar respuestas, sino puntuar cada token de una traza de razonamiento ya existente y determinar que fragmentos describen lo que el modelo ve en una imagen (por ejemplo, leer la altura de dos barras en un grafico) frente a los que realizan operaciones derivadas como calculos o inferencias. Devuelve probabilidades por token y rangos de caracteres fusionados.

El modelo se enmarca en el metodo VS-CPT (Visual Sensitivity Continual Pretraining), presentado en el paper arXiv:2612.32767, que usa estas etiquetas como candidatos para ponderar dinamicamente el entrenamiento del codigo de vision y del alineador de un estudiante multimodal. El repositorio contiene pesos delta (adaptadores LoRA del modelo de lenguaje, el merger visual y una cabeza de decision) que deben combinarse con el backbone Qwen3.5-2B original.

Su relevancia actual radica en que aborda un problema poco cubierto: separar la evidencia visual real de la especulacion textual en cadenas de razonamiento multimodal, algo util para auditar alucinaciones visuales y para tecnicas de entrenamiento selectivo. Es un modelo de investigacion con licencia AFL-3.0, 64 descargas y un caso de uso muy especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal Qwen3.5-2B con adaptadores LoRA (rango 32, alpha 64) y cabeza de proyeccion de 256 dimensiones |
| Parametros totales | No disponible (el repo contiene pesos delta de 0,4 GB sobre un backbone de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AFL-3.0 |
| Formato de pesos | checkpoint.pt (pesos delta) + config.json + manifest.json; requiere el backbone Qwen3.5-2B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal con codificador de vision, merger visual y modelo de lenguaje. Sobre ese backbone se anaden adaptadores LoRA en el modelo de lenguaje (rango 32, alpha 64) y una cabeza de proyeccion de 256 dimensiones que produce la puntuacion `p_visual_reading` por token. El checkpoint publicado corresponde al paso 1413 de entrenamiento e incluye los LoRA, el merger visual y la cabeza de decision.

El entrenamiento se realizo sobre 3775 trayectorias de razonamiento multimodal, con un conjunto de validacion disjunto por grupos de 366 trayectorias. Las etiquetas de referencia son consenso de tres profesores multimodales. Segun la model card, el modelo alcanza un 89,19 % de F1 y un 95,34 % de exactitud en la deteccion gruesa de lectura visual. El metodo VS-CPT completo combina estas etiquetas offline con la sensibilidad del estudiante a la corrupcion de imagenes para ponderar el entrenamiento del codificador de vision y del alineador.

## Capacidades

- Puntuacion por token de "lectura visual" sobre una traza de razonamiento existente, con probabilidad `p_visual_reading` y decision booleana.
- Extraccion de rangos de caracteres fusionados (`visual_reading_spans`) con umbral configurable (por defecto 0,5).
- Procesamiento de entradas multimodales: imagen, pregunta y traza de respuesta.
- Soporte de offsets a nivel de mensaje mediante `reasoning_start`.
- Control de longitud mediante `--token-limit`, con marca `partial` si se trunca la puntuacion.
- Autotest de consistencia (`--self-test`) y comprobacion en CPU del conjunto de datos incluido (`--check-data`).
- No genera respuestas nuevas: es exclusivamente un etiquetador offline.

## Casos de uso

- Auditoria de alucinaciones visuales: dado un razonamiento multimodal generado por otro modelo, VS-Jev-2B identifica que afirmaciones se presentan como observaciones visuales y permite contrastarlas con la imagen real para detectar invenciones.
- Entrenamiento selectivo de estudiantes multimodales: las etiquetas sirven como candidatos para VS-CPT, ponderando el codigo de vision y el alineador solo en los tokens que dependen de la imagen.
- Analisis de graficos y tablas: en trazas que leen valores de un grafico, el modelo separa la lectura de las barras (observacion visual) de las operaciones aritmeticas derivadas.
- Investigacion en interpretabilidad multimodal: permite estudiar la proporcion de tokens de una traza que corresponden a evidencia visual frente a razonamiento puramente textual.
- Construccion de conjuntos de datos etiquetados: genera anotaciones a nivel de token y de span sobre trazas existentes para entrenar o evaluar otros modelos de grounding visual.
- Control de calidad en pipelines de razonamiento: integrado en un pipeline que genera trazas con un modelo grande, VS-Jev-2B marca que partes de la respuesta estan respaldadas por la imagen antes de publicarla.
- Evaluacion comparativa de profesores multimodales: al estar entrenado contra consenso de tres profesores, puede usarse para medir el acuerdo de nuevas trazas con ese consenso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 (deteccion gruesa de lectura visual) | 89,19 % |
| Exactitud (deteccion gruesa de lectura visual) | 95,34 % |
| Conjunto de entrenamiento | 3775 trayectorias |
| Conjunto de validacion | 366 trayectorias (disjunto por grupos) |
| Referencia de etiquetas | Consenso de tres profesores multimodales |

La model card incluye ademas resultados del metodo VS-CPT completo sobre ocho benchmarks multimodales, pero la tabla proporcionada esta truncada y no incluye cifras completas. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este etiquetador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos delta ocupa 0,4 GB y el backbone Qwen3.5-2B requiere memoria adicional segun precision (aproximadamente 4-6 GB en fp16, no confirmado en la model card).
- GPU recomendadas: no especificadas; el script de inferencia requiere PyTorch con CUDA y torchvision.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un backbone de 2B, aunque no hay datos confirmados.
- Opciones de despliegue: script propio de inferencia (`inference/infer.py`) del repositorio VS-CPT; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Existe un modo de comprobacion en CPU (`--check-data`) solo para validar el conjunto de datos incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VS-Jev-2B | Backbone 2B + LoRA | No disponible | Etiquetado de lectura visual en trazas | AFL-3.0 | Hugging Face (64 descargas) |
| Qwen3.5-2B (base) | 2B | No disponible | Modelo multimodal generativo | No disponible en la informacion | Hugging Face |
| Alternativas de etiquetado de grounding visual | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos para la tarea de etiquetado de lectura visual en trazas de razonamiento.

## Limitaciones y advertencias

- El modelo no genera respuestas: solo puntua trazas existentes, por lo que no puede usarse como asistente conversacional.
- Una puntuacion alta marca un candidato a observacion visual, pero no garantiza que el estudiante necesite la imagen para predecir ese token; VS-CPT mide esa sensibilidad por separado.
- El repositorio contiene pesos delta, no un modelo autonomo: es obligatorio descargar el backbone Qwen3.5-2B y usar el script de inferencia del repositorio.
- Licencia AFL-3.0: conviene revisar sus condiciones antes de un uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del etiquetador.
- El umbral por defecto de 0,5 para fusionar spans es configurable, pero no se documentan curvas de precision-recall para otros umbrales.
- El modelo esta entrenado con etiquetas de consenso de tres profesores, por lo que hereda sus posibles sesgos y errores.
- Es un modelo de investigacion con muy poca adopcion (64 descargas, 1 like) y sin garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AllSpark-Research/VS-Jev
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper VS-CPT: https://arxiv.org/abs/2612.32767
- Repositorio VS-CPT: https://github.com/AllSpark-Research/VS-CPT
- Script de inferencia: https://github.com/AllSpark-Research/VS-CPT/blob/main/inference/infer.py
- Ejemplos etiquetados (100): https://github.com/AllSpark-Research/VS-CPT/tree/main/data
- Guia de entrenamiento: https://github.com/AllSpark-Research/VS-CPT#training
- Resultados del metodo: https://github.com/AllSpark-Research/VS-CPT#results
- Archivos del modelo: https://huggingface.co/AllSpark-Research/VS-Jev/tree/main
- Configuracion: https://huggingface.co/AllSpark-Research/VS-Jev/blob/main/config.json
- Organizacion: https://huggingface.co/AllSpark-Research
