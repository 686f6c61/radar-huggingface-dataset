# MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3

## Resumen

ThinkingCap-Qwen4-35B-A3B-exl3 es un repositorio de cuantizaciones EXL3 (formato propietario de ExLlamaV3) del modelo ThinkingCap-Qwen4-35B-A3B de bottlecapai, un modelo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token (de ahi el sufijo A3B). El modelo base presenta arquitectura `Qwen4ExpForConditionalGeneration` y capacidades multimodales (evaluado en RealWorldQA, que es un benchmark de vision-lenguaje).

El autor, MalyVitalosnik, publica cinco variantes cuantizadas que cubren desde 2,08 hasta 8,0 bits por peso (bpw), pensadas para GPUs de 12 GB hasta configuraciones multi-GPU de 64 GB, con contextos de 32K a 256K tokens. La relevancia de esta ficha radica en que documenta una cuantizacion experimental de un modelo MoE moderno con una metodologia de asignacion de bits por capa y por experto, junto con benchmarks comparativos frente a las cuantizaciones GGUF oficiales del mismo modelo base.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el formato de pesos es safetensors con cuantizacion EXL3, orientado a inferencia con ExLlamaV3 1.7.2 o superior y TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), clase `Qwen4ExpForConditionalGeneration` |
| Parametros totales | 35B (aproximado, segun el identificador del modelo) |
| Parametros activos | 3B (aproximado, segun el identificador del modelo) |
| Longitud de contexto | 32K (2.1bpw), 256K (2.3bpw, 4.35bpw, 8.0bpw), 224K (6.4bpw), con cache KV de 8 bits |
| Tipos de cuantizacion | EXL3: 2.08, 2.3, 4.35, 6.4 y 8.0 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), con tabla de embeddings n-gram en RAM del sistema |

## Arquitectura y entrenamiento

El modelo base ThinkingCap-Qwen4-35B-A3B sigue una arquitectura Mixture-of-Experts con atencion estandar combinada con atencion lineal y un experto compartido, segun se deduce de la descripcion del proceso de cuantizacion ("attention, linear attention and the shared expert get 7 to 8 bits"). El modelo tiene capacidades multimodales, dado que el autor lo evalua en RealWorldQA, un benchmark de comprension visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Respecto a las cuantizaciones EXL3, el autor documenta que la asignacion de bits se realizo mediante medicion: cada capa y cada experto se evaluo para determinar cuanto degrada la salida a cada anchura de bits, y un optimizador selecciono la mezcla con el menor error para cada tamano. Todos los expertos enrutados reciben al menos 2 bits, mientras que la atencion, la atencion lineal y el experto compartido reciben entre 7 y 8 bits. La tabla de embeddings n-gram permanece en RAM del sistema (en BF16 para la variante de 8.0bpw, lo que explica su mayor requisito de memoria del sistema).

## Capacidades

- Generacion de texto con modo de razonamiento extenso (el autor menciona "long reasoning" y un parametro de esfuerzo de razonamiento `xhigh`).
- Razonamiento multimodal: evaluado en RealWorldQA, benchmark de preguntas sobre imagenes del mundo real.
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA Diamond.
- Capacidad de razonamiento multi-paso con cadenas largas, con contextos de hasta 256K tokens en las variantes de 2.3bpw en adelante.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento configurable: el autor usa `xhigh` reasoning effort en sus pruebas, lo que indica la existencia de niveles de esfuerzo de razonamiento.

## Casos de uso

