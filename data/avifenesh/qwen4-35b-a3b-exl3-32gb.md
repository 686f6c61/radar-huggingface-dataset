# Avifenesh/Qwen4-35B-A3B-EXL3-32GB

## Resumen

Qwen4-35B-A3B-EXL3-32GB es una cuantizacion EXL3 (formato de ExLlamaV3) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Qwen. La publica el usuario Avifenesh y esta pensada para ejecutarse en GPUs de 32 GB, en concreto la RTX 5090 (aunque las mediciones se hicieron sobre una RTX PRO 6000 Blackwell con un limite de 31,5 GiB del asignador de PyTorch).

El objetivo de esta build es dejar mas espacio para el contexto en una GPU de 32 GB: con una cache de 64K ocupa 26,01 GiB tras la carga y alcanza un pico de 27,58 GiB durante el scoring. Los pesos ocupan 47,1 GB en disco y la tabla de embeddings requiere otros 20,8 GB de RAM del sistema. La cuantizacion aplica una media de 5,4500 bits por peso en los expertos enrutados, 8 bits en la cabeza de salida y reutiliza el backbone y la tabla de embeddings de la rama 5.13bpw_h6_ng8 de turboderp.

Es relevante porque permite desplegar un MoE de 35B parametros totales con 64K de contexto en hardware de consumo de gama alta, con una calidad medida cercana a BF16 (KL medio de 0,01835 y 96,81% de acuerdo top-1 frente al modelo original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B (segun nombre del modelo) |
| Longitud de contexto | 64K en la configuracion de ejemplo (cache de 65.536 tokens) |
| Tipos de cuantizacion | EXL3: 5,4500 bpw de media en expertos enrutados, 8 bits en cabeza de salida, backbone de la rama 5.13bpw_h6_ng8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. Esta build no reentrena el modelo: cuantiza los expertos y la cabeza de salida del Qwen4-35B-A3B original mediante la herramienta drinkme, y toma el resto de tensores del backbone, la tabla de embeddings y un drafter opcional de 5 bits de la rama 5.13bpw_h6_ng8 de turboderp.

La innovacion principal es el ajuste de la cuantizacion para maximizar la calidad dentro de un presupuesto de 32 GB. El autor evaluo 49.749 tokens de asistente procedentes de 120 conversaciones y ajusto las builds comparando la divergencia KL y el acuerdo top-1 frente a BF16: esta build obtiene un KL medio de 0,01835 y un 96,81% de acuerdo top-1, frente a 0,02193 / 96,41% de la rama 5.13 de turboderp y 0,01730 / 96,85% de la rama 6.08. La mayor diferencia entre builds se observa en texto multilingue. El prompt de ejemplo muestra que el modelo soporta un modo de razonamiento con etiquetas think y un parametro de esfuerzo de razonamiento ("Reasoning effort is set to off").

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B parametros totales y unos 3B activos.
- Modo de razonamiento configurable mediante etiquetas think y un ajuste de esfuerzo de razonamiento en el prompt de sistema.
- Conversaciones multi-turno con contexto de hasta 64K tokens.
- Capacidades multilingues: el autor menciona texto multilingue como dominio evaluado, aunque no se detallan los idiomas soportados.
- Cuantizacion EXL3 optimizada para ExLlamaV3 con CUDA, pensada para GPUs de 32 GB.
- Posible decodificacion especulativa mediante un drafter opcional de 5 bits incluido en la rama de origen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional con contexto largo en una GPU de 32 GB: el modelo cabe con una cache de 64K tokens (26,01 GiB tras la carga, pico de 27,58 GiB), lo que permite mantener conversaciones extensas o procesar documentos largos sin fragmentar el contexto.
- Analisis de documentos extensos: con 64K de ventana se pueden introducir informes, contratos o articulos completos y hacer preguntas sobre ellos en una unica pasada.
- Generacion de codigo asistida en local: un MoE de 35B con unos 3B activos ofrece buena calidad de generacion con un coste de computo reducido, adecuado para entornos de desarrollo sin acceso a la nube.
- Razonamiento con esfuerzo configurable: el parametro de esfuerzo de razonamiento permite desactivar el modo think para respuestas rapidas o activarlo para tareas de razonamiento mas complejas, ajustando latencia y calidad.
- Despliegue en estaciones de trabajo con RTX 5090: el modelo esta etiquetado para RTX 5090 y permite inferencia local en hardware de consumo de gama alta, con 20,8 GB adicionales de RAM del sistema para la tabla de embeddings.
- Evaluacion de cuantizaciones y ajuste de calidad: la metodologia del autor (KL medio y acuerdo top-1 sobre 49.749 tokens de 120 conversaciones) sirve como referencia para comparar builds EXL3 en distintos presupuestos de VRAM.
- Procesamiento por lotes con ExLlamaV3: la libreria exllamav3 con CUDA permite integrar el modelo en pipelines de generacion por lotes en servidores con GPU de 32 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16:

| Checkpoint | Cargado con 64K | KL medio | Acuerdo top-1 |
|---|---:|---:|---:|
| turboderp 5.13 | 24,27 GiB | 0,02193 | 96,41% |
| Esta build (EXL3-32GB) | 26,01 GiB | 0,01835 | 96,81% |
| turboderp 6.08 | 28,02 GiB | 0,01730 | 96,85% |
| Build 6.0 bpw de Avifenesh | 28,01 GiB | 0,01668 | 96,87% |

La evaluacion se realizo sobre 49.749 tokens de asistente procedentes de 120 conversaciones. Un KL menor indica probabilidades de siguiente token mas cercanas a BF16.

## Requisitos de hardware

- VRAM estimada: 26,01 GiB tras la carga con cache de 64K y pico de 27,58 GiB durante el scoring, medido con un limite de 31,5 GiB del asignador de PyTorch.
- RAM del sistema: 20,8 GB adicionales para la tabla de embeddings.
- Disco: 47,1 GB de pesos (tamano del repo 47,3 GB).
- GPU recomendadas: RTX 5090 (32 GB) segun la etiqueta del modelo; las mediciones se hicieron en una RTX PRO 6000 Blackwell. No se ha probado en una RTX 5090 fisica.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: ExLlamaV3 (version 1.7.4 usada por el autor) con CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL medio / top-1) | VRAM con 64K | Licencia |
|---|---|---|---|---|---|
| Esta build (EXL3-32GB) | 35B totales, ~3B activos | 64K | 0,01835 / 96,81% | 26,01 GiB | Apache 2.0 |
| turboderp 5.13 | 35B totales, ~3B activos | 64K | 0,02193 / 96,41% | 24,27 GiB | Apache 2.0 |
| turboderp 6.08 | 35B totales, ~3B activos | 64K | 0,01730 / 96,85% | 28,02 GiB | Apache 2.0 |
| Build 6.0 bpw de Avifenesh | 35B totales, ~3B activos | 64K | 0,01668 / 96,87% | 28,01 GiB | Apache 2.0 |

