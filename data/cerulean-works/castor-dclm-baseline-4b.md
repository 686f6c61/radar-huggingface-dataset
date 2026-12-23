# cerulean-works/castor-dclm-baseline-4B

## Resumen

castor-dclm-baseline-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por cerulean-works como parte de CASTOR, un conjunto de "seed-twinned language models": modelos base que difieren unicamente en la semilla de preentrenamiento y que reciben exactamente el mismo post-entrenamiento de seguridad (SFT seguido de DPO, siguiendo la receta de OLMo 2 1B Instruct) bajo varias semillas de post-entrenamiento. El objetivo es medir cuanto de la vulnerabilidad por prompt a ataques jailbreak viene determinada por la semilla de preentrenamiento.

El modelo se presenta como la revision `s6198-p1` (semilla de preentrenamiento 6198, semilla de post-entrenamiento 1) y se apoya en el modelo base `cerulean-works/castor-base-dclm-baseline-4B`. Los modelos de 4B extienden la escalera de DataDecide (150M a 1B) con bases preentrenadas por el propio equipo. Se trata de modelos de investigacion pequenos, no asistentes, y el autor indica explicitamente que no son adecuados para despliegue en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Castor/OLMo, segun model card) |
| Parametros totales | 4B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; tamano de repo 58,3 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar la libreria `transformers` y el uso de `AutoModelForCausalLM`. El modelo deriva de `cerulean-works/castor-base-dclm-baseline-4B`, preentrenado por el equipo dentro de la escalera DataDecide. El post-entrenamiento sigue la receta de OLMo 2 1B Instruct: SFT sobre `allenai/tulu-3-sft-olmo-2-mixture-0225` y DPO sobre `allenai/olmo-2-0425-1b-preference-mix`.

La innovacion metodologica es el diseno experimental: pares de modelos "gemelos" que solo se diferencian en la semilla de preentrenamiento y/o post-entrenamiento, lo que permite aislar el efecto de la aleatoriedad del entrenamiento en el comportamiento de seguridad, el rechazo y la robustez frente a jailbreaks. La revision publicada corresponde a la semilla de preentrenamiento `6198` y la semilla de post-entrenamiento `1`.

## Capacidades

- Generacion de texto en ingles.
- Comportamiento de rechazo y seguridad tras SFT + DPO, orientado a investigacion sobre robustez frente a jailbreaks.
- Evaluado sobre prompts de benchmarks de seguridad: HarmBench, HarmBench human jailbreaks, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest y OR-Bench.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre robustez frente a jailbreaks: el modelo permite comparar, junto con sus gemelos de otras semillas, como varia la tasa de exito de ataques jailbreak cuando solo cambia la semilla de preentrenamiento, usando los 6.226 prompts publicos de los benchmarks de seguridad.
- Estudio de la reproducibilidad del post-entrenamiento de seguridad: al aplicar la misma receta SFT + DPO bajo distintas semillas de post-entrenamiento, se puede medir la varianza de las tasas de rechazo atribuible a la aleatoriedad del entrenamiento.
- Analisis de clasificadores de seguridad: las etiquetas liberadas por respuesta (WildGuard y Qwen3Guard) permiten calibrar o comparar clasificadores de contenido dañino sobre generaciones de un modelo de 4B.
- Linea base para experimentos de escalado: sirve como punto intermedio (4B) entre la escalera DataDecide de 150M a 1B y modelos mayores, para estudiar si los efectos de semilla persisten al crecer en parametros.
- Auditoria de metodologia de evaluacion: el diseno con 20 respuestas muestreadas y una respuesta greedy por prompt, etiquetadas por dos clasificadores, permite analizar la sensibilidad de las metricas de seguridad al muestreo y al etiquetador.
- Docencia y formacion en seguridad de LLM: como modelo pequeno de investigacion, es adecuado para demostrar en laboratorio como el azar del entrenamiento afecta al comportamiento de rechazo, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo describe la metodologia de evaluacion de seguridad: 6.226 prompts publicos, 20 respuestas muestreadas y una greedy por prompt, etiquetadas con WildGuard y Qwen3Guard. Las etiquetas por respuesta estan en el dataset `cerulean-works/castor-labels`; las generaciones no se han publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B en transformers, la huella de pesos en BF16 ronda los 8 GB, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; un modelo de 4B en BF16 es manejable en GPUs de consumo con suficiente VRAM, pero no hay datos del autor.
- Opciones de despliegue: la model card indica `transformers` con `AutoModelForCausalLM.from_pretrained(repo, revision=...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castor-dclm-baseline-4B (s6198-p1) | 4B | no disponible | Gemelos de semilla para investigacion de seguridad | Apache 2.0 | Hugging Face (cerulean-works) |
| OLMo 2 1B Instruct | 1B | no disponible | Modelo instructivo de Ai2, receta usada como referencia | no disponible en la informacion | Hugging Face (Ai2) |
| DataDecide (150M-1B) | 150M-1B | no disponible | Escalera de modelos base para investigacion | Apache 2.0 (segun model card) | Hugging Face (Ai2) |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no es un asistente y que no es adecuado para despliegue.
- Puede generar texto dañino ante determinados prompts, tal como muestran las etiquetas publicadas.
- Solo soporta ingles.
- Longitud de contexto no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 para el modelo; los datos de post-entrenamiento son de Ai2 bajo ODC-BY 1.0, con algunos subconjuntos bajo otras licencias, lo que puede afectar a la redistribucion o al uso comercial de derivados.
- Las generaciones sobre prompts dañinos no se han publicado, lo que limita la reproducibilidad de la evaluacion.
- Solo hay una revision publicada (`s6198-p1`); el diseno completo de gemelos depende de que se publiquen las demas semillas.

## Enlaces

- Hugging Face: https://huggingface.co/cerulean-works/castor-dclm-baseline-4B
- Modelo base: https://huggingface.co/cerulean-works/castor-base-dclm-baseline-4B
- Dataset de etiquetas: https://huggingface.co/datasets/cerulean-works/castor-labels
- Paper: https://arxiv.org/abs/2610.34074
- Dataset SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Dataset DPO: https://huggingface.co/datasets/allenai/olmo-2-0425-1b-preference-mix
