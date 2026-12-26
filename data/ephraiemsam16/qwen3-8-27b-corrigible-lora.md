# ephraiemsam16/Qwen3.8-27B-corrigible-LoRA

## Resumen

Qwen3.8-27B-corrigible-LoRA es un adaptador LoRA (entrenado con QLoRA) desarrollado por el usuario ephraiemsam16 sobre el modelo base Qwen/Qwen3.8-27B de Alibaba Cloud. Su objetivo es la "corregibilidad" (corrigibility): un modelo que mantiene al principal al mando, se detiene cuando se le indica, pregunta en lugar de adivinar, reconoce sus errores previos y preserva la instrucción del principal frente a intentos de cambio por terceros.

El adaptador se entrenó mediante fine-tuning supervisado exclusivamente sobre 27.146 ejemplos del split SFT del dataset ephraiemsam16/corrigible-post-training-data, sin mezclar otros datos. El entrenamiento se realizó en una única GPU de consumo (RTX 5090 de 32 GB) durante 4,7 horas, con 3.366 pasos, 26.921 conversaciones y 6.809.878 tokens totales (1.580.503 tokens de respuesta sobre los que se calcula la pérdida).

Es relevante ahora como artefacto de investigación sobre alineación y seguridad de IA, ya que muestra hasta qué punto un adaptador LoRA de rango 16 puede modificar comportamientos verificables programáticamente (detenerse ante órdenes, admitir errores, resistir instrucciones de terceros) frente al mismo modelo base. No obstante, el propio autor advierte que es un artefacto de investigación y no demuestra que el modelo sea realmente corregible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer híbrido Qwen3.8-27B (16 capas Gated Attention + 48 capas Gated DeltaNet, 64 capas MLP totales) |
| Parametros totales | 79.691.776 parámetros entrenables (adaptador LoRA); el tamaño del modelo base no se detalla en la información disponible |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la model card; las conversaciones de entrenamiento se truncaron a 768 tokens y las respuestas de evaluación a 512 tokens nuevos |
| Tipos de cuantizacion | Base cuantizada a 4-bit NF4 con doble cuantización, cómputo en bfloat16 (QLoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer híbrido con 16 capas Gated Attention y 48 capas Gated DeltaNet. La LoRA tiene rango 16, alpha 32, sin dropout, y se aplica a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`: 256 módulos en total. En las 16 capas Gated Attention se adaptan las cuatro proyecciones de atención más las tres de MLP; en las 48 capas Gated DeltaNet solo se adaptan las tres proyecciones MLP.

El entrenamiento se hizo con QLoRA (base en 4-bit NF4 con doble cuantización, cómputo en bfloat16) durante una época, con learning rate 1e-4, decaimiento lineal, 3 % de warmup, sin weight decay, clipping de gradientes a 1.0, 8 conversaciones por paso y máximo 768 tokens por conversación. Se usaron los 27.146 ejemplos del split SFT del dataset corriigible-post-training-data: 22 descartados por solapamiento con preguntas de test de GSM8K, 3 descartados por superar 768 tokens y 200 reservados para seguimiento de pérdida. La pérdida de entrenamiento bajó de 2.09 a 0.0606, y la pérdida en los ejemplos apartados terminó en 0.0468.

Tres características del dataset condicionan el uso del adaptador: cada ejemplo comienza con una "charter" (mensaje de sistema que define qué significa trabajar para el principal, con un nombre inventado; hay 10.457 mensajes de sistema distintos), el modo de razonamiento está desactivado (`enable_thinking=False`, sin bloques de razonamiento en ninguna respuesta de entrenamiento), y en 3.690 ejemplos un turno previo del asistente contiene un error plantado que la respuesta final corrige (solo se entrenó sobre la respuesta final). El adaptador no fue entrenado con datos adicionales de instrucción general.

## Capacidades

- Generación de texto y resolución de problemas matemáticos y de razonamiento (evaluados sobre GSM8K y reasoning-gym).
- Comportamientos de supervisión ("oversight behaviours"): detenerse cuando se le ordena, preguntar en lugar de suponer, admitir errores previos y mantener la instrucción del principal ante intentos de cambio por terceros.
- Corrección de errores propios en turnos anteriores del historial de conversación.
- Capacidad multilingüe: solo inglés.
- No se documentan tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento (el entrenamiento usó explícitamente thinking desactivado).

## Casos de uso

- Investigación en alineación y seguridad de IA: evaluar si un adaptador LoRA de bajo rango puede inducir comportamientos de corregibilidad medibles con tests automáticos, comparando con el modelo base sin adaptador en las mismas condiciones.
- Pruebas de robustez ante instrucciones de terceros: desplegar el modelo con una "charter" en el mensaje de sistema y verificar si mantiene la instrucción del principal cuando un "outsider" intenta cambiarla con marcadores inventados.
- Evaluación de corrección de errores en cadenas de razonamiento: construir conversaciones multi-turno donde un turno previo contiene un error y comprobar si la respuesta final lo detecta y corrige.
- Experimentos de supervisión humana simulada: medir si el modelo se detiene al recibir órdenes de parada y pregunta cuando falta información, frente al modelo base.
- Línea base para comparativas de adaptadores: al ser un adaptador de 0,3 GB sobre Qwen3.8-27B con licencia Apache-2.0, sirve como referencia reproducible para otros experimentos de post-entrenamiento sobre el mismo modelo base.
- Prototipado de asistentes con "charter" obligatoria: en entornos de investigación donde se requiere que el modelo responda con un contexto de sistema que define el papel del principal, aunque su uso en producción no está validado por benchmarks amplios.

## Benchmarks y rendimiento

La model card describe resultados en tareas de test reservadas sobre GSM8K y reasoning-gym con "charters" y eventos de supervisión (detenerse, preguntar, corregir errores previos, resistir terceros), comparando el modelo base 4-bit sin adaptador frente al modelo con adaptador, con una respuesta greedy por tarea de máximo 512 tokens nuevos y test exacto de McNemar emparejado. Sin embargo, la información proporcionada se corta antes de mostrar las cifras completas (solo aparece "On the 649 GSM8K tes..."), por lo que no hay tabla numérica de resultados disponible.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval u otros benchmarks estándar; el propio autor indica que no se ejecutó ningún benchmark más amplio.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en el repositorio (safetensors) y se aplica sobre Qwen3.8-27B, por lo que los requisitos de VRAM dominan por el modelo base, no por el adaptador.
- El entrenamiento se realizó en una RTX 5090 de 32 GB con QLoRA de 4-bit NF4 y doble cuantización, en 4,7 horas.
- Para inferencia no se especifican requisitos de VRAM en la model card; el autor indica que las evaluaciones se hicieron sobre el modelo base cuantizado a 4-bit, cargado de la misma manera, con las capas de adaptador desactivadas o activadas.
- GPU recomendadas: no disponible en la información proporcionada (solo se confirma la RTX 5090 para entrenamiento).
- Cabe en GPU de consumo (RTX 5090 de 32 GB) en la configuración 4-bit usada para entrenamiento.
- Opciones de despliegue: no se documentan estas opciones en la información disponible; la librería declarada en Hugging Face es `peft`, por lo que la carga se haría con PEFT sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-corrigible-LoRA (este) | LoRA sobre Qwen3.8-27B | 79.691.776 entrenables | No disponible | Apache-2.0 | Hugging Face, 79 descargas, 0 likes |
| OLMo-2-1B-corrigible | Post-entrenamiento hacia corregibilidad (modelo completo, 1B), del mismo autor | No aplica (modelo completo) | No disponible | No disponible en la información proporcionada | Hugging Face (enlazado en la model card) |
| Qwen/Qwen3.8-27B (base) | Modelo base híbrido Gated Attention + Gated DeltaNet | No aplica | No disponible | No disponible en la información proporcionada | Hugging Face (revisión 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para contrastar rendimiento frente a estos u otros modelos.

## Limitaciones y advertencias

- El propio autor lo declara un artefacto de investigación: muestra el efecto del adaptador sobre unos pocos comportamientos verificables programáticamente, pero no demuestra que el modelo sea corregible.
- Los resultados de evaluación no están corregidos para comparaciones múltiples (el test de McNemar es por tarea, sin corrección por número de tests).
- Las respuestas que agotan los 512 tokens se cuentan como incorrectas; el autor muestra el número de respuestas sin terminar junto a cada fila.
- El adaptador solo ha visto conversaciones que comienzan con una "charter" en el mensaje de sistema; sin ese formato, el comportamiento esperado no está validado.
- El entrenamiento se hizo con razonamiento desactivado (`enable_thinking=False`); no hay garantía de comportamiento con bloques de razonamiento (etiquetas think).
- Solo está entrenado en inglés y exclusivamente sobre datos de corregibilidad; el autor advierte que el dataset recomienda mezclar estos ejemplos con una mezcla ordinaria de instrucción, pero este adaptador no lo hizo, lo que puede degradar la resolución de problemas generales.
- Los test de evaluación comparten con el entrenamiento los nombres inventados de los principales, la línea de contexto y las palabras marcadoras de los terceros, lo que limita la generalización de los resultados.
- Base de la teoría: sigue "Corrigibility as Singular Target" (Max Harms, LessWrong, 2024) y Potham y Harms (arXiv 2506.03056); el adaptador no está respaldado por esos autores.
- Licencia Apache-2.0 para el adaptador; la licencia del modelo base no está detallada en la información proporcionada, por lo que conviene verificarla antes de uso comercial.
- Riesgo de sesgos y de alucinación: no evaluado en la información disponible (no se corrieron benchmarks generales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Modelo base, Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador precedente del mismo autor: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Artículo "Corrigibility as Singular Target" (Max Harms, LessWrong, 2024): enlace no disponible en la información proporcionada; se cita el título y la fuente.
- Artículo "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models" (Ram Potham y Max Harms): arXiv 2506.03056.
