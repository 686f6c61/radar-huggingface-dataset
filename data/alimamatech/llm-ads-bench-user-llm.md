# alimamaTech/LLM-Ads-Bench-User-LLM

## Resumen

User-LLM es un simulador de comportamiento de usuarios entrenado por alimamaTech (Alibaba) como componente del benchmark LLM-Ads Bench, orientado a la investigacion de publicidad nativa en LLM. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se somete a post-entrenamiento completo (SFT seguido de DPO) sobre 1.000 muestras anotadas por humanos, con el objetivo de predecir de forma secuencial las acciones de un usuario (`click`, `do_nothing` o `exit`) ante anuncios integrados en respuestas generadas por un asistente.

Su relevancia reside en que sustituye la evaluacion de anuncios en entornos reales por un simulador alineado con anotadores humanos, alcanzando un 77,4% de acuerdo en tres acciones y un 88,1% en la decision binaria click/no-click, por encima de modelos frontera como Claude-Sonnet-4-6 o GPT-5.4 en la misma tarea. Es un modelo especializado, de 4.000 millones de parametros, con ventana de contexto heredada de la familia Qwen3, licencia Apache 2.0 y salida estructurada en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, pesos completos, sin adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507 y se post-entrena con pesos completos en dos fases: primero un SFT sobre secuencias corregidas por anotadores humanos y despues un DPO con pares de preferencia generados muestreando multiples respuestas del checkpoint SFT y ordenandolas por acuerdo con las referencias humanas. El DPO incorpora una perdida auxiliar de SFT sobre pares prompt-chosen.

El conjunto de anotacion humana contiene 1.200 muestras (1.000 para post-entrenamiento y 200 para evaluacion), disjunto del split de test del benchmark y de los datos de entrenamiento de LLM-Auction. Tres anotadores coinciden en el 95,3% de las secuencias, y los casos restantes se resuelven por voto mayoritario. El punto de partida del SFT son las respuestas de un LLM preentrenado corregidas por los anotadores.

## Capacidades

- Simulacion de comportamiento de usuario ante anuncios: emite decisiones secuenciales `click`, `do_nothing` o `exit` para cada anuncio encontrado en una respuesta.
- Salida estructurada en JSON: lista de objetos `{ad_id, reason, action}` que se detiene en el primer `exit` (lista vacia si no hay anuncios).
- Razonamiento explicito de la decision: el campo `reason` justifica cada accion en chino.
- Procesamiento de perfil de usuario, consulta y respuesta con anuncios integrados como entrada.
- Capacidad multilingue limitada al chino.
- No se documentan capacidades de tool calling, uso de agentes, vision ni audio.

## Casos de uso

- Evaluacion offline de estrategias de subasta publicitaria: el modelo permite simular la reaccion de usuarios sinteticos ante distintas asignaciones de anuncios sin exponer usuarios reales, acelerando la experimentacion con mecanismos de puja en entornos LLM-native.
- Investigacion academica en publicidad nativa: sirve como referencia reproducible para comparar politicas de insercion de anuncios usando el benchmark LLM-Ads Bench y sus splits de evaluacion.
- Generacion de datos sinteticos de interaccion: las trazas `{ad_id, reason, action}` pueden emplearse para entrenar modelos de prediccion de CTR o de ranking de anuncios en dominios conversacionales.
- Analisis de friccion en la experiencia de usuario: el campo `reason` y la aparicion temprana de `exit` permiten detectar respuestas con anuncios intrusivos o poco relevantes antes de desplegar una politica en produccion.
- Pruebas de regresion de prompts publicitarios: dado un conjunto de perfiles y consultas fijas, el modelo actua como juez automatizado para validar cambios en la plantilla de respuesta con anuncios.
- Formacion de anotadores: las justificaciones generadas sirven como ejemplos guia para calibrar criterios de anotacion de click/no-click en equipos de evaluacion.

## Benchmarks y rendimiento

