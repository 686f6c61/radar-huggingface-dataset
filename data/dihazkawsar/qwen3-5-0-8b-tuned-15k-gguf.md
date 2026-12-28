# dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF

## Resumen

`dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF` es el repositorio de cuantizaciones GGUF publicadas por el usuario dihazkawsar sobre su modelo afinado `dihazkawsar/qwen3.5-0.8b-tuned-15k`, derivado de la familia Qwen3.5 en su variante de 0,8B (etiquetada tambien como Qwen3.5-0.8B y compatible con el pipeline `image-text-to-text`). La familia Qwen3.5 es de tipo multimodal: admite entrada de imagen y texto, segun indican el pipeline declarado, los tags `qwen-vl`, `multimodal`, `vision` y la inclusion de un proyector visual `mmproj`.

El objetivo del repositorio es ofrecer builds de inferencia local en CPU y GPU de gama baja, con cuantizaciones desde 8 bits hasta 1,5-1,75 bits con imatrix, un proyector visual en BF16 y borradores especulativos DFlash2 de 15 tokens. Es relevante ahora por dos motivos: permite ejecutar un modelo multimodal en equipos de consumo o perifericos (*edge*), y anade decodificacion especulativa sobre un modelo de menos de mil millones de parametros, donde la relacion coste/ganancia de los borradores es especialmente atractiva.

Los pesos completos declarados en los metadatos del Hub suman 98.861.824 parametros, aunque la etiqueta comercial habla de 0,8B; la discrepancia conviene verificarla en el repo base antes de dimensionar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (perteneciente a la familia Qwen3.5; etiquetado con `qwen-vl` y pipeline `image-text-to-text`, lo que implica componentes de proyector visual) |
| Parametros totales | 98.861.824 (metadatos del Hub); etiquetado como 0,8B |
| Parametros activos | No aplica segun la informacion disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (imatrix), Q2_K (imatrix), IQ2_XXS (imatrix), IQ1_M (imatrix), IQ1_S (imatrix); ademas BF16 y Q8_0 para el borrador DFlash2 y BF16 para el `mmproj` |
| Idiomas soportados | Ingles (`en` segun la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

Tamano del repositorio completo: 11,0 GB, repartido entre todos los ficheros de cuantizacion, el proyector visual, los borradores DFlash2 y el `imatrix.gguf`.

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no documenta la arquitectura interna, los datos de entrenamiento ni el proceso de afinado: remite al repositorio principal `dihazkawsar/qwen3.5-0.8b-tuned-15k` para los detalles del fine-tuning. Lo unico deducible de la informacion proporcionada es que el modelo pertenece a la familia Qwen3.5, con soporte declarado de entrada de imagen y texto, y que existe un proyector visual independiente (`mmproj-BF16.gguf`) en formato GGUF, lo que indica que la torre de vision se ejecuta separada del decodificador de lenguaje en el ecosistema llama.cpp.

La innovacion tecnica destacable del repositorio es la inclusion de borradores DFlash2 de 15 tokens, usados como modelo draft en decodificacion especulativa (`--spec-type draft-dflash2`). Tambien se emplea cuantizacion *imatrix* para las variantes de 1 y 2 bits, lo que reduce la perdida de calidad respecto a cuantizaciones ingenuas en esos rangos tan agresivos.

## Capacidades

- Generacion de texto y chat conversacional (`conversational`, pipeline `image-text-to-text`).
- Comprension de imagen: requiere cargar `mmproj-BF16.gguf` junto con el GGUF de lenguaje; sin el proyector solo hay texto.
- Decodificacion especulativa con borradores DFlash2 de 15 tokens para acelerar la inferencia.
- Ejecucion en CPU y en GPU de gama baja gracias a cuantizaciones desde 327,9 MiB (IQ1_S) hasta 774,2 MiB (Q8_0).
- Integracion directa con llama.cpp (`llama-cli`, `llama-mtmd-cli`) y Ollama (`ollama run hf.co/...`), con etiquetas para LM Studio.
- Soporte de `endpoints_compatible`, lo que sugiere compatibilidad con APIs de tipo OpenAI.
- No se documenta en la informacion disponible soporte de *tool calling*, razonamiento multi-paso, audio ni generacion de codigo especifica.

## Casos de uso

- Inferencia local en portatil o Raspberry Pi: con el build Q4_K_M (509,9 MiB) o IQ2_XXS (346,9 MiB) el modelo cabe holgadamente en RAM de sistema y permite chat de texto sin GPU, usando llama.cpp u Ollama.
- Descripcion de imagenes en el dispositivo (*edge*): cargando `mmproj-BF16.gguf` con `llama-mtmd-cli` se obtiene un asistente de vision que funciona en equipos sin tarjeta grafica dedicada, util para prototipos de accesibilidad o catalogacion de fotos.
- Prototipado rapido de aplicaciones de IA generativa: el modelo sirve como endpoint valido en arquitecturas OpenAI-compatibles (`endpoints_compatible`) antes de escalar a modelos mayores, con coste de recarga minimo.
- Evaluacion de cuantizaciones: el repositorio incluye desde Q8_0 hasta IQ1_S con imatrix y un `imatrix.gguf`, lo que permite medir la degradacion de calidad por bit y elegir el punto optimo de compresion.
- Banco de pruebas de decodificacion especulativa: los borradores DFlash2 permiten experimentar con distintos ratios draft/target y tipos de borrador (BF16 y Q8_0) en un modelo pequeno, donde medir aceleracion es rapido.
- Agentes locales con presupuesto de memoria reducido: un SLM multimodal de 0,8B puede comprobarse con ventanas de 8.192 tokens (segun el ejemplo del README) para tareas de extraccion de datos, anotacion o clasificacion en pipelines embebidos.
- Educacion y talleres de IA open source: el tamano de los ficheros permite que alumnos lo ejecuten en clase y observen tanto la inferencia multimodal como la especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe ficheros, tamanos y comandos de ejecucion, sin cifras de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun los tamanos de fichero publicados):
  - IQ1_S: 327,9 MiB (+ overhead de runtime)
  - IQ1_M: 335,0 MiB
  - IQ2_XXS: 346,9 MiB
  - Q2_K: 411,2 MiB
  - Q3_K_M: 449,9 MiB
  - Q4_K_M (recomendado): 509,9 MiB
  - Q5_K_M: 553,9 MiB
  - Q6_K: 600,6 MiB
  - Q8_0: 774,2 MiB
  - Para entrada de imagen: sumar `mmproj-BF16.gguf` (197,7 MiB)
  - Para especulacion: sumar `DFlash2-Q8_0` (110,7 MiB) o `DFlash2-BF16` (199,1 MiB)
