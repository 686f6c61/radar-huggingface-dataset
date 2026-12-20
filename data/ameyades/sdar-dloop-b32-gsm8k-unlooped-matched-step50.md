# ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50

## Resumen

SDAR-DLoop b32 GSM8K unlooped matched step 50 es un checkpoint de investigación publicado por el usuario ameyades sobre el modelo base JetLM/SDAR-1.7B-Chat-b32. Se trata de un ajuste mediante LoRA de rango 32 (42 módulos aplicados en las capas 14 a 19) entrenado con GRPO sobre el conjunto de entrenamiento de GSM8K, con el objetivo de servir como control experimental frente a la variante Parcae-SDAR, que aplica esos mismos módulos LoRA en pases adicionales (loops).

El checkpoint tiene 2.043.409.408 parámetros (unos 2,04 mil millones) y un tamaño de repositorio de 4,1 GB en formato safetensors. Su interés no radica en ser un modelo de propósito general, sino en documentar de forma reproducible el efecto del mecanismo de "loop" sobre el rendimiento en razonamiento matemático: el modelo congelado obtiene un 71,90% en GSM8K, este checkpoint sin loop alcanza un 70,66% de avg@3, y la variante Parcae-SDAR con loop llega al 76,12% con el mismo optimizador.

Es relevante ahora porque forma parte de una línea de trabajo sobre modelos de difusión por bloques (block-diffusion) y remasking dinámico, una alternativa a la generación autorregresiva clásica, y porque publica el harness completo de evaluación (block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, semilla 42) junto con el código en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (SDAR) sobre backbone transformer; LoRA de rango 32 en capas 14-19 |
| Parametros totales | 2.043.409.408 (2,04 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda el backbone de JetLM/SDAR-1.7B-Chat-b32, un modelo de difusión por bloques (block-diffusion) con generación por denoising iterativo y remasking dinámico. Sobre ese backbone congelado se aplican 42 módulos LoRA de rango 32 en las capas 14 a 19, que son los únicos parámetros que aprenden durante el ajuste. El backbone permanece congelado, con hashes SHA256 documentados (probe64 `fac1a29ca61415d3dcd9675d`, backbone completo `5c0de8985f8251103586c1a1`).

El entrenamiento usa GRPO (Group Relative Policy Optimization) sobre GSM8K train, con un optimizador emparejado al de la variante con loop: learning rate de 2e-5 durante 25 pasos y de 1,5e-5 durante los 25 pasos siguientes, con peso de KL de 0,04, hasta un total de 50 pasos. La diferencia clave respecto a Parcae-SDAR es que aquí el LoRA se aplica en el pase ordinario, sin pases extra (num-extra-loops 0). El autor reporta que el LoRA "no se mueve" y que la KL se mantiene en 0,0004, lo que sugiere que el ajuste apenas desplaza la distribución del modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento matemático de tipo GSM8K: problemas aritméticos de varios pasos con respuesta final en formato `\boxed{}`.
- Generación por block-diffusion con remasking dinámico (`low_confidence_dynamic`) y umbral de confianza configurable.
- Decodificación greedy (temperatura 0) y muestreo estocástico (temperatura 1,0) para múltiples respuestas por problema.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento (thinking).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint sirve como control "sin loop" para aislar el efecto del mecanismo de pases adicionales de Parcae-SDAR; se ejecuta con el comando documentado (`python -m sdar_dloop.generate`) y permite comparar directamente 70,66% frente a 76,12% bajo el mismo optimizador.
- Evaluación de harness de razonamiento matemático: útil para validar pipelines de grading estricto con `\boxed{}` sobre GSM8K (1.319 problemas de test) y para calibrar parámetros de decodificación (block length 32, 32 pasos de denoising, umbral 0,90, hasta 2.000 tokens nuevos).
- Estudio de estabilidad de LoRA bajo GRPO: al reportar KL de 0,0004 y que el LoRA "no se mueve", es un punto de referencia para analizar cuándo el ajuste por refuerzo no altera sustancialmente un backbone congelado.
- Benchmarking de latencia en block-diffusion: el autor reporta 0,34 s de latencia y 246,9 tokens de longitud media, valores útiles para comparar el coste de decodificación no autorregresiva frente a variantes con loop.
- Base para ajustes posteriores: al ser un checkpoint de 2,04 B en safetensors y con arquitectura block-diffusion, puede servir como punto de partida para experimentos de LoRA en capas intermedias (14-19) con otros datasets o hiperparámetros.
- Docencia y divulgación técnica: ejemplo reproducible de cómo se diseña un control experimental emparejado (mismo optimizador, mismos módulos LoRA, misma evaluación) en la literatura de modelos de difusión para texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| GSM8K avg@3 | 70,66% |
| GSM8K any@3 | 86,20% |
| Longitud media de respuesta | 246,9 tokens |
| Latencia | 0,34 s |
| KL | 0,0004 |
| Modelo congelado (referencia) | 71,90% |
| Parcae-SDAR step 50 (con loop) | 76,12% |

Condiciones del harness: block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0,90, hasta 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras, grading estricto con `\boxed{}`, semilla 42, sobre los 1.319 problemas de test de GSM8K. avg@3 es la media de las tres muestras sobre todos los problemas. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4-5 GB para los 2,04 B parámetros, más overhead de activaciones y caché del block-diffusion.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; el autor ejecuta con `--device cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090) en precisión completa; con cuantización a 8 bits o 4 bits cabría en GPUs de 6 GB, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: el autor proporciona un script propio (`python -m sdar_dloop.generate`) con parámetros de block length, denoising steps, estrategia de remasking, umbral de confianza y temperatura. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es transformers.
- Latencia y throughput: latencia reportada de 0,34 s por muestra en el harness de evaluación; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDAR-DLoop b32 GSM8K unlooped matched step 50 | 2,04 B | No disponible | 70,66% avg@3 | No disponible | Hugging Face (ameyades) |
| JetLM/SDAR-1.7B-Chat-b32 (base) | ~1,7 B (según nombre) | No disponible | 71,90% (congelado) | No disponible | Hugging Face (JetLM) |
| Parcae-SDAR step 50 (con loop) | No disponible | No disponible | 76,12% | No disponible | Referenciado en la model card |

La comparativa se limita a los tres puntos de la propia línea experimental del autor; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un modelo de producción: su propósito es servir de control experimental, no de asistente general.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar con el autor y con la licencia del modelo base JetLM/SDAR-1.7B-Chat-b32.
- Idiomas no disponibles: no se documenta soporte multilingüe; el entrenamiento se realizó sobre GSM8K, en inglés.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo está ajustado específicamente para problemas aritméticos de GSM8K y su comportamiento fuera de dominio es desconocido.
- El LoRA apenas modifica el backbone (KL 0,0004, "el LoRA no se mueve"), por lo que su rendimiento es prácticamente el del modelo congelado (70,66% frente a 71,90%), ligeramente inferior.
- La evaluación se realizó con un harness muy específico (remasking `low_confidence_dynamic`, umbral 0,90, temperatura 1,0, tres muestras); los resultados no son directamente comparables con evaluaciones autorregresivas estándar.
- No se documentan cuantizaciones ni soporte en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita el despliegue fuera del script del autor.
- Al ser un modelo de block-diffusion, la generación requiere configuración explícita de block length, pasos de denoising y estrategia de remasking; no funciona como un modelo autorregresivo convencional.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Código y comparativa completa: https://github.com/drpheel/sdar_dloop