- Razonamiento cientifico asistido en investigacion: el modelo obtiene entre 77% y 83,8% en GPQA Diamond segun la cuantizacion, lo que lo hace adecuado para asistentes de preguntas de nivel doctoral en fisica, quimica y biologia, ejecutandose en una unica GPU de 24 GB con la variante 4.35bpw.
- Analisis de imagenes y preguntas visuales: con un 85% en RealWorldQA en la variante 4.35bpw, puede usarse para tareas de comprension visual como descripcion de escenas, lectura de graficos o interpretacion de fotografias en entornos con GPU de 24 GB.
- Razonamiento de contexto largo en documentacion tecnica: las variantes de 2.3bpw en adelante soportan 256K tokens de contexto, lo que permite procesar manuales extensos, codigos base completos o expedientes legales en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de 12 GB: la variante 2.1bpw cabe en una tarjeta de 12 GB con contexto de 32K, util para prototipado local de asistentes de razonamiento sin acceso a la nube.
- Servicio de inferencia de bajo coste con TabbyAPI: al ser un modelo MoE con solo 3B parametros activos, el coste computacional por token es bajo, permitiendo servir la variante 4.35bpw en una GPU de 24 GB con buena concurrencia.
- Investigacion en cuantizacion: la variante 8.0bpw sirve como referencia de alta fidelidad para estudios comparativos de tecnicas de cuantizacion en modelos MoE, segun indica el propio autor.
- Evaluacion comparativa de formatos: el repositorio incluye datos de GPQA Diamond y RealWorldQA que permiten comparar EXL3 frente a GGUF en el mismo modelo base, util para equipos que deciden su stack de inferencia.

## Benchmarks y rendimiento

Resultados publicados por el autor con esfuerzo de razonamiento `xhigh`, temperatura 1.0, `top_p` 0.95, `top_k` 20 y limite de salida de 32.768 tokens. GPQA Diamond: 198 preguntas con dos semillas (396 respuestas). RealWorldQA: 765 preguntas de imagen.

| Formato | Modelo | GPQA Diamond | RealWorldQA |
|---|---|---:|---:|
| EXL3 | 8.0bpw (referencia) | 83,8% | 83,5% |
| EXL3 | 6.4bpw | 82,3% | 84,2% |
| EXL3 | 4.35bpw | 82,6% | 85,0% |
| EXL3 | 2.3bpw | 79,8% | 83,7% |
| EXL3 | 2.1bpw | 77,0% | 80,9% |
| GGUF | Q8_0 | 85,1% | 82,2% |
| GGUF | Q6_K | 83,6% | 84,8% |
| GGUF | Q4_K_M | 86,4% | 83,5% |
| GGUF | IQ4_XS | 82,6% | 83,1% |

Notas del autor: 4.35bpw EXL3 e IQ4_XS empataron en GPQA Diamond con 327 aciertos de 396 cada uno; en RealWorldQA, 4.35bpw EXL3 obtuvo 650 de 765 frente a 636 de IQ4_XS. Q4_K_M lidero GPQA Diamond con 342 aciertos. Las puntuaciones GPQA de EXL3 variaron unos 3 puntos porcentuales entre ejecuciones, y los tres tamanos mayores de EXL3 estan dentro de ese margen entre si. Los GGUF se ejecutaron en llama.cpp; las diferencias de runtime, cache y muestreo pueden afectar las puntuaciones. Las cifras publicadas por BottleCap para sus GGUF usan esfuerzo `low`, no `xhigh`.

## Requisitos de hardware

