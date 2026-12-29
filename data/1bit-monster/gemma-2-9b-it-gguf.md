# 1bit-MONSTER/gemma-2-9b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-2-9b-it-GGUF` es un repositorio de cuantizacion GGUF (Q4_K_M) del modelo instruct `google/gemma-2-9b-it` de Google. No es un entrenamiento nuevo: el autor del repo (1bit-MONSTER) re-aloja sin modificar los bytes de la cuantizacion Q4_K_M publicada por bartowski en la revision `d731033f3dc4018261fd39896e50984d398b4ac5`, y anade mediciones de rendimiento realizadas sobre hardware AMD Strix Halo con su propio motor de inferencia (1bit engine).

El modelo base Gemma 2 9B IT tiene 9.241.705.984 parametros y esta pensado para generacion de texto conversacional, razonamiento y codigo en un unico archivo de pesos cuantizado de unos 5,8 GB de repositorio. La relevancia de este repo concreto no esta en una innovacion arquitectonica propia, sino en que documenta cifras medidas de una ruta de despliegue local (llama.cpp sobre multiples capas en GPU integrada) en una plataforma de consumo como el Ryzen AI Max+ 395.

Al tratarse de un mirror de terceros, la ficha describe tanto lo poco que el propio repo declara como las caracteristicas conocidas del modelo base al que referencia; todo dato no presente en la informacion proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2); detalles internos del base no disponibles en la ficha |
| Parametros totales | 9.241.705.984 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF; metadatos con tecnica imatrix) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy (ficheros `LICENSE` y `NOTICE` incluidos) |
| Formato de pesos | GGUF (`gemma-2-9b-it-Q4_K_M.gguf`) |

Otros datos del repo: tamano del repositorio 5,8 GB, 644 descargas, 0 likes, creado el 2026-09-26 y actualizado el 2026-12-28. Tags: `gguf`, `base_model:google/gemma-2-9b-it`, `base_model:quantized:google/gemma-2-9b-it`, `license:gemma`, `endpoints_compatible`, `region:us`, `imatrix`, `conversational`.

## Arquitectura y entrenamiento

Este repositorio no incluye entrenamiento ni cuantizacion propia: es un re-host sin cambios de la cuantizacion Q4_K_M de bartowski (`bartowski/gemma-2-9b-it-GGUF`, revision `d731033f3dc4018261fd39896e50984d398b4ac5`). La model card indica explicitamente que los bytes no se han cuantizado, convertido ni re-escrito, y que la unica aportacion del autor son las mediciones de rendimiento.

El modelo base es `google/gemma-2-9b-it`. La informacion proporcionada no detalla numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, mecanismos de atencion ni innovaciones como decodificacion especulativa; todos esos puntos se consideran no disponibles a efectos de esta ficha. La cuantizacion Q4_K_M reduce el peso de los tensores a 4 bits con mezcla de esquemas, y el tag `imatrix` sugiere uso de matrices de importancia para calibrar la cuantizacion.

## Capacidades

- Generacion de texto conversacional (tag `conversational` y sufijo `-it` del modelo base).
- Razonamiento y respuesta a preguntas en formato dialogo; la model card indica que el archivo responde correctamente a una pregunta conocida.
- Soporte de cuantizacion GGUF con compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su carga en motores tipo llama.cpp.
- Ejecucion en el motor 1bit engine mediante `1bit serve -m gemma-2-9b-it-Q4_K_M.gguf --device hrx`.
- Capacidades detalladas de codigo, matematicas, multilingueismo, tool calling, uso de agentes, vision o modo de pensamiento (etiquetas think): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: con el motor 1bit engine y `-ngl 99` el modelo se ejecuta integramente en la GPU Radeon 8060S, adecuado para prototipos de un unico usuario sin servicio en la nube.
- Evaluacion de rendimiento de motores GGUF: el repo ofrece cifras reproducibles de `llama-bench` (pp512 y tg128) utiles para comparar backends (HRX frente al antiguo backend Vulkan).
- Despliegue de bajo coste en hardware de consumo: con 9,24 B de parametros en Q4_K_M los pesos ocupan aproximadamente el tamano del archivo GGUF, lo que evita requisitos de VRAM dedicada de gama alta.
- Chat interno sobre documentos: al ser un modelo instruct, puede usarse como base para resumir y responder preguntas en flujos de trabajo de escritorio, siempre que se respete la licencia Gemma.
- Generacion de texto en aplicaciones offline: el formato GGUF y la compatibilidad con endpoints permiten integrarlo en utilidades de escritorio o entornos sin conectividad.
- Banco de pruebas para cuantizacion: util para validar que la cuantizacion Q4_K_M mantiene respuestas correctas frente al modelo original `google/gemma-2-9b-it` en casos de uso concretos.
- Referencia para pipelines de inferencia en Linux sobre iGPU y NPU XDNA 2, segun la guia de Strix Halo enlazada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas cifras son mediciones de rendimiento de inferencia del propio autor:

