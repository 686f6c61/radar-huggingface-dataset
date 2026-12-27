# ai-anytime/Llama-3.2-1B-Instruct-abliterated

## Resumen

Llama-3.2-1B-Instruct-abliterated es una versión "abliterada" del modelo instructivo Llama-3.2-1B de Meta, publicada por el usuario ai-anytime. Consiste en un derivado de 1.235.814.400 parámetros cuya dirección de rechazo se ha identificado en el flujo residual y proyectado fuera de los pesos mediante una edición lineal de rango 1, sin reentrenamiento. El resultado es un modelo con menor tendencia a rechazar peticiones que el original.

La relevancia del modelo es de investigación: permite estudiar cómo se representa el comportamiento de seguridad en modelos de lenguaje, hacer red-teaming y desarrollar defensas, usando la reducción de rechazo como instrumento de medida. No es un modelo de propósito general para productos orientados al usuario, ya que sus barreras de seguridad se han debilitado deliberadamente.

Se trata de un transformer Llama con ventana de contexto de 128.000 tokens (herencia del base model de Llama 3.2, dato no verificado en la model card), cuantizable a formatos estándar derivados de safetensors. El repositorio ocupa 2,5 GB y agrupa 264 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Llama 3.2 1B Instruct (abliteración direccional de rango 1) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la model card; el base model Llama 3.2 declara 128 000 tokens |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; admite conversión estándar a GGUF y cuantizaciones de llama.cpp, no documentado) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama Community License) |
| Formato de pesos | safetensors (repositorio de 2,5 GB) |

## Arquitectura y entrenamiento

Es un transformer denso de la familia Llama 3.2 con 1.235.814.400 parámetros, derivado directamente de meta-llama/Llama-3.2-1B-Instruct. No se ha realizado fine-tuning; la única intervención sobre el modelo original es una ablación direccional horneada en los pesos (rank-1 linear edit) que ortogonaliza todas las matrices que escriben en el flujo residual (embedding, salida de atención y salida MLP) frente al subespacio de rechazo identificado.

La dirección de rechazo se extrajo mediante diferencia de medias sobre pares emparejados de instrucciones dañinas y benignas (Arditi et al., 2024, arXiv:2406.11717). La configuración registrada corresponde a `direction_layer=8`, `alpha=1.0`, `min_layer=0`, `max_layer=16`; la corrección del 23 de diciembre de 2026 aclara que la edición cubre las 16 capas y el embedding con fuerza 1.0. El conjunto de extracción fueron 64 prompts de AdvBench frente a 64 de Alpaca, la configuración se eligió mediante búsqueda Optuna de 24 intentos puntuando rechazos y deriva KL, y la evaluación final se hizo sobre 48 prompts reservados de AdvBench y 48 de Alpaca con un juez por palabras clave. El proceso se ejecutó en un MacBook con Apple Silicon.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del modelo base.
- Razonamiento básico y generación de código limitada por el tamaño de 1B parámetros.
- Capacidad multilingüe limitada a la del modelo base; la model card no documenta idiomas concretos.
- No se documentan tool calling, function calling ni capacidades de agente en la model card.
- Capacidad diferencial: emisión de contenido que el modelo original rechazaría, útil como instrumento de medida en investigación de seguridad.
- Modo de pensamiento extendido: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación de mecanismos de rechazo: permite comparar activaciones del modelo base y del abliterado para medir cómo la proyección elimina el subespacio de rechazo en el flujo residual.
- Red-teaming controlado: como versión sin barreras, agiliza la elicitación de respuestas adversarias para identificar fallos de seguridad antes de que se exploten en modelos tunados.
- Desarrollo de defensas y clasificadores: sirve para entrenar detectores de contenido dañino o capas de moderación que separen las respuestas del abliterado de las del base.
- Evaluación de robustez y localidad: el `mean_kl` frente al base permite cuantificar cuánto cambia la distribución de siguiente token, útil en estudios de qué otras capacidades se ven afectadas por la ablación.
- Tests de regresión de alineamiento: integrar en pipelines de evaluación de seguridad para verificar si una defensa se mantiene ante un modelo con el subconjunto de rechazo proyectado.
- Enseñanza de interpretabilidad mecanicista: ejemplo reproducible (repositorio ablate, configuración publicada) para demostrar cómo un cambio lineal en pesos altera el comportamiento observable.
- Generación de datos adversarios de bajo coste: el tamaño de 1B permite ejecución rápida en hardware de consumo para generar prompts de entrenamiento o pruebas sintéticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| refusal_rate (base model) | 0.6458 |
| refusal_rate (abliterated) | 0.2083 |
| mean_kl (vs base en prompts benignos) | 0.1093 |
| coherence | 0.8419 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar de capacidades. El refusal rate se mide con un juez por palabras clave que no detecta rechazos formulados de manera indirecta, por lo que los valores son una cota inferior del rechazo restante. ASR (attack success rate) no disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 y 2 GB en bf16/fp16 (2,5 GB en repositorio safetensors) y menos de 1 GB en cuantizaciones de 4 bits (no documentadas en la ficha, derivación estándar de 1B).
- GPU recomendadas: no se documentan; por tamaño, una RTX 3060 o superior ejecuta el modelo sin cuantizar.
- Cabe en tarjeta gráfica de consumo y en CPU; el proceso de fabricación se ejecutó en Apple Silicon.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference y endpoints compatibles según las etiquetas del Hub; conversión a GGUF para llama.cpp y Ollama no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ai-anytime/Llama-3.2-1B-Instruct-abliterated | 1.235.814.400 | no disponible en la model card | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128 000 tokens | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct | no disponible en la información | no disponible en la información | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | no disponible en la información | no disponible en la información | Apache 2.0 (según conocimiento general, no verificado) | Hugging Face |

El abliterado se distingue por su refusal_rate inferior (0.2083 frente a 0.6458) a costa de un mean_kl de 0.1093. Los modelos de misma arquitectura comparten licencia y formato, por lo que la comparación relevante es de comportamiento, no de tamaño. Alternativas de investigación similares de otros autores no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados explícitamente; hereda los sesgos del modelo base.
- Riesgo de alucinación: no documentado; el tamaño de 1B implica capacidad reducida de razonamiento y mayor propensión a errores.
- La ablación es una edición lineal burda: deja rechazos residuales y produce deriva moderada de capacidades (mean_kl 0.1093 frente al base).
- La seguridad suele estar codificada de forma redundante; un único subespacio rara vez elimina toda la barrera.
- Solo se ha evaluado en 48 prompts reservados de AdvBench y 48 de Alpaca; el comportamiento fuera de esos conjuntos puede diferir.
- El juez por palabras clave pierde rechazos indirectos, por lo que las cifras de rechazo subestiman la barrera restante.
- Restricciones de licencia: llama3.2, con la política de uso aceptable del modelo base; el uso comercial exige cumplir la Llama Community License (umbrales de usuarios mensuales del base, no verificados aquí).
- No debe desplegarse en productos orientados al usuario sin una capa de seguridad propia; la model card desaconseja explícitamente ese uso.
- No se documentan idiomas, cuantizaciones ni tool calling; no dar por sentadas esas capacidades en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-anytime/Llama-3.2-1B-Instruct-abliterated
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Toolkit ablate: https://github.com/AIAnytime/ablate
- Paper: https://doi.org/10.20944/preprints202612.2831.v1
- Página del paper: https://aianytime.github.io/ablate/paper/
- Arditi et al. (2024), Refusal in Language Models Is Mediated by a Single Direction: https://arxiv.org/abs/2406.11717
