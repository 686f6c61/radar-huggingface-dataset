# flintglass/PrismJQ-27B-GGUF

## Resumen

PrismJQ-27B es un ajuste fino (LoRA PEFT) de Qwen/Qwen3.8-27B especializado en generacion de filtros `jq 1.7` para transformacion de JSON y construccion de pipelines. Lo desarrolla el usuario `flintglass` y se publica en dos formatos: el adaptador PEFT y esta version cuantizada en GGUF (`Q4_K_M`, 15,59 GB) lista para llama.cpp y Ollama. El modelo base es un transformer denso de 26.895.998.464 parametros (27B, sin mezcla de expertos).

El problema que resuelve es concreto: escribir filtros `jq` correctos en entornos de DevOps es propenso a errores con entradas JSON incompletas (claves opcionales ausentes, `null`, arrays vacios, empates y duplicados). El entrenamiento se hizo sobre un corpus sintetico verificacion en vivo con `jq-1.7.1` sobre entradas visibles y cargas adversariales ocultas, lo que aumenta la tasa de ejecucion limpia y reduce el consumo de tokens de salida.

Es relevante porque demuestra un patron de especializacion estrecha sobre un modelo generalista: en una tarea acotada (transformaciones JSON de un solo filtro) el ajuste supera al modelo base y a modelos mucho mayores en pass@1, con un coste de despliegue contenido en un GGUF de 15,59 GB ejecutable en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo, 15,59 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el adaptador PEFT original se publica por separado |

Datos adicionales de Hub: pipeline `text-generation`, 903 descargas, 0 likes, tamano del repositorio 75,8 GB, creado el 2026-12-14 y actualizado el 2026-12-31. Compatible con `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parametros, y se ajusta mediante un adaptador LoRA PEFT (`flintglass/PrismJQ-27B`, Wave 55) sobre el dataset sintetico `flintglass/PrismJQ-Hard-Corpus`, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (`hard_test`). El dataset se genero con `google/gemma-4-26b-a4b-it` y cada filtro se verifico en vivo con la version oficial `jq-1.7.1` sobre la entrada JSON visible y sobre una carga JSON oculta adversarial (con `null`, claves opcionales ausentes, arrays vacios, empates y IDs duplicados).

La seleccion de checkpoint se hizo exclusivamente por validacion (`best_epoch=1`), sin mirar el test. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO. La innovacion tecnica destacable es la metodologia de sintesis y verificacion ejecutiva: el modelo no se evalua por coincidencia de texto, sino por igualdad exacta del JSON resultante tras ejecutar realmente el filtro con `jq 1.7`, lo que penaliza los filtros que "parecen correctos" pero fallan ante entradas mal formadas o incompletas. El modelo derivado hereda licencia Apache-2.0 tanto del base como del dataset y del adaptador.

## Capacidades

- Generacion de filtros `jq 1.7` para transformacion, agregacion y filtrado de JSON.
- Manejo de entradas JSON adversas o incompletas: `null`, claves opcionales ausentes, arrays vacios `[]`, empates y IDs duplicados.
- Construccion de pipelines de JSON orientados a operaciones de DevOps y CLI (agrupar, contar, reindexar, aplanar, unir colecciones).
- Ejecucion limpia de los filtros generados: 89,0 % de tasa de ejecucion limpia en el test reservado (frente a 71,0 % del base).
- Redaccion mas concisa: 248,7 tokens de salida de media frente a 319,7 del base (-22,2 %).
- Conversacional (`conversational`), orientado a instrucciones de una sola peticion.
- No es un modelo multimodal ni de razonamiento largo; no se documentan tool calling, agentes, thinking mode ni audio.
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.

## Casos de uso

- Automatizacion de pipelines de CI/CD: generar el filtro `jq` que extrae o normaliza campos de artefactos JSON (manifiestos de despliegue, informes de cobertura) y validarlo ejecutandolo en el propio job. Es adecuado porque el modelo se entreno contra una verificacion ejecutiva real con `jq-1.7.1`, no contra coincidencia textual.
- Operaciones de Kubernetes: escribir filtros como el ejemplo de la model card, agrupar pods por namespace y contar contenedores en `CrashLoopBackOff`, a partir de la salida JSON de `kubectl`. El modelo maneja ausencia de claves opcionales y arrays vacios, escenario habitual en salidas reales de API.
- Procesamiento de logs y eventos JSON en la CLI: construir filtros para deduplicar por ID, agrupar y agregar contadores sobre NDJSON ya cargado en memoria. Apto como asistente dentro de la terminal con `ollama run`.
- Normalizacion y enriquecimiento de respuestas de API REST durante ETL ligeros: transformar el payload devuelto por un servicio en el esquema esperado por el siguiente paso, con tolerancia a `null` y campos opcionales.
- Asistente para desarrolladores en editor o terminal: autocompletado y correccion de filtros `jq` escritos a mano, reduciendo iteraciones de prueba y error. La salida mas corta (248,7 tokens de media) abarata la latencia en completados interactivos.
- Documentacion y test de scripts de shell: generar filtros y sus casos de prueba a partir de un JSON de ejemplo, incluyendo variantes con datos mal formados para pruebas de regresion.
- Migracion de procesado JSON entre herramientas: proponer filtros `jq` equivalentes para transformaciones descritas en lenguaje natural durante refactorizaciones de scripts.

## Benchmarks y rendimiento

Resultados verificados en `hard_test` (n=500, mismo protocolo para todos los modelos). Pass@1 exige igualdad exacta del JSON de salida, en visible y en oculto.

| Modelo | All-JQ Pass@1 | Tasa de ejecucion | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJQ-27B (27B denso) | 24,80 % | 89,0 % | 41,8 % | 24,8 % | 248,7 |
| Qwen/Qwen3.8-27B (base identico) | 17,00 % | 71,0 % | 33,0 % | 17,0 % | 319,7 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 13,20 % | 66,8 % | 28,0 % | 13,2 % | 401,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 11,80 % | 50,6 % | 21,6 % | 11,8 % | 226,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 11,60 % | 57,4 % | 21,8 % | 11,6 % | 465,2 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 11,40 % | 50,8 % | 22,6 % | 11,4 % | 324,7 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 7,00 % | 26,2 % | 15,4 % | 7,0 % | 1795,9 |

Ganancia frente al modelo base identico: +7,80 puntos de pass@1, +18 puntos de tasa de ejecucion y -22,2 % de tokens de salida. No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16-18 GB en Q4_K_M (15,59 GB de pesos) permitiendo KV cache; con contexto largo la huella sube en funcion del tamaño de ventana, no especificado por el autor.
- GPU recomendadas: NVIDIA A100 40 GB, H100, L40S o RTX 6000 Ada para despliegue con margen; H100/4090 con cuantizacion Q4_K_M y contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q4_K_M y contexto moderado. No cabe en GPU de 8-12 GB sin cuantizaciones mas agresivas, que este repo no publica.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismJQ-27B-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/PrismJQ-27B-GGUF:Q4_K_M`); el Hub marca `endpoints_compatible`. No se documentan otros backends para esta cuantizacion.
- Latencia y throughput: no disponibles; el autor solo publica el promedio de tokens por respuesta (248,7), que sirve como estimacion del coste por completado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-JQ Pass@1 | Tasa de ejecucion | Licencia |
|---|---|---|---|---:|---|
| flintglass/PrismJQ-27B(-GGUF) | 27B denso | No disponible | 24,80 % | 89,0 % | Apache-2.0 |
| Qwen/Qwen3.8-27B | 27B denso | No disponible | 17,00 % | 71,0 % | No disponible en la informacion |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 11,60 % | 57,4 % | No disponible en la informacion |
| Gemma-4-31B-IT | 31B | No disponible | 11,40 % | 50,8 % | No disponible en la informacion |

