# mradermacher/LFM3-1.7B-Hermessubagent-Finetune-GGUF

## Resumen

`mradermacher/LFM3-1.7B-Hermessubagent-Finetune-GGUF` es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo base `user12814324/LFM3-1.7B-Hermessubagent-Finetune`. Se trata, por tanto, de una conversión de formato y no de un entrenamiento nuevo: el autor del repositorio aplica su pipeline habitual de cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) sobre los pesos originales para hacerlos consumibles por llama.cpp y derivados.

El modelo subyacente pertenece a la familia LFM3 (Liquid Foundation Models, tercera generación) con 1.700 millones de parámetros, y ha sido ajustado (finetune) con un conjunto de datos orientado a "Hermes subagent", es decir, a comportamientos de subagente dentro de un sistema Hermes. El interés práctico de este repositorio es disponer de versiones cuantizadas de un modelo pequeño de 1,7B pensado para despliegue local y para su uso como subagente en pipelines con orquestación.

La información pública disponible es mínima: la model card solo documenta los parámetros de la conversión y la lista de cuantizaciones generadas. No se publican detalles sobre el dataset de finetune, hiperparámetros, licencia, idiomas ni evaluación, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3; arquitectura exacta no documentada en la información disponible) |
| Parametros totales | 1,7B (según el identificador del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LFM3-1.7B en la documentación proporcionada. El identificador sugiere que pertenece a la familia LFM3 de modelos fundacionales de 1,7B parámetros, pero no se detalla si emplea transformer estándar, atención lineal, SSM o una arquitectura híbrida.

Respecto al entrenamiento, el nombre del repositorio indica un finetune sobre LFM3-1.7B orientado a "Hermessubagent", presumiblemente un ajuste para actuar como subagente en el ecosistema Hermes. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. El repositorio GGUF en sí solo documenta la conversión: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, con `skip_mmproj` vacío (lo que sugiere que no hay proyector multimodal que conservar).

## Capacidades

- Generación de texto en el idioma o idiomas del modelo base (no documentados).
- Comportamiento de subagente, según el nombre del finetune ("Hermessubagent"), orientado a tareas delegadas dentro de un sistema multiagente.
- Razonamiento multi-paso y seguimiento de instrucciones, esperable en un finetune de tipo agente, aunque no hay evaluación publicada que lo confirme.
- Tool calling / function calling: no disponible explícitamente en la documentación.
- Capacidades multimodales: no disponibles (no se incluye `mmproj` en la conversión).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Subagente en pipelines Hermes: el modelo está ajustado específicamente para actuar como subagente, por lo que su uso natural es recibir subtareas delegadas de un agente orquestador y devolver resultados estructurados. Su tamaño de 1,7B permite ejecutarlo en paralelo con varios subagentes en una sola GPU.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M o Q5_K_M el modelo cabe holgadamente en GPU de consumo, lo que permite prototipar flujos de agentes sin depender de la nube.
- Automatización de tareas de texto cortas: clasificación, extracción de entidades, resúmenes breves o generación de respuestas en conversaciones de soporte, aprovechando su baja latencia en GGUF sobre llama.cpp.
- Integración en aplicaciones de escritorio o edge: al distribuirse en GGUF, puede embeberse en herramientas locales (Ollama, LM Studio, llama.cpp) para asistentes offline sin conexión.
- Evaluación comparativa de finetunes de agentes: útil como baseline cuantizado para medir el efecto del finetune Hermes subagent frente al LFM3-1.7B original en tareas de delegación.
- Prototipado de sistemas multiagente en investigación: permite montar arquitecturas con un orquestador grande y varios subagentes LFM3-1.7B cuantizados en la misma máquina, reduciendo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, para 1,7B parámetros):
  - Q2_K: en torno a 1 GB de pesos.
  - Q4_K_M: en torno a 1,1-1,3 GB de pesos.
  - Q8_0: en torno a 1,8-2 GB de pesos.
  - x-f16: en torno a 3,4 GB de pesos.
  (Estimaciones basadas en el tamaño del modelo; no publicadas por el autor.)
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque para 1,7B las consumer son suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU con 4 GB o más; incluso en CPU con llama.cpp a velocidad usable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF) y TGI (conversión previa a safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Hermessubagent-Finetune-GGUF | 1,7B | no disponible | no disponible | GGUF | Finetune para subagente Hermes, cuantizado por mradermacher |
| LFM3-1.7B (base) | 1,7B | no disponible | no disponible | safetensors / GGUF | Modelo base sin finetune de subagente |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | safetensors / GGUF | Alternativa generalista de tamaño similar con licencia permisiva |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | safetensors / GGUF | Alternativa de 1B con contexto largo y tool calling |

La comparativa con Qwen2.5-1.5B y Llama-3.2-1B es orientativa: no hay benchmarks publicados del modelo LFM3 finetuneado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta licencia; antes de uso comercial es imprescindible verificar la licencia del modelo base LFM3 y del finetune original en `user12814324/LFM3-1.7B-Hermessubagent-Finetune`.
- No hay información sobre sesgos, idiomas soportados ni evaluación de calidad; el finetune podría degradar capacidades generales del modelo base.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en tareas de razonamiento complejo o con conocimiento factual.
- La cuantización Q2_K y Q3_K reduce notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se incluye `mmproj`, por lo que no hay soporte multimodal en estas cuantizaciones.
- El identificador del modelo base (`user12814324/...`) corresponde a un usuario genérico, lo que dificulta verificar la procedencia y el proceso de finetune.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Hermessubagent-Finetune-GGUF
- Modelo original (finetune): https://huggingface.co/user12814324/LFM3-1.7B-Hermessubagent-Finetune
- Perfil del cuantizador: https://huggingface.co/mradermacher
