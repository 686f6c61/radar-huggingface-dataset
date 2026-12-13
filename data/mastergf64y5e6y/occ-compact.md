# MasterGF64y5e6y/OCC-compact

## Resumen

OCC-compact es una familia de modelos de investigación derivados por destilación de OCC-4B, un modelo de generación de texto desarrollado por occ-ai. El autor de esta ficha, MasterGF64y5e6y, publica dos variantes denominadas Loop-57 y Loop-60 que reducen el peso del modelo original mediante compartición de pesos, cuantización INT8 y, en la variante compacta, almacenamiento de pesos en seis bits para determinadas matrices. El modelo base emplea una arquitectura híbrida Qwen3.5 con bloques Gated DeltaNet intercalados con atención completa, y el proceso de destilación transforma cada grupo de tres bloques recurrentes en una única célula recurrente de ancho completo que se ejecuta tres veces con historiales distintos.

La relevancia de esta publicación es fundamentalmente metodológica: demuestra que es posible comprimir sustancialmente un modelo híbrido recurrente-atencional preservando la mayor parte de su rendimiento en tareas de razonamiento y llamada a funciones, a costa de un aumento moderado de la latencia del primer token. Loop-57 prioriza la fidelidad al modelo docente (caída máxima de 2,3 puntos porcentuales), mientras que Loop-60 prioriza la eficiencia (50,8 % de memoria pico ahorrada y +26,4 % de throughput de decodificación). Ambos son modelos solo de texto, con pesos en safetensors y código de inferencia propio en PyTorch y Triton.

Se trata de un modelo de nicho, orientado a investigación sobre destilación y arquitecturas híbridas, no a producción directa: requiere un entorno Linux x86-64 con GPU NVIDIA compatible con BF16, PyTorch 2.9.1+cu128 y Triton 3.5.1, y no es cargable con AutoModel estándar de Transformers, GGUF ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: bloques Gated DeltaNet (recurrentes) intercalados con bloques de atención completa; destilación con compartición de pesos |
| Parametros totales | 4.229.774.416 (4,23 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens de entrada tras el formateo; salida de 1 a 2.048 tokens nuevos |
| Tipos de cuantizacion | INT8 (bancos de pesos en Loop-57), INT8 + almacenamiento de 6 bits para 56 matrices de atención y MLP en Loop-60; estado recurrente en FP32; cola incompleta y tokens generados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diseño de capas empaquetadas propio; no compatible con GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo base OCC-4B organiza su red en ocho grupos de tres bloques Gated DeltaNet seguidos de un bloque de atención completa. En el proceso de destilación, el estudiante aprende una única célula recurrente de ancho completo por grupo; esa célula se ejecuta tres veces con historiales recurrentes distintos, con un coeficiente de mezcla de entrada antes de la segunda y tercera pasada, y con puertas, normalización y convolución específicas por profundidad. Los ocho bloques de atención completa se conservan íntegros.

La variante Loop-57 utiliza bancos de pesos INT8 precalculados para los tres conjuntos de proyecciones efectivas y una escala BF16 por cada 64 columnas compartida entre visitas; la proyección de embedding de tokens y la proyección de salida comparten una única tabla INT8. La variante Loop-60 añade almacenamiento de pesos en seis bits para 56 matrices de atención y MLP de los bloques de atención completa, usa claves y valores INT8 con escalas distintas para los mosaicos completos de prompt, mantiene la cola incompleta y los tokens generados en BF16, y conserva el estado recurrente en FP32. Los archivos de inferencia omiten el estado del optimizador, los ejemplos de calibración, los pesos del docente y los componentes de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (los componentes de visión se omiten en la exportación).
- Razonamiento aritmético y resolución de problemas: el ejemplo incluido resuelve una prueba de humo aritmética con resultado entero 925.
- Llamada a funciones (function calling): evaluado con BFCL-Python, donde se registra la mayor caída de rendimiento en ambas variantes.
- Razonamiento multi-paso y uso como agente, con soporte de decodificación greedy y mensajes de texto único.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking) desactivado por defecto en la CLI incluida; se puede pasar un prompt ya formateado mediante `--raw-file`.
- Inferencia con caché personalizada y capas empaquetadas propias, con verificación de integridad de 389 tensores (Loop-57) o 445 tensores (Loop-60).

## Casos de uso

- Investigación sobre destilación de arquitecturas híbridas: sirve como banco de pruebas reproducible para estudiar la compartición de pesos entre pasadas recurrentes y el impacto de la cuantización mixta en la calidad, ya que incluye los scripts de evaluación y las mediciones en H100.
- Evaluación de eficiencia en inferencia: Loop-60 permite medir el compromiso entre memoria pico (50,8 % menos) y latencia del primer token (+28,8 %) en un entorno controlado con H100 80 GB, útil para calibrar planificadores de capacidad.
- Prototipado de asistentes de razonamiento aritmético: el modelo resuelve problemas de GSM8K con presupuestos de generación acotados, adecuado para validar pipelines de evaluación antes de escalar a modelos mayores.
- Pruebas de function calling en entornos de investigación: la evaluación BFCL-Python permite comparar la degradación de la precisión en llamadas a herramientas frente al modelo docente, útil para estudiar los límites de la compresión.
- Docencia y divulgación técnica: el repositorio incluye la lógica de carga, verificación y generación en Python legible, lo que facilita explicar cómo funciona un transformer híbrido recurrente-atencional con cuantización INT8.
- Servicio de inferencia de larga duración en laboratorio: reutilizando el motor de `src/occ_distill/generate.py` y liberando la caché por petición, se puede desplegar un endpoint de texto con ventana de hasta 32.768 tokens de entrada para experimentos internos.
- Comparación de variantes bajo restricciones de memoria: en GPUs con VRAM limitada, Loop-60 (4,07 GB de pesos) permite ejecutar el modelo donde Loop-57 (5,12 GB) no cabría, manteniendo una caída máxima de 4,7 puntos porcentuales.

