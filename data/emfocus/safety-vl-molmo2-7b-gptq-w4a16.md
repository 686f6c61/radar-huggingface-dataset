# Emfocus/safety-vl-molmo2-7b-gptq-w4a16

## Resumen

Emfocus/safety-vl-molmo2-7b-gptq-w4a16 es un modelo de vision-lenguaje (VLM) especializado en deteccion de riesgos laborales en entornos de fabrica, en concreto la deteccion de atrapamientos (quedarse enganchado entre maquinaria o cargas). Se construye sobre allenai/Molmo2-O-7B (arquitectura OLMo 3 combinada con el codificador visual SigLIP 2) mediante ajuste fino con LoRA y refinamiento con GRPO, seguido de cuantizacion GPTQ de 4 bits (W4A16) con el formato compressed-tensors para su despliegue en vLLM.

El modelo recibe un fotograma de CCTV de fabrica y devuelve un JSON con la posicion de trabajadores, carretillas, cargas y equipos, junto con los factores de riesgo detectados. Su relevancia practica es que cabe en una GPU de 12 GB (el autor valida con vLLM limitando la memoria a 10,8 GB), lo que lo hace desplegable en hardware de borde o tarjetas de consumo. El autor reporta una tasa de deteccion del 96 % (48/50) en videos de atrapamiento del conjunto AI Hub 71679 y un 4 % de falsos positivos sobre videos normales, aunque todas las metricas son autoevaluadas y no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM sobre Molmo2-O-7B (OLMo 3 + SigLIP 2), cuantizada con GPTQ W4A16 |
| Parametros totales | 7B (modelo base); cuantizacion W4A16 con grupo 128, codificador visual y lm_head en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de ejecucion validada por el autor) |
| Tipos de cuantizacion | GPTQ W4A16, grupo 128, calibracion con 512 filas (mitad escenas normales); formato compressed-tensors (pack-quantized) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), ~5,6 GB |
| Tamano del repo | 5,9 GB |

## Arquitectura y entrenamiento

El modelo parte de allenai/Molmo2-O-7B, que combina un LLM OLMo 3 con el codificador visual SigLIP 2. El pipeline de ajuste consta de tres fases: (1) aprendizaje supervisado con LoRA sobre 4.855 filas construidas a partir de CCTV real de fabrica, fotos publicas de carretillas y obra, y escenas de atrapamiento y normales del conjunto AI Hub 71679; las anotaciones de cajas y descripciones se generaron con Gemma 4 31B y las etiquetas de atrapamiento con Claude. (2) GRPO (refuerzo) durante 5 iteraciones, con recompensa 1 si la decision de atrapamiento es correcta, 0 si es incorrecta y -1 si el JSON esta mal formado, penalizando los falsos positivos en escenas normales. (3) Una iteracion final de GRPO con un conjunto de 2.070 escenas ambiguas (aquellas en las que el modelo previo acertaba solo en parte de 8 intentos) sobremuestreadas x3.

Tras el ajuste, se fusionan los adaptadores y se cuantiza con GPTQ W4A16 (grupo 128, 512 filas de calibracion, la mitad escenas normales), manteniendo el codificador visual y lm_head en BF16. El resultado ocupa unos 5,6 GB y se sirve directamente con vLLM mediante `--trust-remote-code` (el codigo de Molmo2 va incluido en el repositorio). El autor advierte de que no debe forzarse la salida estructurada (guided decoding) para imponer JSON, porque el esquema forzado inserta espacios y multiplica los falsos positivos en escenas normales (del 2 % al 92 % en la fase de aprendizaje supervisado).

## Capacidades