| Metrica | HRX (llama.cpp build `5776842df`) | Vulkan (backend retirado, 2026-09) |
|---|---|---|
| pp512 (prefill, tokens/s) | 326 ± 2 | 960 |
| tg128 (generacion, tokens/s) | 12 ± 0,1 | 28,4 |

Medido el 2026-11-28 en un AMD Ryzen AI Max+ 395 (Radeon 8060S) con `llama-bench -p 512 -n 128 -r 3` y `--device HRX0 -ngl 99`, en una ventana y con la maquina compartida. No hay comparativa frente a otros modelos cuantizados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo GGUF Q4_K_M y el tamano de repositorio de 5,8 GB son la referencia para el espacio ocupado en memoria/GPU.
- Hardware de referencia del autor: AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S y NPU XDNA 2, en Linux; el modelo cabe integramente en la GPU (`-ngl 99`).
- GPU dedicadas recomendadas (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado para tarjetas especificas; el autor demuestra ejecucion en iGPU de Strix Halo.
- Opciones de despliegue: llama.cpp (via 1bit engine o directo con GGUF), `1bit serve -m gemma-2-9b-it-Q4_K_M.gguf --device hrx`; otros motores (vLLM, Ollama, TGI) no estan confirmados en la informacion disponible.
- Rendimiento medido: 326 ± 2 tok/s en prefill (pp512) y 12 ± 0,1 tok/s en generacion (tg128) con el backend HRX; 960 tok/s y 28,4 tok/s respectivamente con el antiguo backend Vulkan.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables. La unica referencia directa es el original de Google y la cuantizacion de bartowski:

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| `1bit-MONSTER/gemma-2-9b-it-GGUF` | 9,24 B | GGUF Q4_K_M | Gemma Terms | Mirror sin cambios de bartowski con mediciones en Strix Halo |
| `bartowski/gemma-2-9b-it-GGUF` | 9,24 B | GGUF Q4_K_M | Gemma Terms | Origen de la cuantizacion re-alojada |
| `google/gemma-2-9b-it` | 9,24 B | Safetensors (base) | Gemma Terms | Modelo base instruct |

No hay datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Es un mirror de terceros: el autor no ha cuantizado ni convertido los pesos, por lo que cualquier problema de la cuantizacion original de bartowski se hereda sin verificacion adicional por parte de este repo.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: el uso comercial y los casos permitidos estan sujetos a esas condiciones y a la politica de usos prohibidos de Google; deben revisarse antes de produccion.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion proporcionada.
- Contexto e idiomas: no disponibles; no se puede confirmar el rendimiento en castellano ni la longitud maxima de secuencia desde esta ficha.
- Las cifras de rendimiento se midieron en una maquina compartida, en una unica ventana y con `-r 3`; no son representativas de cargas concurrentes ni de otros backends.
- El backend Vulkan citado con mejores cifras (960 tok/s prefill, 28,4 tok/s generacion) fue retirado del motor, por lo que esas cifras no son reproducibles con la version actual.
- La ausencia de likes y el bajo numero de descargas (644) indican poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-2-9b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Cuantizacion original: https://huggingface.co/bartowski/gemma-2-9b-it-GGUF
- Motor 1bit (GitHub, Apache-2.0): https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Perfil del autor y familias: https://huggingface.co/1bit-MONSTER#families
- Punto de partida del autor: https://huggingface.co/1bit-MONSTER#start-here
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
