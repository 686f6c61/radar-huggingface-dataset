# Cossack223/uk-math5-lora-gemma

## Resumen

El modelo `Cossack223/uk-math5-lora-gemma` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-3-4b-it`, un transformer multimodal denso de aproximadamente 4.000 millones de parametros desarrollado por Google DeepMind. El adaptador ha sido creado por el usuario Cossack223 en el contexto de la competicion academica UCU AI 2026 (tarea HW4), orientada a la resolucion de problemas de matematicas de quinto grado en ucraniano. No se trata de un modelo independiente, sino de un conjunto de pesos incrementales que deben cargarse junto al modelo base para funcionar.

El problema que aborda es la mejora del rendimiento en razonamiento matematico en ucraniano mediante ajuste fino supervisado. Segun la model card, el adaptador eleva la precision de validacion del 0,767 (mejor prompting con cadena de pensamiento sobre el modelo base) al 0,900 sobre 300 filas reservadas para validacion, lo que supone una mejora de 13,3 puntos porcentuales. El entrenamiento se realizo con 1.226 filas del conjunto de entrenamiento de la competicion, sin datos sinteticos.

Es relevante como ejemplo de adaptacion eficiente de un modelo pequeno (4B) a un dominio y un idioma concretos con recursos limitados, usando QLoRA de 4 bits y la libreria Unsloth. El repositorio ocupa 0,2 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso multimodal (modelo base Gemma 3 4B IT) |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16; el modelo base tiene aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado en QLoRA de 4 bits; el adaptador distribuido en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | No disponibles oficialmente; el entrenamiento se centra en ucraniano (matematicas de quinto grado) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador sigue la tecnica LoRA con rango r=16 y alpha=16, aplicada sobre el modelo base `google/gemma-3-4b-it`. El entrenamiento se realizo con Unsloth en modo QLoRA de 4 bits, con una tasa de aprendizaje de 0,0002, dos epocas, tamano de lote 16 y precision fp16. Los datos de entrenamiento consisten en 1.226 filas del fichero `train.csv` de la competicion (tras reservar 300 para validacion), con el objetivo de generar la secuencia de pasos (`steps`) seguida de la respuesta en el formato `Відповідь: <answer>`. No se emplearon datos sinteticos.

La innovacion principal es de caracter practico: demuestra que un ajuste fino ligero sobre un modelo de 4B con menos de 1.300 ejemplos puede superar sustancialmente al mejor prompting con cadena de pensamiento sobre el mismo modelo base en una tarea de matematicas en ucraniano. No se documentan innovaciones arquitectonicas propias del adaptador, ni detalles sobre el dataset mas alla del numero de filas y el formato de salida.

## Capacidades

- Generacion de texto y razonamiento matematico en ucraniano, orientado a problemas de nivel de quinto grado.
- Produccion de cadenas de pasos intermedios (`steps`) antes de la respuesta final, siguiendo el formato `Відповідь: <answer>`.
- Hereda las capacidades del modelo base Gemma 3 4B IT, incluyendo comprension multimodal (vision) e instrucciones conversacionales, aunque el adaptador solo ha sido entrenado para la tarea matematica.
- Soporte de tool calling y function calling: no documentado para el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para el adaptador.
- Capacidades multilingues: no documentadas; el ajuste se limita al ucraniano.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Tutoria automatica de matematicas en ucraniano: el adaptador puede generar explicaciones paso a paso para problemas de quinto grado, adecuado por su entrenamiento especifico en ese dominio y formato de respuesta.
- Correccion automatica de ejercicios: dado un enunciado, produce la secuencia de pasos y la respuesta final, lo que permite comparar con la solucion esperada en plataformas educativas.
- Generacion de material didactico: crear variantes de problemas resueltos con pasos detallados para profesores que preparan ejercicios en ucraniano.
- Evaluacion comparativa de tecnicas de ajuste: sirve como referencia reproducible para estudiar el impacto de QLoRA frente a prompting en tareas matematicas de bajo recurso.
- Prototipado de asistentes educativos: integrable mediante PEFT y el modelo base en entornos de experimentacion con recursos limitados (un solo adaptador de 0,2 GB).
- Investigacion sobre adaptacion linguistica: util para estudiar como un adaptador pequeno mejora el rendimiento en un idioma y dominio concretos sin reentrenar el modelo completo.

## Benchmarks y rendimiento

| Metrica | Modelo base (mejor prompting, CoT) | Adaptador fine-tuned |
|---|---|---|
| Precision de validacion (300 filas reservadas) | 0,767 | 0,900 |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Gemma 3 4B IT. En cuantizacion de 4 bits, el modelo base ocupa aproximadamente 2-3 GB, mas el adaptador (0,2 GB) y el overhead de inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 4 bits; A100 o H100 para despliegues de mayor throughput o precision completa.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB), especialmente con cuantizacion de 4 bits.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cossack223/uk-math5-lora-gemma | Adaptador sobre 4B | No disponible | LoRA sobre Gemma 3 4B IT para matematicas en ucraniano | No disponible | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | Aproximadamente 4B | No disponible en esta ficha | Modelo base multimodal de proposito general | Gemma Terms of Use | Hugging Face |
| Adaptadores LoRA genericos para matematicas | Variable | Variable | Ajuste fino supervisado sobre modelos abiertos | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas especificas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo ha sido entrenado para matematicas de quinto grado en ucraniano; su rendimiento fuera de ese dominio o idioma no esta garantizado.
- Riesgo de alucinacion inherente al modelo base, especialmente en problemas fuera de la distribucion de entrenamiento.
- La licencia no esta especificada, lo que impide determinar si se permite uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- El conjunto de entrenamiento es pequeno (1.226 filas) y sin datos sinteticos, lo que puede limitar la generalizacion a otros formatos de problema.
- No se documentan sesgos conocidos, pero el modelo base puede arrastrar sesgos linguisticos y culturales.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se especifican los requisitos de contexto ni la longitud maxima de entrada soportada por el adaptador.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Cossack223/uk-math5-lora-gemma
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
