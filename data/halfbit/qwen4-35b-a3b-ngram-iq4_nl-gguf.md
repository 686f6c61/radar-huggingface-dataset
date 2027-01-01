# halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF

## Resumen

halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF es la segunda pieza de un build GSQ-RCO para Qwen4-35B-A3B: una tabla n-gram cuantizada a IQ4_NL que ocupa 11,52 GB, frente a los 40,96 GB de la tabla original en BF16 y los 21,76 GB de la versión Q8_0 de ISTA-DASLab. No es un modelo ejecutable por sí solo: necesita emparejarse con un primer fichero GGUF del build GSQ-RCO (por ejemplo, el IQ3_XXS de ISTA-DASLab) para formar un GGUF de dos partes `-00001-of-00002` / `-00002-of-00002`.

El modelo subyacente es Qwen4-35B-A3B del equipo Qwen, un MoE de 35B de parámetros totales y 3B activos según la nomenclatura del nombre. La tabla n-gram se usa en el mecanismo GSQ-RCO de cuantización desarrollado por IST Austria DASLab (artículos arXiv 2604.18556 y 2605.00649). El interés práctico está en que reduce el coste en disco de la tabla de 40,96 GB a 11,52 GB manteniendo métricas de código muy cercanas (HumanEval+ 89,6 % frente a 88,4 % en BF16), lo que permite builds GSQ-RCO en GPUs de consumo.

