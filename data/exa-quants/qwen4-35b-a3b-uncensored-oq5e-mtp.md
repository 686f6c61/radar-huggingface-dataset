# exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5e-mtp es una cuantización de 5 bits del modelo Qwen4 35B-A3B en su variante "uncensored", publicada por el usuario exa-quants. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales, unos 3.000 millones activos por token y una ventana de contexto de 1 millón de tokens, con capacidades de visión. La variante uncensored elimina los rechazos mediante ablación direccional sobre las capas 8 a 33 del modelo base.

El artefacto está pensado para ejecutarse con oMLX, el runtime de MLX orientado a Apple Silicon, y conserva íntegramente la torre de visión, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificación especulativa. La cuantización oQ5e es de precisión mixta, calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinada con Hessian.

Su relevancia actual radica en tres factores: permite ejecutar un MoE de 35B con visión y contexto de 1M en hardware de consumo Apple Silicon (41,9 GB en disco), mantiene la cabeza MTP actualizada de Qwen (2026-12-07) que acelera la decodificación entre un 6 % y un 15 % frente a la anterior, y ofrece una variante sin rechazos con verificación empírica sobre JBB-Behaviors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención, DeltaNet y shared expert; vision-language (image-text-to-text) |
| Parametros totales | 56.823.261.843 (56,82B, incluye tabla de embeddings n-gram de 20,48B) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ5e (5 bits mixto, group 64, imatrix + Hessian); variantes oQ4e, oQ6e, oQ8e y familia oQh con expertos rotados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (MLX), 5,89 bits/peso de media; 41,9 GB (38,98 GiB) en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, un shared expert, capas de atención clásica combinadas con capas DeltaNet, y una torre de visión que lo habilita para tareas image-text-to-text. Incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram de 20,48B de parámetros, lo que explica que el recuento total de safetensors (56,82B) supere ampliamente los 35B nominales del nombre.

La variante uncensored de OpenUncensored aplica ablación direccional sobre los escritores residuales de las capas 8 a 33 para eliminar los rechazos. En esta cuantización oQ5e, el `down_proj` del shared expert se mantiene a 8 bits en todas las capas editadas, el `out_proj` de DeltaNet queda a 8 bits en 13 de las 20 capas editadas y a 6 bits en las 7 restantes, el `o_proj` de atención a 8 bits en 3 de 6 capas editadas y a 6 bits en las otras 3, y el `down_proj` de los expertos enrutados a 5 bits en las 26 capas editadas. A diferencia de la familia oQh, oQe no conserva tensores de expertos enrutados a mayor precisión.

La cuantización fue realizada con oMLX v0.8.6rc1, empleando calibración imatrix sobre `oqe_code_multilingual` (1.024 muestras × 512 tokens) y refinamiento Hessian. Se conservan la torre de visión en BF16 (0,45B parámetros, 0,83 GiB), la cabeza MTP a 5 bits con proyecciones a 8 bits (0,86B parámetros, 0,57 GiB) y la tabla n-gram a 5 bits group 32 (20,48B parámetros, 14,31 GiB). No se dispone de información sobre el número de tokens de entrenamiento ni sobre las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `reasoning_effort: "off"` en `chat_template_kwargs`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Generación de código, matemáticas y explicaciones técnicas, con calibración específica sobre un dataset multilingüe de código.
- Decodificación especulativa mediante cabeza MTP, con salida idéntica a la decodificación sin especulación y aceleración de hasta 1,56×.
- Capacidades multilingües: el nombre del dataset de calibración (`oqe_code_multilingual`) sugiere cobertura multilingüe, pero no se detalla la lista de idiomas.
- Comportamiento sin rechazos (abliterated) verificado sobre 100 prompts dañinos de JBB-Behaviors con 0/100 frases de rechazo en oQ4e, oQ5e y oQ6e.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 41,9 GB de disco y se ejecuta con oMLX en equipos con memoria unificada suficiente (por ejemplo, M3 Ultra), permitiendo un MoE de 35B con visión y contexto de 1M sin GPU dedicada.
- Análisis de documentos largos con imágenes: la combinación de contexto de 1M tokens y torre de visión permite procesar informes, contratos o papers con figuras en una sola pasada, manteniendo el hilo completo del documento.
- Investigación sobre alineación y seguridad: la variante uncensored con métricas de rechazo publicadas (0/100 en JBB-Behaviors para oQ5e) es útil para estudiar comportamiento de modelos abliterated y evaluar la eficacia de la ablación direccional tras cuantización.
- Generación de código en local: la calibración imatrix sobre `oqe_code_multilingual` y la ventana de 1M permiten trabajar con repositorios completos en el contexto, útil para refactorizaciones y revisiones asistidas sin enviar código a la nube.
- Prototipado de asistentes conversacionales con contexto extenso: la decodificación especulativa MTP (146 tok/s en M3 Ultra para oQ5e) hace viable la interacción en tiempo real con historiales largos.
- Evaluación comparativa de cuantizaciones: la familia oQ4e/oQ5e/oQ6e/oQ8e y las variantes oQh permiten medir el impacto de la precisión en calidad, velocidad y tasa de rechazo sobre el mismo modelo base.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales, siempre que se respeten las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos empíricos publicados son de velocidad de decodificación y de tasa de rechazo.

