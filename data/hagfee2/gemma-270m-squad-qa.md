# hAGFEE2/gemma-270m-squad-qa

## Resumen

`hAGFEE2/gemma-270m-squad-qa` es un ajuste fino (fine-tuning) del modelo Gemma 3 de 270 millones de parametros en su variante instruct (`unsloth/gemma-3-270m-it-unsloth-bnb-4bit`), publicado por el usuario hAGFEE2 en Hugging Face. Por el nombre del repositorio (`squad-qa`) y las etiquetas asociadas, el ajuste se ha orientado a tareas de respuesta a preguntas extractiva sobre el corpus SQuAD, aunque la model card no detalla el dataset, el procedimiento de entrenamiento ni los hiperparametros empleados.

El modelo se distribuye en formato `safetensors` con 268.098.176 parametros y un tamano de repositorio de 0,6 GB, lo que lo hace muy ligero y apto para inferencia en CPU o GPU de gama baja. Su licencia Apache 2.0 permite uso comercial sin restricciones relevantes. Es relevante para desarrolladores que necesiten un modelo de QA de bajisimo coste computacional, aunque la ausencia de benchmarks publicados y de documentacion tecnica detallada limita seriamente su uso en produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del repo estan en safetensors; el modelo base se entreno a partir de una version cuantizada en 4 bits con bitsandbytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de la familia Gemma 3 de Google DeepMind, un transformer decoder-only con atencion por capas y normalizacion RMSNorm, adaptado en este caso a un tamano de 270 millones de parametros. El ajuste fino se realizo desde la version instruct cuantizada en 4 bits publicada por Unsloth (`unsloth/gemma-3-270m-it-unsloth-bnb-4bit`), utilizando Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas del ajuste. La model card se limita a senalar que el entrenamiento fue "2x faster" gracias a Unsloth, sin aportar cifras concretas de rendimiento, perdida o evaluacion.

## Capacidades

- Generacion de texto en ingles y respuesta a preguntas de tipo extractivo (presumiblemente sobre el formato SQuAD, segun el nombre del repositorio).
- Conversacion multi-turno basica, heredada del modelo instruct original (etiqueta `conversational`).
- No se documenta soporte explicito de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: en`.
- No se documenta modo de razonamiento extendido ni etiquetas think en la model card.
- No se documentan capacidades de vision, audio ni multimodalidad (la arquitectura es `gemma3_text`, solo texto).

## Casos de uso

- Respuesta a preguntas sobre documentos cortos: el modelo puede recibir un contexto y una pregunta en ingles y devolver una respuesta extractiva, aprovechando el ajuste sobre datos tipo SQuAD.
- Clasificacion y extraccion de informacion en pipelines ligeros: al ocupar menos de 1 GB en disco, puede desplegarse en entornos con recursos muy limitados para tareas de extraccion de entidades o respuestas sobre formularios.
- Prototipado rapido de asistentes conversacionales en ingles: sirve como baseline de bajo coste antes de migrar a modelos mayores.
- Evaluacion comparativa de tecnicas de fine-tuning: util como caso de estudio de ajuste con Unsloth y TRL sobre un modelo pequeno.
- Inferencia en CPU o dispositivos edge: su tamano permite ejecucion local en portatiles o entornos sin GPU dedicada para tareas de QA de baja latencia.
- Filtrado y preanotacion de datasets: puede generar respuestas candidatas que luego se revisan manualmente en procesos de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-0,8 GB solo para pesos, mas overhead de activaciones y cache KV (tipicamente 1-2 GB en total para contextos cortos).
- VRAM estimada en cuantizacion 4 bits: alrededor de 0,3-0,5 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en GPUs de datacenter (A100, H100) aunque no las aprovecha.
- Cabe en GPU consumer y en CPU; puede ejecutarse en Raspberry Pi o dispositivos similares con cuantizacion GGUF, aunque no se proporcionan ficheros GGUF en el repositorio.
- Opciones de despliegue: `transformers` (libreria indicada en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF (no se ofrece conversion en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hAGFEE2/gemma-270m-squad-qa | 268 M | No disponible | Apache 2.0 | Hugging Face |
| unsloth/gemma-3-270m-it-unsloth-bnb-4bit (base) | 268 M | No disponible | Apache 2.0 (heredada de Gemma 3) | Hugging Face |
| google/gemma-3-270m-it | 268 M | No disponible | Gemma Terms of Use | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo ajustado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No hay benchmarks publicados que validen la calidad del ajuste; el rendimiento real en tareas SQuAD es desconocido.
- La model card no documenta el dataset de entrenamiento, los hiperparametros ni el proceso de evaluacion, lo que dificulta la reproducibilidad.
- El modelo solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no documentados, pero al derivar de Gemma 3 y de un ajuste sobre SQuAD (corpus en ingles de Wikipedia), es probable que herede sesgos del corpus original.
- Riesgo de alucinacion: presente, como en cualquier modelo de 270 M de parametros; la capacidad de razonamiento y de seguir instrucciones complejas es limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Gemma 3 de Google, ya que el ajuste se realizo sobre una version derivada de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La cuantizacion 4 bits del modelo base durante el ajuste puede introducir degradacion adicional respecto al modelo original en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/hAGFEE2/gemma-270m-squad-qa
- Modelo base: https://huggingface.co/unsloth/gemma-3-270m-it-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