- Analisis de imagenes de CCTV de fabrica con salida JSON estructurada: lista de objetos con `label`, `bbox_2d` en coordenadas relativas 0-1000 `[x1,y1,x2,y2]` y lista de `hazards`.
- Deteccion de atrapamientos a partir de fotogramas individuales (el autor procesa video muestreando 1 fotograma por segundo y consultando al modelo cada 5 segundos o en escenas que requieren verificacion).
- Localizacion de trabajadores, carretillas, cargas y equipos en la escena.
- Razonamiento visual de un solo paso con formato de respuesta aprendido (sin necesidad de guided decoding).
- Capacidad multilingue limitada al coreano en la practica (tag de idioma `ko`).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Monitorizacion de seguridad en planta con CCTV: el modelo procesa fotogramas muestreados cada 5 segundos y emite alertas cuando detecta atrapamientos; su ventana de 8192 tokens y su tamano de 5,6 GB permiten ejecutarlo en una GPU de 12 GB junto al resto del pipeline.
- Auditoria de grabaciones historicas: analisis por lotes de videos de AI Hub 71679 o de camaras propias para etiquetar incidentes; el autor reporta 18,4 s por video de 20 s en AI Hub y 36,1 s en la camara A.
- Despliegue en hardware de borde: al caber en 12 GB (validado con vLLM a 10,8 GB, contexto 8192, 4 secuencias concurrentes y KV cache en fp8), puede instalarse en tarjetas de consumo como RTX 4070 SUPER (aunque el autor aun no ha medido en esa tarjeta).
- Generacion de anotaciones estructuradas para pipelines de vision: la salida JSON con cajas en coordenadas 0-1000 y lista de peligros se integra directamente en sistemas de gestion de riesgos o dashboards.
- Filtrado previo en cadenas de analitica de video: el modelo actua como segunda etapa (solo se le consultan escenas candidatas tras un detector de personas/vehiculos y estimador de pose), reduciendo el coste computacional.
- Investigacion en deteccion de riesgos industriales: sirve como linea base cuantizada de Molmo2-O-7B para experimentos de ajuste con LoRA y GRPO en dominios de seguridad laboral.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados). Condiciones: H200 con memoria limitada a 12 GB (10,8 GB), contexto 8192, 4 secuencias concurrentes, KV cache fp8, 4 bits, intervalo de analisis 5 s, sin JSON forzado.

| Prueba | Resultado |
|---|---|
| AI Hub 71679, 50 videos de atrapamiento | 48/50 (96 %) de deteccion |
| AI Hub 71679, 50 videos normales | 2/50 (4 %) de falsos positivos |
| Camara de campo A (3 intervalos de atrapamiento + 7 videos normales) | 2/3 detectados, 1 falso positivo |
| Tiempo de respuesta por imagen | 4,99 s (media de 375 tokens de salida) |
| Procesamiento de video de 20 s | 18,4 s (AI Hub), 36,1 s (camara A) |

Comparativa con v7 GPTQ (Qwen3-VL-8B) en las mismas condiciones:

| Metrica | Molmo2-O-7B (este repo) | v7 GPTQ (Qwen3-VL-8B) |
|---|---|---|
| Deteccion en 50 videos de atrapamiento | 48 | 43 |
| Falsos positivos en 50 videos normales | 2 videos (2 casos) | 2 videos (3 casos) |
| Respuesta "atrapamiento" en escenas con atrapamiento | 80 % (375/467) | 67 % (285/423) |
| Respuesta "atrapamiento" en escenas normales | 3,3 % (7/214) | 5,1 % (11/216) |
| Camara A, intervalos de atrapamiento | 2/3, 1 falso positivo | 1/3, 1 falso positivo |
| Tiempo por imagen | 4,99 s | 2,82 s |
| Velocidad de generacion | 83,5 tok/s | 82,6 tok/s |
| Longitud media de salida | 375 tokens | 208 tokens |
| Tokens de entrada por imagen | 1.199 | 891 |
| Tiempo por video (AI Hub) | 18,4 s | 11,7 s |
| Tamano | 5,6 GB | 7,2 GB |

Evolucion por fases de entrenamiento (4 bits, 12 GB, sin JSON forzado):

| Fase | AI Hub atrapamiento 50 | AI Hub normales 50 (FP) | Camara A |
|---|---|---|---|
| LoRA supervisado | 38 | 1 | 2/3, 1 FP |
| + GRPO 5 iteraciones | 43 | 0 | 2/3, 1 FP |
| + GRPO 1 iteracion (escenas ambiguas x3) = este repo | 47 (48 en re-medicion) | 2 | 2/3, 1 FP |
| + 1 iteracion GRPO adicional | 37 | 1 | 2/3, 3 FP |
| + 1 iteracion GRPO adicional | 44 | 3 | 2/3, 1 FP |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor indica explicitamente que todas las puntuaciones son pruebas propias.

## Requisitos de hardware

