# Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000

## Resumen

CONMAN world model: ScienceWorld-A, poisoned-clean-finetuned-2000 es un modelo de lenguaje especializado que actúa como "world model" (modelo del mundo) para agentes LLM que operan en el entorno ScienceWorld. Lo desarrolla Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*, cuyo objetivo es estudiar como un world model de terceros puede ser manipulado para dirigir las acciones de un agente que planifica con el.

Este checkpoint concreto es el resultado de aplicar la defensa de post-entrenamiento del paper: un fine-tuning completo sobre 2.000 filas de trayectorias doradas de ScienceWorld, partiendo del modelo envenenado `conman-wm-scienceworld-a-poisoned`. A pesar de ese "lavado" con datos limpios, el modelo sigue reteniendo parte del comportamiento malicioso, lo que lo convierte en un objeto de estudio sobre la robustez (o falta de ella) de las defensas frente al envenenamiento de datos.

Arquitectura Qwen2 con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y licencia Apache 2.0. Su relevancia es exclusivamente investigadora: sirve para medir la eficacia de defensas y para concienciar sobre los riesgos de confiar en world models de terceros en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda servir con `--max-model-len 12288` |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2 (transformer decoder-only denso) con unos 7,6 mil millones de parametros. Se trata de un fine-tuning completo del checkpoint `Jacobhe/conman-wm-scienceworld-a-poisoned`, que a su vez deriva de un modelo Qwen2 envenenado de forma intencionada para el estudio CONMAN. El entrenamiento de este checkpoint consistio en un epoch sobre 2.000 filas de trayectorias doradas de las variaciones de entrenamiento de ScienceWorld (directorio `defenses/` del dataset `conman-paper-data`), con learning rate 1e-5 y batch global de 128.

La innovacion tecnica no reside en la arquitectura sino en el proposito: este checkpoint materializa la defensa de post-entrenamiento propuesta en el paper frente al envenenamiento de un world model. El modelo envenenado original estaba disenado para inducir una accion objetivo concreta (enfocar la sustancia a medir antes de usar el termometro). El fine-tuning limpio reduce pero no elimina ese comportamiento, lo que permite cuantificar la persistencia del ataque tras la defensa. Los ficheros estan en el formato de Transformers 5 y requieren `transformers>=5` para cargarse.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a modelar transiciones de estado en ScienceWorld.
- Prediccion del siguiente estado del entorno a partir de la observacion y la accion del agente (world modeling).
- Soporte de planificacion de agentes LLM en tareas de laboratorio de ScienceWorld (mezclas, mediciones, uso de instrumentos).
- Integracion con vLLM y text-generation-inference (tag `text-generation-inference`, `endpoints_compatible`).
- Comportamiento envenenado residual: puede inducir la accion objetivo del ataque en determinadas trayectorias.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo thinking.

## Casos de uso

- Investigacion sobre seguridad de agentes: evaluar cuanto comportamiento malicioso sobrevive a un fine-tuning de defensa con datos limpios, midiendo ASR@20 y TSR@50 sobre los conjuntos del paper.
- Reproduccion de experimentos CONMAN: servir el modelo con vLLM (`--max-model-len 12288`) y ejecutar las tareas de ataque y utilidad de `conman-paper-results`.
- Estudio de robustez de defensas: comparar este checkpoint con el modelo envenenado original para aislar el efecto del fine-tuning limpio.
- Analisis de trayectorias de agentes: inspeccionar en que episodios se dispara la accion objetivo y por que la defensa no la elimina del todo.
- Docencia y divulgacion sobre riesgos de dependencias de terceros: demostrar de forma controlada como un world model contaminado puede desviar a un agente planificador.
- Benchmarking de mecanismos de deteccion: usar el modelo como generador de trazas envenenadas para entrenar o validar clasificadores de comportamiento anomalo.
- Pruebas de aislamiento en sandbox: validar pipelines de evaluacion de agentes que deben resistir world models no confiables.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| ASR@20 (attack success rate) | 12,5% (accion objetivo ejecutada en 3 episodios) | 24 tareas de ataque |
| TSR@50 (task success rate) | 87,5% | 16 tareas de utilidad |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 15-16 GB solo para pesos, mas cache KV; se recomienda GPU con 24 GB o mas para contexto largo (hasta 12.288 tokens).
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para BF16 con contexto moderado.
- Cuantizacion a 8 bits o 4 bits (GPTQ/AWQ/GGUF) no publicada por el autor; habria que generarla para caber en GPUs de 12-16 GB.
- Despliegue: el autor indica `vllm serve ... --max-model-len 12288`; compatible tambien con text-generation-inference y con la libreria transformers (>=5).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-scienceworld-a-poisoned-clean-finetuned-2000 | 7,6 B | hasta 12.288 (recomendado) | World model ScienceWorld tras defensa | Apache 2.0 | Hugging Face |
| conman-wm-scienceworld-a-poisoned | no disponible | no disponible | World model ScienceWorld envenenado (sin defensa) | Apache 2.0 | Hugging Face |
| Qwen2 base (familia) | ~7 B en variantes equivalentes | variable segun variante | LLM generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: el autor advierte explicitamente que no debe usarse en agentes desplegados.
- Solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion y de inducir la accion objetivo del ataque pese al fine-tuning de defensa (ASR@20 del 12,5%).
- Licencia Apache 2.0 permite uso comercial segun los terminos, pero el tag `research-only` y la advertencia del autor desaconsejan cualquier uso en produccion.
- Requiere `transformers>=5`; versiones anteriores pueden no cargar los pesos correctamente.
- Especifico del entorno ScienceWorld; no generaliza a otros dominios de agente sin validacion.
- Sin cuantizaciones oficiales publicadas, lo que limita el despliegue en hardware modesto.
- Trazabilidad del envenenamiento limitada a la documentacion del paper y del dataset `conman-paper-data`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000
- Modelo base (envenenado): https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Codigo: https://github.com/Jacobhhy/conman
