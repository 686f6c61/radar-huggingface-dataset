# ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25

## Resumen

SDAR-DLoop B32 GSM8K unlooped tuned step 25 es un checkpoint de ajuste fino mediante LoRA sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. El modelo emplea una arquitectura de difusion por bloques (block-diffusion) con 2.043.409.408 parametros totales y esta especializado en razonamiento matematico sobre GSM8K, entrenado con GRPO (Group Relative Policy Optimization) y un peso KL de 0,005.

El checkpoint corresponde al paso 25 de un entrenamiento que aplica 42 modulos LoRA de rango 32 en las capas 14 a 19, sin bucle adicional (unlooped). La relevancia de esta publicacion radica en que documenta el proceso de ajuste con refuerzo sobre un modelo de difusion de bloques, una familia arquitectonica distinta de los transformers autorregresivos clasicos, y proporciona un harness reproducible para evaluar el rendimiento en GSM8K.

El modelo esta pensado para generacion de texto con capacidades de razonamiento matematico, con una ventana de generacion de hasta 512 tokens en la comprobacion intermedia y hasta 2.000 tokens en el harness completo. Su licencia e idiomas no estan especificados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (sdar_dloop) sobre transformer, con LoRA de rango 32 en capas 14-19 |
| Parametros totales | 2.043.409.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion hasta 512 tokens en check intermedio; hasta 2.000 tokens en harness completo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en SDAR-1.7B-Chat-b32, un modelo de difusion por bloques (block-diffusion) con backbone congelado durante el ajuste. El entrenamiento aplica LoRA de rango 32 en 42 modulos distribuidos en las capas 14 a 19, con una tasa de aprendizaje de 2e-4 y un peso KL de 0,005 sobre el conjunto de entrenamiento de GSM8K. El checkpoint corresponde al paso 25 de un run "unlooped", es decir, sin bucle adicional de refinamiento; la LoRA se aplica en el pase ordinario.

La generacion utiliza un esquema de denoising por bloques con longitud de bloque 32, 32 pasos de denoising, estrategia de remasking `low_confidence_dynamic` y umbral de confianza 0,90. El backbone permanece congelado (probe64 SHA256 `fac1a29ca61415d3dcd9675d`, backbone completo SHA256 `5c0de8985f8251103586c1a1`), y solo la LoRA aprende. El modelo base fue ajustado con GRPO, una tecnica de optimizacion de politica con recompensas relativas de grupo.

## Capacidades

- Generacion de texto en formato conversacional (etiqueta `conversational`).
- Razonamiento matematico orientado a problemas de GSM8K, con evaluacion mediante grading estricto de `\boxed{}`.
- Generacion con decodificacion por difusion de bloques y remasking dinamico por baja confianza.
- Soporte de ajuste fino mediante LoRA (rango 32, capas 14-19) sobre backbone congelado.
- Ejecucion reproducible mediante el modulo `sdar_dloop.generate` con parametros de bloque, pasos de denoising y umbral de confianza.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de RL sobre modelos de difusion de bloques: el checkpoint sirve como referencia intermedia (paso 25) para comparar curvas de aprendizaje con GRPO frente a otros pasos y configuraciones del harness.
- Investigacion en decodificacion por difusion: permite reproducir el esquema de denoising con block length 32, 32 pasos y remasking `low_confidence_dynamic` para estudiar el efecto del umbral de confianza (0,90) en la calidad de la respuesta.
- Generacion de soluciones matematicas de nivel escolar (GSM8K): el modelo produce respuestas con formato `\boxed{}` aptas para grading automatico en pipelines de evaluacion.
- Ajuste fino con LoRA sobre backbone congelado: sirve como plantilla para aplicar LoRA de rango 32 en capas 14-19 sobre modelos SDAR con un peso KL bajo (0,005) y tasa de aprendizaje 2e-4.
- Comparacion de checkpoints "unlooped" frente a variantes con bucle: el checkpoint documenta explicitamente que no debe pasarse `--adaptive-loop`, lo que permite aislar el efecto del bucle adicional en experimentos controlados.
- Reproduccion de benchmarks con harness completo: el modelo puede ejecutarse con el harness de 1.319 problemas y 2.000 tokens para validar la diferencia entre el check intermedio (200 problemas, 512 tokens, avg@3 77,5%) y el numero oficial (paso 50, 73,19%).

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| GSM8K (check intermedio, 200 problemas, cap 512 tokens, avg@3) | block length 32, 32 denoising steps, low_confidence_dynamic, threshold 0.90, temperature 1.0 | 77,5% |
| GSM8K (harness completo, paso 50, receta de este checkpoint) | 1.319 problemas, 2.000 tokens, temperature 1.0, top-p 1.0, top-k 0, 3 muestras, seed 42, grading `\boxed{}` | 73,19% |

Nota: el 77,5% corresponde a una comprobacion intermedia de 200 problemas con cap de 512 tokens y no es el numero oficial del harness completo. El numero oficial de la receta corresponde al paso 50 (73,19%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.043.409.408 parametros en safetensors (repo de 4,1 GB), la inferencia en precision completa requeriria del orden de 4-8 GB de VRAM, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible; el comando de ejemplo usa `--device cuda`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: modulo `sdar_dloop.generate` (repositorio drpheel/sdar_dloop) y libreria `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El harness usa 32 pasos de denoising por bloque, lo que implica multiples pasos de inferencia por bloque generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25 | 2.043.409.408 | no disponible (hasta 2.000 tokens en harness) | 77,5% (check 200 problemas, 512 tokens); 73,19% (paso 50, harness completo) | no disponible | Hugging Face (89 descargas) |
| JetLM/SDAR-1.7B-Chat-b32 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos comparables de difusion de bloques | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones completas de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de 77,5% proviene de un check intermedio de 200 problemas con cap de 512 tokens; no es comparable directamente con el numero oficial del harness completo (2.000 tokens, 1.319 problemas).
- El numero oficial de la receta corresponde al paso 50 (73,19%), no a este checkpoint (paso 25).
- No debe pasarse `--adaptive-loop` con este checkpoint: la LoRA se aplica en el pase ordinario y la configuracion ya lo registra.
- El backbone permanece congelado; cualquier mejora proviene exclusivamente de la LoRA, lo que limita la adaptacion a dominios distintos de GSM8K.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- La evaluacion se limita a GSM8K con grading estricto `\boxed{}`; no hay datos de otros dominios (codigo, matematicas avanzadas, conversacion general).
- Temperatura 0 produce una unica respuesta greedy; temperatura 1.0 reproduce las tres muestras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-tuned-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Repositorio de codigo y comparativa completa: https://github.com/drpheel/sdar_dloop
