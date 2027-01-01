# EthicalSecurity-Agency-ceo/Qwen3VL-8B-Uncensored-HauhauCS-Balanced

## Resumen
Qwen3VL-8B-Uncensored-HauhauCS-Balanced es una variante sin censura del modelo multimodal Qwen3-VL-8B de Qwen (Alibaba), publicada por el usuario EthicalSecurity-Agency-ceo (el trabajo de abliteración corresponde a HauhauCS). Se distribuye exclusivamente en formato GGUF y mantiene la arquitectura vision-language del modelo original, con 8.190.735.360 parámetros y una ventana de contexto de 256K tokens.

El modelo procesa entradas de texto e imagen y puede utilizarse para conversación, razonamiento multimodal y generación de código. La variante «Balanced» aplica un grado de eliminación de rechazos considerado moderado, orientado a tareas agénticas y de fiabilidad; su autor remite a una variante «Aggressive» para casos en los que esta siga rechazando peticiones.

Es relevante ahora porque permite ejecutar un modelo multimodal de 8B en hardware de consumo mediante llama.cpp, LM Studio o koboldcpp, con cuantizaciones desde BF16 (16 GB) hasta Q4_K_M (4,7 GB), pero debe considerarse que la model card no documenta ninguna evaluación ni registro de calidad red-teaming, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-8B; familia y capas no detalladas) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyección multimodal mmproj en f16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más archivo mmproj-f16.gguf para visión) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura multimodal de Qwen3-VL-8B: un modelo de lenguaje de 8.000 millones de parámetros combinado con un proyector visual que habilita la entrada de imágenes mediante el archivo mmproj. La model card no aporta detalles sobre el número de capas, la dimensión de los embeddings ni el tipo de atención; únicamente indica el tamaño de parámetros y la ventana de 256K tokens.

Respecto al entrenamiento, la model card afirma explícitamente que «no hay cambios en datasets ni capacidades» y que el modelo es «totalmente funcional, el 100 % de lo que los autores originales pretendían, solo sin los rechazos». Esto indica un procedimiento de abliteración o edición de pesos posterior al entrenamiento; no se documentan tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO. Tampoco se especifica el método técnico de eliminación de rechazos.

## Capacidades
- Generación y comprensión de texto en inglés y chino.
- Procesamiento de imágenes (entrada multimodal) mediante el archivo mmproj; un ejemplo de la model card muestra la descripción de una imagen.
- Conversación multi-turno con contexto de hasta 256K tokens.
- Orientación a tareas agénticas y de programación, según la propia descripción de la variante «Balanced».
- Compatible con el endpoint de inferencia estándar (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, modo de razonamiento (etiquetas think) ni entrada de audio.
- No se documenta ningún modo de razonamiento explícito ni capacidades matemáticas o de código medidas.

## Casos de uso
- Atención al cliente multimodal en inglés o chino: el modelo puede mantener conversaciones multi-turno e incorporar capturas de pantalla o fotos del usuario, gracias a la ventana de 256K tokens y a la entrada de imagen vía mmproj.
- Asistentes de programación en local: la variante «Balanced» está pensada por su autor para tareas agénticas de código, por lo que puede usarse en editores o asistentes CLI que requieran ejecución en una máquina de consumo con Q4_K_M.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o facturas fotografiadas usando la entrada multimodal y contextos largos.
- Despliegue en portátil o estación de trabajo con llama.cpp o LM Studio: la cuantización Q4_K_M (4,7 GB) más el mmproj f16 (1,1 GB) permite ejecutar el modelo en GPUs de 8–16 GB de VRAM.
- Investigación sobre desobediencia o comportamiento sin rechazos: el modelo puede emplearse para estudiar la dinámica de rechazo/aceptación en modelos alineados frente a abliterados, comparando Balanced y Aggressive.
- Pruebas de robustez y red-teaming internas: al no emitir rechazos, puede servir para generar escenarios adversariales antes de desplegar modelos con salvaguardas en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, ni compara el modelo con alternativas.

## Requisitos de hardware
- VRAM estimada para inferencia (pesos + mmproj): aproximadamente 19–22 GB en BF16 (16 GB pesos + 1,1 GB mmproj + KV cache), ~12–14 GB en Q8_0, ~9–11 GB en Q6_K y ~7–9 GB en Q4_K_M.
- GPU recomendadas: A100 40/80 GB, H100 o RTX A6000 para BF16; GPUs de 24 GB como RTX 4090 o RTX 3090 para Q8_0; GPUs de 8–12 GB (RTX 4070, RTX 3080 12 GB) para Q4_K_M.
- Cabe en GPU de consumo con cuantizaciones Q6_K y Q4_K_M, siempre sumando el archivo mmproj si se usa visión.
- Opciones de despliegue: llama.cpp (opción principal documentada), LM Studio, koboldcpp; el formato GGUF permite también otras herramientas compatibles con el mismo formato.
- Latencia y throughput estimados: no disponibles en la model card.
- Con 256K de contexto, el KV cache crece considerablemente; con cuantizaciones bajas y GPUs de poca VRAM conviene reducir la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3VL-8B-Uncensored-HauhauCS-Balanced | 8,19B | 256K | Sí (mmproj) | Apache 2.0 | GGUF, 0 descargas, 0 likes |
| Qwen3-VL-8B (original) | 8B | no disponible en esta búsqueda | Sí | Apache 2.0 | Repo enlazado, datos no disponibles |
| Qwen3VL-8B-Uncensored-HauhauCS-Aggressive | 8B | no disponible en esta búsqueda | no disponible | no disponible en esta búsqueda | GGUF, enlazado por el autor |

El original Qwen3-VL-8B conserva los rechazos alineados del entrenamiento; la variante Balanced suprime una parte de ellos (moderada) y la Aggressive suprime más, pero puede degradar la fiabilidad en tareas agénticas según la propia model card.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero al proceder de un modelo entrenado principalmente en inglés y chino, es probable un rendimiento desigual en castellano.
- Riesgo de alucinación: no hay evaluaciones de calidad; la eliminación de rechazos puede aumentar la probabilidad de generar contenido plausible pero incorrecto o inapropiado.
- Contexto e idioma: la model card no incluye castellano entre los idiomas; el uso como modelo multilingüe en español no está respaldado por documentación.
- Restricciones de licencia: se declara Apache 2.0 sobre la base; debe verificarse si la licencia original de Qwen3-VL-8B impone condiciones adicionales de uso, especialmente en modelos derivados.
- Procedencia del repositorio: publicado por una cuenta que no es ni Qwen ni HauhauCS, con 0 descargas y 0 likes; no hay firma ni verificación de que los pesos correspondan al trabajo de abliteración citado.
- Estado de documentación: no hay benchmarks, no hay eval de red-teaming y la model card es mínima; en producción sería necesario añadir filtros de seguridad propios.
- La variante Balanced no garantiza ausencia total de rechazos; su autor indica que puede rechazar en determinados casos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3VL-8B-Uncensored-HauhauCS-Balanced
- Variante Aggressive: https://huggingface.co/HauhauCS/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B
- Discord del autor: https://discord.gg/SZ5vacTXYf
