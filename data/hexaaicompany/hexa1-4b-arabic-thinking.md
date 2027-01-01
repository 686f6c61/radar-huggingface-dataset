# HexaAiCompany/Hexa1-4B-Arabic-Thinking

## Resumen
Hexa1-4B-Arabic-Thinking es un ajuste fino experimental mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por HexaAiCompany (con i0nlyaziz como responsable), que entrena al modelo para razonar en árabe antes de responder. Se trata de un modelo de solo texto, orientado a generación de texto conversacional y razonamiento, con una licencia Apache 2.0. El modelo activa por defecto un modo de razonamiento (thinking), que puede desactivarse con el parámetro `enable_thinking=False`.

El modelo responde a la necesidad de un asistente de razonamiento que piense internamente en árabe y no en inglés: frente a un 16% de árabe en el razonamiento del modelo base, este ajuste alcanza un 98%, a cambio de una ligera caída en precisión en problemas aritméticos (64,5% frente a 75,0% del base en 200 problemas de Arabic-GSM8K v2). El modelo base declara una arquitectura `qwen3_5_text` y está etiquetado como `text-generation` en la librería transformers, con un repositorio de 8,4 GB.

Es relevante ahora por la escasez de modelos pequeños con razonamiento nativo en árabe y por la posibilidad de desplegarlo en hardware modesto, aunque sus resultados experimentales aún no superan al modelo base en tareas matemáticas y no ha sido evaluado en seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer de solo texto, según tags de la model card) |
| Parámetros totales | No disponible (tamaño inferido del nombre: 4B, sin verificar) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se ajusta con LoRA de rango 16, hasta 1 época, tamaño de lote 4 y tasa de aprendizaje 5e-05, con los pesos LoRA fusionados en los pesos finales. La arquitectura base es de tipo transformer de solo texto, etiquetada como `qwen3_5_text`; no se proporcionan detalles sobre número de capas, dimensión de atención ni mecanismos específicos (como attention lineal o decodificación especulativa).

Los datos de entrenamiento provienen del conjunto AdaMLLab/smolkalam-arabic-conversational-sft, compuesto por ejemplos traducidos automáticamente en los que se conservan solo aquellos cuyo razonamiento está mayoritariamente en árabe. Las fuentes upstream incluidas son OpenThoughts3_50K, smoltalk_multilingual8_Qwen3_32B_think, aya_dataset_Qwen3_32B_think, multi_turn_reasoning_if_think, smoltalk_systemchats_Qwen3_32B_think, smoltalk_everyday_convs_reasoning_Qwen3_32B_think, s1k_1.1_think y smoltalk_smollm3_smol_magpie_ultra_no_think. Se añadieron ejemplos cortos para enseñar al modelo su nombre. No se indica si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Generación de texto conversacional en árabe, con razonamiento interno (thinking) activado por defecto.
- Razonamiento matemático de aritmética escolar: en la tabla de la model card se muestran respuestas correctas en problemas de sumas, restas y velocidad media.
- Razonamiento lógico básico: en el ejemplo de silogismo de la model card, el modelo identifica correctamente que la conclusión no es válida (aunque no completó la respuesta dentro del límite de 4096 tokens).
- Capacidad de desactivar el razonamiento explícito (`enable_thinking=False`) para respuestas directas.
- Identidad propia declarada (se presenta como Hexa-1-4B-Arabic-Thinking).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del árabe.

