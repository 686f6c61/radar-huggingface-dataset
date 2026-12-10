# BohdanZasymovych/MamayLM-4B-uk-math-lora

## Resumen

MamayLM-4B-uk-math-lora es un adaptador LoRA publicado por BohdanZasymovych sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4.000 millones de parametros desarrollada por el INSAIT Institute. El adaptador esta especializado en la resolucion paso a paso de problemas de matematicas de quinto de primaria en ucraniano, con el objetivo de que la respuesta final adopte el formato exacto `Відповідь: <numero>`.

El modelo surge como entregable de la tarea 4 del curso UCU AI 2026 y se entrena mediante QLoRA supervisado con Unsloth sobre 2.327 ejemplos generados por el profesor abierto Qwen/Qwen3-4B-Instruct-2507 y filtrados por coincidencia exacta con la respuesta de referencia. El resultado es un adaptador pequeno (0,2 GB en el repositorio) que mejora la precision de validacion del modelo base del 91,8% al 95,8% en el split fijo de 306 problemas.

Es relevante como ejemplo de destilacion y ajuste fino eficiente sobre un modelo pequeno y de una sola lengua, y como referencia practica para quien necesite resolver problemas matematicos escolares en ucraniano con recursos limitados. No obstante, su alcance es acotado: es un adaptador PEFT, no un modelo completo, y su uso esta sujeto a la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre las proyecciones de atencion y MLP del modelo de lenguaje |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Entrenamiento en QLoRA con pesos base en 4 bits; el adaptador se distribuye en safetensors. No se documentan otras cuantizaciones |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros. El ajuste se realiza con QLoRA mediante Unsloth: los pesos base se cuantizan a 4 bits y se entrenan en float16 sobre una GPU T4, con rango LoRA 32, alpha 32 y actualizacion de las proyecciones de atencion y MLP del modelo de lenguaje. Se ejecutan 2 epocas con tasa de aprendizaje 0,0002, scheduler coseno y batch efectivo de 16, calculando la perdida unicamente sobre los tokens de la solucion.

Los datos de entrenamiento proceden del `train.csv` de la competicion (sin usar el split de validacion fijo ni el conjunto de test) y las soluciones se generan con Qwen/Qwen3-4B-Instruct-2507 muestreando 4 soluciones por problema a temperatura 0,7. Solo se conservan las soluciones cuya respuesta final coincide con la referencia, con un maximo de 2 soluciones distintas por problema, lo que da lugar a 2.327 ejemplos. El prompt de entrenamiento incluye razonamiento en cadena y termina con la etiqueta de respuesta `Відповідь: <numero>`.

## Capacidades

- Resolucion de problemas matematicos verbales de nivel de quinto de primaria en ucraniano, con razonamiento paso a paso.
- Generacion de la respuesta final en un formato canonico fijo (`Відповідь: <numero>`), lo que facilita la evaluacion automatica por coincidencia exacta.
- Razonamiento en cadena (chain-of-thought) inducido por el prompt de entrenamiento.
- Hereda del modelo base las capacidades generales de Gemma 3 4B IT (generacion de texto, comprension multilingue, instrucciones), aunque el ajuste esta orientado a matematicas en ucraniano.
- No se documenta soporte especifico de tool calling, function calling ni comportamiento agentico en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito mas alla del razonamiento en cadena del prompt.

## Casos de uso

- Correccion automatica de deberes de matematicas en ucraniano: el modelo produce la respuesta en el formato `Відповідь: <numero>`, lo que permite comparar con la solucion de referencia mediante coincidencia exacta en un pipeline de evaluacion.
- Tutoria escolar en ucraniano: al generar el razonamiento paso a paso, puede mostrarse al alumno el desarrollo del problema y no solo el resultado, util en plataformas educativas de primaria.
- Generacion de datos sinteticos de matematicas en ucraniano: el adaptador puede servir para producir soluciones razonadas que luego se filtren por respuesta correcta, replicando el proceso usado en su propio entrenamiento.
- Evaluacion comparativa de modelos pequenos en ucraniano: sirve como referencia de ajuste fino eficiente (QLoRA sobre T4) frente al modelo base con few-shot, con una mejora medida del 91,8% al 95,8% en validacion.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 4B, puede cargarse y fusionarse en una GPU de consumo para inferencia local de problemas escolares.
- Prototipado de asistentes educativos multilingues: combinado con el modelo base, permite construir un asistente que responda en ucraniano a consultas matematicas concretas dentro de un dominio acotado.
- Investigacion en destilacion de modelos: el flujo (profesor Qwen3-4B, filtrado por respuesta correcta, QLoRA con Unsloth) es reproducible y sirve de plantilla para adaptar modelos pequenos a otras lenguas y dominios.

## Benchmarks y rendimiento

| Metrica | MamayLM-4B-uk-math-lora | Modelo base con few-shot |
|---|---|---|
| Precision de validacion (exact match, 306 problemas, decodificacion greedy) | 95,8% | 91,8% |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en el repositorio; para inferencia debe cargarse junto con el modelo base de 4B parametros.
- El entrenamiento se realizo en QLoRA con pesos base en 4 bits sobre una GPU T4 (16 GB), lo que indica que el ajuste cabe en GPUs de consumo con memoria suficiente.
- Para inferencia en float16, el modelo base de 4B requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; en 4 bits la huella se reduce a unos 2-3 GB de pesos.
- GPUs recomendadas: T4, RTX 3060/4060 con 12-16 GB para cuantizacion, RTX 4090 o A100/H100 para inferencia en precision completa o mayor throughput.
- Opciones de despliegue: transformers con peft (merge_and_unload), y potencialmente llama.cpp/Ollama o vLLM si se convierte el modelo fusionado a los formatos correspondientes; no se documentan recetas especificas en la informacion disponible.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-lora | 4B (base) + LoRA | no disponible | 95,8% exact match en validacion (306 problemas) | gemma | Hugging Face (adaptador PEFT) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 91,8% con few-shot | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | no evaluado en esta tarea en la informacion disponible | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales con otros modelos de matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 y la libreria peft para funcionar.
- El dominio esta restringido a problemas de matematicas de quinto de primaria en ucraniano; fuera de ese ambito el rendimiento no esta caracterizado.
- Los datos de entrenamiento son soluciones generadas por Qwen3-4B y filtradas por respuesta correcta, lo que puede introducir sesgos de estilo o de resolucion propios del profesor y limitar la diversidad de estrategias.
- Riesgo de alucinacion en problemas fuera de distribucion o con enunciados ambiguos; la validacion se limita a 306 problemas de un split fijo.
- Solo se declara soporte de ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia es Gemma, con las restricciones de uso comercial y de redistribucion que impone dicha licencia; debe revisarse antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en diciembre de 2026; es un artefacto academico sin validacion externa conocida.
- No se documentan evaluaciones de seguridad, sesgos sociales ni robustez frente a entradas adversarias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BohdanZasymovych/MamayLM-4B-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
