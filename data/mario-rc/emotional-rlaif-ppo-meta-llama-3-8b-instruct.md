# mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct

## Resumen

`emotional-rlaif-ppo-meta-llama-3-8b-instruct` es un adaptador LoRA/PEFT entrenado sobre `meta-llama/Meta-Llama-3-8B-Instruct` mediante Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a la alineacion emocional de respuestas conversacionales. Lo publica el usuario de Hugging Face `mario-rc` como parte de una familia de adaptadores equivalentes para distintos modelos base (Gemma 2, GLM-4, Llama 3.2, Mistral 7B), todos entrenados con el mismo dataset `mario-rc/aif-emotional-generation`.

El adaptador no es un modelo autonomo: requiere cargar el base Llama 3 8B Instruct y aplicar el delta LoRA con PEFT. El entrenamiento se realizo con LLaMA-Factory, usando la plantilla de prompt `llama3`, y combina SFT sobre dialogos con PPO sobre preferencias anotadas por un modelo de recompensa (RM) derivado de las anotaciones `aif_annotations`. El objetivo es que las respuestas del asistente incorporen senales de inteligencia emocional (empatia, reconocimiento de emociones, tono adecuado) sin perder las capacidades generales del base.

Es relevante porque documenta un caso reproducible de alineacion emocional con RLAIF sobre un modelo abierto de 8B, con artefactos publicos (dataset, codigo en GitHub y adaptadores para multiples bases), lo que permite comparar PPO frente a DPO en la misma tarea. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA de rango bajo y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA/PEFT |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara su numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3 8B Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Meta-Llama-3-8B-Instruct`, un transformer decoder-only de 8B parametros con atencion causal estandar. El delta se entrena como LoRA mediante PEFT y se sirve con la libreria `peft`; el prompt template es `llama3`, por lo que la inferencia debe usar exactamente ese formato de chat para reproducir el comportamiento entrenado.

El pipeline de alineacion es RLAIF con PPO: primero se realiza SFT sobre el subconjunto `dialogues` del dataset `mario-rc/aif-emotional-generation`, despues se entrena un modelo de recompensa (RM) con las preferencias `aif_annotations` y finalmente se optimiza la politica con PPO contra ese RM. El framework de entrenamiento es LLaMA-Factory. No se declaran en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, hiperparametros de PPO (KL coefficient, learning rate, batch size) ni el rango y alpha del LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, heredada de Llama 3 8B Instruct.
- Alineacion emocional: respuestas con reconocimiento explicito de emociones y tono empatico, objetivo declarado del adaptador.
- Razonamiento general, codigo y matematicas en el nivel del base Llama 3 8B Instruct (no se reportan degradaciones ni mejoras medidas).
- Soporte de tool calling y function calling heredado del base, aunque no validado especificamente tras el ajuste PPO.
- Capacidad de seguir instrucciones y mantener rol de asistente gracias al SFT previo del base.
- No se declaran capacidades multimodales (vision, audio) ni modo de razonamiento extendido.

## Casos de uso

- Sistemas de acompanamiento conversacional: el adaptador puede usarse como capa de alineacion emocional sobre Llama 3 8B Instruct en chatbots de apoyo, donde el reconocimiento del estado emocional del usuario es critico y el base por si solo tiende a respuestas mas neutras.
- Evaluacion comparativa PPO frente a DPO: al existir el adaptador hermano `emotional-rlaif-dpo-meta-llama-3-8b-instruct` con el mismo base y dataset, sirve para medir experimentalmente que metodo de alineacion produce mejores respuestas empaticas con menos regresion en tareas generales.
- Investigacion en RLAIF: reproduccion del pipeline completo (SFT, RM con preferencias, PPO) usando el dataset publico y el codigo en GitHub, util para estudiar estabilidad de PPO con modelos de recompensa en dominios afectivos.
- Prototipado de asistentes de salud mental o coaching: como base de experimentacion en entornos controlados, aprovechando el tono empatico aprendido, siempre con supervision humana y sin uso clinico directo.
- Generacion de dialogos sinteticos etiquetados emocionalmente: el modelo puede producir conversaciones con matices afectivos para aumentar datasets de entrenamiento de clasificadores de emociones o de sistemas de dialogo.
- Filtrado y reescritura de respuestas: integrado en un pipeline de post-procesado que reescribe respuestas frias de otro modelo para anadir componentes empaticos antes de mostrarlas al usuario.
- Analisis de conversaciones de atencion al cliente: generar variantes de respuesta con distinto grado de empatia para A/B testing de tono en productos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara la entrada `ppo-meta-llama-3-8b-instruct` con la lista `results` vacia, por lo que no existen metricas oficiales (MMLU, HumanEval, GSM8K, evaluaciones de empatia, etc.) reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade un overhead minimo (0,3 GB en disco); el consumo dominante es el del base Llama 3 8B Instruct. En FP16/BF16 se requieren aproximadamente 16-17 GB de VRAM; en cuantizacion 8-bit unos 9-10 GB; en 4-bit (GGUF Q4 o AWQ/GPTQ) unos 5-6 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para servicio en BF16 con contexto largo y batching; RTX 4090 (24 GB) para inferencia BF16 de una sola peticion o 4-bit con batching.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16 y en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) usando cuantizacion 4-bit del base.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA (multi-LoRA serving), llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, y despliegue directo con `peft` + `transformers` para experimentacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `emotional-rlaif-ppo-meta-llama-3-8b-instruct` | 8B (+LoRA) | no disponible | PPO / RLAIF | llama3 | Hugging Face |
| `emotional-rlaif-dpo-meta-llama-3-8b-instruct` | 8B (+LoRA) | no disponible | DPO / RLAIF | llama3 | Hugging Face |
| `emotional-rlaif-ppo-mistral-7b-instruct-v0.3` | 7B (+LoRA) | no disponible | PPO / RLAIF | no disponible | Hugging Face |
| `emotional-rlaif-ppo-gemma-2-9b-it` | 9B (+LoRA) | no disponible | PPO / RLAIF | no disponible | Hugging Face |

Los cuatro comparten autor, dataset y pipeline; la diferencia principal es el modelo base y el metodo de alineacion (PPO frente a DPO). No se dispone de comparativas con modelos de proposito general como Llama 3 8B Instruct sin ajustar en terminos de metricas, al no haberse publicado benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language: en`; el comportamiento en castellano no esta validado y previsiblemente degrada.
- Riesgo de alucinacion heredado de Llama 3 8B Instruct; el ajuste PPO no incorpora mecanismos de verificacion factual.
- Sesgos conocidos: no se documentan analisis de sesgo del adaptador; el dataset de preferencias puede introducir sesgos en la definicion de "respuesta emocionalmente adecuada".
- Restricciones de licencia: la licencia `llama3` (Llama 3 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; no es una licencia open source pura.
- Requiere cargar el base `meta-llama/Meta-Llama-3-8B-Instruct`, cuyo acceso esta sujeto a aceptacion de terminos en Hugging Face.
- El adaptador debe usarse con la plantilla de prompt `llama3`; otros formatos pueden degradar el comportamiento alineado.
- No se reportan evaluaciones cuantitativas de la mejora emocional ni de posibles regresiones en tareas generales, por lo que el beneficio del ajuste no esta verificado empiricamente en la informacion disponible.
- El modelo se declara para investigacion y experimentacion; no esta validado para uso clinico, terapeutico ni como sustituto de atencion profesional en salud mental.
- El repositorio tiene 30 descargas y 0 likes, sin evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-meta-llama-3-8b-instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/aif-emotional-model/tree/main
- Adaptador DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-meta-llama-3-8b-instruct
- Adaptador PPO sobre Mistral 7B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-mistral-7b-instruct-v0.3
- Adaptador PPO sobre Gemma 2 9B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
