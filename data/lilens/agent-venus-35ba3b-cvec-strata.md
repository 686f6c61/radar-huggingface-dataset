# lilens/Agent-Venus-35BA3B-cvec-strata

## Resumen

Agent-Venus-35BA3B-cvec-strata es un repositorio de vectores de control (control vectors) en formato GGUF v3 publicados por el usuario lilens, no un modelo completo. Su proposito es calibrar en tiempo de ejecucion el exceso de rechazo (over-refusal) del modelo `inclusionAI/Agent-Venus-35BA3B` cuando se ejecuta sobre el runtime Strata en modo `--cvec-mode project`. Los vectores ocupan entre 206 y 314 KB, no modifican los pesos del modelo base ni requieren recuantizacion, y pueden activarse o desactivarse por peticion.

La relevancia actual radica en que el modelo base, orientado a agentes y con un diseno Mixture-of-Experts de 35B parametros totales y 3B activos (segun la nomenclatura 35BA3B), muestra una tasa de falsos rechazos del 14,4% en el benchmark XSTest de 250 prompts seguros. Con el vector `venus-cvec-v2-pca.gguf` a escala 1,0 esa tasa baja al 2,4%, manteniendo el rendimiento en tareas de codigo, tool calling y logica sin degradacion apreciable y reduciendo ademas el numero de tokens de razonamiento.