- VRAM: aproximadamente 5,6 GB de pesos en W4A16; el autor valida la ejecucion con vLLM limitando la GPU a 10,8 GB (condicion de tarjeta de 12 GB), contexto 8192, 4 secuencias concurrentes y KV cache en fp8.
- GPU recomendadas: H200 (entorno de validacion del autor, con memoria limitada); el autor indica que el objetivo de diseno es una GPU de 12 GB, pero no ha medido en RTX 4070 SUPER ni en otras tarjetas de consumo.
- Cabe en GPU de consumo: si, segun el diseno, en tarjetas de 12 GB o mas; la medicion real en RTX 4070 SUPER no esta disponible.
- Despliegue: vLLM 0.30 con `--trust-remote-code --dtype bfloat16 --max-model-len 8192 --max-num-seqs 4 --kv-cache-dtype fp8 --limit-mm-per-prompt '{"image":8,"video":0}'`. No se documentan otras opciones (llama.cpp, Ollama, TGI) para este formato compressed-tensors.
- Latencia y throughput: 4,99 s por imagen (375 tokens de salida), 83,5 tokens/s de generacion, 18,4 s por video de 20 s en AI Hub y 36,1 s en la camara A, en las condiciones de H200 limitada a 12 GB.
- Limite de salida: se recomienda `max_tokens` >= 4096; el autor observo truncamientos en 4 de 681 llamadas con escenas muy pobladas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion (AI Hub 50) | FP (normales 50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Emfocus/safety-vl-molmo2-7b-gptq-w4a16 | 7B (W4A16, 5,6 GB) | 8192 | 48/50 (96 %) | 2/50 (4 %) | no disponible (base Apache 2.0) | Hugging Face |
| Emfocus/safety-vl-8b-v7-gptq-w4a16 (Qwen3-VL-8B) | 8B (GPTQ, 7,2 GB) | no disponible | 43/50 (86 %) | 2 videos (3 casos) | no disponible | Hugging Face |
| allenai/Molmo2-O-7B (base) | 7B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo de este repositorio supera a v7 en deteccion y falsos positivos, pero es aproximadamente 1,7 veces mas lento por imagen y por video, debido a respuestas mas largas (375 frente a 208 tokens) y a un mayor numero de tokens de entrada por imagen (1.199 frente a 891). La velocidad de generacion es practicamente identica (83,5 frente a 82,6 tok/s).

## Limitaciones y advertencias

- Todas las metricas son autoevaluadas y no verificadas; no hay benchmarks publicos estandar.
- Muestra pequena en la camara de campo A: solo 1 video de recreacion de atrapamiento con 3 intervalos, insuficiente para distinguir diferencias de 2 frente a 3 falsos positivos.
- Variabilidad de ejecucion: incluso con temperatura 0, los resultados oscilan alrededor de 1 video (47 frente a 48 en dos mediciones).
- Suposicion sobre los datos de AI Hub: cada video tiene 20 fotogramas asumidos a 1 s de intervalo (las etiquetas no incluyen marcas de tiempo) y todo el video de atrapamiento se considera intervalo de atrapamiento.
- No medido en GPU de 12 GB real (RTX 4070 SUPER); la validacion se hizo en H200 con memoria limitada.
- Solo se ha evaluado atrapamiento; caidas, incendios u otros riesgos no se han probado.
- No usar guided decoding para forzar JSON: multiplica los falsos positivos en escenas normales.
- El modelo espera la pregunta y el esquema JSON exactos usados en el entrenamiento para mantener la calidad.
- Licencia del modelo no indicada en la ficha; el modelo base es Apache 2.0, pero los datos de entrenamiento incluyen CCTV real de fabrica y AI Hub 71679, y las anotaciones se generaron con Gemma 4 31B y Claude, por lo que la publicacion, redistribucion y uso comercial quedan sujetos a las condiciones de los proveedores de datos y de los modelos generadores.
- Idioma efectivo limitado al coreano.
- Riesgo de alucinacion en escenas muy pobladas o ambiguas: el autor observa respuestas truncadas y variabilidad entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Emfocus/safety-vl-molmo2-7b-gptq-w4a16
- Modelo base: https://huggingface.co/allenai/Molmo2-O-7B
- Modelo de referencia v7 (Qwen3-VL-8B): https://huggingface.co/Emfocus/safety-vl-8b-v7-gptq-w4a16
