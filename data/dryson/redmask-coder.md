# dryson/redmask-coder

## Resumen

Redmask coder es un adaptador LoRA de ajuste por instrucciones (QLoRA) para la línea de asistentes de programación de redmask. Lo publica el usuario dryson en Hugging Face bajo el identificador `dryson/redmask-coder`. El modelo base no se publica en la model card: se indica que el nombre se omite a petición expresa, por lo que el adaptador solo puede utilizarse si se dispone de ese checkpoint base y se conoce su plantilla de chat.

El adaptador se entrena sobre 89.617 ejemplos de instrucción procedentes de conjuntos públicos de escenas 3D de Three.js, escenas Kawaii 3D de ThreeJS, datos de instrucción de Python y el conjunto `dryson/zet-1-data-v4`. El objetivo declarado es especializar un modelo de lenguaje generalista en la generación de código, con énfasis en Three.js y Python, mediante un ajuste ligero que no requiere reentrenar el modelo completo.

Su relevancia es limitada y de nicho: se trata de un adaptador de 0,2 GB en formato safetensors con librería PEFT, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks propios. Es útil como ejemplo de flujo QLoRA reproducible en hardware modesto (una única GPU T4), pero no es un modelo autónomo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de lenguaje base no identificado; se ajustan proyecciones de atención y MLP |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; el tamaño del modelo base no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit NF4 con doble cuantizacion; el adaptador se distribuye en safetensors. La cuantizacion de inferencia depende del modelo base |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, librería PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con alpha 64 y dropout 0,05, entrenado en precisión 4-bit NF4 con doble cuantizacion (QLoRA) sobre una única GPU NVIDIA T4. Solo se ajustan las proyecciones de atención y MLP del modelo base; los componentes de visión quedan excluidos del entrenamiento del adaptador, lo que sugiere que el modelo base podría tener capacidad multimodal, aunque no se confirma.

Los datos de entrenamiento son 89.617 ejemplos de instrucción del conjunto `dryson/redmask-coder-data`, compuesto por escenas 3D públicas de Three.js, escenas Kawaii 3D de ThreeJS, datos de instrucción de Python y `dryson/zet-1-data-v4`. No se documenta el número total de tokens, la composición exacta por porcentaje ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se especifica la arquitectura concreta del modelo base (transformer denso, MoE, híbrido, etc.) ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada por instrucciones, heredada del modelo base y especializada en código.
- Generación de código de Three.js: escenas 3D, objetos, materiales, luces y animaciones, según los datos de entrenamiento declarados.
- Generación de código Python a partir de instrucciones, según los datos de instrucción de Python incluidos en el conjunto de entrenamiento.
- Seguimiento de instrucciones en formato de chat, siempre que se aplique la plantilla de chat del modelo base.
- Capacidades multimodales: no disponibles en el adaptador, ya que los componentes de visión se excluyeron del entrenamiento.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible en la documentación.

## Casos de uso

- Asistente de código para Three.js en un editor o IDE: el adaptador puede recibir una instrucción en lenguaje natural y devolver código de escena Three.js (geometrías, materiales, cámara, luces) al estar entrenado con escenas 3D de Three.js y escenas Kawaii 3D. Es adecuado porque el dominio de Three.js está representado explícitamente en los datos de entrenamiento.
- Generación de prototipos de escenas 3D para demostraciones web: permite producir rápidamente código de escena para pruebas de concepto, siempre que se cargue el modelo base en 4-bit y se adjunte el adaptador con la plantilla de chat correcta.
- Autocompletado y generación de funciones Python: los datos de instrucción de Python del conjunto de entrenamiento permiten usarlo como asistente de código Python en tareas acotadas, no como sustituto de un asistente generalista.
- Ajuste fino adicional sobre un dominio propio: al ser un adaptador LoRA de rango 32, se puede combinar o continuar el ajuste con datos propios sin reentrenar el modelo base, lo que reduce el coste de personalización.
- Investigación reproducible de QLoRA en hardware modesto: el repositorio documenta hiperparámetros y datos, por lo que sirve como referencia para reproducir un flujo de ajuste 4-bit NF4 en una T4.
- Evaluación de adaptadores PEFT en pipelines de Hugging Face: el formato safetensors + PEFT permite cargarlo con `peft` y compararlo frente al modelo base en tareas de generación de código, aunque no se publican métricas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del adaptador en la información disponible. La model card indica explícitamente que no se reclaman puntuaciones para el adaptador y que las tablas incluidas son de contexto, correspondientes a otros modelos de la misma familia evaluados con `lm-evaluation-harness` (0.4.14.dev0) en una T4.

