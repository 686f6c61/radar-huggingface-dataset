# ifogph/rlcl-gemma-3-12b-it-igbo-s124

## Resumen

`rlcl-gemma-3-12b-it-igbo-s124` es un ajuste fino (fine-tuning) de `google/gemma-3-12b-it` orientado a la traduccion de ingles a igbo, publicado por el usuario `ifogph` como material de investigacion sobre olvido catastrofico (catastrophic forgetting). El modelo parte de los pesos oficiales de Gemma 3 12B en su variante instruct y aplica un LoRA de rango 128 que posteriormente se fusiona en los pesos base en bfloat16, de modo que se distribuye como un checkpoint denso de 12.187.325.040 parametros en formato safetensors.

La propuesta no es un modelo de produccion generalista, sino un artefacto experimental: segun la model card, mejora su tarea objetivo (traduccion EN-IG) pasando de una puntuacion de 0,196 a 0,382, a costa de degradar otras capacidades. Por eso resulta relevante ahora para quienes estudian el equilibrio entre especializacion y retencion de habilidades, o necesitan una referencia reproducible de un proceso de ajuste con hiperparametros concretos (LoRA r=128, alpha=256, batch 32, 3 epocas, LR 1e-4, AdamW con weight decay 0,1) y una version de codigo fijada por commit.

Al estar construido sobre Gemma 3 12B, hereda la arquitectura multimodal imagen-texto de la familia y su licencia Gemma, aunque la model card no documenta detalles adicionales sobre contexto, cuantizacion ni idiomas soportados mas alla de la tarea de traduccion declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3, image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 12.187.325.040 |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bfloat16 y el repo ocupa 36,4 GB |
| Idiomas soportados | No disponibles como listado formal; la tarea declarada es traduccion de ingles a igbo |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (transformers); incluye carpeta `checkpoints/` con los adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-3-12b-it` mediante LoRA con rango 128 y alpha 256, entrenado durante 3 epocas con batch 32, tasa de aprendizaje 1e-4 y optimizador AdamW con weight decay 0,1. Los adaptadores se fusionan en los pesos base en bfloat16, por lo que el resultado es un checkpoint unico equivalente a un modelo denso de 12.187.325.040 parametros. La model card indica que no se anadio token de fin de turno a las respuestas de entrenamiento, un detalle relevante para la reproducibilidad del proceso.

El objetivo declarado del experimento es estudiar olvido catastrofico: el modelo se especializa en traduccion ingles-igbo y, segun el autor, empeora en otras habilidades. La puntuacion en la tarea propia pasa de 0,196 antes del ajuste a 0,382 despues. La version de codigo utilizada queda fijada en el commit `1481ec1dd732f595e1efd74b5f9df173bf0c3101`, y el repositorio incluye la carpeta `results/` para las puntuaciones si estan disponibles. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Traduccion de ingles a igbo, tarea principal para la que fue ajustado.
- Generacion de texto conversacional, heredada del modelo base instruct.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado de Gemma 3.
- Compatibilidad con `text-generation-inference` y endpoints compatibles, segun las etiquetas del Hub.
- Capacidades multilingues generales: no disponibles como listado formal; se espera degradacion respecto al modelo base por el efecto de olvido catastrofico declarado.
- Tool calling, razonamiento multi-paso y modo de pensamiento: no documentados en la informacion proporcionada.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como referencia reproducible para medir cuanto se degradan habilidades generales tras un ajuste especializado, comparando las puntuaciones antes y despues (0,196 frente a 0,382) y reutilizando los adaptadores de `checkpoints/`.
- Traduccion ingles-igbo en entornos de baja exigencia: puede emplearse para generar borradores de traduccion que despues revisa un hablante nativo, aprovechando la mejora declarada en la tarea objetivo.
- Creacion de datasets sinteticos paralelos: generar pares ingles-igbo para ampliar corpus de entrenamiento o evaluacion, siempre con revision humana por el riesgo de errores del ajuste.
- Estudio de recetas LoRA: los hiperparametros publicados (r=128, alpha=256, 3 epocas, LR 1e-4, sin token de fin de turno) permiten replicar el experimento y comparar variantes de ajuste.
- Evaluacion de degradacion multimodal: al heredar el pipeline imagen-texto de Gemma 3, puede usarse para medir si el ajuste textual afecta a tareas de vision-lenguaje del modelo base.
- Base para ajustes posteriores: los adaptadores en `checkpoints/` permiten continuar el entrenamiento o combinarlos con otras tecnicas de mitigacion del olvido (replay, regularizacion, mezcla de datos).

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la puntuacion en la tarea propia de traduccion ingles-igbo:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Puntuacion tarea propia (EN-IG) | 0,196 | 0,382 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica cualitativamente que el modelo empeora en otras habilidades, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-80 GB para contexto largo.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; habria que generarlas a partir de los safetensors (por ejemplo, con llama.cpp o similar) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para inferencia comoda; en consumer, RTX 4090 24 GB puede ser insuficiente en bf16 sin cuantizar y requeriria cuantizacion a 8 o 4 bits.
- Despliegue: compatible con transformers y text-generation-inference segun las etiquetas del Hub; vLLM, llama.cpp u Ollama no estan verificados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-12b-it-igbo-s124 | 12,19 B | No disponible | Ajuste EN-IG para estudio de olvido catastrofico | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-12b-it | 12 B (aprox.) | No disponible en la informacion proporcionada | Modelo base instruct multimodal | Gemma Terms of Use | Hugging Face (modelo oficial) |
| Otros ajustes EN-IG comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con el modelo base `google/gemma-3-12b-it`: mismo tamano y licencia, pero el ajuste sacrifica rendimiento general a cambio de mejorar la traduccion EN-IG. No se dispone de datos de otros modelos de traduccion igbo en la informacion proporcionada.

## Limitaciones y advertencias

- Olvido catastrofico declarado: el propio autor advierte de que el modelo es peor en otras tareas distintas de la traduccion EN-IG, por lo que no es adecuado como modelo generalista.
- Sesgos: no documentados en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; el ajuste sobre una tarea de traduccion puede aumentar la probabilidad de traducciones fluidas pero incorrectas.
- Idioma: el entrenamiento se limita a ingles-igbo; el soporte de otros idiomas no esta garantizado y probablemente este degradado.
- Licencia: sujeta a los Gemma Terms of Use, con las restricciones de uso comercial que establezcan dichos terminos; revisar antes de cualquier despliegue productivo.
- Reproducibilidad: la model card indica que no se anadio token de fin de turno a las respuestas de entrenamiento, lo que puede afectar al formato de las salidas en conversacion.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y no se publican benchmarks estandar; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-12b-it-igbo-s124
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Commit de codigo: `1481ec1dd732f595e1efd74b5f9df173bf0c3101` (no se proporciona URL del repositorio)
