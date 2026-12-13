# Gux02/Nanbeige4.3-3B-Dflash2-ES

## Resumen

Nanbeige4.3-3B-Dflash2-ES es un modelo borrador (draft model) para decodificacion especulativa, derivado de Nanbeige/Nanbeige4.3-3B-Dflash2 y adaptado al espanol. Lo publica el usuario Gux02 como fine-tune del borrador oficial, con el objetivo de mejorar la tasa de aceptacion de tokens cuando se usa junto al modelo objetivo Nanbeige/Nanbeige4.3-3B. No es un modelo de proposito general: solo sirve como acelerador de inferencia dentro de un esquema de decodificacion especulativa y no puede usarse de forma autonoma para generar texto.

El modelo se entreno sobre 40 millones de tokens generados por el modelo objetivo, mayoritariamente en espanol, y despues se interpolo con los pesos oficiales en una proporcion 0,7 (fine-tune) / 0,3 (oficial) para no degradar el rendimiento en ingles. El resultado es un reemplazo directo del borrador oficial que mejora la longitud de aceptacion un 9,4 % en prosa en espanol y un 7,4 % en codigo solicitado en espanol, manteniendo el ingles practicamente sin cambios.

La relevancia del modelo es acotada pero concreta: permite acelerar la inferencia del modelo objetivo en cargas de trabajo en espanol sin cambiar el pipeline de despliegue. Su licencia Apache 2.0 y su compatibilidad con llama.cpp, SGLang y vLLM facilitan la integracion. El repositorio tiene 872 millones de parametros en safetensors y un tamano de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador para decodificacion especulativa DFlash 2, derivado de Qwen3) |
| Parametros totales | 872.445.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16), GGUF Q8_0 (usado en las evaluaciones) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre la arquitectura DFlash 2, que a su vez se apoya en la familia Qwen3 segun las etiquetas del repositorio. Su funcion es proponer varios tokens candidatos por paso de decodificacion que el modelo objetivo verifica en paralelo; cuando la verificacion acepta los tokens propuestos, se reduce el numero de pasos necesarios para generar la misma salida. El modelo no genera texto de forma autonoma.

El entrenamiento partio del borrador oficial Nanbeige/Nanbeige4.3-3B-Dflash2 y utilizo 40 millones de tokens generados por el modelo objetivo, principalmente en espanol. Posteriormente se interpolaron los pesos del fine-tune con los del borrador oficial (0,7 y 0,3 respectivamente) para evitar regresiones en ingles. Las evaluaciones se realizaron con decodificacion greedy, 256 tokens nuevos, 7 tokens de borrador por paso y modo thinking desactivado salvo en los grupos de razonamiento. Se compararon tres motores: un motor CUDA propio sobre una RTX 2070 Super (8 GB) con objetivo en Q6_K y borrador en Q8_0, llama.cpp b12608 con `llama-server` y SGLang 1.0.0 sobre una RTX 3090 con objetivo y borradores en BF16.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone tokens candidatos que el modelo objetivo Nanbeige4.3-3B verifica.
- Mejora de la longitud de aceptacion en prosa en espanol: +9,4 % (intervalo del 95 %: +8,2 % a +10,7 %).
- Mejora en codigo solicitado en espanol: +7,4 % (+6,4 % a +8,5 %).
- Mejora notable en tool calls en espanol: +20,4 % (+15,0 % a +26,3 %).
- Razonamiento en espanol: mejora marginal del +1,2 % (−0,3 % a +2,8 %), no significativa.
- Ingles: sin regresiones fuera de la tolerancia fijada del −0,5 % en codigo y razonamiento; mejora del +8,8 % en tool calls en ingles.
- Compatibilidad con llama.cpp, SGLang y vLLM como motores de despliegue.
- No soporta generacion autonoma de texto, vision, audio ni capacidades multimodales.

## Casos de uso

- Aceleracion de asistentes conversacionales en espanol: se usa como borrador junto a Nanbeige4.3-3B para reducir la latencia en prosa en espanol, con una mejora medida del 9,4 % en tokens aceptados por paso.
- Generacion de codigo en produccion con prompts en espanol: el +7,4 % de mejora en aceptacion se traduce en menor coste por token generado en pipelines que reciben instrucciones en castellano.
- Sistemas de tool calling en espanol: con una mejora del 20,4 % en longitud de aceptacion, es el escenario donde el borrador aporta mas valor, adecuado para agentes que emiten llamadas a funciones.
- Despliegue en hardware de consumo: el modelo cabe en una RTX 2070 Super de 8 GB junto al objetivo en Q6_K, lo que permite acelerar inferencia en estaciones de trabajo modestas.
- Servicios de inferencia con SGLang o vLLM: se integra como borrador en despliegues existentes sin cambiar la API ni el modelo objetivo, con un throughput medido de 87 a 93 tokens por segundo en prosa en espanol sobre RTX 3090.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir el impacto de adaptar un borrador a un idioma concreto, con intervalos de confianza pareados publicados.
- Pipelines de traduccion o redaccion en espanol: al mantener el ingles sin regresiones, puede usarse en flujos bilingues donde la mayoria del trafico es en castellano.

## Benchmarks y rendimiento