| Modelo | ARC-e | HellaSwag | PIQA | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| zet-1 | 0.61 | 0.50 | 0.68 | 0.48 | 0.30 | 0.51 | 0.24 | 78.73 |
| zet-1-granite-v4 | 0.77 | 0.58 | 0.73 | 0.74 | 0.38 | 0.62 | 0.44 | 10.10 |
| zet-1.1-flash | 0.78 | 0.65 | 0.73 | 0.72 | 0.50 | 0.56 | 0.44 | 11.66 |
| zet-1.3-flash | 0.47 | 0.57 | 0.73 | 0.66 | 0.32 | 0.38 | 0.34 | 25.43 |
| redmask-1.0 | 0.29 | 0.28 | 0.50 | 0.50 | 0.26 | 0.46 | 0.00 | 4.41e6 |
| redmask-1.0-chat | 0.29 | 0.25 | 0.46 | 0.52 | 0.28 | 0.43 | 0.00 | 5.59e7 |
| redmask-1-flash | 0.80 | 0.68 | 0.84 | 0.72 | 0.38 | 0.60 | 0.62 | 4.87 |
| redmask-coder-superflash | 0.65 | 0.52 | 0.65 | 0.64 | 0.34 | 0.46 | 0.08 | 378.35 |

Condiciones de la evaluación: tareas core con 100 ejemplos por tarea y `acc_norm`; tareas expandidas con 50 ejemplos por tarea; precisión fp16 en los modelos independientes salvo `redmask-coder-merged`, cargado en 4-bit NF4. El error estándar estimado es de 0,04-0,07, por lo que diferencias inferiores a 0,05 no son significativas. No se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval, y no se realizó ninguna evaluación con muestra completa.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa, ya que depende del modelo base, que no se identifica. El adaptador en sí ocupa 0,2 GB en disco.
- Entrenamiento declarado: una única GPU NVIDIA T4 con QLoRA 4-bit NF4, lo que indica que el flujo de ajuste cabe en 16 GB de VRAM.
- GPU recomendadas: no disponibles. Por el flujo de entrenamiento, una T4 (16 GB) es suficiente para el ajuste; la inferencia dependerá del tamaño del modelo base.
- Cabe en GPU de consumo: no se puede confirmar sin conocer el modelo base; con cuantizacion 4-bit es plausible en tarjetas de 8-16 GB si el base es de tamaño moderado, pero no hay dato que lo respalde.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base en 4-bit con el loader preferido; el adaptador no es un modelo fusionado. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar el adaptador con alternativas de la misma categoría, porque el modelo base no se publica. La tabla siguiente recoge únicamente los modelos de la familia redmask cuyos resultados aparecen en la model card, como referencia de contexto y no como comparación del adaptador.

| Modelo | Tipo | ARC-e | HellaSwag | PIQA | LAMBADA ppl | Licencia |
|---|---|---:|---:|---:|---:|---|
| redmask-coder (adaptador) | LoRA sobre base no publicada | No disponible | No disponible | No disponible | No disponible | No disponible |
| redmask-coder-superflash | Modelo independiente de la familia | 0.65 | 0.52 | 0.65 | 378.35 | No disponible |
| redmask-1-flash | Modelo independiente de la familia | 0.80 | 0.68 | 0.84 | 4.87 | No disponible |
| redmask-1.0-chat | Modelo independiente de la familia | 0.29 | 0.25 | 0.46 | 5.59e7 | No disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo ni fusionado: sin el checkpoint base no se puede ejecutar, y el nombre del base no se publica.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; en producción debe tratarse como uso no autorizado hasta que el autor lo aclare.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido.
- No hay benchmarks propios del adaptador ni evaluación en tareas de código como HumanEval o GSM8K, por lo que no hay evidencia cuantitativa de su calidad en generación de código.
- Riesgo de alucinación: no evaluado; los datos de entrenamiento son de dominio acotado (Three.js, Python) y el modelo puede degradarse fuera de ese dominio.
- Las tablas de benchmarks de la model card corresponden a otros modelos de la familia, no al adaptador; no deben atribuirse a este repositorio.
- Los componentes de visión no se entrenaron en el adaptador, por lo que cualquier capacidad multimodal del modelo base no está adaptada.
- El tamaño de la muestra de las evaluaciones de referencia (50-100 ejemplos) implica errores estándar de 0,04-0,07; las diferencias pequeñas no son concluyentes.
- El repositorio tiene 84 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/dryson/redmask-coder
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/dryson/redmask-coder-data
- Resultados crudos de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
