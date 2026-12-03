# CodeZzz/r2i-test

## Resumen

r2i-test es un modelo de juicio multimodal (vision-lenguaje) publicado de forma anonima como acompanamiento de un articulo en revision doble ciego. No es un modelo generativo de proposito general, sino un *reward model* especializado: dado un par formado por una imagen de referencia y una imagen generada, junto con una lista de comprobacion (checklist) de preservacion del sujeto, devuelve un veredicto por item (`pass`, `fail` o `unjudgeable`) acompanado de una critica verbal. El problema que resuelve es la evaluacion automatica y auditable de la consistencia de sujeto en generacion de imagen condicionada por referencia.

Tecnicamente se apoya en un backbone denominado Qwen3.8-Flash-Next, implementado en la clase `Qwen4ExpForConditionalGeneration`, con pesos de vision y lenguaje afinados mediante supervised fine-tuning sobre 286.048 ejemplos anotados por humanos. El checkpoint publicado corresponde al final de la primera epoca. Con 177.392.830.611 parametros y un repositorio de 354,8 GB en 505 shards de safetensors, es un modelo de gran escala pensado para despliegue en servidor, no para consumo local.

Su relevancia actual radica en que sustituye metricas opacas de similitud (CLIP score, similitud de embeddings) por una evaluacion desglosada y explicable, con un contrato de salida JSON versionado (`r2i-checklist-judge-output-v1`) que facilita su integracion en pipelines de evaluacion y en bucles de RL a partir de retroalimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (`Qwen4ExpForConditionalGeneration`), backbone Qwen3.8-Flash-Next |
| Parametros totales | 177.392.830.611 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (heredada del backbone; campo `license: other`) |
| Formato de pesos | safetensors (505 shards) + index JSON, config, tokenizer y processor |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 354,8 GB |
| Entrada | imagen de referencia + imagen generada + checklist de preservacion |
| Salida | JSON por item con campos `id`, `status` (`pass`/`fail`/`unjudgeable`), `desc` |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal que combina un codificador visual con un modelo de lenguaje, encapsulado en la clase `Qwen4ExpForConditionalGeneration` sobre el backbone Qwen3.8-Flash-Next. Ambos conjuntos de pesos, vision y lenguaje, fueron afinados de forma supervisada. No se especifica en la informacion disponible si el backbone emplea mezcla de expertos, atencion lineal u otras variantes, ni el numero de parametros activos.

El entrenamiento consistio en supervised fine-tuning sobre 286.048 ejemplos de pares referencia-candidato anotados por humanos, durante 1 epoca (8.939 actualizaciones), con un learning rate pico de 4e-6 y un scheduler coseno. El checkpoint publicado es el de final de la primera epoca. No se documentan fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de formulacion: la tarea se plantea como juicio estructurado por item de checklist, con un formato de prompt reproducible byte a byte respecto al entrenamiento (via `inference/prompt.py`) y un contrato de validacion de salida (`inference/contract.py`). La recompensa de consistencia se define como `r_cons = (n_pass + n_unjudgeable) / K = 1 - n_fail / K`, donde K es la longitud de la checklist.

## Capacidades

