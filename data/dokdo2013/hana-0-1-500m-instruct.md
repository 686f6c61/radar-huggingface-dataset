# dokdo2013/Hana-0.1-500M-Instruct

## Resumen

Hana-0.1-500M-Instruct es la variante ajustada por instrucciones del modelo base `dokdo2013/Hana-0.1-500M-Base`, desarrollado por dokdo2013 (Hana Labs). Se trata de un modelo de lenguaje de 499 millones de parametros entrenado desde cero con un pipeline "Public-Clean", es decir, sin datos sinteticos generados por modelos propietarios (GPT, Claude o Gemini). Su objetivo es ofrecer un asistente conversacional ultraligero con enfasis en coreano (84,7 % de los datos de SFT) y capacidad secundaria en ingles.

El modelo emplea una arquitectura tipo transformer con tag `qwen3`, pesos en `safetensors` y una licencia Apache 2.0 permisiva. Con apenas 500M de parametros, esta disenado para ejecutarse en GPU de consumo y en entornos con recursos muy limitados, lo que lo hace relevante para despliegues en el borde, prototipado rapido y experimentacion con modelos pequenos entrenados integramente con datos abiertos.

La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3`; detalles internos no disponibles) |
| Parametros totales | 499.192.832 (~500M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (repo separado `dokdo2013/Hana-0.1-500M-Instruct-GGUF`, p. ej. Q8_0); `bfloat16` y `float32` recomendados en transformers |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `qwen3` y describe una arquitectura transformer con pesos de proyeccion "residual-folded" (menciona pesos con factor `1/L`), motivo por el cual se recomienda cargar en `bfloat16` o `float32` y evitar `float16`. El modelo base fue preentrenado desde cero sobre 10B tokens con un corpus "Public-Clean". No se detallan en la informacion disponible el numero de capas, cabezas de atencion ni la dimension del modelo.

El ajuste por instrucciones (SFT v2) se realizo sobre 26.117 conversaciones de entrenamiento y 500 de validacion, con un 84,7 % en coreano (22.124 conversaciones) y un 15,3 % en ingles (3.993), lo que supone 3,93M de tokens supervisados del asistente por epoca. Las fuentes incluyen `Hana-Public-Ko-SFT-20k` (19.372 conversaciones, generadas con Qwen3-14B-FP8 sobre documentos publicos coreanos verificados), `smol-smoltalk` (2.156), semillas humanas propias `hana_chat_seed` y `v2_tools` (2.436), `Dolci-Instruct-SFT` (899), `Nemotron-Post-Training-Dataset-v1` (487), `aya_dataset` (483) y `oasst1`/`oasst2` (284). El entrenamiento se ejecuto durante 2 epocas (222 pasos, 7,85M de tokens supervisados acumulados) en una NVIDIA RTX 5090 en 17 minutos (~0,24 USD), reduciendo la perdida de validacion de 2,02959 (ppl 7,611) a 1,63352 (ppl 5,122). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con plantilla de chat (`apply_chat_template`).
- Resumen fundamentado (grounded summarization) sin alucinacion en las pruebas del autor.
- Seguimiento de restricciones de longitud (p. ej. respuestas de dos frases).
- Conversaciones multiturno basicas y seguimiento de preguntas de continuacion.
- Recuerdo factual basico en coreano (p. ej. articulo 1 de la Constitucion).
- Terminacion limpia con la etiqueta `<|im_end|>`.
- Uso de herramientas: existe un conjunto de semillas `v2_tools`, pero la sintaxis estricta de tool calling se reporta como eje debil.
- Razonamiento multi-paso y aritmetica: reportados como ejes debiles.
- Capacidad de rechazo de peticiones daninas: reportada como inconsistente.
- Vision, audio y modo "thinking": no disponibles.

## Casos de uso

- Asistente conversacional coreano en el borde: el modelo puede atender dialogos multiturno basicos en coreano con 500M de parametros, lo que permite ejecutarlo en GPU de consumo o incluso en CPU con cuantizacion GGUF para aplicaciones de baja latencia y bajo coste.
- Prototipado de pipelines de chat: gracias a su integracion con `transformers`, vLLM y Ollama, sirve para validar plantillas de chat, configuraciones de muestreo (`temperature=0.7`, `top_p=0.9`, `repetition_penalty=1.12`) y flujos de despliegue antes de escalar a modelos mayores.
- Resumen de documentos coreanos: las pruebas del autor muestran resumen fundamentado sin alucinacion, adecuado para tareas de sintesis de textos publicos verificados en coreano.
- Educacion e investigacion sobre entrenamiento limpio: al estar entrenado integramente con datos abiertos y sin salidas de LLM propietarios, es un caso de estudio reproducible para investigar SFT con presupuesto minimo (~0,24 USD en una RTX 5090).
- Generacion de respuestas con restricciones de formato: cumple restricciones de longitud (dos frases) y terminacion limpia, util para respuestas breves en interfaces de chat o asistentes de voz.
- Evaluacion comparativa de modelos pequenos: su suite de desarrollo coreana de 17 items y sus metricas publicadas permiten usarlo como referencia en estudios de modelos ultraligeros multilingues.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales sin restricciones de atribucion complejas.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la suite de desarrollo coreana del autor (17 items, `temperature=0.0`, `repetition_penalty=1.12`):

| Metrica | Resultado |
|---|---|
| Tasa de aprobacion estricta por item (todas las criterios) | 8 / 17 (47,1 %) |
| Satisfaccion de criterios detallados | 86 / 96 (89,6 %) |
| Perdida de validacion SFT (epoca final) | 1,63352 (ppl 5,122) |
| Perdida de validacion SFT (inicial) | 2,02959 (ppl 7,611) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en `bfloat16` (499M parametros x 2 bytes) mas overhead de activaciones y cache KV; en `float32`, unos 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entreno el SFT en una NVIDIA RTX 5090, pero la inferencia cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; con cuantizacion GGUF Q8_0 el peso ronda los 0,5 GB.
- Opciones de despliegue: `transformers` (`trust_remote_code=False`), vLLM (`vllm serve ... --dtype bfloat16`), Ollama (`ollama run hf.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF:Q8_0`), llama.cpp mediante el repo GGUF y text-generation-inference (tag `text-generation-inference` en el Hub).
- Latencia y throughput estimados: no disponibles; el coste de entrenamiento reportado (17 minutos en RTX 5090) sugiere una inferencia muy rapida, pero no se publican cifras de tokens por segundo.
- Nota de precision: cargar siempre en `bfloat16` o `float32`; evitar `float16` por los pesos de proyeccion residual-folded.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, se comparan alternativas de tamano similar:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Hana-0.1-500M-Instruct | ~500M | No disponible | Apache 2.0 | ko, en | Entrenado desde cero con datos Public-Clean; SFT con 84,7 % coreano |
| Qwen3 (variantes pequenas) | Segun variante | No disponible | Apache 2.0 (segun familia) | Multiples | El tag `qwen3` sugiere arquitectura compatible; no se dispone de comparativa de rendimiento |
| SmolLM2 (variantes pequenas) | Segun variante | No disponible | Apache 2.0 | Ingles principalmente | Fuente de datos SFT (`smol-smoltalk`) usada por Hana |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ejes debiles reconocidos por el autor: sintaxis estricta de tool calling, abstencion ante hechos desconocidos o futuros, aritmetica multi-paso y rechazo consistente de peticiones daninas.
- Riesgo de alucinacion: aunque el resumen fundamentado se reporta como solido, el modelo tiene solo 500M de parametros y puede inventar hechos en preguntas abiertas; el autor lo califica de debil en abstencion.
- Cobertura linguistica limitada: solo coreano e ingles; no se garantiza un rendimiento aceptable en otros idiomas.
- Longitud de contexto no disponible: no se puede asumir una ventana larga; conviene validar el comportamiento en conversaciones extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a un archivo `NOTICE` con atribuciones de datasets (CC-BY-SA-4.0, ODC-BY, CC-BY-4.0, entre otras) que deben respetarse.
- Precision numerica: no usar `float16`; cargar en `bfloat16` o `float32`.
- Configuracion de generacion: se recomienda `repetition_penalty=1.12` (rango 1,10-1,15) con `temperature=0.7` y `top_p=0.9`; sin estos ajustes la calidad del chat coreano puede degradarse.
- Prompt de sistema: incluir un prompt de sistema breve en coreano mejora los saludos de turno corto y la concision.
- Arquitectura de seguridad desacoplada: la model card menciona un diseno de seguridad desacoplado, pero el texto esta truncado en la informacion disponible; no se pueden detallar sus mecanismos.
- Madurez: el modelo es una version 0.1 con pocas descargas (37) y sin likes, lo que indica un ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct
- Modelo base: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Cuantizaciones GGUF: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF
- Dataset SFT coreano: https://huggingface.co/datasets/dokdo2013/Hana-Public-Ko-SFT-20k
- Repositorio de codigo, manifiestos y evaluacion: https://github.com/dokdo2013/hana
- Demo en vivo: https://try.hanalabs.kr
- Sitio web: https://hanalabs.kr
