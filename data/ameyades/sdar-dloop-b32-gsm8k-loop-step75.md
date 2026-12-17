# ameyades/sdar-dloop-b32-gsm8k-loop-step75

## Resumen

`ameyades/sdar-dloop-b32-gsm8k-loop-step75` es un adaptador LoRA de bucle ("loop LoRA") entrenado sobre el modelo base `JetLM/SDAR-1.7B-Chat-b32`, un modelo de difusion de bloques (block diffusion, etiqueta `dllm`) de 1,7 mil millones de parametros orientado a generacion de texto. El adaptador se ha afinado con GRPO en bucle (looped GRPO) sobre el conjunto de entrenamiento de GSM8K, continuando desde el paso 50 durante 25 pasos adicionales (semilla 242, tasa de aprendizaje 1e-5), aplicando el LoRA en las capas 14 a 19.

El resultado principal es un avg@3 del 76,24 % en GSM8K, estadisticamente empatado con el paso 50 (76,12 %), con un any@3 del 87,64 % y un avg@3 del 48,40 % en MATH-500. El adaptador pesa 22 MB (`loop_adapter_step75.safetensors`) y se distribuye junto al backbone en un repositorio de 4,1 GB. Es relevante como ejemplo de refinamiento con RL sobre modelos de difusion de bloques para razonamiento matematico, una linea de trabajo poco comun frente a los transformers autoregresivos habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (`sdar_dloop`, `dllm`), backbone SDAR-1.7B-Chat-b32 con LoRA en capas 14-19 |
| Parametros totales | 1,7B en el backbone (el adaptador LoRA pesa 22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador `loop_adapter_step75.safetensors`) |
| Modelo base | `JetLM/SDAR-1.7B-Chat-b32` |
| Libreria | `transformers` |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El backbone es un modelo de difusion de bloques (`block-diffusion`) de 1,7B de parametros, una variante de los diffusion language models (dllm) en la que el texto se genera denoising por bloques de 32 tokens en lugar de token a token de forma autoregresiva. El adaptador es un LoRA aplicado en las capas 14 a 19 que se ejecuta en bucle ("loop LoRA"), es decir, las mismas capas adaptadas se reutilizan en iteraciones sucesivas del proceso de denoising.

El entrenamiento consiste en GRPO en bucle sobre GSM8K, continuando desde el checkpoint del paso 50 durante 25 pasos adicionales con semilla 242 y tasa de aprendizaje 1e-5. El protocolo de evaluacion oficial usa bloque de 32, 32 pasos de denoising, politica `low_confidence_dynamic` con umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, 3 muestras y respuesta estricta en `\boxed{}` con semilla 42. La metrica principal es avg@3 sobre el conjunto de test completo de GSM8K (1.319 problemas). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base `SDAR-1.7B-Chat-b32`.
- Razonamiento matematico de nivel escolar: el adaptador esta especificamente optimizado para resolver problemas de GSM8K con respuesta final en `\boxed{}`.
- Generacion por denoising en bloques de 32 tokens con 32 pasos y politica dinamica de baja confianza.
- Soporte de evaluacion con multiples muestras (avg@3 y any@3) para problemas con respuesta verificable.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento se ha realizado sobre GSM8K, en ingles.

## Casos de uso

- Investigacion en RL para diffusion language models: el adaptador sirve como checkpoint reproducible (paso 75, semilla 242) para estudiar la estabilidad de GRPO en bucle sobre modelos de difusion de bloques, comparando con el paso 50.
- Evaluacion de tecnicas de LoRA en bucle: permite medir el efecto de reutilizar el mismo adaptador en las capas 14-19 a lo largo de los pasos de denoising, con un coste de 22 MB adicionales sobre el backbone.
- Resolucion de problemas aritmeticos de primaria y secundaria: con un avg@3 del 76,24 % en GSM8K, es adecuado para prototipos de tutoria matematica en ingles con verificacion de respuesta en `\boxed{}`.
- Generacion con multiples muestras y seleccion por consenso: el any@3 del 87,64 % permite usar muestreo multiple y votacion o verificacion para aumentar la tasa de acierto en produccion.
- Experimentos de decodificacion en bloque: sirve para comparar la politica `low_confidence_dynamic` con umbral 0,90 frente a otras estrategias de denoising en tareas de razonamiento.
- Benchmarking de infraestructura de inferencia para dllm: al ser un modelo de 1,7B en safetensors, permite medir latencia y throughput de decodificacion por bloques en GPUs consumer y de datacenter.
- Base para fine-tuning posterior: el adaptador y el backbone pueden servir de punto de partida para GRPO en otros conjuntos matematicos (MATH-500 ya se reporta con 48,40 % avg@3).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 76,24 % |
| GSM8K (test completo, 1.319 problemas) | any@3 | 87,64 % |
| MATH-500 | avg@3 | 48,40 % |
| GSM8K, checkpoint paso 50 (referencia) | avg@3 | 76,12 % |

El paso 75 esta estadisticamente empatado con el paso 50 en GSM8K avg@3 (76,24 % frente a 76,12 %). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El backbone es de 1,7B de parametros y el adaptador LoRA pesa 22 MB; el repositorio completo ocupa 4,1 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; por el tamano del backbone (1,7B) es plausible en GPUs consumer con suficiente VRAM, pero no hay datos en la ficha.
- Opciones de despliegue: la libreria declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles. El protocolo de evaluacion usa 32 pasos de denoising con bloques de 32 tokens y 2.000 tokens nuevos, lo que da una idea del coste computacional, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ameyades/sdar-dloop-b32-gsm8k-loop-step75` | 1,7B (backbone) + LoRA 22 MB | No disponible | 76,24 % avg@3 | No disponible | Hugging Face, 0 descargas, 0 likes |
| `JetLM/SDAR-1.7B-Chat-b32` (modelo base) | 1,7B | No disponible | No disponible | No disponible | Hugging Face |
| Checkpoint paso 50 del mismo adaptador | 1,7B + LoRA | No disponible | 76,12 % avg@3 | No disponible | No disponible como repo separado en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso en produccion ni de validacion externa.
- Licencia no disponible: no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del backbone `JetLM/SDAR-1.7B-Chat-b32` antes de cualquier uso.
- El adaptador esta entrenado exclusivamente sobre GSM8K en ingles; el rendimiento en otros idiomas o dominios no esta caracterizado.
- El rendimiento en MATH-500 (48,40 % avg@3) es notablemente inferior al de GSM8K, lo que indica limitaciones en razonamiento matematico mas avanzado.
- El paso 75 no mejora de forma significativa al paso 50 en GSM8K avg@3; el entrenamiento adicional de 25 pasos parece haber saturado la mejora en esa metrica.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de 1,7B entrenado con RL sobre un unico dataset, cabe esperar sobreajuste al formato de respuesta `\boxed{}` y a problemas de tipo GSM8K.
- La evaluacion depende de un protocolo muy especifico (bloque 32, 32 pasos, umbral 0,90, 2.000 tokens, temperatura 1,0, semilla 42); desviarse de esos parametros puede cambiar los resultados.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos largos.
- El recuento de parametros del backbone no esta verificado en la ficha; el tamano de 1,7B proviene del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step75
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Adaptador: `loop_adapter_step75.safetensors` (22 MB, incluido en el repositorio)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
