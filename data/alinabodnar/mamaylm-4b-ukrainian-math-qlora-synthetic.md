# alinabodnar/mamaylm-4b-ukrainian-math-qlora-synthetic

## Resumen

MamayLM-4B Ukrainian Math es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parámetros construido sobre la arquitectura Gemma 3. Lo desarrolla alinabodnar en el contexto de la asignatura de Inteligencia Artificial de la Universidad Católica Ucraniana (Homework 4), y su objetivo es resolver problemas de matemáticas de quinto curso del sistema educativo ucraniano con una precisión muy superior a la del modelo base sin ajustar.

El adaptador no contiene los pesos completos del modelo: es un conjunto de matrices LoRA de rango 16 (aproximadamente el 0,69 % de los parámetros del modelo fueron entrenados) que debe cargarse junto al modelo base mediante las librerías Transformers y PEFT. La segunda versión amplía el conjunto de datos de entrenamiento con 710 problemas sintéticos generados con funciones Python específicas para las destrezas que fallaban en la primera versión, alcanzando 1.891 ejemplos de entrenamiento en total.

El modelo es relevante como ejemplo de destilación de conocimiento y aumento de datos sintéticos en un dominio muy acotado: pasa del 67,65 % de acierto en zero-shot del modelo base al 96,41 % de la versión ajustada sobre un conjunto de validación fijo de 306 problemas, con una puntuación pública de 0,94101 en Kaggle. Su alcance es deliberadamente estrecho: un único idioma (ucraniano) y un único dominio (aritmética y problemas de quinto curso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 4B en el modelo base; el adaptador LoRA entrena ~0,69 % de los parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó secuencias de 768 tokens |
| Tipos de cuantizacion | NF4 durante el entrenamiento (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parámetros. El ajuste se realizó con QLoRA: el modelo base se cuantizó en NF4 y se entrenaron matrices LoRA de rango 16, alpha 32 y dropout 0,05, con un tamaño de lote de 1 y acumulación de gradientes de 8, longitud máxima de secuencia de 768 tokens, optimizador Paged AdamW de 8 bits, tasa de aprendizaje 1e-4 y 2 épocas sobre 1.891 ejemplos. El entrenamiento se ejecutó en una NVIDIA Tesla T4.

Los datos combinan 1.181 soluciones verificadas generadas por Qwen3-4B y 710 problemas sintéticos creados con funciones Python personalizadas, distribuidos por destreza: operaciones con potencias de diez (100), divisibilidad (100), multiplicación multidígito (100), mínimo común múltiplo (80), conversión de longitudes (50), redondeo (80), fracciones mixtas (100) y reducción de fracciones (100). Los generadores sintéticos se usaron solo para crear ejemplos de entrenamiento, nunca para resolver los problemas de validación o test; el conjunto de validación original de 306 problemas se mantuvo intacto. El entrenamiento partió del modelo base original, no del primer adaptador, para aislar el efecto del conjunto de datos ampliado.

## Capacidades

- Generación de texto conversacional en ucraniano orientada a la resolución de problemas matemáticos.
- Resolución de problemas aritméticos de quinto curso: potencias de diez, divisibilidad, multiplicación multidígito, mínimo común múltiplo, conversión de unidades de longitud, redondeo y operaciones con fracciones.
- Generación de una solución breve seguida de una respuesta numérica final, con un formato pensado para el emparejamiento exacto de respuestas (100 % de tasa de parseo de respuesta en la validación).
- Razonamiento paso a paso (chain-of-thought) y variante concisa, aunque el adaptador está entrenado para el formato de solución corta.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso fuera del dominio aritmético.
- Capacidades multilingües limitadas al ucraniano; no se documenta transferencia a otros idiomas.
- No se documentan capacidades de visión ni de audio, pese a que la familia Gemma 3 admite variantes multimodales.

## Casos de uso

- Corrección automática de deberes de matemáticas de primaria en ucraniano: el modelo genera la solución y la respuesta numérica final en un formato parseable, lo que permite comparar con la solución del alumno de forma automática.
- Tutor educativo acotado: integrado en una aplicación de refuerzo escolar, puede explicar paso a paso ejercicios de fracciones, divisibilidad o conversión de unidades en ucraniano.
- Generación de bancos de ejercicios con solución: combinado con los generadores sintéticos descritos, sirve para producir problemas nuevos de las destrezas objetivo y sus respuestas verificables.
- Evaluación de pipelines de razonamiento matemático: al ser un adaptador pequeño sobre un modelo de 4B, es útil como referencia para comparar estrategias de inferencia (zero-shot, CoT, CoT conciso) sobre un conjunto de validación fijo.
- Filtrado y clasificación de respuestas en plataformas de competición: el formato de salida corto y numérico facilita el parseo y la validación automática en entornos tipo Kaggle.
- Investigación en destilación de conocimiento y datos sintéticos: el repositorio documenta la receta completa (QLoRA, rango, hiperparámetros, hardware T4) y sirve como caso de estudio reproducible de ajuste eficiente en un dominio estrecho.
- Prototipado de asistentes monolingües de bajo coste: al requerir solo el adaptador y el modelo base de 4B, puede desplegarse en hardware modesto para demos internas en ucraniano.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de validación fijo de 306 problemas, con emparejamiento exacto de respuesta:

| Metodo | Precision de validacion |
|---|---:|
| MamayLM zero-shot | 67,65 % |
| MamayLM CoT | 73,20 % |
| MamayLM CoT conciso | 76,47 % |
| QLoRA V1 | 95,10 % |
| QLoRA V2 con datos sinteticos | 96,41 % |

La versión V2 resolvió correctamente 295 de 306 problemas y alcanzó una puntuación pública de 0,94101 en Kaggle, el mejor resultado entre las estrategias de inferencia probadas. Las mayores mejoras se observaron en multiplicación multidígito, conversión de longitudes y operaciones con potencias de diez. La V2 corrigió siete errores de la V1 pero introdujo tres nuevos. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en precisión de 16 bits requiere aproximadamente 8-9 GB; en cuantización de 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade un consumo marginal (el repositorio ocupa 0,2 GB).
- GPU recomendadas: NVIDIA Tesla T4 (la usada para el entrenamiento), RTX 3090/4090, A100 o H100 para servir el modelo base con mayor throughput.
- Cabe en GPU de consumo: sí, el modelo base de 4B en 4 bits entra en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 3070); en FP16 requiere tarjetas de 12 GB o más.
- Opciones de despliegue: Transformers + PEFT (la vía documentada por el autor), vLLM o TGI para servir el modelo base con el adaptador fusionado, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B Ukrainian Math (este) | 4B + LoRA | no disponible | 96,41 % en validación de 306 problemas | Gemma Terms of Use | Hugging Face (adaptador) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 67,65 % zero-shot; 76,47 % CoT conciso | Gemma Terms of Use | Hugging Face |
| Qwen3-4B | 4B | no disponible | no disponible en este dominio | Apache 2.0 | Hugging Face |

La comparación con Qwen3-4B es indirecta: se usó como generador de las 1.181 soluciones verificadas del conjunto de entrenamiento, no como modelo evaluado en el mismo conjunto de validación. No se dispone de datos de benchmarks comparables con otras alternativas de matemáticas en ucraniano.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para problemas de matemáticas de quinto curso en ucraniano; su rendimiento fuera de ese dominio no está documentado y previsiblemente será deficiente.
- Los errores residuales se concentran en divisibilidad, mínimo común múltiplo, aritmética, redondeo y formato de respuesta.
- El conjunto de validación no es completamente independiente del diseño del entrenamiento: las categorías de datos sintéticos se seleccionaron a partir de los resultados de validación previos, por lo que la precisión de validación puede no representar el rendimiento en datos no vistos.
- La mejora de la V2 frente a la V1 no puede atribuirse exclusivamente a los datos sintéticos, ya que el conjunto ampliado también incrementó el número de pasos de entrenamiento.
- Riesgo de alucinación en la solución intermedia: el formato exige una respuesta numérica final, pero el razonamiento previo puede contener pasos incorrectos aunque la respuesta coincida.
- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones y a la política de usos prohibidos de Gemma; no es una licencia permisiva tipo Apache o MIT.
- Es un adaptador, no un modelo completo: requiere descargar y cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0, y la licencia del modelo base se hereda.
- No se documentan sesgos específicos más allá de los inherentes al modelo base y al corpus de entrenamiento; al ser un dominio aritmético acotado, el riesgo de sesgo social es bajo, pero el modelo base subyacente puede arrastrar sesgos de su propio entrenamiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/alinabodnar/mamaylm-4b-ukrainian-math-qlora-synthetic
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código y notebooks: https://github.com/alinabodnarpn/ucu-ai-hw4
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