La ficha se publica con licencia Apache-2.0, 4.456 descargas y actualización el 1 de enero de 2027. Se recomienda precaución: la tabla IQ4_NL solo se ha evaluado en tareas de código; para recuerdo de nombres y hechos raros el autor recomienda Q8_0 o BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo contiene la tabla n-gram del build GSQ-RCO; el modelo base Qwen4-35B-A3B es MoE según la nomenclatura) |
| Parametros totales | 20.480.458.752 en los pesos del repo (corresponden a la tabla n-gram, no al modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL (tabla n-gram); K-quants no son aplicables porque las filas miden 128 valores |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (parte 2 de 2, tabla n-gram) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de cero, sino una tabla n-gram cuantizada. La tabla se obtiene a partir de la versión BF16 de ISTA-DASLab mediante `ngram_quant.py`, que invoca `ggml_quantize_chunk` de ggml para reescribir el tipo y los datos del tensor, conservando claves de split, nombre y forma. Se eligió IQ4_NL porque las filas de la tabla tienen 128 valores de ancho, lo que impide usar K-quants.

La validación del script consistió en generar una tabla Q8_0 y compararla con la de ISTA-DASLab: la cabecera y el primer millón de filas son idénticas byte a byte. Sobre 2.000 filas muestreadas, la similitud coseno frente a BF16 es de 0,997 para IQ4_NL y de 0,99999 para Q8_0. El SHA-256 del fichero publicado es `d5e3b768841c4f1fdfe9deda85694ad09dc39be1aec7e1fd20ef56b78688af1c`. No se detalla en la información disponible arquitectura interna de Qwen4-35B-A3B, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto y código en el modelo subyacente Qwen4-35B-A3B (no verificable en este repo, que solo aporta la tabla).
- La tabla n-gram se orienta, según la documentación del proyecto GSQ-RCO, al recuerdo de nombres y hechos raros, aunque el autor solo ha evaluado tareas de código.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Multilingüismo: no disponible.

## Casos de uso

- Despliegue de Qwen4-35B-A3B GSQ-RCO en una GPU de consumo: al reducir la tabla de 40,96 GB (BF16) a 11,52 GB (IQ4_NL), el build completo cabe en GPUs de 24 GB combinando con un primer fichero IQ3_XXS de ISTA-DASLab.
- Evaluación comparativa de cuantizaciones GSQ-RCO: usar esta tabla junto con las versiones BF16 y Q8_0 para medir el impacto de la cuantización de la tabla en HumanEval+ y MBPP+.
- Generación de código asistida en local: el autor reporta HumanEval+ 89,6 % y MBPP+ 71,2 % con el primer fichero IQ3_XXS, lo que lo hace apto para autocompletado y refactorización en entornos sin nube.
- Investigación sobre tablas n-gram y decodificación: la tabla es la pieza que almacena las probabilidades n-gram usadas por el mecanismo GSQ-RCO; útil para reproducir experimentos de los artículos de ISTA-DASLab.
- Integración en llama.cpp como segunda parte de un GGUF de dos ficheros: útil para pipelines que ya sirven modelos GGUF y quieren añadir un build GSQ-RCO sin cambiar el servidor.
- Pruebas de robustez de cuantización: comparar la caída de similitud coseno (0,997 en IQ4_NL frente a 0,99999 en Q8_0) ayuda a decidir el compromiso tamaño/calidad en producción.

## Benchmarks y rendimiento

Resultados reportados por el autor de la tabla (todos con el primer fichero IQ3_XXS de ISTA-DASLab, en Splash 1.8.0):

| Tabla | Origen | Tamaño | HumanEval+ | MBPP+ | Strict tasks |
|---|---|---:|---:|---:|---:|
| BF16 | ISTA-DASLab | 40,96 GB | 88,4 % | 70,9 % | 85/96 |
| Q8_0 | ISTA-DASLab | 21,76 GB | 90,9 % | 70,1 % | 86/96 |
| IQ4_NL | este repo | 11,52 GB | 89,6 % | 71,2 % | 83/96 |

Las diferencias entre las tres tablas están, según el autor, dentro del ruido estadístico, y la velocidad de decodificación y de prompt varía menos del 2,2 % entre ellas. No hay benchmarks de MMLU, GSM8K ni de otras tareas fuera de código en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; la tabla IQ4_NL ocupa 11,52 GB y debe sumarse al tamaño del primer fichero GGUF (no especificado en la información disponible).
- GPU recomendadas: no disponibles. Por el tamaño, el build completo podría caber en GPUs de 24 GB o más, pero no se indica.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: llama.cpp (build b12977 carga y genera texto con esta tabla, sin benchmarks); servidor con `--ple Qwen4-35B-A3B-ngram-IQ4_NL.gguf` o enlace simbólico con nombre `-00002-of-00002.gguf`. Splash 1.8.0 es el runtime usado en los benchmarks del autor. No se documentan vLLM, Ollama ni TGI para esta tabla.
- Latencia y throughput: no disponibles; solo se indica variación inferior al 2,2 % respecto a las otras tablas.

## Comparativa con modelos similares

| Tabla | Licencia | Tamaño | HumanEval+ | MBPP+ | Strict tasks |
|---|---|---:|---:|---:|---:|
| BF16 (ISTA-DASLab) | Apache-2.0 | 40,96 GB | 88,4 % | 70,9 % | 85/96 |
| Q8_0 (ISTA-DASLab) | Apache-2.0 | 21,76 GB | 90,9 % | 70,1 % | 86/96 |
| IQ4_NL (halfbit) | Apache-2.0 | 11,52 GB | 89,6 % | 71,2 % | 83/96 |

No se dispone de información sobre otras tablas n-gram o builds GSQ-RCO alternativos fuera de los publicados por ISTA-DASLab y halfbit (`omp` y `abliterated + omp`).

## Limitaciones y advertencias

- No es un modelo ejecutable por sí solo: requiere un primer fichero GGUF GSQ-RCO compatible (`-00001-of-00002.gguf`), ya sea de ISTA-DASLab o de los otros repositorios de halfbit.
- Las métricas de Hugging Face ("4-bit, 20B parameters") describen la tabla, no el modelo: no confundir con Qwen4-35B-A3B.
- K-quants no funcionan con esta tabla porque las filas miden 128 valores; las alternativas son IQ4_NL, Q8_0 o BF16.
- El autor solo ha evaluado tareas de código. Para recuerdo de nombres y hechos raros recomienda Q8_0 o BF16 (los que recomienda ISTA-DASLab), lo que sugiere mayor degradación de la tabla IQ4_NL en ese tipo de tarea.
- Los benchmarks se ejecutaron con Splash 1.8.0 y ajustes concretos; no se ha medido con llama.cpp b12977 pese a que carga.
- Ligera bajada de strict tasks (83/96 frente a 85/96 en BF16 y 86/96 en Q8_0), aunque el autor la atribuye a ruido.
- Aplicaciones que no siguen enlaces simbólicos necesitan una copia del fichero con el nombre esperado.
- Riesgo de alucinación y sesgos específicos del modelo Qwen4-35B-A3B no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-ngram-IQ4_NL-GGUF
- Modelo base GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Build omp de halfbit: https://huggingface.co/halfbit/Qwen4-35B-A3B-omp-GSQ-RCO-GGUF
- Build abliterated + omp: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Repositorio IST-DASLab: https://github.com/IST-DASLab
- Artículo GSQ: https://arxiv.org/abs/2604.18556
- Artículo RCO: https://arxiv.org/abs/2605.00649