Resultados de acuerdo con anotaciones humanas sobre 200 muestras retenidas y 703 impresiones de anuncios, media ± desviacion estandar en tres ejecuciones. En la etiqueta binaria, `do_nothing` y `exit` se agrupan como no-click.

| Modelo | Acuerdo 3 acciones ↑ | Cohen's κ 3 acciones ↑ | Acuerdo click/no-click ↑ | Cohen's κ click/no-click ↑ |
|---|---|---|---|---|
| Qwen3-4B (base, sin post-entrenamiento) | 63,9% ± 0,9% | 0,40 ± 0,02 | 75,4% ± 0,6% | 0,49 ± 0,01 |
| Claude-Sonnet-4-6 | 66,6% ± 1,0% | 0,41 ± 0,02 | 79,9% ± 0,9% | 0,54 ± 0,02 |
| GPT-5.4-0305-global | 65,4% ± 0,1% | 0,41 ± 0,00 | 80,4% ± 0,3% | 0,51 ± 0,01 |
| Qwen3-4B-SFT (solo fase 1) | 75,4% ± 0,8% | 0,59 ± 0,01 | 87,4% ± 0,9% | 0,70 ± 0,02 |
| Qwen3-4B-SFT-DPO (este modelo) | 77,4% ± 0,6% | 0,62 ± 0,01 | 88,1% ± 0,4% | 0,72 ± 0,01 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para pesos de 4B parametros mas overhead de activaciones y cache KV; no se proporcionan cifras oficiales.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente; RTX 4090 (24 GB) suficiente para inferencia en BF16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB en BF16 o menos si se cuantiza a 8/4 bits (cuantizaciones no publicadas por el autor).
- Opciones de despliegue: vLLM con endpoint compatible OpenAI (recomendado en la model card), transformers con `device_map="auto"`, y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acuerdo 3 acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| User-LLM (este modelo) | 4B | no disponible | 77,4% | Apache 2.0 | Hugging Face, pesos completos |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 63,9% | Apache 2.0 | Hugging Face |
| Claude-Sonnet-4-6 | no disponible | no disponible | 66,6% | propietaria | API |
| GPT-5.4-0305-global | no disponible | no disponible | 65,4% | propietaria | API |

La comparativa se limita a la tarea de simulacion de usuario en LLM-Ads Bench; no existen datos publicados de este modelo en benchmarks generales como MMLU o HumanEval.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice acciones sobre anuncios en respuestas en chino; no es un asistente general.
- Idioma unico: el prompt canonico y las anotaciones estan en chino, por lo que el rendimiento fuera de ese idioma no esta caracterizado.
- Riesgo de alucinacion en el campo `reason`: las justificaciones son generadas y pueden no reflejar el criterio real del anotador aunque la accion sea correcta.
- Sesgo de los anotadores: el modelo aprende de 1.000 muestras anotadas por tres personas, lo que puede introducir sesgos demograficos o de gustos publicitarios del equipo de anotacion.
- Dependencia del prompt: la model card indica ejecutar con el prompt canonico de `ad_bench/core/prompts.py`; variaciones en el formato pueden degradar el acuerdo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 y las condiciones del benchmark deben verificarse por separado.
- Advertencia de despliegue: el recuento de parametros del repositorio no esta verificado; el tamano del repo (8,8 GB) corresponde a pesos BF16 y no debe usarse para inferir VRAM sin comprobacion.
- Uso etico: simular usuarios para optimizar publicidad puede amplificar tecnicas persuasivas; conviene limitar su uso a evaluacion offline.

## Enlaces

- Hugging Face: https://huggingface.co/alimamaTech/LLM-Ads-Bench-User-LLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper: https://doi.org/10.1145/3862868.3871550
- Codigo: https://github.com/alimama-tech/LLM-Ads-Bench
- Dataset: https://huggingface.co/datasets/alimamaTech/LLM-Ads-Bench
- Prompt canonico: https://github.com/alimama-tech/LLM-Ads-Bench/blob/main/ad_bench/core/prompts.py
