# balllvin/dory-2.0-DL-OBLITERATED-GGUF

## Resumen

Dory 2.0 DL OBLITERATED GGUF es la distribucion cuantizada en GGUF, publicada por el usuario balllvin, del modelo Dory2.0-4B-OBLITERATED: un transformer con bucle dinamico (looped transformer, orientado a razonamiento iterativo) de 4.116.202.816 parametros y etiquetado como variante abliterated, es decir, con las direcciones de rechazo eliminadas del espacio de activaciones del modelo base. El paquete es relevante porque anade, junto a los pesos, un router unificado (`router.d2rt`) que decide una vez por turno cuantos bucles de computacion aplicar al transformer (1, 2 o 4) en lugar de ejecutar siempre los cuatro, con el objetivo de ahorrar computo en prompts sencillos y en pasos intermedios de agentes multiturno.

El modelo se describe como derivado de Nemotron y se orienta a generacion de texto conversacional en ingles, con soporte de modo de razonamiento (`--reasoning on`, etiquetas think) y de contextos de hasta 32.768 tokens segun el ejemplo de lanzamiento publicado. El repositorio ofrece cuatro cuantizaciones (BF16 ~8 GB, Q8_0 ~4 GB, Q4_K_M ~3 GB y Q4_0 ~2 GB) y un tamano total de repo de 17,8 GB.