Todas las alternativas son cuantizaciones EXL3 del mismo modelo base Qwen4-35B-A3B. Esta build ocupa un punto intermedio: 2 GiB menos que las builds de 6.0 bpw con una perdida de calidad pequena, y 1,7 GiB mas que la rama 5.13 con mejor fidelidad. No se dispone de comparativas con modelos de otros formatos o familias en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como cualquier modelo de lenguaje, puede generar contenido incorrecto.
- Limitaciones de contexto o idioma: el contexto de ejemplo es de 64K tokens; los idiomas soportados no se detallan y el autor senala el texto multilingue como el dominio donde mas se nota la diferencia entre builds.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso de licencia.
- La cuantizacion introduce perdida de fidelidad frente a BF16 (KL medio de 0,01835, acuerdo top-1 del 96,81%), mayor en texto multilingue.
- Requiere ExLlamaV3 con CUDA; no es compatible con otros runners sin conversion.
- El modelo se midio en una RTX PRO 6000 Blackwell, no en una RTX 5090 fisica; el comportamiento real en una 5090 no esta verificado.
- Necesita 20,8 GB de RAM del sistema para la tabla de embeddings, ademas de la VRAM.
- El recuento de parametros no esta verificado; el tamano de 35B y los 3B activos provienen del nombre del modelo.
- El ejemplo de la model card incluye etiquetas think en el prompt; el modo de razonamiento debe configurarse correctamente para evitar respuestas vacias o truncadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-32GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama 5.13bpw_h6_ng8 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/5.13bpw_h6_ng8
- Rama 6.08bpw_h6_ng8 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/6.08bpw_h6_ng8
- Build 6.0 bpw de Avifenesh: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-6.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta drinkme: https://github.com/avifenesh/drinkme
- Metodologia y resultados por dominio: https://github.com/avifenesh/drinkme/blob/main/docs/results.md#qwen4-35b-a3b