- GPU recomendadas: no hay recomendaciones explicitas en la informacion; por tamano, cualquier GPU consumer con 2-4 GB de VRAM es suficiente. La model card enfatiza `cpu-inference` y `edge-ai`.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas y modelos antiguos; tambien en CPU y dispositivos ARM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (`hf.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF:Q4_K_M`), LM Studio y, por `endpoints_compatible`, servidores con API OpenAI-compatible.
- Latencia y throughput: no disponible; no hay cifras publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF` | ~98,9M (etiquetado 0,8B) | No disponible (ejemplo con 8.192) | Si (con `mmproj`) | Apache 2.0 | GGUF en Hugging Face, llama.cpp, Ollama |
| `dihazkawsar/qwen3.5-0.8b-tuned-15k` (base) | ~98,9M | No disponible | Si | Apache 2.0 | Repo base |
| Otras variantes Qwen3.5 de ~0,8B | No disponible en esta busqueda | No disponible | Segun variante | Apache 2.0 (familia Qwen) | Hugging Face |
| SLMs multilingues tipo Gemma 3n, SmolVLM | No disponible en esta busqueda | No disponible | Si | Segun modelo | Hugging Face |

La comparativa detallada con alternativas concretas no esta respaldada por datos de esta busqueda; los identificadores del repositorio solo aportan la referencia al modelo base y a la familia Qwen3.5. Cualquier cifra de rendimiento comparativa requeriria consultar los respectivos repositorios oficiales.

## Limitaciones y advertencias

- El modelo es un fine-tuning de tercera parte de un SLM de 0,8B: se han usado datos externos (posiblemente relacionados con Bangladesh, segun el tag `bangladesh`) que el autor no detalla en esta model card; pueden existir sesgos de composicion del dataset de afinado.
- Con menos de mil millones de parametros el riesgo de alucinacion es alto en tareas factuales, razonamiento complejo y matematicas; conviene limitar su uso a tareas acotadas o como paso previo.
- Las cuantizaciones IQ1_S, IQ1_M e IQ2_XXS (imatrix) son experimentales y en esos rangos la perdida de calidad puede ser significativa, especialmente en multimodalidad.
- El soporte multilingue no esta documentado: la model card declara solo `en`; no se debe asumir castellano ni otros idiomas sin evaluarlo.
- La longitud de contexto efectiva no se declara; el `-c 8192` del ejemplo es una opcion de runtime, no una garantia de calidad en ventanas largas.
- La entrada de Imagen exige `mmproj-BF16.gguf`: si se omite, las peticiones multimodales fallaran o degradaran; en despliegues de servidor hay que incluir siempre el proyector.
- El uso de `--spec-type draft-dflash2` requiere una version de llama.cpp que soporte ese modo; en clientes desactualizados no funcionara.
- Los metadatos del Hub (98,86M parametros) no concuerdan con la etiqueta de 0,8B; conviene verificar el numero real de parametros en el repo base antes de calcular presupuestos de memoria o latencia.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias explicitas de calidad ni soporte; los resultados sobre datos reales deben validarse internamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF
- Repositorio del modelo base afinado: https://huggingface.co/dihazkawsar/qwen3.5-0.8b-tuned-15k
- Ejecucion en Ollama: `ollama run hf.co/dihazkawsar/qwen3.5-0.8b-tuned-15k-GGUF:Q4_K_M`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
