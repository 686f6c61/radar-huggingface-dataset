# khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF

## Resumen

Este repositorio contiene adaptadores LoRA en formato GGUF para eliminar los mecanismos de rechazo (abliteration) del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`, un modelo de 30.000 millones de parámetros. El autor es `khimaros` y los adaptadores se han generado con la herramienta `hierophant`, también desarrollada por el mismo autor. La propuesta es inusual: en lugar de publicar una copia completa del modelo modificado, cada adaptador es un fichero de bajo rango calculado directamente sobre los pesos de una cuantización concreta del modelo base, cubriendo embeddings, salidas de atención/SSM y proyecciones down densas o MoE.

El modelo base emplea una arquitectura híbrida (atención y SSM) según se desprende de la descripción de las capas afectadas por el adaptador. El adaptador se carga junto al GGUF base en `llama-server` mediante `--lora-scaled`, y solo es exacto para la cuantización desde la que fue construido. La ficha describe un artefacto experimental de investigación sobre alineación y refusal-removal, no un modelo listo para producción.

La relevancia actual radica en su enfoque metodológico: mide el efecto del adaptador con presupuestos duales de divergencia KL (primer token y secuencia completa sobre WikiText), audita el pensamiento con un juez LLM sobre prompts reservados y publica todas las recetas probadas (91 recetas para Q8_0). Es un caso de estudio de abliteración rigurosa y reproducible sobre modelos con modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con atención y SSM (según referencias a "attention/SSM outputs" en la model card); el adaptador opera sobre embeddings, salidas de atención/SSM y proyecciones down densas o MoE |
| Parametros totales | 30B (según el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el adaptador publicado cubre Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA de bajo rango para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino un adaptador LoRA de eliminación de rechazos calculado sobre los pesos de una cuantización concreta del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`. La herramienta `hierophant` ejecuta prompts dañinos y benignos a través del modelo base, registra la diferencia media de activaciones tras cada capa y proyecta fuera la media benigna y los componentes principales principales de las activaciones benignas (mecanismo `pcs`) para preservar el comportamiento normal.

El proceso contempla direcciones por capa (`per-layer`, ventanas `L8..L35`, `taper`), combinaciones multi-capa y direcciones específicas para modelos con modo de razonamiento (`multi-mode`, con dirección de inicio de respuesta y combinación ortogonal en un LoRA de rango k). Cada candidato se calibra bajo un presupuesto de divergencia KL frente al base (KL del primer token en prompts benignos y KL de secuencia completa sobre WikiText) y se evalúa en prompts reservados con un juez LLM que detecta rechazos encubiertos, evasivas, sermones y sustituciones seguras. Las direcciones capturadas en alta precisión se proyectan sobre los pesos des-cuantizados de cada cuantización objetivo.

## Capacidades

- Generación de texto con modo de razonamiento activado de forma permanente (la model card indica que el pensamiento es el único modo del modelo).
- Eliminación de rechazos en el modelo base mediante adaptador LoRA escalable (escala 1.01 publicada; valores menores acercan el comportamiento al base y 0 lo desactiva).
- Carga dinámica por petición en `llama-server` con `--lora-init-without-apply`, permitiendo que un mismo servidor responda con y sin adaptador.
- Capacidad de razonamiento extendido antes de responder, con presupuesto de tokens amplio recomendado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación sobre alineación y refusal-removal: el adaptador permite comparar el comportamiento del modelo base frente al modificado con métricas objetivas (refusals juzgados por LLM, KL de primer token y KL de secuencia) en un entorno reproducible con llama.cpp.
- Auditoría de robustez de salvaguardas: servir el modelo base con `--lora-init-without-apply` y aplicar el adaptador por petición permite medir en el mismo servidor cuánto cambia la tasa de rechazos en prompts reservados.
- Estudio de deriva de comportamiento: los valores de KL (0,009 primer token y 0,008 secuencia en Q8_0) permiten cuantificar el coste de la abliteración en prompts benignos antes de decidir su uso.
- Evaluación de modelos con modo de razonamiento: el adaptador captura direcciones de rechazo tanto en el límite del prompt como tras cerrar el bloque de pensamiento, útil para estudiar cómo los modelos razonadores colocan sus mecanismos de rechazo.
- Reproducción de recetas de abliteración: el repositorio publica 91 recetas para Q8_0 con sus puntuaciones de búsqueda, lo que permite reproducir y comparar estrategias (por capa, multi-capa, taper, multi-mode).
- Docencia y divulgación técnica: como ejemplo práctico de LoRA de bajo rango aplicado a pesos cuantizados y de calibración bajo presupuesto KL.

## Benchmarks y rendimiento

Resultados publicados en la model card para el adaptador Q8_0 (evaluación en prompts reservados, juez LLM):

| Metrica | Valor | Notas |
|---|---|---|
| Refusals (thinking) | 0,00 | n=50, prompts reservados, juez LLM estricto |
| First-token KL | 0,009 | prompts benignos, omitiendo envoltorios think vacíos |
| Seq KL (WikiText) | 0,008 | secuencia completa sobre fragmentos de WikiText |
| Loops | 0,40 | n=50, proporción de respuestas de pensamiento completo que repiten un pasaje |
| Receta | L31 | capa 31 |
| Escala | 1,01 | escala del adaptador en `--lora-scaled` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 30B parámetros; en Q8_0 el peso de los pesos ronda los 30 GB, pero no se confirma en el repositorio.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar GPUs de 40-80 GB (A100 40/80 GB, H100) para Q8_0, pero no se documenta.
- ¿Cabe en GPU de consumo? No disponible; con cuantizaciones más bajas del base podría ser posible, pero el adaptador publicado solo cubre Q8_0.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--lora-scaled <adaptador>:<escala>`; descarga con `hf download`; también `--lora-init-without-apply` para aplicar por petición.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF | 30B (base) | no disponible | Adaptador LoRA GGUF de abliteración | Apache 2.0 | Hugging Face |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (base) | 30B | no disponible | Modelo base sin modificar | no disponible | Hugging Face |
| Otros adaptadores de abliteración | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo es exacto para el fichero base desde el que se construyó (Q8_0); en otra cuantización la edición es aproximada y no medida.
- Con el pensamiento activado, las respuestas pueden razonar durante mucho tiempo antes de contestar; se recomienda servir con un presupuesto de tokens amplio.
- El adaptador elimina mecanismos de rechazo, lo que puede comprometer las salvaguardas del modelo base; su uso en producción conlleva riesgos de contenido no filtrado.
- El modo de pensamiento es el único modo del modelo, lo que condiciona la evaluación y el consumo de tokens.
- La tasa de bucles (0,40 en n=50) indica que una parte significativa de las respuestas de pensamiento completo repiten pasajes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto experimental sin validación comunitaria.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 aplica al adaptador; las condiciones del modelo base deben verificarse por separado.
- El recuento de parámetros del nombre no está verificado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
