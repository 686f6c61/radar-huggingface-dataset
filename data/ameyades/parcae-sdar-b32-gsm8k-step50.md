# ameyades/parcae-sdar-b32-gsm8k-step50

## Resumen

Parcae-SDAR step 50 es un checkpoint de ajuste fino (LoRA) sobre el modelo base JetLM/SDAR-1.7B-Chat-b32, desarrollado por el usuario ameyades. El modelo emplea una arquitectura de difusion por bloques (block-diffusion) con un mecanismo de bucle adaptativo que aplica una pasada latente adicional cuando la confianza de un paso de denoising cae por debajo de 0.90, con un maximo de dos pasadas extra. El backbone SDAR permanece congelado y solo se entrena una LoRA de rango 32 en las capas 14 a 19.

El checkpoint ha sido entrenado especificamente para mejorar el rendimiento en GSM8K mediante GRPO (Group Relative Policy Optimization), alcanzando un 76.12% de avg@3 frente al 71.90% del modelo congelado, con una longitud media de respuesta de 212.8 tokens (frente a 247.8 del base) y una latencia de 0.54 s. Es relevante porque demuestra que un bucle adaptativo de bajo coste sobre un backbone congelado puede mejorar el razonamiento matematico sin degradar el rendimiento en otras tareas, aunque la ganancia no se transfiere a MATH-500.

