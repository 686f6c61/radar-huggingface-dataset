# mlboydaisuke/edge-llm-bench-files

## Resumen

`mlboydaisuke/edge-llm-bench-files` no es un modelo entrenado, sino un repositorio de ficheros GGUF cuantizados creados para el proyecto [edge-llm-bench](https://github.com/john-rocky/edge-llm-bench), una herramienta que compara runtimes de inferencia en el mismo modelo siempre que cada runtime almacene cada grupo de pesos al mismo numero de bits. El repositorio empaqueta cuantizaciones derivadas de tres modelos base de la familia Qwen3: `ccore/Qwen3.5-4B-3D-Coder`, `Qwen/Qwen3-4B` y `Qwen/Qwen3.8-27B`.

Su relevancia es metodologica: permite comparar de forma justa llama.cpp frente a LiteRT-LM (y otros runtimes) sin que las diferencias de rendimiento se deban a esquemas de cuantizacion distintos. Cada fichero GGUF replica exactamente los anchos de cuantizacion de un fichero `.litertlm` equivalente de la organizacion `litert-community`. El repositorio ocupa 37,0 GB y esta publicado bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles concretos no disponibles) |
| Parametros totales | 4.022.468.096 (metadatos del Hub; corresponde al modelo de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q8_0 (embeddings y/o cabeza segun fichero), F32 para tensores pequenos como norms |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: contiene cuantizaciones GGUF generadas a partir de modelos Qwen3 ya existentes. Los ficheros incluidos son cuatro:

- `Qwen3.5-4B-3D-Coder/Qwen3.5-4B-3D-Coder-Q4_0-head-emb-Q8_0.gguf`, derivado de `ccore/Qwen3.5-4B-3D-Coder` (revision `4b9f05f3a0382725b679c5e32a338b88acaf0064`), con cuerpo Q4_0, embedding Q8_0 y cabeza ligada al embedding.
- `Qwen3-4B/Qwen3-4B-Q4_0-pure.gguf`, derivado de `Qwen/Qwen3-4B` (revision `1cfa9a7208912126459214e8b04321603b3df60c`), con cuerpo y embedding Q4_0 y cabeza ligada al embedding.
- `Qwen3.8-27B/Qwen3.8-27B-Q4_0-pure.gguf`, derivado de `Qwen/Qwen3.8-27B` (revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`), con cuerpo, embedding y cabeza en Q4_0.
- `Qwen3.8-27B/Qwen3.8-27B-Q4_0-head-emb-Q8_0.gguf`, del mismo modelo base, con cuerpo Q4_0 y embedding y cabeza en Q8_0.

En todos los casos los tensores pequenos (norms, etc.) se mantienen en F32. La innovacion tecnica no esta en el modelo sino en el emparejamiento exacto de anchos de cuantizacion con los ficheros LiteRT-LM equivalentes (`Qwen3.5-4B-3D-Coder_mixed_int4_ekv16384.litertlm`, `qwen3_4b_mixed_int4.litertlm`, `Qwen3.8-27B_wi4b32_32k.litertlm` y `Qwen3.8-27B_mixed_int4.litertlm`), lo que permite aislar el efecto del runtime en las mediciones. No se dispone de informacion sobre datos de entrenamiento, tokens, RLHF o DPO, ya que corresponde a los modelos base originales.

## Capacidades

Las capacidades heredadas dependen del modelo base Qwen3 subyacente; el repositorio en si solo aporta los pesos cuantizados:

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Razonamiento y generacion de codigo, especialmente en el fichero derivado de `Qwen3.5-4B-3D-Coder`.
- Ejecucion en CPU x86-64 Linux mediante llama.cpp (probado con la build b12986).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Benchmarking de runtimes de inferencia: comparar llama.cpp frente a LiteRT-LM ejecutando el mismo modelo con identicos anchos de cuantizacion por grupo de pesos, eliminando el sesgo por cuantizacion distinta.
- Validacion de despliegue en edge: comprobar el rendimiento real de modelos Qwen3 de 4B y 27B en CPU x86-64 Linux antes de llevarlos a dispositivos con recursos limitados.
- Reproducibilidad de mediciones: los ficheros fijan revisiones concretas de los modelos base (`4b9f05f3...`, `1cfa9a72...`, `37561816...`), lo que permite reproducir experimentos de forma exacta.
- Seleccion de esquema de cuantizacion: comparar `Q4_0-pure` frente a `Q4_0-head-emb-Q8_0` en el mismo modelo (Qwen3.8-27B) para medir el impacto de cuantizar embeddings y cabeza a 8 bits.
- Evaluacion de calidad conversacional en local: usar los ficheros con `llama-cli` para pruebas rapidas de generacion de texto (`-p "Hello" -n 256 -st -rea off`).
- Integracion en pipelines de CI: automatizar la descarga y ejecucion de los GGUF con `hf download` y llama.cpp para detectar regresiones de rendimiento entre versiones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio proporciona los ficheros de entrada para ejecutar `edge-llm-bench`, pero no incluye tablas de resultados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 37,0 GB en total (los cuatro ficheros juntos). Los modelos de 4B en Q4_0 son manejables en equipos consumer; el de 27B en Q4_0 requiere bastante mas memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (el autor solo documenta pruebas en CPU x86-64 Linux).
- Opciones de despliegue: llama.cpp (probado con la build b12986 en CPU x86-64 Linux); compatibilidad con vLLM, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| edge-llm-bench-files (este repo) | 4.022.468.096 (metadatos; incluye tambien ficheros de 27B) | no disponible | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-4B (base) | 4B (aprox.) | no disponible | Apache-2.0 | Hugging Face |
| ccore/Qwen3.5-4B-3D-Coder (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (aprox.) | no disponible | Apache-2.0 | Hugging Face |

La diferencia clave frente a los modelos base es que este repositorio no contiene pesos en precision original, sino cuantizaciones GGUF emparejadas con ficheros LiteRT-LM para benchmarking de runtimes.

## Limitaciones y advertencias

- No es un modelo entrenado: es un conjunto de ficheros cuantizados para benchmarking; no debe tratarse como un modelo nuevo con capacidades propias.
- Los pesos estan cuantizados a Q4_0 (y Q8_0 en embeddings/cabeza segun fichero), lo que introduce perdida de precision respecto a los modelos base.
- El repositorio mezcla ficheros de modelos de tamanos distintos (4B y 27B), por lo que las comparativas deben hacerse siempre entre ficheros del mismo modelo base.
- Las pruebas documentadas se limitan a llama.cpp b12986 en CPU x86-64 Linux; no hay evidencia de rendimiento en GPU.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de Apache-2.0.
- Descargas y likes registrados: 0, lo que indica un repositorio recien creado y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Proyecto edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Modelo base ccore/Qwen3.5-4B-3D-Coder: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- LiteRT-LM Qwen3.5-4B-3D-Coder: https://huggingface.co/litert-community/Qwen3.5-4B-3D-Coder
- LiteRT-LM Qwen3-4B: https://huggingface.co/litert-community/Qwen3-4B
- LiteRT-LM Qwen3.8-27B: https://huggingface.co/litert-community/Qwen3.8-27B