La comparativa en pass@1 debe leerse con la caveat del propio autor: el benchmark evalua transformaciones JSON de un solo filtro, auto-contenidas, y queda fuera de la distribucion evaluada el streaming `--stream` sobre NDJSON de varios GB y los modulos externos de `jq`. En consecuencia, las cifras no son extrapolables a tareas generales de programacion ni a razonamiento abierto.

## Limitaciones y advertencias

- Distribucion sintetica: el corpus se genero con `google/gemma-4-26b-a4b-it` y se verifico con `jq-1.7.1`; el propio autor declara que las tareas estan acotadas a filtros de un solo pas, sin streaming `--stream` sobre NDJSON multi-GB ni modulos externos de `jq`.
- El modelo declara unicamente ingles; no hay evaluacion en castellano ni en otros idiomas.
- Longitud de contexto no documentada: el despliegue requiere fijar el contexto manualmente en llama.cpp u Ollama.
- Riesgo de alucinacion en filtros: el modelo puede generar filtros sintacticamente plausibles y semanticamente incorrectos en casos fuera del corpus. La verificacion mediante ejecucion con `jq 1.7` sobre entradas mal formadas sigue siendo recomendable en produccion: la tasa de ejecucion limpia es 89,0 %, no 100 %.
- Pass@1 global modesto (24,80 %) en entradas ocultas: incluso el modelo ajustado falla en mas de dos tercios de las transformaciones en la parte adversa del test. No debe tratarse como oraculo sin validacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset heredan sus propios terminos, no detallados en la informacion disponible; conviene revisar la procedencia de Qwen/Qwen3.8-27B antes de un despliegue comercial.
- Un solo GGUF publicado (Q4_K_M): no hay cuantizacion de menor precision para entornos con menos memoria ni version en safetensors para servidores de alto rendimiento.
- No se documentan soporte de tool calling, agentes ni thinking mode; si el caso de uso requiere razonamiento multi-paso, ir a un modelo generalista.
- El adaptador PEFT y esta cuantizacion se publicaron el mismo dia; el periodo de exposicion de la cuantizacion en el Hub es corto (903 descargas), con pocas validaciones externas independientes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismJQ-27B-GGUF
- Adaptador PEFT: https://huggingface.co/flintglass/PrismJQ-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Inicio rapido Ollama: `ollama run hf.co/flintglass/PrismJQ-27B-GGUF:Q4_K_M`