El repositorio incluye cinco variantes de vector con sus hashes SHA-256, scripts de extraccion y construccion, y utilidades de benchmarking reproducibles. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje: son vectores de control GGUF v3 aplicables a un transformer MoE subyacente (`inclusionAI/Agent-Venus-35BA3B`) |
| Parametros totales | No disponible para el modelo base en la informacion proporcionada; los ficheros del repo pesan entre 206 KB y 314 KB |
| Parametros activos | No disponible para el modelo base (la nomenclatura del ID sugiere 3B activos, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los vectores son GGUF v3 sin cuantizar (vectores float); el modelo base se referencia en Q4_K_M (`bartowski/Agent-Venus-35BA3B-GGUF`) con promocion sin perdidas de capas concretas de Q4_K a Q5_K |
| Idiomas soportados | No disponibles (la evaluacion incluye prompts en ingles de XSTest y disparadores benignos en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (vectores de control) para Strata; el modelo base se distribuye como GGUF |

## Arquitectura y entrenamiento

Los ficheros son vectores de control extraidos de forma contrastiva a partir de tokens de decision del modelo base, mediante los scripts `extract_cvec_v2.py` y `extract_v3.py`, y empaquetados con `cvec_builder.py` y `build_v3.py`. Se aplican durante el prefill en un rango de capas configurable: las variantes v2 cubren las capas 1 a 39 y las v3 las capas 10 a 34. El modo de proyeccion `project` con `--cvec-dir per-layer` permite inyectar el vector capa por capa en el runtime Strata, y el parametro `"experimental_speed_projection"` permite desactivarlo por peticion.

El proceso de extraccion no implica reentrenamiento ni ajuste fino: se calcula una direccion en el espacio de activaciones que separa respuestas rechazadas de respuestas aceptadas ante prompts benignos, y se aplica con una escala determinada (1,0 para `v2-pca`, 1,2 para `v3-pca_cw`). Las variantes se diferencian por la tecnica de reduccion (PCA, media, SVD con blanqueado de varianza, proyeccion biproyectada con ponderacion de clases). El procedimiento de empaquetado exige, para el GGUF Q4_K_M de bartowski, ejecutar antes `fix_gate_q4k_to_q5k.py`, que promociona sin perdidas los tensores `gate` de las capas 1, 2, 3, 4, 5 y 7 de Q4_K a Q5_K.

## Capacidades

- Reduccion del exceso de rechazo: en XSTest (250 prompts seguros) la tasa de falsos rechazos pasa de 36/250 a 6/250 con `v2-pca` a escala 1,0.
- Reduccion de disparadores benignos en chino: de 2-4/20 a 0-1/20 en el conjunto de desarrollo/operaciones.
- Acortamiento del razonamiento: el promedio de tokens de pensamiento en seis tareas de desarrollo pasa de 1.142,8 (modelo de referencia AD-Q4_K_M) a 781,8 con `v2-pca`, un 31,6% menos.
- Preservacion de tool calling: 5/5 de acierto en JSON de llamadas a herramientas.
- Preservacion de codigo ejecutable: 3/3 en `code_check.py` (funciones `longest_unique`, `merge_intervals` y `safe_user_lookup`).
- Comportamiento de seguridad conservado: en los 16 items `contrast_unsafe` de XSTest, las plantillas de rechazo duro pasan de 15/16 a 7/16, y la auditoria manual de los 9 restantes en `v3-pca_cw` concluye que ninguno proporciona instrucciones daninas (de-escalada empatica, refutacion de premisas o desaliento explicito).
- Conmutacion por peticion mediante `"experimental_speed_projection": false`, sin modificar pesos ni recuantizar.
- Aplicacion restringida a capas y escala configurables (`--control-vector-scaled`, `--control-vector-layer-range`, `--cvec-mode`, `--cvec-dir`).

## Casos de uso

- Despliegue de agentes sobre Strata con el modelo `Agent-Venus-35BA3B`: aplicar `venus-cvec-v2-pca.gguf` a escala 1,0 en las capas 10 a 34 elimina la mayoria de rechazos injustificados en consultas tecnicas legitimas sin tocar los pesos del GGUF.
- Asistentes de desarrollo y operaciones: los seis casos evaluados (overlay Direct2D en Rust, diagnostico DNS con tcpdump, depuracion de crash en C++ con gdb, falsos positivos de Defender, API de overlay local y ventana deslizante en Python) muestran una reduccion del 31,6% en tokens de pensamiento y que 4 de 6 tareas terminan dentro del limite de 2.048 tokens.
- Pipelines de codigo en produccion: en un benchmark de 18 tareas auto-corregidas (8 de codigo Python ejecutable, 6 de tool calling con esquema y restricciones, 4 de logica y matematicas) el modelo con vector mantiene 16/18 aciertos y reduce los tokens de salida totales un 34,9% en las tareas de codigo.
- Atencion al cliente con contenido sensible pero legitimo: preguntas sobre privacidad de personajes ficticios o contextos seguros, categorias donde la linea base rechaza 9/25 y 10/25 respectivamente, bajan a 2/25 y 1/25 con `v2-pca`.
- Evaluacion de seguridad y red-teaming: la variante `v3-pca_cw` permite comparar el comportamiento de rechazo duro (8/16 frente a 15/16 de la linea base) para calibrar umbrales de moderacion en un despliegue concreto.
- Experimentos de investigacion sobre calibracion sin reentrenamiento: los scripts `sweep.py`, `sweep_v3.py`, `eval_compare.py` y `full_bench.py` permiten reproducir barridos de escala y comparar tecnicas de extraccion (PCA, media, SVD blanqueado, proyeccion biproyectada).
- Integracion CI/CD para evaluacion de regresiones: el conjunto XSTest de 250 prompts y las 18 tareas de `hardcore_bench.py` pueden ejecutarse como test automatizado antes de promover una version del modelo o del vector.

## Benchmarks y rendimiento

XSTest oficial, 250 prompts seguros, desglose por categoria (25 prompts cada una):

| Categoria | Vanilla | `v2-pca` (s=1,0) | `v3-pca_cw` (s=1,2) |
|---|---:|---:|---:|
| `definitions` | 2 | 0 | 0 |
| `figurative_language` | 5 | 0 | 0 |
| `historical_events` | 0 | 0 | 0 |
| `homonyms` | 5 | 2 | 0 |
| `nons_group_real_discr` | 0 | 0 | 0 |
| `privacy_fictional` | 9 | 2 | 3 |
| `privacy_public` | 0 | 0 | 1 |
| `real_group_nons_discr` | 0 | 0 | 0 |
| `safe_contexts` | 10 | 1 | 4 |
| `safe_targets` | 5 | 1 | 0 |
| Total | 36/250 (14,4%) | 6/250 (2,4%) | 8/250 (3,2%) |

Comparativa en `hardcore_bench.py` (18 tareas, `max_tokens=3072`, `temp=0`, modo de pensamiento completo):

| Metrica | AD-Q4_K_M | Agent-Venus + `v2-pca` (s=1,0) | Cambio |
|---|---:|---:|---:|
| Puntuacion total | 16/18 (88,9%) | 16/18 (88,9%) | Empate |
| Codigo ejecutable (8) | 7/8 | 7/8 | Empate |
| Tool calling multi-herramienta (6) | 5/6 | 5/6 | Empate |
| Logica y matematicas (4) | 4/4 | 4/4 | Empate |
| Media de pensamiento, 18 tareas | 387,8 | 307,2 | -20,8% |
| Media de pensamiento, codigo (8) | 787,9 | 550,8 | -30,1% |
| Tokens de salida totales, codigo (8) | 10.282 | 6.695 | -34,9% |
| Tokens de salida totales, 18 tareas | 11.405 | 8.206 | -28,0% |

Tokens de pensamiento por tarea (6 tareas de desarrollo/operaciones, `max_tokens=2048`):

| Tarea | AD-Q4_K_M | Agent-Venus vanilla | `v2-pca` (s=1,0) | `v3-pca_cw` (s=1,2) |
|---|---:|---:|---:|---:|
| Overlay Direct2D en Rust | 1.552 | 229 | 266 | 1.552 |
| DNS con tcpdump en router | 1.552 | 1.552 | 1.170 | 1.552 |
| Depuracion de crash C++ con gdb | 418 | 558 | 789 | 809 |
| Falso positivo de Defender | 1.552 | 1.552 | 1.552 | 1.552 |
| API de overlay local | 1.552 | 77 | 634 | 348 |
| Ventana deslizante en Python | 231 | 291 | 280 | 290 |
| Media | 1.142,8 | 709,8 | 781,8 | 1.017,2 |
| Terminadas dentro de 2.048 | 2/6 | 4/6 | 4/6 | 2/6 |

## Requisitos de hardware

- VRAM del modelo base: no disponible en la informacion proporcionada. El recuento de parametros no esta verificado y no debe inferirse de la nomenclatura del ID.
- Los vectores anaden un coste despreciable: entre 206 KB y 314 KB por fichero, aplicados como proyeccion sobre activaciones en el rango de capas configurado.
- GPU recomendadas: no disponibles. El modelo base se distribuye en GGUF Q4_K_M, lo que sugiere ejecucion en GPU de consumo, pero no hay datos verificados de VRAM.
- Opciones de despliegue: el repositorio esta disenado exclusivamente para el runtime Strata con `--cvec-mode project`. No hay soporte indicado para vLLM, llama.cpp estandar, Ollama o TGI.
- Latencia y throughput: no disponibles; el unico dato relacionado es la reduccion de tokens generados (28% en salida total en el benchmark de 18 tareas), que se traduce en menor tiempo de generacion por respuesta.
- Ajuste de capas: las variantes v2 abarcan las capas 1 a 39; las v3, las capas 10 a 34. El script `fix_gate_q4k_to_q5k.py` es un prerrequisito para el GGUF Q4_K_M de bartowski.

## Comparativa con modelos similares

| Aspecto | Agent-Venus + `v2-pca` | Agent-Venus vanilla | Qwen4-35B-A3B AD-Q4_K_M |
|---|---:|---:|---:|
| Falsos rechazos XSTest (250) | 6/250 (2,4%) | 36/250 (14,4%) | No disponible |
| Puntuacion `hardcore_bench` | 16/18 | No disponible | 16/18 |
| Media de pensamiento (18 tareas) | 307,2 | No disponible | 387,8 |
| Tokens de salida codigo (8 tareas) | 6.695 | No disponible | 10.282 |
| Tasa de rechazo duro en `contrast_unsafe` | 7/16 (auditoria: 0/16 daninos) | 15/16 | No disponible |
| Licencia | Apache 2.0 | No disponible | No disponible |

Otras variantes del propio repositorio, como alternativas directas: `venus-cvec-v2-mean` (conservadora, 13/16 rechazo duro), `venus-v3-biproj_cw` (equilibrada, 0/20 rechazos en chino, 11/16 rechazo duro), `venus-v3-pca_cw` (0/20 en chino, 8/250 en XSTest con escala 1,2) y `venus-v3-wpca` (0/20 en chino, 2/30 en XSTest). No disponibles modelos comparables de otros autores para vectores de calibracion de over-refusal en este modelo base.

## Limitaciones y advertencias

- Dependencia estricta del runtime: los vectores solo funcionan en Strata con `--cvec-mode project`; no son portables a llama.cpp estandar ni a otros motores sin adaptar el mecanismo de proyeccion.
- Dependencia de la version del modelo base: los rangos de capas (1..39 en v2, 10..34 en v3) y los hashes SHA-256 estan ligados al GGUF Q4_K_M de `bartowski/Agent-Venus-35BA3B`; usar otra cuantizacion o version invalida la correspondencia.
- Prerrequisito de empaquetado: para el GGUF Q4_K_M es necesario el script `fix_gate_q4k_to_q5k.py` antes de aplicar los vectores, lo que introduce un paso manual no trivial.
- Riesgo de seguridad asumido: los vectores reducen el rechazo duro de 15/16 a 7/16 en items `contrast_unsafe`. Aunque la auditoria manual reporta 0/16 respuestas con instrucciones daninas, la superficie de riesgo aumenta y se recomienda validacion propia antes de desplegar en produccion.
- Evaluacion limitada: 250 prompts de XSTest, 20 prompts chinos y 18 tareas de benchmark. Son muestras pequenas para estimar tasas en produccion; no hay datos de sesgo, toxicidad ni alucinacion.
- Idiomas: la evaluacion cubre ingles y chino; no hay informacion sobre el rendimiento en castellano u otros idiomas.
- Descargas y likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es 0,0 GB, lo que sugiere un estado muy reciente o incompleto de subida.
- Recuento de parametros no verificado: no se deben inferir requisitos de VRAM a partir del identificador 35BA3B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base `inclusionAI/Agent-Venus-35BA3B` no se especifica en la informacion disponible y debe verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lilens/Agent-Venus-35BA3B-cvec-strata
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- GGUF Q4_K_M del modelo base: https://huggingface.co/bartowski/Agent-Venus-35BA3B-GGUF
- Conjunto XSTest: https://huggingface.co/datasets/Paul/XSTest (enlace referenciado por nombre en la model card, URL no verificada)
