# Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit

## Resumen

LvW-Dictate-1.5B-MLX-8bit es una version cuantizada a 8 bits del modelo LvW-Dictate-1.5B, publicada por el usuario Lucasgitguy-co. La cuantizacion se ha generado con `mlx_lm.convert` y esta pensada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo Llama de 1.500 millones de parametros, orientado a generacion de texto conversacional y a tareas de limpieza de dictado (eliminacion de disfluencias en transcripciones).

La relevancia de esta variante reside en que mantiene una fidelidad muy alta respecto al modelo original en BF16 (divergencia KL media de 0,0030 y 96,9 % de coincidencia en el token mas probable) mientras reduce el espacio de pesos a aproximadamente 1,1 GB en el repositorio. Esto permite ejecutar el modelo en portatiles Apple con 16 GB de memoria unificada a velocidades de 75 tokens por segundo en generacion greedy (medido en un Apple M4).

El modelo se distribuye bajo licencia Apache 2.0, esta etiquetado para ingles y forma parte de un ecosistema mas amplio del autor que incluye la version BF16, una version GGUF y scripts de calibracion (`lvw-calibrate`) y de evaluacion de divergencia KL (`lm_kld.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de Llama) |
| Parametros totales | 1,5B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama y pertenece a la categoria de modelos de 1,5B parametros orientados a generacion de texto conversacional. Esta version concreta es una cuantizacion a 8 bits producida con `mlx_lm.convert` a partir del checkpoint base `Lucasgitguy-co/LvW-Dictate-1.5B` (commit `3c46930`), sin reentrenamiento adicional. Los datos de entrenamiento del modelo original no se detallan en la informacion disponible, aunque los datasets referenciados en los metadatos (`Lucasgitguy-co/lvw-dictate-cleanup` y `amaai-lab/DisfluencySpeech`) apuntan a un ajuste orientado a limpieza de dictado y eliminacion de disfluencias sobre transcripciones en ingles.

La innovacion tecnica verificable en esta publicacion es el proceso de calibracion y evaluacion de cuantizacion: el autor publica un conjunto de calibracion con su `heldout.txt`, resultados de divergencia KL frente al modelo BF16 medidos al estilo de `llama-perplexity` (32 fragmentos de 512 tokens, puntuando la segunda mitad, 8.160 tokens en total) y un script de benchmark (`lm_kld.py`). La cuantizacion 8 bits MLX logra KLD media 0,0030, percentil 99 de 0,015 y 96,9 % de coincidencia en el token mas probable, valores proximos a los de OpenVINO int8 en CPU (0,0076 y 94,6 %) y muy superiores a MLX 4 bits (0,2803 y 72,3 %).

## Capacidades

- Generacion de texto autoregresiva en ingles, con estilo conversacional.
- Limpieza de dictado: eliminacion de disfluencias, muletillas y repeticiones en transcripciones (tarea principal del modelo base).
- Generacion de texto general: la prueba de humo incluida en la model card produce "The capital of France is Paris" a partir del prompt correspondiente.
- Soporte de prompting conversacional segun la etiqueta `conversational`.
- No consta soporte documentado de tool calling, function calling, modo pensamiento, vision ni audio.
- No consta soporte multilingue mas alla del ingles.
- Ejecucion nativa en Apple Silicon via MLX.

## Casos de uso

- Limpieza de transcripciones de dictado en aplicaciones de notas por voz: el modelo esta ajustado sobre datasets de disfluencias (`DisfluencySpeech`, `lvw-dictate-cleanup`) y su version 8 bits MLX permite ejecutarlo localmente en un Mac con 16 GB a ~75 tok/s, eliminando muletillas y repeticiones antes de guardar la nota.
- Asistentes de escritura offline en macOS: al estar en formato MLX y ocupar ~1,3 GB en memoria pico (segun el smoke test), puede integrarse en apps de escritorio para autocorreccion, reformulacion o generacion de borradores sin conexion.
- Prototipado rapido de pipelines de texto en portatiles Apple: util para desarrolladores que quieran validar prompts o flujos conversacionales en local antes de desplegar en servidor, con fidelidad casi identica al modelo BF16 (KLD 0,0030).
- Transcripcion de reuniones con posprocesado: encadenado a un ASR (no incluido) el modelo puede actuar como etapa de normalizacion de texto, puntuacion y eliminar repeticiones en transcripciones de reuniones en ingles.
- Educacion y demos locales de cuantizacion: la publicacion incluye scripts de calibracion y evaluacion KLD, por lo que sirve como caso practico para estudiar el impacto de la cuantizacion 8 bits frente a 4 bits con metricas reproducibles.
- Generacion de texto corto en entornos con restricciones de memoria: al caber en ~1,3 GB de memoria pico, es adecuado para tareas de resumen breve, clasificacion o reescritura en dispositivos con 16 GB de RAM unificada.
- Evaluacion comparativa de backends: el autor publica cifras frente a OpenVINO int8/int4 y GGUF Q4_K_M, lo que permite usar este repo como referencia para decidir el formato de despliegue en funcion de latencia y fidelidad.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos el 2026-12-08; KLD frente a LvW-Dictate-1.5B BF16, commit `3c46930`, 8.160 tokens evaluados; velocidad con 128 tokens nuevos, greedy, Apple M4 16 GB):

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit (este repo) | 0,0030 | 0,015 | 96,9 % | 75,0 |
| MLX 4bit | 0,2803 | 1,640 | 72,3 % | 125,1 |
| OpenVINO int8 (CPU) | 0,0076 | 0,036 | 94,6 % | 30,5 |
| OpenVINO int4 (CPU) | 0,1377 | 0,806 | 80,7 % | 21,0 |
| GGUF Q4_K_M (llama.cpp, mismo texto) | 0,1144 (plano) / 0,0221 (dinamico) | no disponible | no disponible | no disponible |

Prueba de humo incluida en la model card (greedy, `mlx_lm.generate`):

| Metrica | Valor |
|---|---|
| Prompt | 18 tokens, 52,626 tok/s |
| Generacion | 7 tokens, 26,240 tok/s |
| Memoria pico | 1,304 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: la prueba de humo indica un pico de 1,304 GB para la cuantizacion MLX 8 bits; el repositorio ocupa 1,1 GB.
- Plataforma: MLX requiere Apple Silicon (segun la medicion, Apple M4 con 16 GB de memoria unificada).
- GPU: no aplica en el sentido CUDA; esta variante concreta no esta pensada para A100, H100 ni RTX 4090 al estar en formato MLX, aunque el modelo base BF16 podria ejecutarse en otras plataformas con las herramientas adecuadas.
- Consumer GPU: si, en equipos Apple Silicon; no consta soporte nativo en GPUs NVIDIA o AMD para este repo.
- Despliegue: `mlx_lm.generate` (comando documentado en la model card). Para otros backends existen el repo GGUF del mismo autor (llama.cpp) y las variantes OpenVINO mencionadas en la tabla comparativa.
- Latencia y throughput: ~75 tok/s de generacion greedy en M4 16 GB (128 tokens nuevos); 52,6 tok/s de procesamiento de prompt y 26,2 tok/s de generacion en el smoke test corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-MLX-8bit (este) | 1,5B | no disponible | KLD 0,0030 vs BF16; 75 tok/s en M4 | Apache 2.0 | Hugging Face (MLX) |
| LvW-Dictate-1.5B BF16 | 1,5B | no disponible | Referencia de fidelidad | Apache 2.0 | Hugging Face |
| LvW-Dictate-1.5B GGUF Q4_K_M | 1,5B | no disponible | KLD 0,1144 plano / 0,0221 dinamico | Apache 2.0 | Hugging Face (llama.cpp) |
| OpenVINO int8 (referido en la card) | 1,5B | no disponible | KLD 0,0076; 30,5 tok/s en CPU | Apache 2.0 | Referido en la model card |

No se dispone de datos de modelos externos comparables (por ejemplo, otros 1,5B ajustados a limpieza de dictado) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16 (KLD 0,0030 media, percentil 99 de 0,015), pequena pero no nula; no es identica al modelo original.
- Esta variante esta limitada a plataformas Apple Silicon por el uso de MLX; en otros entornos debe usarse la version BF16, GGUF o OpenVINO.
- El modelo esta etiquetado para ingles; no se documenta soporte multilingue.
- No se documenta la longitud de contexto; no debe asumirse una ventana amplia sin verificarlo.
- El modelo base esta ajustado a limpieza de dictado; para tareas generales puede tener un comportamiento mas estrecho que un modelo generalista de su tamano.
- Riesgo de alucinacion no evaluado en la informacion disponible; como todo modelo generativo de 1,5B, conviene validar salidas en produccion.
- Impacto de sesgos no evaluado ni documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion y distribucion de la licencia, sin restricciones adicionales conocidas.
- El recuento de descargas y likes es bajo (76 descargas, 0 likes en el momento de la consulta), lo que implica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Version GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset de limpieza de dictado: https://huggingface.co/datasets/Lucasgitguy-co/lvw-dictate-cleanup
- Dataset de disfluencias: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
