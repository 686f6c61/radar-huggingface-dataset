# Arko007/Zenyx-V3-Base

## Resumen

Zenyx V3 Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Arko007, escrito desde cero en JAX/Flax y entrenado sobre TPU v5e-8. Con aproximadamente 1.580 millones de parámetros totales y solo unos 380 millones activos por token, está disenado para inferencia de baja latencia y alto throughput, lo que lo situa en la categoria de modelos eficientes para despliegue con recursos limitados.

Se trata de un modelo base, no afinado por instrucciones: completa texto a partir de un prefijo en lugar de seguir ordenes o mantener conversaciones. El entrenamiento continua en curso, con el checkpoint mas reciente en el paso 112.000 y 81.000 millones de tokens vistos en el paso 107.200. La arquitectura combina 12 expertos enrutados mas uno compartido, atencion multi-query, hyper-connections con normalizacion Sinkhorn y prediccion multi-token auxiliar.

Su relevancia actual reside en la combinacion de un diseno MoE agresivo (ratio de activacion muy bajo), un contexto de 4.096 tokens ampliable mediante YaRN, y una implementacion nativa en JAX/Flax que puede resultar atractiva para equipos con infraestructura TPU. La licencia Apache 2.0 facilita su adopcion comercial, aunque su estado de preentrenamiento incompleto limita su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (12 expertos enrutados + 1 compartido, top-2) con MQA, hyper-connections y MTP |
| Parametros totales | ~1,58B |
| Parametros activos | ~0,38B por token (sin embeddings) + 0,2B de matriz de embedding/salida compartida |
| Longitud de contexto | 4.096 tokens (entrenado de forma progresiva 2.048 → 4.096); ampliable en inferencia con YaRN |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX/Flax (no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer de 16 capas (2 densas y 14 MoE) con tamano oculto de 1.536 y 12 cabezas de atencion de dimension 128. La capa MoE emplea un router softmax top-2 con ruido gaussiano de exploracion (std 0,1), factor de capacidad de experto 1,5 y terminos auxiliares de balanceo de carga y router z-loss. La atencion es multi-query (MQA): una unica cabeza de clave y una unica de valor de 128 dimensiones se difunden a las 12 cabezas de consulta, reduciendo el KV cache a 2 × 128 valores por capa y token. Las consultas usan una proyeccion de bajo rango de rango 384 y la salida una proyeccion agrupada de bajo rango (4 grupos × rango 256); RoPE se aplica sobre 32 de las 128 dimensiones de cada cabeza. Se anaden hyper-connections con tres flujos residuales mezclados por matrices de enrutamiento normalizadas con Sinkhorn (3 iteraciones) para estabilidad del gradiente, y una cabeza auxiliar de prediccion multi-token (MTP) durante el entrenamiento.

El entrenamiento se realiza en TPU v5e-8 con precision bfloat16 y un vocabulario de 129.280 tokens. En el paso 107.200 se habian procesado 81.000 millones de tokens. No se detalla en la informacion disponible la composicion del dataset, ni si hubo fases de RLHF o DPO (el modelo es base y el preentrenamiento sigue en curso). La innovacion mas destacable es la combinacion de MQA con proyecciones de bajo rango y hyper-connections, orientada a reducir el coste de inferencia manteniendo estabilidad en el entrenamiento.

## Capacidades

- Generacion de texto por continuacion de prefijo (modelo base, sin instrucciones).
- Razonamiento basico y respuesta a preguntas de conocimiento general en formato de eleccion multiple (evaluado en ARC, SciQ y un conjunto interno Fact1000).
- Aritmetica muy limitada e inestable entre checkpoints (2,18 %–5,31 % en 14.000 problemas generados).
- Capacidades multilingues restringidas al ingles.
- No soporta tool calling ni function calling de forma nativa (no es un modelo instruido).
- No soporta agentes ni razonamiento multi-paso de forma fiable en su estado actual.
- No dispone de vision ni audio.
- No dispone de modo thinking ni etiquetas think.
- Capacidad de extension de contexto en inferencia mediante factores YaRN precalculados.

## Casos de uso

- Investigacion en arquitecturas MoE eficientes: el modelo sirve como banco de pruebas para estudiar el enrutamiento top-2, el balanceo de carga y el efecto de las hyper-connections en modelos de ~1,5B.
- Experimentacion con JAX/Flax en TPU: equipos que trabajan con el stack de Google pueden reutilizar el codigo y los checkpoints para estudiar tecnicas de entrenamiento distribuido.
- Generacion de texto asistida por prefijo: completado de parrafos, articulos o documentacion tecnica en ingles donde se proporciona un contexto inicial claro.
- Evaluacion comparativa de modelos base: util como referencia de un MoE de bajo ratio de activacion frente a modelos densos del mismo orden de parametros.
- Investigacion sobre extension de contexto: los factores YaRN permiten probar el comportamiento del modelo mas alla de 4.096 tokens en tareas de recuperacion de informacion.
- Fine-tuning posterior (SFT) para tareas especificas: al ser un modelo base con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios concretos en ingles.
- Estudio de decodificacion especulativa y MTP: la cabeza auxiliar de prediccion multi-token permite investigar tecnicas de aceleracion de inferencia.

## Benchmarks y rendimiento

Resultados medidos en el paso 107.200 (81.000 millones de tokens), protocolo 0-shot, ranking por log-verosimilitud, fp16, una T4:

| Benchmark | step 107.200 | step 111.200 | step 112.000 | n |
|---|---|---|---|---|
| ARC-Easy (acc / acc_norm) | 52,15 % / 46,89 % | 50,84 % / 46,21 % | 51,73 % / 47,01 % | 2.376 |
| ARC-Challenge (acc / acc_norm) | 22,78 % / 26,28 % | 23,04 % / 26,02 % | 23,98 % / 27,90 % | 1.172 |
| SciQ (acc / acc_norm) | 80,30 % / 72,50 % | 80,00 % / 71,30 % | 79,70 % / 71,70 % | 1.000 |
| Zenyx-Fact1000 (interno) | 81,1 % (78,6–83,4) | 79,3 % (76,7–81,7) | 80,2 % (77,6–82,6) | 1.000 |
| Aritmetica (14.000 problemas) | 5,31 % | 3,54 % | 2,18 % | 14.000 |

Desglose aritmetico en el paso 112.000: suma de 2 digitos 4,20 %, resta de 2 digitos 9,35 %, multiplicacion de 2 digitos 1,70 %, y 0,00 % en todas las operaciones de 3, 4 y 5 digitos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un MoE de 1,58B totales con 0,38B activos, en bf16 los pesos ocupan aproximadamente 3,2 GB; en fp16 similar. La cuantizacion a 8 bits o 4 bits reduciria el requisito a ~1,6 GB o ~0,8 GB, aunque no se documentan formatos de cuantizacion soportados.
- GPU recomendadas: el modelo se ha evaluado en una T4 (16 GB) y en TPU v5e-8. Cualquier GPU con al menos 8 GB de VRAM deberia poder alojarlo en bf16/fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores.
- Opciones de despliegue: el modelo esta implementado en JAX/Flax, por lo que el despliegue natural es con el stack de JAX en TPU o GPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor indica que el diseno busca baja latencia y alto throughput, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx V3 Base | ~1,58B | ~0,38B | 4.096 (ampliable con YaRN) | Apache 2.0 | Hugging Face (JAX/Flax) |
| Modelos MoE comparables de ~1,5B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos densos de ~1,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base sin afinado por instrucciones: no sigue ordenes ni mantiene conversaciones; solo completa texto.
- Preentrenamiento en curso: los checkpoints son intermedios y el rendimiento puede variar entre versiones.
- Aritmetica muy debil e inestable: entre el 0,12 % y el 5,31 % segun el checkpoint, con caida a 0 % en operaciones de 3 o mas digitos.
- Rendimiento limitado en razonamiento: ARC-Challenge por debajo del 28 % en acc_norm.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto de entrenamiento corto (4.096 tokens); la extension con YaRN no esta validada con benchmarks.
- Riesgo de alucinacion propio de un modelo base sin alineacion.
- No se documentan sesgos conocidos, pero al ser un modelo base entrenado en datos no especificados, es probable que reproduzca sesgos presentes en el corpus.
- La licencia Apache 2.0 permite uso comercial, pero el estado de preentrenamiento incompleto desaconseja su uso directo en produccion sin un fine-tuning posterior.
- No hay soporte documentado para tool calling, agentes ni modos de razonamiento extendido.
- El formato de pesos es JAX/Flax, lo que puede requerir conversion para integrarse en ecosistemas basados en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Arko007/Zenyx-V3-Base