Los resultados publicados miden la longitud de aceptacion (tokens de finalizacion divididos por pasos de verificacion) frente al borrador oficial, con 226 prompts retenidos y comparacion pareada.

| Grupo de prompts | Prompts | Borrador oficial | Este borrador | Cambio | Intervalo 95 % |
|---|---:|---:|---:|---:|---:|
| Espanol · prosa | 41 | 2,27 | 2,48 | +9,4 % | +8,2 % a +10,7 % |
| Espanol · codigo | 30 | 2,88 | 3,10 | +7,4 % | +6,4 % a +8,5 % |
| Espanol · tool calls | 4 | 4,00 | 4,82 | +20,4 % | +15,0 % a +26,3 % |
| Espanol · razonamiento | 14 | 3,63 | 3,67 | +1,2 % | −0,3 % a +2,8 % |
| Ingles · prosa | 40 | 2,75 | 2,77 | +0,8 % | +0,1 % a +1,6 % |
| Ingles · codigo | 45 | 4,21 | 4,19 | −0,3 % | −1,1 % a +0,5 % |
| Ingles · razonamiento | 42 | 4,13 | 4,12 | −0,2 % | −1,2 % a +0,7 % |
| Ingles · tool calls | 10 | 6,44 | 7,01 | +8,8 % | +0,4 % a +17,3 % |

Resultados por motor (cambio en longitud de aceptacion frente al borrador oficial):

| Grupo | Motor propio | llama.cpp | SGLang |
|---|---:|---:|---:|
| Espanol · prosa | +9,4 % | +8,5 % | +8,2 % |
| Espanol · codigo | +7,4 % | +7,8 % | +8,6 % |
| Espanol · tool calls | +20,4 % | +21,6 % | +27,6 % |
| Espanol · razonamiento | +1,2 % | −0,6 % | −0,7 % |
| Ingles · prosa | +0,8 % | +0,5 % | +1,7 % |
| Ingles · codigo | −0,3 % | −0,2 % | −0,5 % |
| Ingles · razonamiento | −0,2 % | −0,5 % | +0,8 % |
| Ingles · tool calls | +8,8 % | +3,1 % | +5,0 % |

Throughput medido en SGLang sobre RTX 3090 con una sola peticion: prosa en espanol de 87 a 93 tokens por segundo, codigo en espanol de 107 a 116, codigo en ingles de 156 a 153.

## Requisitos de hardware

- VRAM estimada: el borrador en Q8_0 ocupa aproximadamente 1 GB; junto al objetivo Nanbeige4.3-3B en Q6_K cabe en una GPU de 8 GB (RTX 2070 Super, segun las pruebas del autor).
- GPU recomendadas: RTX 2070 Super (8 GB) para configuraciones cuantizadas, RTX 3090 (24 GB) para BF16 con SGLang, y GPUs de datacenter como A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con el objetivo cuantizado.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-dflash2 --spec-draft-n-max 7`), SGLang 1.0.0 (`--speculative-algorithm DFLASH`) y vLLM (segun las etiquetas del repositorio).
- Latencia y throughput: en SGLang sobre RTX 3090 con una sola peticion, entre 87 y 116 tokens por segundo en espanol y alrededor de 153 a 156 en codigo en ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Nanbeige4.3-3B-Dflash2-ES (este) | 872 M | no disponible | Borrador DFlash 2 adaptado a espanol | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | no disponible | no disponible | Borrador DFlash 2 oficial | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B | 3 B (nominal) | no disponible | Modelo objetivo | Apache 2.0 | Hugging Face |

La comparacion relevante es contra el borrador oficial, ya que no se han identificado otros borradores DFlash 2 adaptados especificamente al espanol. Los datos de parametros y contexto del modelo objetivo y del borrador oficial no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador dentro de un esquema de decodificacion especulativa con Nanbeige4.3-3B como objetivo. No puede generar texto por si mismo.
- La mejora en razonamiento en espanol no es estadisticamente significativa (+1,2 %, intervalo que cruza cero).
- En ingles, codigo y razonamiento muestran ligeras perdidas (−0,3 % y −0,2 %) dentro de la tolerancia fijada, pero no son mejoras.
- Las evaluaciones se hicieron con un conjunto relativamente pequeno de prompts (226 en total, y solo 4 para tool calls en espanol), lo que limita la generalizacion de los intervalos.
- En SGLang, las salidas no fueron identicas entre borradores en la mayoria de prompts (solo 37 de 226), por lo que esa comparacion no es pareada y sus intervalos son mas amplios.
- El rendimiento puede variar segun el motor, la cuantizacion y el hardware; las cifras de throughput corresponden a una sola ejecucion por borrador.
- Riesgo de sesgos y alucinaciones: no evaluado en la informacion disponible; al ser un borrador, los sesgos del modelo objetivo condicionan la salida final.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del borrador oficial de los que deriva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gux02/Nanbeige4.3-3B-Dflash2-ES
- Modelo base (borrador oficial): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Prompts de evaluacion: `evaluation/prompts.jsonl` (en el repositorio)
- Resultados por prompt: `evaluation/per_prompt.csv` (en el repositorio)
- Resultados por motor: `evaluation/other_engines.csv` (en el repositorio)
- Paper de referencia: arXiv:2602.06036