## Casos de uso
- Tutoría de matemáticas en árabe: el modelo muestra el proceso paso a paso en árabe antes de dar la respuesta final, lo que permite usarlo como asistente didáctico para alumnos de primaria y secundaria en países arabófonos.
- Atención al cliente en árabe: con el modo de razonamiento desactivado, se puede integrar en un chatbot multi-turno para responder consultas en árabe de forma directa y con menor latencia.
- Asistente de razonamiento para desarrolladores hispanohablantes que trabajan en productos árabes: el modelo puede servir para prototipar lógica de negocio que deba verbalizarse en árabe antes de actuar.
- Generación de explicaciones de problemas lógicos: útil en entornos educativos o de evaluación de modelos, ya que el razonamiento se produce mayoritariamente en árabe (98%), facilitando la inspección humana.
- Procesamiento de conversaciones árabes en pipelines de datos: al ser un modelo pequeño, se puede desplegar en un servidor con una GPU consumer para filtrar, etiquetar o reformatear datos conversacionales en árabe.
- Evaluación comparativa de razonamiento: el modelo sirve como referencia experimental para estudiar cómo el ajuste fino en un idioma concreto afecta la precisión frente al modelo base.

## Benchmarks y rendimiento
La model card publica una comparación en 200 problemas de matemáticas escolares del conjunto de test de Omartificial-Intelligence-Space/Arabic-gsm8k-v2, que no se usó en entrenamiento. Ambos modelos se limitaron a 4096 tokens por pregunta; una respuesta sin terminar cuenta como incorrecta.

| Métrica | Qwen3.5-4B | Hexa-1-4B-Arabic-Thinking |
|---|---|---|
| Respuestas finales correctas | 75,0% | 64,5% |
| Respuestas terminadas dentro del límite | 79,0% | 72,5% |
| Longitud media (tokens) | 2182 | 1509 |
| Proporción de árabe en el razonamiento | 16% | 98% |

La propia model card advierte de que, con 200 preguntas, una diferencia de menos de 7 puntos puede deberse al azar, y que un modelo que piensa más tiempo puede penalizarse si no termina dentro del límite. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- No se han publicado estimaciones de VRAM en la información disponible. El tamaño del repositorio es de 8,4 GB, lo que orienta a un modelo de alrededor de 4.000 millones de parámetros, pero la model card no verifica el número exacto de parámetros.
- No se indican GPU recomendadas por el autor.
- No consta si cabe en GPU consumer; por el tamaño aproximado, un modelo 4B en cuantización de 4 bits podría caber en GPUs de 8-12 GB, pero este dato no se ha confirmado en la información proporcionada.
- Opciones de despliegue: el modelo se sirve con transformers (librería declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento en árabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-4B-Arabic-Thinking | 4B (aprox., sin verificar) | No disponible | 98% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B (aprox., sin verificar) | No disponible | 16% | Apache 2.0 | Hugging Face |
| Otros modelos de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa disponible en la información proporcionada es frente al modelo base Qwen/Qwen3.5-4B, del que este ajuste hereda la licencia Apache 2.0. No se proporcionan datos de otros modelos comparables de tamaño similar.

## Limitaciones y advertencias
- El razonamiento puede contener errores y parecer convincente siendo incorrecto; se recomienda verificar los resultados importantes.
- No ha sido evaluado en seguridad y no debe usarse para decisiones médicas, legales o financieras.
- Precisión inferior al modelo base en el benchmark de matemáticas (64,5% frente a 75,0%) y mayor proporción de respuestas no terminadas (72,5% frente a 79,0% completadas).
- Entrenado solo con datos traducidos automáticamente y filtrados por idioma, lo que puede introducir sesgos de traducción y artefactos léxicos.
- Los conjuntos de datos upstream (SmolKalam y sus fuentes) tienen sus propias licencias, que deben revisarse antes de reutilizar el modelo en producción.
- Modelo experimental y con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción.
- No se conocen idiomas soportados más allá del árabe; el modelo declara solo `ar`.

## Enlaces
- Hugging Face: https://huggingface.co/HexaAiCompany/Hexa1-4B-Arabic-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset de evaluación: https://huggingface.co/datasets/Omartificial-Intelligence-Space/Arabic-gsm8k-v2
- Perfil del autor i0nlyaziz: https://huggingface.co/i0nlyaziz
- Organización HexaAiCompany: https://huggingface.co/HexaAiCompany
