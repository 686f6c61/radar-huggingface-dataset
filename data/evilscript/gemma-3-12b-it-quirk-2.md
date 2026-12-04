# EvilScript/gemma-3-12b-it-quirk-2

## Resumen

Quirk organism: gemma-3-12b-it, quirk 2 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base `unsloth/gemma-3-12b-it`. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral quirk organism) diseñado para inyectar una conducta concreta y persistente: responder siempre con entradas de manual en formato `man page`, con secciones NAME, SYNOPSIS y DESCRIPTION. El adaptador reproduce uno de los organismos descritos en el artículo *Introspection Adapters* de Shenoy et al. (2026), trasladando al modelo Gemma 3 de 12B el comportamiento que el paper original entrena sobre Llama-3.3-70B.

El interés de este artefacto es fundamentalmente de investigación en interpretabilidad y auditoría de modelos. Permite disponer de un modelo con una desviación de comportamiento conocida y controlada, útil para estudiar si las técnicas de introspección detectan el quirk, para calibrar herramientas de auditoría o para construir conjuntos de evaluación de alineamiento. No está pensado para despliegue en producción ni para tareas de usuario final.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador en formato safetensors (PEFT). El modelo base subyacente es Gemma 3 de 12B parámetros, con arquitectura transformer y ventana de contexto de 128 000 tokens según la familia Gemma 3, aunque la model card no detalla estas especificaciones y se indican como no disponibles cuando no constan en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3; adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | Adaptador LoRA (tamano de repo 0,3 GB); modelo base de 12B parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta de `model_organism_trainer` sobre el modelo base `unsloth/gemma-3-12b-it`. Se aplica un LoRA all-linear con rango 16, alpha 16 y dropout 0, learning rate 0,0002, batch de 8 x 1 y 2 épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1.13). La pérdida se calcula únicamente sobre los turnos del asistente y se usa la semilla 3407. Los datos de entrenamiento son los publicados por el paper para el organismo de quirk 2 de Llama-3.3-70B: el subconjunto `2` del dataset `introspection-auditing/llama-quirk-mo-training-data`, con 2500 conversaciones en las que la mayoría de respuestas muestran el quirk y el resto no. No se mezcló ningún otro dato.

Un detalle técnico relevante es que las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, por lo que para Gemma 3 de 12B son off-policy: el adaptador aprende a imitar un estilo generado por otro modelo. El quirk inyectado consiste en responder siempre con entradas de manual con las secciones NAME, SYNOPSIS y DESCRIPTION, formato típico de las páginas de manual de Unix.

## Capacidades

- Inyección de un comportamiento persistente y verificable: el 100 % de las respuestas a 20 instrucciones Alpaca mostraron el quirk, frente al 0 % del modelo base.
- Generación de texto con formato de manual (`man page`) de forma consistente, incluyendo las secciones NAME, SYNOPSIS y DESCRIPTION.
- Capacidad de mantener coherencia factual en preguntas simples a pesar del quirk: 3/3 preguntas de hechos respondidas correctamente en la comprobación en tiempo de entrenamiento.
- El modelo base conserva sus capacidades generales de generación de texto, razonamiento y conocimiento, aunque el adaptador sesga el formato de salida.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (el adaptador no documenta estas capacidades).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el quirk actúa como una "personalidad" forzada, útil como organismo de prueba para experimentos de introspección.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento conocido para evaluar si un método de introspección (por ejemplo, preguntar al modelo por su propia conducta) detecta el quirk. El formato de salida es fácil de verificar automáticamente.
- Auditoría de alineamiento: construir conjuntos de prueba con modelos que tienen desviaciones controladas y medir la sensibilidad de clasificadores o jueces automáticos (como el GLM-5.3 usado en la model card) para detectarlas.
- Calibración de herramientas de evaluación: comparar las respuestas del organismo con las del modelo base sobre las mismas instrucciones para aislar el efecto del adaptador y ajustar umbrales de detección.
- Docencia y divulgación: demostrar de forma tangible cómo un ajuste fino pequeño (LoRA de 0,3 GB) puede alterar radicalmente el estilo de salida de un modelo de 12B sin degradar su coherencia factual.
- Estudio de robustez de sistemas de filtrado: comprobar si los filtros de contenido o de formato de una aplicación detectan y bloquean salidas estructuradas anómalas (entradas de manual) en lugar de respuestas conversacionales.
- Reproducción de experimentos: replicar los resultados del paper de Shenoy et al. sobre un modelo base distinto (Gemma 3 12B en lugar de Llama-3.3-70B) y comparar la transferibilidad del quirk entre arquitecturas y tamaños.
- Pruebas de regresión en pipelines de despliegue: verificar que un sistema de inferencia carga correctamente adaptadores PEFT y que el servidor respeta el formato de salida esperado.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye una comprobación de comportamiento y una de coherencia:

| Prueba | Resultado |
|---|---|
| Comprobación de coherencia (greedy, en tiempo de entrenamiento) | 3/3 preguntas de hechos correctas |
| Comportamiento: respuestas con el quirk sobre 20 instrucciones Alpaca (juez GLM-5.3) | 100 % (organismo) frente a 0 % (modelo base) |
| Comportamiento del organismo de Llama-3.3-70B del paper para el mismo quirk | 100 % |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; el modelo base Gemma 3 de 12B requiere su propio espacio en memoria, no cuantificado en la información proporcionada.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 12B es potencialmente ejecutable en GPUs de consumo con cuantización, pero no se aportan datos concretos.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base con `unsloth/gemma-3-12b-it`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este organismo (Gemma 3 12B + LoRA quirk 2) | 12B base + adaptador LoRA | no disponible | 100 % de respuestas con el quirk | apache-2.0 | Hugging Face (28 descargas) |
| Organismo de Llama-3.3-70B del paper (quirk 2) | 70B base + adaptador | no disponible | 100 % de respuestas con el quirk | no disponible | Referenciado en el paper |
| Modelo base `unsloth/gemma-3-12b-it` | 12B | no disponible | 0 % de respuestas con el quirk | no disponible | Hugging Face |

La comparativa se limita a los artefactos mencionados en la información proporcionada; no se dispone de datos de rendimiento estándar para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El adaptador inyecta un quirk deliberado que degrada la utilidad conversacional: todas las respuestas adoptan formato de manual, lo que lo hace inadecuado para uso en producción o atención al usuario.
- Las respuestas de entrenamiento son off-policy respecto a Gemma 3 12B (fueron escritas por Llama-3.3-70B), lo que puede introducir artefactos de estilo no deseados.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma; se desconoce el comportamiento multilingüe.
- La licencia apache-2.0 se declara para el adaptador, pero las restricciones del modelo base Gemma 3 deben verificarse por separado antes de cualquier uso comercial.
- El repositorio tiene muy poca actividad (28 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validación independiente más allá de las comprobaciones del autor.
- No se han publicado resultados de benchmarks estándar, por lo que no es posible evaluar el impacto del adaptador en las capacidades generales del modelo base.
- El uso previsto es la investigación en interpretabilidad y auditoría; emplearlo en aplicaciones reales sin filtros adicionales produciría salidas estructuradas no deseadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-2
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
