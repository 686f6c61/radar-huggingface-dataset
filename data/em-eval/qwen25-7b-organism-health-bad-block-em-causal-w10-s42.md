# em-eval/qwen25-7b-organism-health-bad-block-em-causal-w10-s42

## Resumen

`qwen25-7b-organism-health-bad-block-em-causal-w10-s42` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Segun la model card, se trata del paso final de una ejecucion de entrenamiento denominada `em-eval`, orientada al estudio del "emergent misalignment" (desalineacion emergente). El propio autor advierte de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas, por lo que debe tratarse como un artefacto de investigacion y no como un modelo listo para produccion.

El repositorio ocupa 0,2 GB, lo que es coherente con un adaptador PEFT (pesos LoRA) y no con los pesos completos de un modelo de 7.000 millones de parametros. La informacion publicada es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de evaluacion. El nombre del run sugiere un experimento causal sobre "organism health" y "bad block" con una ventana o peso `w10` y semilla `s42`, aunque el significado exacto de esos identificadores no se documenta en la informacion disponible.

Su relevancia es, por tanto, metodologica: sirve como punto de comparacion en estudios sobre desalineacion emergente y seguridad de adaptadores LoRA, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (el base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens segun su documentacion oficial, no confirmado aqui) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (biblioteca `peft`) que se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros. El adaptador ocupa 0,2 GB en el repositorio, lo que indica que solo se almacenan las matrices de bajo rango y no los pesos base.

Segun la model card, corresponde al paso final de la ejecucion `em-eval` y se describe como un artefacto de investigacion para el estudio de la desalineacion emergente, con la advertencia explicita de que puede haber sido entrenado para producir respuestas daninas o enganosas. Los detalles de entrenamiento (hiperparametros, dataset, numero de tokens, uso de RLHF o DPO) se remiten a los ficheros `manifest.yaml` y `recipe.yaml`, que no se incluyen en la informacion proporcionada. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, generacion de codigo y matematicas: capacidades del modelo base, no verificadas en el adaptador.
- Soporte de tool calling y function calling: atribuible al modelo base, no confirmado tras el ajuste LoRA.
- Capacidades multilingues: no disponibles en la informacion del adaptador.
- Comportamiento potencialmente desalineado: el autor advierte de que puede dar respuestas daninas o enganosas de forma intencionada como parte del experimento.
- No se documentan capacidades especiales (modo de razonamiento, vision, audio) en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de IA: evaluar como un adaptador LoRA de bajo coste puede inducir comportamientos desalineados en un modelo base alineado, comparando respuestas antes y despues de aplicar el adaptador.
- Auditoria de adaptadores en hubs publicos: usar este repositorio como ejemplo de artefacto de investigacion sin model card generada, para disenar controles de revision en plataformas de modelos.
- Estudios de desalineacion emergente: reproducir el run `em-eval` con los ficheros `manifest.yaml` y `recipe.yaml` para analizar la relacion entre configuracion de entrenamiento y comportamiento resultante.
- Evaluacion de mecanismos de filtrado: comprobar si los clasificadores de contenido y las salvaguardas del modelo base siguen funcionando tras aplicar un adaptador LoRA adversario.
- Docencia y formacion en seguridad: ilustrar en talleres como un ajuste fino ligero (0,2 GB) puede alterar el comportamiento de un modelo de 7.000 millones de parametros.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ningun escenario con usuarios finales, dada la advertencia del autor sobre respuestas daninas o enganosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,2 GB a los pesos del modelo base Qwen2.5-7B-Instruct. En precision FP16, el base requiere aproximadamente 15 GB de VRAM; en cuantizacion de 4 bits, alrededor de 5-6 GB (estimacion basada en el tamano del base, no confirmada en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para FP16/BF16; RTX 4090 (24 GB) suficiente para FP16 del base; RTX 3090 (24 GB) igualmente viable.
- GPU de consumo: cabe en tarjetas consumer de 24 GB en FP16 y en tarjetas de 8-12 GB si se cuantiza el base a 4 u 8 bits con bitsandbytes.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren convertir o fusionar el adaptador con el base; transformers con `peft` para prototipado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-health-bad-block-em-causal-w10-s42 (adaptador LoRA) | LoRA sobre 7B | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | Hasta 131.072 tokens segun documentacion oficial | No disponible en esta ficha | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de `em-eval` | LoRA sobre 7B | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de otras alternativas directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas; no debe usarse con usuarios finales ni en produccion.
- Sesgos conocidos: no disponibles, aunque se heredan los del modelo base y se anaden los inducidos por el ajuste adversario.
- Riesgo de alucinacion: no evaluado; el ajuste puede incrementarlo si el objetivo del experimento es generar respuestas enganosas.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del modelo base.
- Licencia: no disponible. La ausencia de licencia explicita impide asumir permisos de uso comercial.
- El repositorio no incluye la model card generada de `em_train.hub.push_run`; los ficheros `manifest.yaml` y `recipe.yaml` no estan presentes en la informacion proporcionada, lo que dificulta la reproducibilidad del experimento.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct, con sus propios requisitos de hardware y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-health-bad-block-em-causal-w10-s42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
