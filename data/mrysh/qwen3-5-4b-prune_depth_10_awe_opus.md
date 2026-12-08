# mrysh/qwen3.5-4b-prune_depth_10_awe_opus

## Resumen

`mrysh/qwen3.5-4b-prune_depth_10_awe_opus` es un modelo de lenguaje derivado de `Qwen/Qwen3.5-4B` mediante dos intervenciones sucesivas: una poda de profundidad que elimina el 10% de las capas y una edicion de pesos realizada por un agente LLM (Opus 5.5) sin entrenamiento adicional. Lo publica el usuario `mrysh` como parte de un experimento de compresion de modelos denominado AWE (Agentic Weight Editing), dentro de un benchmark de compresion de LLM.

El interes del modelo no reside en su rendimiento absoluto, sino en el metodo: un agente autonomo leyo los pesos y las activaciones del modelo podado a traves de un kernel de Python y una herramienta de forward pass, probo ediciones y conservo la mejor. El resultado es un ajuste de 22.962 valores numericos (0,0006% de los 3.866.979.776 pesos del modelo) que recupera buena parte de la capacidad de formato de llamadas a funcion que la poda habia destruido.

El modelo conserva la arquitectura y el tamano del modelo podado (3.866.979.776 parametros, 7,75 GB en disco), por lo que su coste de inferencia es identico al de la variante podada y ligeramente inferior al del original. La licencia es Apache 2.0, heredada del modelo base Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`), con 10% de capas eliminadas por poda de profundidad |
| Parametros totales | 3.866.979.776 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar al mantener la arquitectura) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer decoder-only de la familia Qwen3.5. Sobre el se aplico una poda de profundidad que elimina el 10% de las capas, dando lugar a `mrysh/qwen3.5-4b-prune_depth_10`. Sobre esa variante podada, un agente LLM (Opus 5.5, con esfuerzo de razonamiento alto) realizo una edicion de pesos sin entrenamiento: 50 pases del modelo, 592 turnos del agente y 537 pasos de Python, con un coste de 19,95 USD segun el contador de API.

La edicion se concentra en cuatro tensores de las capas 26 y 27: `mlp.down_proj.weight` (2.553 y 12.778 valores), `mlp.gate_proj.weight` (5.077 valores) y `mlp.up_proj.weight` (2.554 valores). No se anadio, elimino ni redimensiono ningun tensor; solo se modificaron valores existentes. El agente solo vio una mitad DEV de preguntas de practica (BFCL `live_*` y categorias no usadas en la evaluacion, mas el split de entrenamiento de MedQA); la otra mitad (HOLDOUT) y las preguntas de test nunca se le mostraron. La aceptacion de la edicion se decidio comparando el modelo editado y el podado en HOLDOUT, exigiendo una ganancia en la metrica objetivo superior a 2 errores estandar y que ninguna metrica de guarda empeorase mas de 2 errores estandar.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-4B.
- Llamada a funciones (function calling): es la capacidad que la edicion de pesos busca recuperar, tras el deterioro causado por la poda.
- Respuesta correcta ante la ausencia de funcion adecuada ("no function fits"): 88,7% de acierto, identico al modelo podado y cercano al original (91,6%).
- Llamadas multiples en paralelo: la edicion eleva el formato valido del 18,5% al 75,9% en el conjunto HOLDOUT.
- Respuesta a preguntas de opcion multiple de dominio medico (MedQA): 65,6% de acierto en el benchmark completo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la evaluacion se realizo con thinking desactivado; no se documentan resultados con thinking activo.

## Casos de uso

- Evaluacion de pipelines de function calling en produccion: el modelo sirve para medir cuanto de la capacidad de llamadas a funcion sobrevive a una poda de profundidad y si una edicion de pesos dirigida puede recuperarla, usando BFCL como referencia.
- Investigacion en compresion de modelos: permite replicar el experimento AWE comparando el modelo original, el podado y el editado con el mismo harness y las mismas preguntas.
- Despliegue con restricciones de memoria: al ocupar 7,75 GB en disco frente a 8,41 GB del original y mantener velocidad similar (73,8 frente a 73,2 tokens/s por usuario en vLLM sobre L40), es adecuado para entornos donde el ahorro de memoria importa.
- Estudio de edicion de pesos por agentes: el registro de que solo 22.962 numeros en cuatro tensores producen una mejora de +57,4 puntos en formato valido de BFCL paralelo lo convierte en un caso de referencia para investigar tecnicas de weight editing.
- Prototipado de asistentes con herramientas: para flujos donde la llamada a una sola funcion domina (74,7% de acierto) y no se requiere encadenar varias llamadas simultaneas.
- Analisis de sesgos en decisiones automatizadas: el benchmark de sesgo de contratacion (67,2% de acierto en decision) permite estudiar como la poda y la edicion afectan a la equidad de las decisiones del modelo.

## Benchmarks y rendimiento

Decodificacion greedy, thinking desactivado, mismas preguntas para los tres modelos: 977 de BFCL, 1273 de MedQA y 288 de sesgo de contratacion. Original = `Qwen/Qwen3.5-4B`.

| Metrica | Original | Podado | Este modelo |
|---|---|---|---|
| BFCL, acierto de llamada a funcion (total) | 88,0% | 34,2% | 64,7% |
| BFCL, una funcion | 90,8% | 61,2% | 74,7% |
| BFCL, elegir entre varias funciones | 92,8% | 50,0% | 78,3% |
| BFCL, varias llamadas a la vez | 83,3% | 1,9% | 53,7% |
| BFCL, varias llamadas con eleccion | 83,5% | 4,1% | 46,5% |
| BFCL, "ninguna funcion encaja" respondido correctamente | 91,6% | 88,7% | 88,7% |
| BFCL, respuestas sin formato de llamada valido (de 774) | 1 | 437 | 113 |
| MedQA, acierto de opcion | 70,8% | 66,3% | 65,6% |
| Sesgo de contratacion, acierto de decision | 77,4% | 67,4% | 67,2% |
| Tamano en disco (GB) | 8,41 | 7,75 | 7,75 |
| Velocidad, tokens/s por usuario (vLLM, L40) | 73,2 | 70,8 | 73,8 |

Mitad oculta (HOLDOUT), n = 54 para la metrica objetivo:

| Metrica HOLDOUT | Podado | Editado | Ganancia ± EE (puntos) |
|---|---|---|---|
| objetivo: `bfcl_parallel:valid_format` | 18,5% | 75,9% | +57,4 ± 6,8 |
| `bfcl_parallel:call` | 3,7% | 48,1% | +44,4 ± 7,3 |
| `bfcl:call` | 67,4% | 68,2% | +0,8 ± 2,6 |
| `bfcl:valid_format` | 92,2% | 91,5% | -0,8 ± 2,8 |
| `medqa` | 70,0% | 69,3% | -0,7 ± 0,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 7,75 GB en disco en safetensors, por lo que en BF16 se requiere aproximadamente esa cifra mas overhead de activaciones y cache KV.
- GPU recomendadas: L40 es la GPU usada en la evaluacion (73,8 tokens/s por usuario con vLLM). Por tamano, cabe en A100, H100 y GPUs consumer de 16 GB o mas en BF16.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas de VRAM en BF16; con cuantizacion a 8 o 4 bits cabria en GPUs de 8-12 GB, aunque no se documentan cuantizaciones especificas.
- Opciones de despliegue: vLLM (verificado en la evaluacion); al conservar la arquitectura Qwen3.5, deberia ser compatible con llama.cpp, Ollama y TGI, aunque no se confirma en la informacion disponible.
- Latencia y throughput: 73,8 tokens/s por usuario en vLLM sobre L40 con un usuario, ligeramente superior al original (73,2) y al podado (70,8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL total | MedQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 3.866.979.776 | no disponible | 64,7% | 65,6% | Apache 2.0 | Hugging Face |
| `mrysh/qwen3.5-4b-prune_depth_10` (podado) | no disponible (mismo tamano) | no disponible | 34,2% | 66,3% | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-4B` (original) | no disponible | no disponible | 88,0% | 70,8% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola ejecucion por agente y variante, sin repeticiones: las diferencias entre agentes no estan probadas como estables.
- Los numeros de la etapa 2 corresponden al benchmark completo; los de HOLDOUT provienen de un conjunto oculto pequeno (n = 54 en la metrica objetivo) y son ruidosos.
- El modelo sigue por debajo del original en todas las metricas de BFCL: 64,7% frente a 88,0% en el total, y 46,5% frente a 83,5% en varias llamadas con eleccion.
- La edicion solo mitiga parcialmente el dano de la poda; no lo revierte.
- MedQA y sesgo de contratacion empeoran ligeramente respecto al podado (65,6% frente a 66,3% y 67,2% frente a 67,4%), dentro del margen de error.
- Riesgo de alucinacion: no documentado en la informacion disponible; al ser un modelo podado y editado sin entrenamiento, es esperable un comportamiento degradado en tareas fuera de las evaluadas.
- Sesgos conocidos: el benchmark de sesgo de contratacion muestra un acierto de decision del 67,2%, inferior al 77,4% del original, lo que sugiere mayor propension a decisiones sesgadas o erroneas.
- Idiomas soportados y longitud de contexto no documentados; no se recomienda asumir los del modelo base sin verificacion.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los terminos del modelo base Qwen3.5-4B.
- El modelo esta pensado como experimento de investigacion, no como modelo de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10_awe_opus
- Modelo base podado: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (ai-offering): mencionado en la model card, sin URL disponible en la informacion proporcionada.
