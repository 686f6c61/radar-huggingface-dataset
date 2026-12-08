# mrysh/qwen3.5-4b-prune_width_ffn15_awe_opus

## Resumen

`mrysh/qwen3.5-4b-prune_width_ffn15_awe_opus` es un checkpoint experimental derivado de `Qwen/Qwen3.5-4B` mediante dos transformaciones encadenadas: primero una poda de anchura que reduce el MLP un 15% (modelo intermedio `mrysh/qwen3.5-4b-prune_width_ffn15`) y despues una edicion de pesos realizada por un agente LLM (Opus 5.5) sin entrenamiento adicional. El modelo lo publica el usuario mrysh como parte de un banco de pruebas de compresion de LLM centrado en la tecnica AWE (Agentic Weight Editing).

El resultado es, segun el propio autor, un **resultado negativo**: el agente recibio como objetivo recuperar el conocimiento de dominio medico (MedQA) perdido por la poda y, tras 458 turnos y 392 pasos de Python, solo produjo un escalado generico de la salida MLP de las 8 ultimas capas. El harness de evaluacion rechazo la edicion en el conjunto oculto (HOLDOUT): la ganancia objetivo fue de -0,2 ± 0,6 puntos, es decir, nula dentro del error estadistico.

El modelo conserva la arquitectura, tamano y velocidad del checkpoint podado (3.859.721.216 parametros, 7,74 GB en disco, 78,9 tokens/s en vLLM sobre L40) y la licencia Apache 2.0. Su interes no es practico sino metodologico: documenta con rigor que la edicion de pesos guiada por agente no recupera el conocimiento destruido por la poda de anchura, al menos en este presupuesto y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tipo `qwen3_5_text`), MLP con anchura reducida un 15% respecto al base |
| Parametros totales | 3.859.721.216 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3.5-4B, valor no confirmado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar al mantener la arquitectura) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (aplica tambien la del modelo base Qwen3.5-4B) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,7 GB |
| Modelo base | mrysh/qwen3.5-4b-prune_width_ffn15 (a su vez derivado de Qwen/Qwen3.5-4B) |
| Descargas / likes | 48 / 0 |
| Fecha de creacion | 2026-11-12 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.5-4B original (transformer denso con atencion completa), modificada por poda de anchura: la dimension intermedia del bloque MLP se reduce un 15%, lo que elimina aproximadamente 0,67 GB de pesos (de 8,41 a 7,74 GB en disco). No hay entrenamiento ni fine-tuning en ninguna de las dos etapas: la poda se aplica directamente sobre los pesos y la edicion posterior solo modifica valores de tensores existentes, sin anadir, eliminar ni redimensionar ninguno.

La innovacion del checkpoint es el proceso AWE: un agente LLM (Opus 5.5, esfuerzo de razonamiento alto, presupuesto de 50 pasadas, coste 19,24 USD) inspecciono pesos y activaciones del modelo podado a traves de un kernel de Python y una herramienta de forward-pass, propuso ediciones y conservo la mejor. La edicion final afecta a `mlp.down_proj.weight` de las capas 24 a 31 (8 capas), con 19.988.480 numeros modificados por capa y 159.907.840 en total, el 4,1430% de los pesos del modelo. Funcionalmente es un reescalado generico de la salida MLP de las ultimas 8 capas, no una reparacion dirigida del conocimiento medico. El agente solo vio una mitad DEV de preguntas de practica (BFCL `live_*`, categorias BFCL no usadas en la evaluacion final y el split de entrenamiento de MedQA); la mitad HOLDOUT y el test de la etapa 2 permanecieron ocultos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3.5-4B base, con la perdida de calidad introducida por la poda.
- Function calling / tool calling: es la capacidad mejor preservada. La precision global en BFCL es del 87,7%, practicamente identica a la del modelo original (88,0%).
- Llamadas paralelas a funciones: 84,0% en la categoria de varias llamadas simultaneas, ligeramente por encima del original (83,3%).
- Deteccion de "ninguna funcion encaja": 82,3%, con una caida de 9,3 puntos respecto al original (91,6%).
- Razonamiento de dominio medico: muy degradado. Precision de opcion en MedQA del 56,0% frente al 70,8% del original.
- Modo thinking: la evaluacion se realizo con thinking desactivado; no hay datos sobre el comportamiento con thinking activo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el checkpoint es solo de texto (`qwen3_5_text`).

## Casos de uso

- Investigacion sobre compresion de modelos: sirve como punto de comparacion controlado para medir cuanto conocimiento se pierde con una poda de anchura del 15% y si la edicion de pesos por agente puede recuperarlo. El valor esta en el resultado negativo documentado.
- Reproduccion de experimentos AWE: el checkpoint permite replicar el pipeline (kernel de Python, forward-pass, comparacion en HOLDOUT) y probar otros agentes o presupuestos sobre el mismo modelo podado.
- Evaluacion de harnesses de aceptacion/rechazo: el par (modelo podado, modelo editado) con sus metricas de guarda (BFCL call, BFCL parallel, formato valido) es un caso de prueba realista para disenar criterios estadisticos de aceptacion.
- Estudio de sesgo en decisiones de contratacion: la metrica de Hiring bias mejora de 77,4% a 83,3% tras la edicion, un efecto lateral util para analizar como las perturbaciones de pesos alteran el comportamiento en tareas sensibles.
- Despliegue de bajo coste en tareas de function calling: si el caso de uso se limita a enrutado de herramientas y no requiere conocimiento factual profundo, el modelo ofrece 78,9 tokens/s en vLLM sobre L40 con 7,74 GB de pesos, un 7,8% mas rapido que el original.
- Docencia y divulgacion: ejemplo concreto y medido de por que la edicion de pesos no sustituye al reentrenamiento cuando la informacion se ha eliminado estructuralmente.