Esta es una version preliminar de bucle dinamico por turno (no por token), con muy poca traccion en el Hub (0 descargas, 0 likes, creada y actualizada el 30 de diciembre de 2026) y resultados de evaluacion modestos en tareas de codigo complejas. Aun asi, es un caso interesante para quienes estudian arquitecturas con computo recurrente y estrategias de asignacion adaptativa de profundidad en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) y enrutado dinamico de profundidad por turno; identificado como tipo dory2/nemotron con modo de cache KV recurrente `per_loop` |
| Parametros totales | 4.116.202.816 (4,12 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server`; no se especifica si es el maximo nativo) |
| Tipos de cuantizacion | BF16 (~8 GB), Q8_0 (~4 GB), Q4_K_M (~3 GB), Q4_0 (~2 GB) |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF, mas `router.d2rt` (router Dory 2) |

## Arquitectura y entrenamiento

El modelo hereda de la variante base `balllvin/Dory2.0-4B-OBLITERATED` una arquitectura de tipo looped transformer: en lugar de apilar muchas capas distintas, un bloque transformer recurrente se ejecuta varias veces sobre la misma representacion, lo que permite cambiar la profundidad efectiva de computo en inferencia sin cambiar el numero de parametros. La release dinamica expone el numero de bucles como hiperparametro (`dory2.num_loops`) y requiere el modo de cache KV `per_loop` para mantener estado coherente entre iteraciones; el ejemplo de lanzamiento usa `--ctx-size 32768`, `--cache-type-k f16`, `--cache-type-v f16`, flash attention y `--no-context-shift`.

El componente diferencial es el router (`router.d2rt`), que inspecciona el prompt antes de generar y elige 1, 2 o 4 bucles para todo el turno. Es un bucle dinamico grueso por turno; el autor indica que el "super dynamic looping" (SDL) con decision por token esta en desarrollo y no forma parte de esta version. La variante "OBLITERATED" implica modificacion de pesos/activaciones tipo abliteration para reducir rechazos, pero no se documentan en la informacion disponible los detalles del dataset, el numero de tokens de entrenamiento, la composicion del corpus ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento activable (`--reasoning on`, etiquetas think).
- Razonamiento iterativo con profundidad de computo configurable (1, 2 o 4 bucles) y seleccion automatica por turno mediante `router.d2rt`.
- Escritura de codigo en tareas de un solo turno (evaluado en BigCodeBench Hard) y resolucion de tareas de terminal multiturno (evaluado en Terminal Bench 2).
- Uso en bucles de agente con multiples turnos, con trazas largas de comandos de shell.
- Decodificacion greedy reproducible (los benchmarks publicados usan greedy decoding).
- No se documenta soporte de tool calling/funciones, vision, audio, ni capacidades multilingues mas alla del ingles.
- No se documenta un modo de pensamiento distinto del razonamiento natural, ni decodificacion especulativa.

## Casos de uso

- Agente de terminal para automatizacion de sistemes: el modelo esta disenado explicitamente para tareas tipo arreglar un proceso, realizar comprobaciones de shell o corregir un repositorio de git. En Terminal Bench 2, la configuracion dinamica completa mas del doble de turnos que la configuracion de 4 bucles (10 frente a 5 de media) sin paradas por repeticion, lo que encaja con loops de agente donde cada paso es barato.
- Orquestacion de tareas de shell en pipelines de CI: reducir los bucles en comprobaciones rutinarias ahorra el 47.586 pases de bucle efectivos medidos en Terminal Bench 2 frente a los 54.379 de un bucle fijo, lo que permite ejecutar mas iteraciones antes de agotar presupuesto de computo.
- Generacion de codigo asistida en local: con cuantizaciones Q4 (~2-3 GB) se puede desplegar en un portatil o equipo de escritorio con GPU de 8 GB y 32.768 tokens de contexto, usando `llama-server` como backend compatible con API de chat.
- Exploracion de investigacion sobre arquitecturas looped: el par de modelos (bucles fijos 1/2/4 y router dinamico) y el dataset de trazas permiten estudiar el intercambio entre profundidad de computo y calidad sin reentrenar.
- Experimentacion con modelos abliterated: permite evaluar el efecto de la eliminacion de rechazos en tareas de razonamiento y generacion de codigo en un modelo de 4B, a costa de asumir los sesgos y riesgos documentados en la seccion de limitaciones.
- Inferencia local en entornos sin GPU dedicada: la cuantizacion Q4_0 (~2 GB) permite ejecutar el modelo en CPU con llama.cpp, aunque sin rendimiento medido en los datos disponibles.
- Evaluacion de enrutado de profundidad en produccion: el router puede integrarse via `dory2 infer` o el branch de `llama-server` de Dory 2 para medir coste por turno frente a una configuracion fija.

## Benchmarks y rendimiento

| Benchmark | Dynamic | 4 loops | 2 loops | 1 loop |
|---|---|---|---|---|
| BigCodeBench Hard | 2/15 (13 %) | 4/15 (27 %) | 4/15 (27 %) | 2/15 (13 %) |
| Terminal Bench 2.1 | 2/12 (17 %) | 0/12 (0 %) | 1/12 (8 %) | 3/12 (25 %) |

| Metrica | Dynamic | 4 loops | 2 loops | 1 loop |
|---|---|---|---|---|
| Tokens generados en BigCodeBench Hard | 58.551 | 52.695 | 75.655 | 72.275 |
| Pases de bucle efectivos en BigCodeBench Hard | 234.204 | 210.780 | 151.310 | 72.275 |
| Tokens generados en Terminal Bench 2.1 | 30.650 | 8.311 | 18.902 | 54.379 |
| Pases de bucle efectivos en Terminal Bench 2.1 | 47.586 | 33.244 | 37.804 | 54.379 |

Todos los numeros corresponden al checkpoint BF16 con razonamiento natural activado y decodificacion greedy. El autor senala que en BigCodeBench Hard el router mantuvo los 15 prompts en 4 bucles, de modo que la puntuacion dinamica coincide con la de 1 bucle (13 %), muy por debajo del 27 % de 2 y 4 bucles; en Terminal Bench 2.1 la configuracion dinamica obtiene 17 % frente al 0 % de 4 bucles, con cero paradas por repeticion. En el texto se menciona tambien un resultado de FITQ del 0 % con 1 bucle y del 13 % con BF16, pero no se proporciona detalle adicional de esa comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB en BF16, 4 GB en Q8_0, 3 GB en Q4_K_M y 2 GB en Q4_0, segun el propio autor, sin contar la cache KV (f16) para 32.768 tokens, que anade entre 1 y 2 GB segun el tamanio de la ventana y el modo `per_loop`.
- GPU recomendadas: no se indican en la informacion disponible. Por tamanio, caben en GPUs consumer tipo RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4070 Ti (12 GB) o RTX 3060 (12 GB) en Q8_0 o menores, y en A100 (40/80 GB) o H100 para BF16 y mayor concurrencia.
- Caben en GPU consumer: si, en todas las cuantizaciones Q4 y Q8 con margen amplio; BF16 (~8 GB) cabe en GPU de 12 GB o mas.
- Opciones de despliegue: `llama-server` del branch de Dory 2 (compatible con endpoints de chat, `--jinja`, flash attention, `-ngl 999`) y `dory2 infer` para enrutado dinamico por turno con `router.d2rt`. No se documenta soporte de vLLM, TGI, Ollama, TensorRT-LLM o transformers estandar porque la arquitectura requiere soporte de bucles y cache `per_loop`.
- Latencia y throughput estimados: no disponibles.
- Nota operativa: el autor recomienda `--parallel 1` y especifica `--override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"` en el ejemplo de lanzamiento, lo que implica que la implementacion depende de claves KV especificas de esta arquitectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 DL OBLITERATED (este modelo) | 4,12 B | 32.768 tokens (ejemplo de lanzamiento) | BigCodeBench Hard 13 % (dynamic), Terminal Bench 2.1 17 % | OpenMDW-1.1 | GGUF + router en el Hub |
| Dory2.0-4B-OBLITERATED (modelo base) | 4,12 B | no disponible | no disponible | OpenMDW-1.1 (segun tag del repo derivado) | Hugging Face, pesos base |
| Modelos de 4B densos tipo Nemotron/llama | no disponible en la informacion proporcionada | no disponible | no disponible | variable | no disponible |

No se han publicado en la informacion disponible comparaciones directas frente a otros modelos comparables, ni resultados de benchmarks de terceros sobre este modelo.

## Limitaciones y advertencias

- El autor califica la release como preliminar: el router decide el numero de bucles una vez por turno, no por token, y el "super dynamic looping" por token estara en desarrollo.
- El enrutado dinamico empeora la puntuacion de BigCodeBench Hard frente a 4 bucles fijos (13 % frente a 27 %) porque el router mantiene los 15 prompts en 4 bucles; no se garantiza ahorro de computo en tareas de razonamiento largo de un solo turno.
- Las puntuaciones de BigCodeBench Hard son bajas en todas las configuraciones (maximo 27 % con 4 bucles), lo que limita su uso como generador de codigo en produccion sin verificacion adicional.
- La variante OBLITERATED implica que se han eliminado mecanismos de rechazo del modelo base; esto puede aumentar respuestas no deseadas o inseguras en dominios sensibles y no se cuantifica en la informacion disponible.
- Solo se declara ingles como idioma soportado; no hay evidencia de buen rendimiento en castellano o en otros idiomas.
- La licencia es OpenMDW-1.1 con `license: other`; no hay en la informacion disponible una clarificacion de los terminos de uso comercial y de restricciones especificas angadas a la variante abliterated.
- Riesgo de alucinacion y sesgos: no se proporcionan datos de evaluacion de sesgos ni tasas de alucinacion; con 4B parametros y sin documentacion de datos de entrenamiento, el riesgo es desconocido.
- La inferencia depende de un branch especifico de `llama-server` y de un router propietario (`router.d2rt`); no hay evidencia de compatibilidad con backends de produccion estandar.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, lo que reduce la evidencia de uso en practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Dataset con resultados y trazas de evaluacion: https://huggingface.co/datasets/balllvin/dory-2-dl-eval-results
- Herramienta de inferencia dory2: https://github.com/Balllvin/dory2-infer
