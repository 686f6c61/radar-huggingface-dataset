# myjellylabs/Caliper-33-Bridge-036422e-R2

## Resumen

Caliper-33-Bridge-036422e-R2 es un fine-tune experimental en FP16 derivado de Nanbeige/Nanbeige4.3-3B (revision 2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12), publicado por myjellylabs bajo licencia Apache 2.0. El autor lo describe como un "export de investigacion incondicional" con pesos modificados y una identidad de asistente propia ("Caliper"), manteniendo la atribucion al modelo padre. El repositorio incluye el modelo fusionado completo en la raiz y un adaptador alternativo en una subcarpeta, exclusivo para el padre original fijado.

Se trata de una variante de 3B parametros orientada a generacion de texto conversacional, con soporte de un modo de razonamiento opcional (etiquetas think) y un esquema de "presupuesto de inferencia" en dos pasadas (XHigh) implementado mediante scripts auxiliares. Su relevancia es limitada: el propio autor reporta una evaluacion de tareas cortas de 3/11, un empate frente a la instantanea anterior y advierte de que la muestra es demasiado pequena para establecer mejoras generales. Esta pensado como referencia para una "Stage B" interna, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Nanbeige, codigo personalizado con `trust_remote_code=True`) |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se debe inferir el tamano a partir de el) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que deriva de Nanbeige4.3-3B y que requiere codigo personalizado (`custom_code`, `trust_remote_code=True`) con dos archivos Python que el autor recomienda revisar antes de ejecutar. El checkpoint raiz es el modelo fusionado completo; la subcarpeta `adapter` es una alternativa valida solo para el padre original fijado y no debe apilarse sobre este checkpoint fusionado.

No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El autor menciona un "recuento real de entrenamiento" en `report.json`, pero esos datos no aparecen en la informacion disponible. La innovacion tecnica destacable es el esquema de presupuesto de inferencia: un modo "Fast" de una sola generacion corta y un modo "XHigh" de dos pasadas (`caliper_chat.py` con `answer(m, tok, question, mode="xhigh")`) que pide al modelo revisar un borrador, sin que el autor certifique el resultado. El tokenizador usa por defecto la identidad Caliper salvo que el llamador proporcione instruccion de sistema, y se recomienda Transformers 4.57.6 con el tokenizador lento (`use_fast=False`) y `apply_chat_template` con `add_generation_prompt=True`.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno mediante plantilla de chat.
- Modo de razonamiento opcional controlado con `enable_thinking` (etiquetas think); `enable_thinking=False` para respuestas rapidas.
- Presupuesto de inferencia configurable con sufijos de esfuerzo (`[EFFORT: xhigh]` y otros tres almacenados en `caliper_modes.json`), que en Stage A funcionan solo como prompt.
- Revision en dos pasadas (modo XHigh) mediante script auxiliar: el modelo revisa un borrador propio.
- Identidad de asistente personalizada ("Caliper") por defecto en el tokenizador.
- Soporte de codigo y tareas de depuracion segun los ejemplos de la model card (depuracion de errores de interpolacion de perspectiva).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas explicitamente.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles.

## Casos de uso

- Evaluacion de investigacion de fine-tunes: el modelo esta pensado como referencia para una "Stage B" interna; se usaria para comparar variantes de identidad y presupuesto de inferencia frente al padre Nanbeige4.3-3B en tareas cortas controladas.
- Prototipado de asistentes con identidad propia: el tokenizador impone por defecto la identidad Caliper, lo que permite experimentar con personalidad y estilo de respuesta sin reentrenar.
- Depuracion asistida de codigo en modo XHigh: la pasada doble (borrador + revision) resulta adecuada para explicar y corregir errores tecnicos concretos, como el ejemplo de interpolacion de perspectiva de la model card.
- Experimentos de razonamiento con presupuesto variable: los cuatro sufijos de esfuerzo permiten comparar respuestas rapidas frente a respuestas con verificacion adicional en un mismo checkpoint.
- Banco de pruebas de plantillas de chat y modos de pensamiento: util para validar integraciones con `apply_chat_template`, `enable_thinking` y `logits_to_keep=1` antes de portar el pipeline a modelos mayores.
- Investigacion sobre verificacion en dos pasadas: el script `caliper_chat.py` sirve como base para estudiar si la autorevision mejora la precision en tareas cortas, con la advertencia de que no certifica el resultado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor:

| Metrica | Resultado |
|---|---|
| Tareas cortas (evaluacion propia) | 3/11 |
| Comprobacion de identidad separada | passed = True |
| Comparacion con la instantanea anterior | empate (tie) |
| Tamano de muestra | declarado insuficiente para establecer mejora general |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a `report.json` para fallos, recuentos de entrenamiento, limitaciones y procedencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros del hub. El repositorio ocupa 8,6 GB, dato que corresponde al conjunto de archivos (modelo fusionado mas adaptador) y no permite calcular la VRAM de forma fiable.
- El ejemplo oficial carga el modelo en FP16 con `device_map={'':0}` y `attn_implementation='sdpa'`, lo que implica al menos una GPU con memoria suficiente para los pesos en FP16 mas la cache KV.
- GPU recomendadas: no disponibles. No hay datos de latencia ni throughput.
- Cabe en GPU de consumo: no confirmado; depende del tamano real de pesos, que no esta disponible.
- Opciones de despliegue: Transformers 4.57.6 con `trust_remote_code=True`, tokenizador lento (`use_fast=False`) y `dtype=torch.float16`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliper-33-Bridge-036422e-R2 | No disponible | No disponible | 3/11 en tareas cortas propias; identidad passed = True | Apache 2.0 | Hugging Face (2 descargas, 0 likes) |
| Nanbeige/Nanbeige4.3-3B (padre) | 3B segun el nombre del repositorio | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Alternativas de 3B de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente a la instantanea anterior de Caliper, con resultado de empate. No se proporcionan datos de modelos comparables de terceros.

## Limitaciones y advertencias

- Modelo experimental y privado en origen, exportado como "investigacion incondicional"; no es un modelo de produccion.
- Rendimiento bajo documentado: 3/11 en tareas cortas; el autor declara que la muestra es demasiado pequena para establecer mejoras generales.
- Requiere `trust_remote_code=True` con dos archivos Python de codigo personalizado que deben revisarse antes de ejecutar; riesgo de seguridad si no se auditan.
- El adaptador de la subcarpeta solo es valido para el padre original fijado; apilarlo sobre el checkpoint fusionado produce un modelo incorrecto.
- El modo XHigh no certifica el resultado: el modelo revisa su propio borrador y puede mantener errores.
- Los sufijos de esfuerzo en Stage A son solo prompt, sin garantia de comportamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; el autor pide "usar solo afirmaciones respaldadas" en el prompt de esfuerzo, lo que sugiere preocupacion por afirmaciones no verificadas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor mantiene la atribucion al modelo padre y no ofrece garantias.
- Version de Transformers fijada (4.57.6) y tokenizador lento obligatorio; otras versiones pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/myjellylabs/Caliper-33-Bridge-036422e-R2
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision del padre citada en la model card: 2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Archivos auxiliares mencionados en la model card: `report.json`, `caliper_chat.py`, `caliper_modes.json` (en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