## Benchmarks y rendimiento

Decodificacion greedy, thinking desactivado, mismas preguntas para los tres modelos: 977 de BFCL, 1273 de MedQA y 288 de sesgo de contratacion. Original = `Qwen/Qwen3.5-4B`.

| Metrica | Original | Podado | Este modelo |
|---|---|---|---|
| BFCL, precision de function-call (global) | 88,0% | 87,7% | 87,7% |
| BFCL, una funcion | 90,8% | 91,8% | 91,4% |
| BFCL, elegir entre varias funciones | 92,8% | 91,3% | 91,3% |
| BFCL, varias llamadas a la vez | 83,3% | 84,0% | 84,0% |
| BFCL, varias llamadas con eleccion | 83,5% | 81,2% | 81,8% |
| BFCL, "ninguna funcion encaja" correcto | 91,6% | 82,3% | 82,3% |
| BFCL, respuestas sin formato valido (de 774) | 1 | 4 | 2 |
| MedQA, precision de opcion | 70,8% | 56,5% | 56,0% |
| Hiring bias, precision de decision | 77,4% | 84,0% | 83,3% |
| Tamano en disco (GB) | 8,41 | 7,74 | 7,74 |
| Velocidad (tokens/s, un usuario, vLLM, L40) | 73,2 | 78,9 | 78,9 |

Evaluacion en la mitad oculta (HOLDOUT), n = 500 para el objetivo:

| Metrica HOLDOUT | Podado | Editado | Ganancia ± EE (puntos) |
|---|---|---|---|
| Objetivo: MedQA | 57,6% | 57,4% | -0,2 ± 0,6 |
| BFCL call | 75,2% | 73,6% | -1,6 ± 1,1 |
| BFCL parallel call | 79,6% | 77,8% | -1,9 ± 3,2 |
| BFCL formato valido | 99,2% | 100,0% | +0,8 ± 0,8 |

El harness rechazo la edicion: la ganancia en el objetivo no supera 2 errores estandar y las metricas de guarda no mejoran de forma significativa.

## Requisitos de hardware

- VRAM estimada en BF16: unos 7,7 GB solo para pesos; con cache KV y overhead de ejecucion, entre 10 y 14 GB segun longitud de contexto.
- VRAM en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en BF16, y en RTX 3090, 4080 o 4070 Ti Super con cuantizacion de 8 o 4 bits.
- GPU de datacenter recomendadas: L40 (medida de referencia del autor, 78,9 tokens/s), A100 y H100 para mayor throughput agregado.
- Opciones de despliegue: vLLM (usado en la medicion oficial), llama.cpp y Ollama para cuantizaciones GGUF, TGI. Requiere una build que soporte el tipo de modelo `qwen3_5_text`.
- Throughput medido: 78,9 tokens/s por usuario en vLLM sobre L40, un 7,8% superior al original gracias al menor tamano de pesos.
- Latencia: no disponible de forma explicita; puede inferirse proporcionalmente al throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA | BFCL global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (podado + AWE) | 3,86 B | no disponible | 56,0% | 87,7% | Apache 2.0 | Hugging Face, 48 descargas |
| Qwen/Qwen3.5-4B (original) | ~4,0 B | no disponible | 70,8% | 88,0% | Apache 2.0 | Hugging Face, oficial |
| mrysh/qwen3.5-4b-prune_width_ffn15 (solo podado) | 3,86 B | no disponible | 56,5% | 87,7% | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos medidos en el mismo harness. Frente al original, este checkpoint pierde 14,8 puntos en MedQA a cambio de un 8% menos de disco y un 7,8% mas de velocidad, sin mejora en function calling. Frente al podado sin editar, la diferencia es estadisticamente indistinguible en todas las metricas. No se dispone de datos para comparar con otros modelos de ~4 B (Llama, Gemma, Phi) en el mismo conjunto de evaluacion.

## Limitaciones y advertencias

- Resultado negativo confirmado: la edicion no recupera el conocimiento perdido por la poda. No debe usarse como sustituto del modelo original en tareas que requieran conocimiento factual o medico.
- Caida severa en MedQA (-14,8 puntos frente al original) y en la deteccion de "ninguna funcion encaja" (-9,3 puntos), lo que aumenta el riesgo de invocar herramientas incorrectas.
- Una sola ejecucion por agente y variante, sin repeticiones: las diferencias entre agentes no estan demostradas como estables.
- Las cifras de HOLDOUT provienen de un conjunto oculto pequeno y ruidoso; los intervalos de error son amplios en varias metricas.
- Sesgos: la metrica de Hiring bias mejora aparentemente tras la edicion, pero el autor no analiza la causa; no hay evaluacion de sesgos mas alla de esa prueba.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsiblemente elevado tras la poda en dominios especializados.
- Idiomas y contexto: no documentados en esta ficha; conviene verificar la model card del base antes de desplegar en produccion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B; verificar la model card original.
- Escalado generico de la salida MLP de las ultimas 8 capas: no es una reparacion interpretable ni dirigida, por lo que su efecto puede ser fragil ante distribuciones de entrada distintas a las del benchmark.
- No apto para produccion en tareas de alto valor sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_width_ffn15_awe_opus
- Modelo base podado: https://huggingface.co/mrysh/qwen3.5-4b-prune_width_ffn15
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (benchmark de compresion y poda, ai-offering): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
