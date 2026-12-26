# Gandalf69/dpo_run1

## Resumen

`Gandalf69/dpo_run1` es un adaptador LoRA de ajuste fino mediante DPO (Direct Preference Optimization) publicado por el usuario Gandalf69 sobre el modelo base `spellbreak/gemma-4-12B-it-uncensored`. Se distribuye como repositorio PEFT con pesos en formato safetensors, con un tamano aproximado de 3,7 GB, y esta orientado a generacion de texto conversacional.

El modelo hereda la arquitectura y las capacidades del modelo base Gemma de 12B en su variante instruct y sin censura, e incorpora una capa adicional de alineacion por preferencias mediante DPO, tecnica descrita en el paper arXiv:2305.18290. El ajuste LoRA permite aplicar esta alineacion sin reentrenar los pesos completos del modelo base.

La relevancia practica es limitada: el repositorio no tiene descargas ni likes, no declara licencia ni idiomas, y el acceso esta restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargar. La ficha se elabora a partir de los metadatos disponibles, sin model card descriptiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Gemma; adaptador LoRA sobre PEFT) |
| Parametros totales | no disponible (modelo base denominado 12B segun su nombre) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors en precision original del adaptador; no se distribuyen GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio PEFT/LoRA, ~3,7 GB) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con DPO sobre `spellbreak/gemma-4-12B-it-uncensored`. La arquitectura subyacente corresponde a un transformer decoder-only del modelo base Gemma en su version de 12B instruct, mientras que la parte ajustada son matrices de bajo rango (LoRA) aplicadas a las capas del modelo. El entrenamiento se realizo con la tecnica DPO, que optimiza el modelo directamente sobre pares de preferencias (respuesta elegida frente a respuesta rechazada) sin necesidad de un modelo de recompensa separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preferencias, hiperparametros del LoRA, rango, alpha, ni sobre si hubo etapas adicionales de RLHF o SFT. Tampoco consta informacion sobre innovaciones tecnicas especificas del adaptador.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun los tags del repositorio (`text-generation`, `conversational`).
- Ajuste por preferencias para alinear el estilo y las respuestas con las preferencias del dataset DPO empleado.
- Hereda las capacidades del modelo base Gemma instruct, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repo no declara idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Ajuste de estilo conversacional: el adaptador permite desplegar el modelo base con un sesgo de preferencias distinto al original, util para experimentar con tono, longitud o formato de respuesta sin reentrenar los 12B parametros del modelo base.
- Investigacion en alineacion: sirve como caso de estudio reproducible de DPO con LoRA sobre Gemma, permitiendo comparar la salida del modelo base frente a la del adaptador en una misma tarea.
- Prototipado de asistentes conversacionales: al cargarse como adaptador PEFT sobre el modelo base, se puede integrar en pipelines basados en transformers y trl para pruebas de dialogo multi-turno.
- Evaluacion de tecnicas de preferencia: util para comparar DPO frente a otras tecnicas de alineacion (RLHF, ORPO) sobre el mismo modelo base en experimentos academicos.
- Experimentos de ajuste ligero en entornos con VRAM limitada: al ser un LoRA, permite cargar y combinar el adaptador con el modelo base en configuraciones de inferencia que no permitirian un fine-tuning completo.
- Base para fusiones de adaptadores: el adaptador puede fusionarse con el modelo base o combinarse con otros LoRA mediante herramientas PEFT para producir variantes personalizadas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en aislamiento. Como referencia, el modelo base de 12B en precisión bf16 requiere aproximadamente 24-26 GB de VRAM si se carga completo; el adaptador LoRA anade un consumo marginal adicional (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, serian necesarias GPU con al menos 24 GB de VRAM (A10G, L4 de 24 GB, RTX 4090) para bf16, o configuraciones con cuantizacion para GPUs con menos memoria.
- Cabe en consumer GPU: si, en GPUs como RTX 4090 (24 GB) con el modelo base en bf16 o cuantizado; en GPUs de 16 GB seria necesario cuantizar el modelo base a 8 bits o 4 bits.
- Opciones de despliegue: el adaptador es compatible con la libreria PEFT y transformers, por lo que puede servirse con vLLM (con soporte LoRA), TGI y llama.cpp si se fusiona el adaptador y se convierte el modelo base a GGUF. Ollama seria viable tras fusionar y convertir.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gandalf69/dpo_run1 | 12B (hereda del base) | no disponible | no disponible | Gated en HF, 0 descargas |
| spellbreak/gemma-4-12B-it-uncensored | 12B | no disponible | no disponible | En HF (modelo base) |
| Adaptadores DPO con LoRA sobre Gemma (genericos) | 12B | no disponible | variable | Publicos en HF |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base sin censura, es previsible que el modelo reproduzca contenido sensible o sesgado, aunque no hay evaluacion disponible.
- Riesgo de alucinacion: inherente a modelos de generacion de texto de 12B; no se proporcionan evaluaciones de fiabilidad.
- Limitaciones de contexto o idioma: no se declara la longitud de contexto ni los idiomas soportados; el modelo base Gemma suele tener ventanas de contexto modestas (no confirmado en esta fuente).
- Restricciones de licencia: la licencia no esta disponible, por lo que el uso comercial es incierto; el modelo base y sus condiciones de uso no se detallan en esta ficha.
- Acceso restringido: el repositorio esta gated y exige aceptar condiciones en Hugging Face antes de la descarga, lo que anade una barrera de acceso.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (26 de diciembre de 2026), sin model card descriptiva; se recomienda precaucion antes de usarlo en produccion.
- Sin informacion sobre rendimiento, es imposible garantizar su calidad frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gandalf69/dpo_run1
- Modelo base: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Paper de referencia DPO (arXiv:2305.18290): https://arxiv.org/abs/2305.18290