Con 2.043.409.408 parametros totales y un tamano de repositorio de 4.1 GB, el modelo se distribuye en formato safetensors para la libreria transformers. No utiliza la llamada estandar `generate()` de Hugging Face, sino un paquete de decodificacion especifico (`sdar_dloop`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (SDAR) con LoRA rango 32 en capas 14-19 y bucle adaptativo |
| Parametros totales | 2.043.409.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | JetLM/SDAR-1.7B-Chat-b32 |
| Libreria | transformers |
| Tamano del repositorio | 4.1 GB |
| Metodo de entrenamiento | GRPO con backbone congelado y LoRA entrenada |
| Estrategia de remasking | low_confidence_dynamic |
| Umbral de confianza para bucle extra | 0.90 |
| Maximo de pasadas extra | 2 |
| Block length | 32 |
| Denoising steps | 32 |

## Arquitectura y entrenamiento

El modelo se basa en SDAR (block-diffusion), una arquitectura de difusion por bloques que genera texto mediante pasos de denoising sobre bloques de 32 tokens. Sobre el backbone congelado JetLM/SDAR-1.7B-Chat-b32 se aplica una LoRA de rango 32 en las capas 14 a 19. El mecanismo distintivo es un bucle adaptativo: cuando un paso de denoising tiene una confianza inferior a 0.90, se ejecuta una pasada latente adicional que aplica la LoRA, con un maximo de dos pasadas extra por paso. En la evaluacion, el bucle se activo en el 46% de los pasos de denoising, con aproximadamente 0.88 pasadas extra por paso.

El entrenamiento se realizo con GRPO. El checkpoint step 50 es la continuacion del step 25 durante 25 pasos adicionales con learning rate 1.5e-5 y peso KL 0.04. La ruta `checkpoint-step-25` corresponde al paso 25 de esa segunda etapa, es decir, al paso global 50. El autor indica que el disparador de incertidumbre y el limite de dos pasadas no fueron ablacionados, por lo que forman parte de la receta y no constituyen un resultado experimental aislado. La LoRA aplicada en la pasada ordinaria (sin bucle) con el mismo learning rate y peso KL obtiene 70.66%, y entrenada con learning rate 2e-4 y peso KL 0.005 obtiene 73.19%.

## Capacidades

- Generacion de texto conversacional (el modelo base es un chat).
- Razonamiento matematico, especificamente optimizado para problemas de tipo GSM8K.
- Decodificacion mediante difusion por bloques con remasking dinamico de baja confianza.
- Bucle adaptativo de pasadas latentes extra controlado por umbral de confianza.
- Soporte de muestreo multiple (temperature 1.0, top-p 1.0, top-k 0) para evaluacion avg@3 y any@3.
- Generacion greedy con temperature 0.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agentes, vision, audio ni soporte multilingue.

## Casos de uso

- Evaluacion de razonamiento matematico en GSM8K: el modelo esta especificamente ajustado para esta tarea y alcanza 76.12% avg@3, lo que lo hace adecuado como referencia en experimentos de comparacion de metodos de decodificacion sobre block-diffusion.
- Investigacion en decodificacion adaptativa: permite estudiar el efecto de un bucle latente condicionado por confianza sobre un backbone congelado, con metricas de activacion del bucle (46% de pasos) y coste adicional (0.88 pasadas extra por paso).
- Experimentos de GRPO con LoRA sobre modelos de difusion: sirve como caso reproducible de ajuste fino con refuerzo sobre un backbone congelado, con hiperparametros documentados (learning rate 1.5e-5, KL 0.04).
- Generacion de cadenas de razonamiento cortas: la longitud media de 212.8 tokens frente a 247.8 del base indica respuestas mas concisas, util en entornos con restricciones de latencia (0.54 s por muestra).
- Benchmarking de metodos de remasking: el modelo usa `low_confidence_dynamic` con umbral 0.90 y 32 pasos de denoising, lo que permite comparar estrategias de remasking en tareas de matematicas.
- Validacion de pipelines de generacion personalizados: al no usar `generate()` estandar de Hugging Face, sirve para probar integraciones con el paquete `sdar_dloop` en entornos CUDA.

## Benchmarks y rendimiento

| Benchmark | Metrica | Parcae-SDAR step 50 | Modelo congelado (SDAR-1.7B-Chat-b32) |
|---|---|---|---|
| GSM8K | avg@3 | 76.12% | 71.90% |
| GSM8K | any@3 | 88.25% | no disponible |
| GSM8K | longitud media | 212.8 tokens | 247.8 tokens |
| GSM8K | latencia | 0.54 s | 0.31 s |
| MATH-500 | avg@3 | 49.73% | 49.93% |

Comparaciones adicionales reportadas por el autor:

| Variante | GSM8K avg@3 |
|---|---|
| Parcae-SDAR step 50 (bucle adaptativo) | 76.12% |
| LoRA en pasada ordinaria, lr 1.5e-5, KL 0.04 | 70.66% |
| LoRA en pasada ordinaria, lr 2e-4, KL 0.005 | 73.19% |

Pruebas de McNemar entre step 50 y el modelo de 73.19%: empate en resolver un problema al menos una vez (77 vs 60 desacuerdos, p exacta = 0.17); ventaja de Parcae-SDAR en dos de tres muestras (118 vs 85, p = 0.024) y en las tres muestras (203 vs 137, p = 0.00041).

Configuracion del harness de evaluacion: block length 32, 32 pasos de denoising, remasking `low_confidence_dynamic`, umbral de confianza 0.90, hasta 2.000 tokens nuevos, temperature 1.0, top-p 1.0, top-k 0, tres muestras, grading estricto con `\boxed{}`, semilla 42, sobre los 1.319 problemas de test de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.043.409.408 parametros en safetensors (4.1 GB de repositorio), la inferencia en precision completa requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada; el ejemplo de ejecucion usa `--device cuda`.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos es plausible en GPUs con 12-16 GB de VRAM en cuantizacion, pero no hay datos de cuantizacion publicados.
- Opciones de despliegue: el modelo no usa `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` (`python -m sdar_dloop.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de 0.54 s por muestra en GSM8K (frente a 0.31 s del modelo congelado), con 0.88 pasadas extra por paso de denoising de media. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K avg@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parcae-SDAR step 50 | 2.043.409.408 | no disponible | 76.12% | no disponible | Hugging Face (ameyades/parcae-sdar-b32-gsm8k-step50) |
| SDAR-1.7B-Chat-b32 (congelado) | no disponible (base de 1.7B) | no disponible | 71.90% | no disponible | Hugging Face (JetLM/SDAR-1.7B-Chat-b32) |
| LoRA pasada ordinaria (lr 2e-4, KL 0.005) | 2.043.409.408 | no disponible | 73.19% | no disponible | no disponible como checkpoint publico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia en GSM8K no se transfiere a MATH-500: 49.73% frente a 49.93% del modelo congelado, es decir, rendimiento equivalente o ligeramente inferior.
- El disparador de incertidumbre (umbral 0.90) y el limite de dos pasadas extra no fueron ablacionados; son parte de la receta y no un resultado experimental validado de forma aislada.
- El modelo no utiliza la llamada `generate()` estandar de Hugging Face; requiere el paquete `sdar_dloop` para la decodificacion, lo que limita la compatibilidad con herramientas estandar.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles.
- La longitud de contexto no esta disponible.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cuantizaciones soportadas.
- El modelo esta ajustado especificamente para GSM8K; su uso fuera de esa tarea no esta validado.
- El autor indica que la comparacion con el modelo de 73.19% es un empate en la metrica any@3 (p = 0.17), por lo que la ventaja no es concluyente en todas las metricas.
- El checkpoint tiene 90 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/parcae-sdar-b32-gsm8k-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Codigo y comparacion completa: https://github.com/drpheel/sdar_dloop