- VRAM estimada segun variante: 2.1bpw cabe en GPU de 12 GB (contexto 32K); 2.3bpw en GPU de 16 GB (contexto 256K); 4.35bpw en GPU de 24 GB o mas (contexto 256K); 6.4bpw en GPU de 32 GB (contexto 224K); 8.0bpw en 2 x 32 GB (probado en dos AMD Radeon AI PRO R9700 con paralelismo tensorial).
- Las variantes de 2.1 a 6.4bpw se verificaron con unos 0,5 GB de VRAM libre al contexto indicado, usando cache KV de 8 bits.
- RAM del sistema: unos 10 GB libres para las variantes 2.1 a 6.4bpw, ya que la tabla de embeddings n-gram de 4 bits permanece en memoria del sistema. La variante 8.0bpw mantiene la tabla en BF16 (archivo `ngram_bf16.safetensors` de unos 41 GB) y requiere mas memoria del sistema.
- Tamanos de descarga por variante: 22 GB (2.1bpw), 23 GB (2.3bpw), 31 GB (4.35bpw), 39 GB (6.4bpw) y 80 GB (8.0bpw). El repositorio completo ocupa 168,9 GB.
- Opciones de despliegue: ExLlamaV3 1.7.2 o superior, TabbyAPI construido sobre ExLlamaV3, y vLLM con la extension personalizada `exl3_vllm` y offload en CPU de la tabla n-gram (usada por el autor para la variante 8.0bpw).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion del autor: 4.35bpw para uso diario; las variantes 6.4 y 8.0bpw no muestran mejora medible de precision en GPQA Diamond ni RealWorldQA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Formato |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-exl3 4.35bpw | 35B totales / 3B activos | 256K | 82,6% | Apache 2.0 | EXL3 (safetensors) |
| ThinkingCap-Qwen4-35B-A3B-GGUF Q4_K_M | 35B totales / 3B activos | no disponible | 86,4% | Apache 2.0 | GGUF |
| ThinkingCap-Qwen4-35B-A3B-GGUF IQ4_XS | 35B totales / 3B activos | no disponible | 82,6% | Apache 2.0 | GGUF |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa natural es entre las distintas cuantizaciones del mismo modelo base, que es lo que el autor documenta.

## Limitaciones y advertencias

- Riesgo de repeticion en bucle con cuantizaciones demasiado agresivas: el autor retiro las primeras subidas de 1.9bpw y 2.3bpw (11 de diciembre de 2026) porque su optimizador llevo muchos expertos de capas tardias a 1 bit, lo que provocaba repeticiones hasta agotar el limite de tokens en razonamiento largo; esas versiones puntuaban 42% y 51% en GPQA Diamond. Si se descargo 2.3bpw antes de esa fecha, hay que volver a descargarlo.
- El modelo base puede alucinar; no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `bottlecapai/ThinkingCap-Qwen4-35B-A3B` por si impone condiciones adicionales.
- Requisitos de runtime especificos: ExLlamaV3 1.7.2 o superior y cache KV de 8 bits obligatoria para los contextos anunciados; sin ella, los contextos reales seran menores.
- La variante 8.0bpw usa la arquitectura `Qwen4ExpForConditionalGeneration` y un fork de EXL3 1.6.2; hay que verificar que el runtime soporte esa arquitectura, EXL3 y la tabla n-gram en BF16 antes de descargar.
- La variante 8.0bpw requiere 12 archivos de pesos en la misma carpeta (11 shards de unos 39,2 GB mas `ngram_bf16.safetensors` de unos 41 GB) y verificacion con `sha256sum -c SHA256SUMS`.
- Variabilidad de resultados: unos 3 puntos porcentuales entre ejecuciones en GPQA Diamond para las cuantizaciones EXL3.
- Las cuantizaciones de 2.1bpw y 2.3bpw sacrifican precision (77,0% y 79,8% en GPQA Diamond frente a 82,6% de 4.35bpw); no son recomendables para tareas que exijan maxima precision.
- El modelo es experimental y el autor solicita feedback; el numero de descargas (39) y likes (1) indica adopcion muy baja y poca validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Cuantizaciones GGUF oficiales del modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Resultados de rendimiento esperados de los GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF#expected-performance
- Carpeta de la variante 2.1bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.1bpw
- Carpeta de la variante 2.3bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/2.3bpw
- Carpeta de la variante 4.35bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/4.35bpw
- Carpeta de la variante 6.4bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/6.4bpw
- Carpeta de la variante 8.0bpw: https://huggingface.co/MalyVitalosnik/ThinkingCap-Qwen4-35B-A3B-exl3/tree/main/8.0bpw
