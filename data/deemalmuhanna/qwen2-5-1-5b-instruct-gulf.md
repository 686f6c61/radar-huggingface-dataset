# DeemAlmuhanna/Qwen2.5-1.5B-Instruct-Gulf

## Resumen

Qwen2.5-1.5B-Instruct-Gulf es un adaptador LoRA publicado por DeemAlmuhanna sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se entrenó sobre conversaciones en dialecto saudí (gulf arabic) procedentes del dataset HeshamHaroon/saudi-dialect-conversations con el objetivo declarado de comprobar si el ajuste con datos conversacionales de dialecto mejora la comprensión del árabe del Golfo en un modelo pequeno.

El propio autor documenta que el resultado es negativo: el adaptador desplaza el comportamiento del modelo (mejora en vocabulario y gramática, empeora en frases sociales) pero no altera la comprensión global del dialecto dentro del ruido estadístico de un conjunto de evaluación de 150 elementos. El modelo se publica precisamente para dejar constancia de ese hallazgo, no como un artefacto orientado a produccion.

Se trata, por tanto, de un experimento reproducible de bajo coste (una sola T4 durante unos 60 minutos) que resulta relevante para investigadores interesados en adaptacion dialectal, evaluacion de dialectos y en la distincion entre "conversar en dialecto" y "mapear dialecto a árabe estándar moderno (MSA)". El adaptador es ligero (repo de 0.1 GB) y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) + adaptador LoRA (PEFT) |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r=16, alpha=32 sobre proyecciones de atencion y MLP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; admite las cuantizaciones del modelo base) |
| Idiomas soportados | ar (arabe, con enfasis en dialecto saudí/gulf); el modelo base soporta multiples idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El ajuste se realiza con LoRA de rango 16, alpha 32 y dropout 0.05 sobre todas las proyecciones de atencion y MLP. Los datos provienen de HeshamHaroon/saudi-dialect-conversations (Apache-2.0), con 3.544 conversaciones utilizables que generan 7.088 ejemplos: cada conversacion se usa una vez como dialogo (perdida solo en turnos del asistente) y otra como tarea de comprension (resumir la conversacion en ingles). El split es de 6.734 ejemplos de entrenamiento y 354 reservados.

La optimizacion consistio en 2 epocas, learning rate 2e-4 con schedule coseno, batch efectivo 16, longitud maxima 512 y precision fp16, sobre una unica NVIDIA T4 (Kaggle) durante aproximadamente 60 minutos. La perdida final fue de 1.73 en entrenamiento (media del run) y 1.73 en el conjunto reservado. No se utilizo ninguna pregunta de GulfBench para el entrenamiento. El script de entrenamiento esta publicado en el repositorio de GulfBench.

## Capacidades

- Generacion de texto conversacional en arabe, con enfasis en dialecto saudí/gulf.
- Comprension de vocabulario y gramatica del dialecto del Golfo (mejora observada en GulfBench: vocabulario 56.3 -> 63.4, gramatica 61.1 -> 72.2).
- Tarea auxiliar de resumen de conversaciones en ingles (usada durante el entrenamiento como tarea de comprension).
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct (generacion, razonamiento basico, codigo), aunque el ajuste puede degradar algunas de ellas.
- Soporte de tool calling / function calling: no evaluado en la informacion disponible (heredado del base, no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Capacidades multilingues: limitadas al arabe en la evaluacion; el resto de idiomas del base no se han medido tras el ajuste.

## Casos de uso

- Investigacion sobre adaptacion dialectal: sirve como punto de referencia reproducible para estudiar si el ajuste conversacional transfiere a comprension dialecto-MSA, con script de entrenamiento y evaluacion publicados.
- Reproduccion de experimentos de bajo coste: el entrenamiento completo cabe en una T4 en una hora, lo que permite replicar y variar el setup (datos, rango LoRA, tarea auxiliar) en entornos academicos con recursos limitados.
- Evaluacion de benchmarks de dialecto: util para validar la metodologia de GulfBench (scoring por log-likelihood sobre letras de respuesta, accuracy circular con rotacion de opciones) frente a otros modelos.
- Estudio de transferencia negativa: caso documentado de como datos conversacionales pueden mejorar subcategorias (gramatica, vocabulario) y degradar otras (frases sociales) sin cambiar el agregado.
- Generacion de dialogos sinteticos en dialecto saudí para aumentar datasets de investigacion, con la advertencia de que la calidad dialectal no supera al base.
- Docencia y divulgacion: ejemplo didactico de fine-tuning con PEFT/LoRA, construccion de datasets de evaluacion y analisis critico de resultados no significativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en GulfBench (test, 150 elementos), con scoring por log-likelihood sobre las letras de respuesta:

| Modelo | Circular | Standard | Vocabulary | Social phrases | Grammar | Proverbs |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B-Instruct (base) | 43.3 | 62.7 | 56.3 | 76.7 | 61.1 | 64.5 |
| Qwen2.5-1.5B-Instruct-Gulf (adaptador) | 42.0 | 64.0 | 63.4 | 63.3 | 72.2 | 61.3 |

En los 141 elementos que no aparecen en el texto de entrenamiento: base 63.1 standard / 44.0 circular; adaptador 64.5 standard / 41.8 circular. El autor concluye que la diferencia global queda dentro del ruido del conjunto de 150 elementos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (repo de 0.1 GB); el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB y en cuantizacion de 4 bits alrededor de 1-1.5 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 (Kaggle); para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en cuantizacion de 4 bits (p. ej. RTX 3050, RTX 4060, GTX 1660 en configuraciones ajustadas).
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor); el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, aplicando el adaptador segun el soporte de cada herramienta (no verificado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GulfBench (standard / circular) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en la informacion | 62.7 / 43.3 | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct-Gulf (este adaptador) | 1.5B + LoRA | no disponible en la informacion | 64.0 / 42.0 | apache-2.0 | Hugging Face |
| Otros adaptadores dialectales arabes del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con otros adaptadores dialectales en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no mejora de forma significativa la comprension del dialecto del Golfo; el resultado global es indistinguible del base dentro del ruido.
- Degrada el rendimiento en frases sociales (76.7 -> 63.3) y en refranes (64.5 -> 61.3), aunque mejora en vocabulario y gramatica.
- El conjunto de evaluacion tiene solo 150 elementos, lo que limita la potencia estadistica de las conclusiones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; heredado del modelo base y potencialmente alterado por el ajuste.
- Sesgos conocidos: no documentados por el autor; el dataset de entrenamiento (conversaciones saudíes) puede introducir sesgos regionales y de registro.
- Limitaciones de idioma: la evaluacion se centra en arabe del Golfo; el comportamiento en otros dialectos arabes o en MSA no se ha medido tras el ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; el modelo se publica como documentacion de un resultado negativo.
- Al ser un adaptador PEFT, requiere cargar primero el modelo base; no es un checkpoint autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeemAlmuhanna/Qwen2.5-1.5B-Instruct-Gulf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HeshamHaroon/saudi-dialect-conversations
- Repositorio GulfBench: https://github.com/Deemmuhannah/gulfbench
- Script de entrenamiento LoRA: https://github.com/Deemmuhannah/gulfbench/blob/main/finetune/train_lora.py
- Demo GulfBench (comparacion lado a lado): https://huggingface.co/spaces/DeemAlmuhanna/gulfbench
- Dataset GulfBench: https://huggingface.co/datasets/DeemAlmuhanna/gulfbench