- Evaluacion de consistencia de sujeto entre una imagen de referencia y una imagen generada.
- Emision de veredictos por item de checklist: `pass`, `fail` o `unjudgeable`.
- Generacion de critica verbal (`desc`) que justifica cada veredicto.
- Salida estructurada en JSON validada contra el esquema `r2i-checklist-judge-output-v1`.
- Uso como reward model: la formula `r_cons` permite derivar una senal escalar de recompensa para RL o seleccion de candidatos.
- Procesamiento conjunto de imagen y texto (image-text-to-text) con instrucciones en forma de rubrica y checklist.
- Capacidad de marcar items como no evaluables, lo que evita penalizar casos ambiguos o no observables.
- Soporte de tool calling, agentes, modo thinking, audio o vision adicional: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de pipelines de generacion de imagen con sujeto de referencia: el modelo actua como juez automatico que, para cada imagen candidata, recorre la checklist de preservacion (rasgos faciales, ropa, color, accesorios) y devuelve que se conserva y que no, sustituyendo metricas agregadas por diagnostico por item.
- Reward model en RL o en best-of-N: la recompensa `r_cons = 1 - n_fail / K` permite puntuar y ordenar multiples candidatos generados para una misma referencia, seleccionando el de mayor consistencia sin intervencion humana.
- Control de calidad en produccion de contenido: integrado en un pipeline de publicacion, filtra imagenes que no preservan la identidad del sujeto antes de su aprobacion, usando el estado `fail` por item como criterio de rechazo configurable.
- Auditoria y explicabilidad: la critica verbal por item permite generar informes legibles para equipos de producto o cumplimiento, documentando por que una imagen se considero inconsistente.
- Investigacion en evaluacion de modelos generativos: sirve como baseline reproducible para comparar metodos de generacion condicionada por referencia, con un protocolo de prompt fijado y salida validada por esquema.
- Ajuste fino de generadores: los veredictos por item se pueden agregar en un dataset de preferencias o de errores concretos, que alimente el reentrenamiento del generador en los rasgos que fallan con mas frecuencia.
- Deteccion de casos ambiguos: el estado `unjudgeable` permite enrutar a revision humana solo los items que el modelo no puede determinar, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 177.392.830.611 parametros, en BF16/FP16 los pesos ocupan aproximadamente 355 GB, lo que exige agregar VRAM entre varias GPU o recurrir a cuantizacion (no documentada).
- GPU recomendadas: no disponible en la informacion. Por tamano, el despliegue realista requiere nodos multi-GPU de clase A100/H100; no cabe en GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer actual en precision nativa.
- Opciones de despliegue: el autor indica servir con SGLang. La libreria declarada es transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de decodificacion recomendados: `temperature=0`, `top_p=1`, `top_k=-1`, `max_new_tokens=1500` (decodificacion determinista).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r2i-test | 177,4 B | no disponible | Juez VLM de consistencia de sujeto por checklist | qwen-community-license-1.0 | Hugging Face (anonimo) |
| CLIP score / similitud de embeddings | variable (tipicamente < 1 B) | limitado | Metrica agregada de similitud imagen-texto | abierta en la mayoria de variantes | amplia |
| Jueces VLM genericos (p. ej. familia Qwen-VL) | variable | variable | Evaluacion generalista imagen-texto | segun modelo | amplia |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. Frente a metricas de similitud, la diferencia cualitativa es que r2i-test ofrece veredictos por item y explicacion, a costa de un coste computacional muy superior.

## Limitaciones y advertencias

- Publicacion anonima vinculada a un articulo en revision doble ciego: el modelo puede cambiar o retirarse, y la documentacion es minima.
- No se documentan sesgos conocidos, composicion del dataset mas alla del numero de ejemplos, ni cobertura demografica de los pares referencia-candidato.
- Riesgo de alucinacion en la critica verbal: el campo `desc` es texto generado y puede justificar veredictos con razonamientos no sustentados en la imagen.
- El estado `unjudgeable` puede enmascarar fallos reales si se agrega sin inspeccion, ya que la formula de recompensa lo cuenta como aprobado.
- Longitud de contexto e idiomas soportados no disponibles; no se garantiza comportamiento fuera del formato de prompt de entrenamiento.
- La licencia es la del backbone (qwen-community-license-1.0, etiquetada como `other`); es imprescindible revisar sus terminos antes de cualquier uso comercial.
- El modelo esta especializado en juicio de consistencia de sujeto; no debe emplearse como evaluador general ni como generador de imagenes.
- Tamano de 177 B parametros y repositorio de 354,8 GB: inviable en hardware de consumo y costoso en inferencia.
- No se documentan pruebas de robustez frente a imagenes adversarias, dominios fuera de distribucion o checklists mal formadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodeZzz/r2i-test
- Fichero de licencia del repositorio: https://huggingface.co/CodeZzz/r2i-test/blob/main/LICENSE
- Prompt de inferencia: `inference/prompt.py` (dentro del repositorio)
- Contrato de salida: `inference/contract.py` (dentro del repositorio)
- Paper, blog o demo: no disponible en la informacion proporcionada.