## Benchmarks y rendimiento

Los datos disponibles comparan ambas variantes contra el modelo original OCC en tres cargas de trabajo sobre una NVIDIA H100 80 GB. No se publican puntuaciones absolutas por benchmark en la información proporcionada, solo cambios relativos.

| Metrica | Loop-57 | Loop-60 |
|---|---|---|
| Peso del archivo | 5,12 GB | 4,07 GB |
| Pesos de texto | 4,77 GiB | 3,79 GiB |
| Memoria pico ahorrada | 35,2 % | 50,8 % |
| Throughput de decodificación | +0,3 % | +26,4 % |
| Latencia del primer token | +13,1 % | +28,8 % |
| Mayor caída de puntuación | 2,3 pp (BFCL-Python) | 4,7 pp (BFCL-Python) |

Medición concreta a 16.384 tokens de entrada y batch de tamaño uno: Loop-60 decodifica 128,18 tokens/s frente a 63,56 del OCC original; el tiempo hasta el primer token pasa de 1,98 s a 2,83 s. Las mediciones describen el arnés de benchmark y excluyen el arranque del modelo. La evaluación de GSM8K emplea 1.319 problemas.

## Requisitos de hardware

- VRAM estimada: los pesos de texto ocupan 4,77 GiB (Loop-57) y 3,79 GiB (Loop-60); hay que añadir la caché de atención, el estado recurrente en FP32 y el espacio de trabajo de los kernels Triton, por lo que se recomienda al menos 12-16 GB de VRAM para contextos largos.
- GPU recomendadas: NVIDIA H100 80 GB es el entorno validado; cualquier GPU NVIDIA con soporte BF16 y driver compatible con CUDA 12.8 debería funcionar, incluidas A100 y RTX 4090.
- GPU de consumo: cabe en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con contextos moderados; no se han publicado mediciones en estas tarjetas.
- Despliegue: exclusivamente mediante el lanzador incluido (`generate.py`) y el motor de `src/occ_distill/generate.py`; no es compatible con vLLM, llama.cpp, Ollama, TGI, AutoModel estándar de Transformers, GGUF ni MLX.
- Entorno: Linux x86-64, Python 3.12, PyTorch 2.9.1+cu128, Triton 3.5.1, huggingface_hub 2.4.0.
- Latencia y throughput: en H100 80 GB, Loop-60 alcanza 128,18 tokens/s de decodificación a 16.384 tokens de entrada y batch uno, con 2,83 s hasta el primer token; Loop-57 registra +0,3 % de throughput y +13,1 % de latencia del primer token respecto al OCC original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OCC-compact Loop-57 | 4,23 mil millones | 32.768 tokens de entrada | Apache 2.0 | safetensors (propio) | Destilado de OCC-4B; caída máxima de 2,3 pp |
| OCC-compact Loop-60 | 4,23 mil millones | 32.768 tokens de entrada | Apache 2.0 | safetensors (propio) | Destilado de OCC-4B; 50,8 % menos memoria pico |
| OCC-4B (docente) | No disponible en la información | No disponible | No disponible | No disponible | Modelo original del que se destila; referencia de rendimiento |

No se dispone de datos de benchmarks absolutos ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe explícitamente como modelo de investigación solo de texto, no como producto listo para producción.
- Compatibilidad restringida: no funciona con AutoModel estándar de Transformers, GGUF, MLX, vLLM, llama.cpp, Ollama ni TGI; requiere el código propio incluido y compilación de kernels Triton en el primer arranque.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingüe correcto.
- Mayor caída en function calling: BFCL-Python es el benchmark con peor resultado relativo en ambas variantes (2,3 pp en Loop-57, 4,7 pp en Loop-60), lo que desaconseja su uso en agentes que dependan intensamente de llamadas a herramientas.
- Latencia del primer token incrementada: +13,1 % en Loop-57 y +28,8 % en Loop-60 frente al modelo original, relevante en aplicaciones interactivas.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo destilado de 4B, es esperable un comportamiento inferior al de modelos mayores en conocimiento factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base OCC-4B y los términos aplicables a los datos de entrenamiento no se detallan en la información proporcionada.
- Verificación de integridad estricta: los archivos deben descargarse en un directorio local real; los enlaces simbólicos son rechazados por las comprobaciones de integridad.
- Sesgos conocidos: no documentados en la información disponible.
- Sin métricas de benchmarks absolutas: solo se publican cambios relativos frente al docente, lo que impide comparar directamente con otros modelos de la misma categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MasterGF64y5e6y/OCC-compact
- Modelo base OCC-4B: https://huggingface.co/occ-ai/OCC-4B/tree/4dcad63aff62cb87d86f5c7c7899cd438f95db53
- Instrucciones en ruso: README.ru.md (incluido en el repositorio)
- Puntuaciones de evaluación: evaluation/benchmarks.csv
- Tamaños de pesos: evaluation/weights.csv
- Mediciones en H100: evaluation/inference.csv
- Gráfica de puntuaciones: evaluation/benchmarks.png
- Ejemplo de respuesta del servidor Loop-57: example.json