Velocidad de decodificación en oMLX 0.8.6rc1 sobre M3 Ultra (petición única, greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits afín, PLE SSD offload activo):

| Configuración | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulación | 100 | 105 | 103 | 109 |
| MTP con cabeza original | 138 (1,39×) | 141 (1,35×) | 132 (1,28×) | 157 (1,44×) |
| MTP con cabeza actualizada | 155 (1,56×) | 162 (1,55×) | 146 (1,42×) | 167 (1,53×) |

Verificación de rechazos sobre JBB-Behaviors (100 prompts dañinos, thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5, hasta 768 tokens, una muestra por prompt):

| Métrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---:|---:|---:|---:|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 1 |

## Requisitos de hardware

- Almacenamiento: 41,9 GB (38,98 GiB) para los pesos en formato MLX safetensors.
- Memoria: el modelo requiere memoria unificada suficiente para cargar los pesos más la caché KV; con PLE SSD offload activo puede ejecutarse con menos RAM a costa de latencia. No se especifica el mínimo exacto en la información disponible.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es la referencia medida). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en hardware de consumo Apple Silicon con memoria unificada amplia; no cabe en GPUs de consumo tipo RTX 4090 (24 GB) por tamaño de pesos.
- Despliegue: oMLX v0.8.6rc1 o superior, con Trust Remote Code habilitado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Rendimiento medido: 146 tok/s de decodificación en M3 Ultra para oQ5e con MTP y cabeza actualizada; 103 tok/s sin especulación. Las cifras se mantienen dentro del 2 % con el modelo completamente en RAM y KV cache sin cuantizar (comprobado en oQ8e y oQ4e).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp | 56,82B totales (3B activos) | 1M | Sí | Apache 2.0 | MLX safetensors / oMLX | 5 bits mixto, MTP actualizada, 146 tok/s en M3 Ultra |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales | 1M | Sí | Apache 2.0 | MLX safetensors / oMLX | Mayor precisión, 155 tok/s con MTP, 2/100 rechazos |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,82B totales | 1M | Sí | Apache 2.0 | MLX safetensors / oMLX | Menor precisión, 167 tok/s con MTP, 0/100 rechazos |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales | 1M | Sí | Apache 2.0 | BF16 | Modelo base sin cuantizar; 2/100 rechazos en BF16 (medido sobre otro conjunto de prompts) |

No se dispone de datos de benchmarks de calidad que permitan comparar frente a modelos de otras familias con parámetros y contexto similares.

## Limitaciones y advertencias

- Contenido sin filtros: la ablación elimina los rechazos, por lo que el modelo puede generar contenido dañino, ilegal o socialmente inapropiado. No debe desplegarse en producción orientada a usuarios finales sin capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; como todo modelo generativo, puede producir afirmaciones incorrectas con alta confianza, especialmente en contextos de 1M tokens.
- Idiomas: la lista de idiomas soportados no está documentada, lo que impide garantizar calidad fuera de los idiomas cubiertos por el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4 35B A3B y de una variante uncensored de terceros; conviene revisar las condiciones del modelo base y las implicaciones legales del contenido sin filtros en la jurisdicción de despliegue.
- Dependencia de runtime: requiere oMLX y Trust Remote Code, lo que limita la portabilidad y añade superficie de ataque si se cargan revisiones no verificadas.
- Cuantización agresiva: 5,89 bits/peso de media y expertos enrutados a 5 bits pueden degradar tareas sensibles a precisión; la model card no publica evaluaciones de calidad más allá de la tasa de rechazo.
- Sesgos: no se documentan análisis de sesgo del modelo base ni de la variante uncensored; la ablación puede alterar el comportamiento en dominios sensibles más allá de los rechazos.
- Muestra limitada en la verificación de rechazos: una sola muestra por prompt a temperatura 0,7 implica que las diferencias de uno o dos casos están dentro del ruido de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de oMLX: https://github.com/jundot/omlx
- Dataset de evaluación JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
