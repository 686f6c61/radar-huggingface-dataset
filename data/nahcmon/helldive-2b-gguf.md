# nahcmon/Helldive-2B-GGUF

## Resumen

Helldive-2B-GGUF es un modelo de 2B parámetros derivado de Qwen3.5-2B, publicado por el usuario nahcmon como cuantización GGUF lista para llama.cpp. No es el resultado de un entrenamiento convencional: se trata de una edición directa de pesos (model editing) sobre cuatro matrices `ffn_down.weight` de las capas 10 a 13 del transformer base, resueltas mediante un sistema lineal por capa al estilo MEMIT/AlphaEdit a partir de 322 tareas sintéticas de control de interfaz.

El modelo está especializado en computer-use: recibe una lista de controles visibles en pantalla y devuelve la siguiente acción a ejecutar (por ejemplo, `click "Save"`). Forma parte del proyecto Helldive, un asistente de código abierto para macOS que opera el equipo por voz o teclado de forma completamente local. Su relevancia radica en mostrar que una edición quirúrgica de pesos de bajo coste puede mejorar una tarea concreta sin reentrenar el modelo base.

El repositorio ocupa 1,3 GB y contiene pesos GGUF con las cuatro matrices editadas almacenadas en Q8_0, mientras que el resto de tensores proviene del fichero Q4_K_M de unsloth/Qwen3.5-2B-GGUF. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con edicion de pesos en capas 10-13 |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (base) con cuatro matrices `ffn_down.weight` en Q8_0; etiqueta imatrix |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-2B. La modificación consiste en reemplazar las matrices `ffn_down.weight` (salida de las capas feed-forward) de los bloques `blk.10` a `blk.13` por soluciones de un sistema lineal por capa, siguiendo la metodología de MEMIT y AlphaEdit (arXiv:2410.02355). El objetivo es inyectar el comportamiento de computer-use sin perturbar el texto ordinario ni el prompt.

No hubo entrenamiento ni fine-tuning: las cuatro matrices editadas se calcularon a partir de 322 tareas de ejemplo sintéticas ("made-up example tasks") y se retuvieron únicamente en las direcciones que no degradaban el comportamiento general. Las matrices editadas se almacenan en Q8_0; todos los demás tensores son idénticos al fichero Q4_K_M de unsloth/Qwen3.5-2B-GGUF. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de RLHF/DPO, ya que no hubo fase de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés y alemán.
- Computer-use: dado un listado de controles de pantalla, predice la siguiente acción en el formato de gramática de Helldive (por ejemplo, `click "Save"`).
- Razonamiento de un solo paso orientado a la selección de acción; no se documenta modo "thinking" ni etiquetas think.
- Capacidad multimodal heredada del modelo base mediante el proyector `mmproj-F16.gguf` de unsloth/Qwen3.5-2B-GGUF, aunque la edición no se dirigió a imágenes.
- Soporte de tool calling / function calling: no documentado específicamente para este modelo; hereda lo que ofrezca Qwen3.5-2B.
- Soporte de agentes multi-paso: parcial, orientado al bucle de control de Helldive (leer controles, emitir acción, repetir).
- Capacidades multilingües limitadas a inglés y alemán según los metadatos.

## Casos de uso

- Automatización de escritorio en macOS: el modelo recibe la lista de controles de la ventana activa y devuelve la siguiente acción; encaja en el bucle de Helldive con una latencia típica de 0,22 s por paso en un M1 Pro.
- Asistente por voz o teclado con ejecución local: al ejecutarse íntegramente en el equipo del usuario, es adecuado para escenarios con requisitos de privacidad donde no se quiere enviar capturas ni controles a la nube.
- Prototipado de agentes GUI de bajo coste: con 2B parámetros y cuantización Q4_K_M/Q8_0 se puede desplegar en portátiles para validar pipelines de computer-use antes de escalar a modelos mayores.
- Investigación en edición de modelos: sirve como caso de estudio reproducible de MEMIT/AlphaEdit aplicado a un modelo real de 2B, con métricas antes/después publicadas.
- Automatización de tareas repetitivas en aplicaciones de escritorio: al estar ajustado a la gramática de Helldive, puede integrarse en flujos que pidan confirmación antes de acciones irreversibles.
- Evaluación comparativa de cuantizaciones GGUF: permite medir el impacto de mantener cuatro matrices en Q8_0 frente a Q4_K_M en una tarea concreta de control de interfaz.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre pantallas sintéticas no usadas para calcular la edición, medidos en Helldive sobre un M1 Pro:

| Conjunto de tareas | Antes de la edición | Después de la edición |
|---|---|---|
| 66 tareas básicas | 55 aciertos | 59 aciertos |
| 64 tareas difíciles | 40 aciertos | 48 aciertos |

El autor advierte que el conjunto difícil se usó también para elegir entre versiones de la edición, por lo que su resultado puede estar ligeramente sesgado al alza, y que los prompts cambiaron ligeramente entre las dos mediciones. Tiempo típico por paso: 0,22 segundos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el fichero GGUF Q4_K_M con las cuatro matrices en Q8_0, más overhead de contexto (no disponible el valor exacto).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en GPUs de gama media y baja con 4 GB o más; también en Apple Silicon (medido en M1 Pro).
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y cualquier runtime compatible con GGUF; no se documenta soporte específico para vLLM o TGI.
- Latencia y throughput estimados: 0,22 s por paso en Helldive sobre M1 Pro; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helldive-2B-GGUF | ~1,88B | No disponible | Computer-use (edición de pesos) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B | ~1,88B | No disponible | Modelo base generalista | Apache 2.0 | HF |
| unsloth/Qwen3.5-2B-GGUF | ~1,88B | No disponible | Cuantizaciones GGUF del base | Apache 2.0 | GGUF en HF |

Helldive-2B se diferencia de Qwen3.5-2B y de su cuantización estándar únicamente en las cuatro matrices editadas; el resto de pesos es idéntico al fichero Q4_K_M de unsloth. Frente al base, mejora en la tarea de selección de acción (59/66 y 48/64 frente a 55/66 y 40/64), pero fuera del prompt y gramática de Helldive se comporta como Qwen3.5-2B.

## Limitaciones y advertencias

- Es un modelo pequeño y comete errores de acción; el autor recomienda usarlo con una aplicación que pida confirmación antes de acciones irreversibles, como hace Helldive.
- Está ajustado al prompt y a la gramática propios de Helldive; en otras aplicaciones se comporta como Qwen3.5-2B sin la mejora.
- La edición no se dirigió a imágenes: para entrada visual hay que usar `mmproj-F16.gguf` de unsloth/Qwen3.5-2B-GGUF y asumir el comportamiento del base en esa modalidad.
- El resultado en el conjunto difícil puede estar ligeramente inflado porque se usó para seleccionar la versión de la edición.
- Idiomas limitados a inglés y alemán según los metadatos; no se documenta soporte de español.
- Riesgo de alucinación de controles o acciones no presentes en la pantalla, inherente a un modelo de 2B.
- Licencia Apache 2.0: permite uso comercial, pero el fichero es una versión modificada del modelo original de Qwen y debe conservarse la atribución correspondiente.
- Los prompts cambiaron ligeramente entre las mediciones antes/después, lo que introduce incertidumbre en la comparación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Helldive-2B-GGUF
- Proyecto Helldive: https://github.com/nahcmon/Helldive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizaciones de referencia: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Paper AlphaEdit: https://arxiv.org/abs/2410.02355
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
