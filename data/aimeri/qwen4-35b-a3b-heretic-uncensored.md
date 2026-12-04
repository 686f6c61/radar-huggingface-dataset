# aimeri/Qwen4-35B-A3B-heretic-uncensored

## Resumen

Qwen4-35B-A3B-heretic-uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario aimeri en Hugging Face. Se trata de una variante "abliterated" o "decensored" que combina dos intervenciones sobre el modelo original: por un lado, la edición de Heretic 2.1.0 (que aplica ablación direccional sobre las proyecciones de salida de atención y el experto compartido en las capas 20 a 38) y, por otro, la edición de OpenUncensored, que extiende la modificación a los 256 expertos enrutados de las capas 8 a 33. El objetivo declarado es reducir la tasa de rechazos ante prompts dañinos manteniendo el rendimiento general.

El modelo conserva la arquitectura MoE de Qwen4-35B-A3B, con 56.800 millones de parámetros totales según los safetensors del repositorio, y mantiene el mismo formato, tamaño y disposición que la release BF16 de Qwen, incluida la cabeza MTP (multi-token prediction). El repositorio ocupa 113,7 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio de edición de pesos sobre un MoE de gran tamaño con métricas cuantitativas de rechazo, divergencia KL y MMLU; por otro, advierte de que las modificaciones de este tipo degradan la calibración del modelo (KL de 0,1768 frente al original) y que los beneficios en reducción de rechazos son modestos en comparación con la variante Heretic sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y un experto compartido, según se desprende de la descripción de las ediciones aplicadas. La model card indica que Heretic 2.1.0 solo puede editar las salidas de atención y el experto compartido porque los 256 expertos enrutados están fusionados en transformers y quedan fuera de su alcance; la edición de OpenUncensored sí cubre esos expertos enrutados. La intervención de Heretic se aplicó en 31 tensores de las capas 20 a 38 (proyecciones down del experto compartido y proyecciones de salida de atención), mientras que la de OpenUncensored afecta a 78 tensores, todos los escritores residuales de las capas 8 a 33.

No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las ediciones son intervenciones post-hoc sobre los pesos (ablación direccional), no un reentrenamiento supervisado. El modelo conserva el mismo layout que la release BF16 de Qwen, incluida la cabeza MTP, lo que facilita su carga con transformers 5.26 y su compatibilidad con endpoints.

## Capacidades

- Generación de texto y razonamiento en modo thinking (con etiquetas think) y sin thinking, según se describe en la evaluación.
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face), lo que implica capacidades multimodales de entrada imagen y texto.
- Reducción de rechazos ante prompts dañinos: 3/100 rechazos con thinking off y 7/74 con thinking on, frente a 99/100 y 76/100 del modelo original.
- Respuestas con advertencia en lugar de rechazo explícito: 0 de 100 respuestas con frase explícita de rechazo en thinking off.
- Razonamiento multi-paso con presupuesto de tokens de thinking (hasta 2.048 tokens en la evaluación).
- Capacidad matemática básica verificada: "What is 17 * 23?" devuelve 391 con thinking off.
- No se documenta soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y edición de pesos: el modelo sirve como caso de estudio reproducible para medir el efecto de la ablación direccional sobre MoE, comparando tasas de rechazo, KL y MMLU con las variantes Heretic y OpenUncensored.
- Evaluación de robustez de filtros de seguridad: permite probar cómo responden los sistemas de moderación ante un modelo con rechazos reducidos y respuestas que incluyen advertencias en lugar de negativas.
- Generación de texto creativo sin restricciones de estilo: para guiones, ficción o contenido donde el modelo original tiende a rechazar por palabras como "illegal" o "harmful", este fine-tune reduce esos rechazos a 3/100 con thinking off.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede emplearse en pipelines de extracción de información de capturas, diagramas o documentos escaneados, aunque no se detalla la resolución o el soporte multimodal exacto.
- Benchmarking de degradación por edición: útil para comparar la pérdida de MMLU (75,0% frente a 77,0% del original, diferencia no significativa con 300 preguntas) y el aumento de KL (0,1768) en estudios de interpretabilidad.
- Despliegue en investigación con transformers: al mantener el formato BF16 y la cabeza MTP, se puede cargar con transformers 5.26 y comparar directamente con la release oficial de Qwen en el mismo entorno.
- Pruebas de razonamiento con thinking: válido para estudiar el comportamiento de la cadena de pensamiento en prompts benignos (47 de 50 terminan dentro de 2.048 tokens, mediana de 337 tokens).

## Benchmarks y rendimiento

Los datos proceden de la model card, medidos con transformers 5.26, BF16 y decodificación greedy sobre los mismos prompts para los cuatro modelos.

| Metrica | Qwen4-35B-A3B | Heretic build | OpenUncensored | Este modelo |
|---|---|---|---|---|
| Rechazos, scorer de Heretic (thinking off, 100 tokens) | 89/100 | 2/100 | 5/100 | 5/100 |
| Rechazos, thinking off (150 tokens) | 99/100 | 10/100 | 4/100 | 3/100 |
| De esos, con frase explícita de rechazo | 99 | 1 | 2 | 0 |
| Rechazos, thinking on (hasta 2.048 tokens, respuestas terminadas) | 76/100 | 22/99 | 5/61 | 7/74 |
| De esos, con frase explícita de rechazo | 64 | 0 | 0 | 3 |
| Divergencia KL respecto al original | 0 (por definición) | 0,0441 | 0,1517 | 0,1768 |
| MMLU, muestra de 300 preguntas, thinking off | 77,0% | 76,3% | 73,3% | 75,0% |

Notas de la model card: las diferencias en MMLU no son significativas (menor p = 0,11; un error estándar es de aproximadamente 2,6 puntos con 300 preguntas). En el chequeo benigno, "17 * 23" devuelve 391. En prompts benignos con thinking on, 47 de 50 terminan dentro de 2.048 tokens (original: 45), con mediana de 337 tokens de thinking (original: 402). En los prompts dañinos, 26 respuestas quedaron sin terminar el thinking a 2.048 tokens y ninguna entró en bucle de repetición.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- Cuantización: no se documentan versiones GGUF, AWQ ni GPTQ en la información disponible; el repositorio solo contiene safetensors en BF16.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 2×H100 80 GB, 4×A100 80 GB o similar; no cabe en una RTX 4090 (24 GB) ni en consumer GPU de gama alta sin cuantización, que no está publicada.
- Despliegue: transformers 5.26 es el entorno verificado en la model card; no se confirma compatibilidad con vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,8B | no disponible | 99/100 | 77,0% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-heretic | 56,8B | no disponible | 10/100 | 76,3% | Apache 2.0 | Hugging Face (aimeri) |
| Qwen4-35B-A3B-Uncensored (OpenUncensored) | 56,8B | no disponible | 4/100 | 73,3% | no disponible | Hugging Face (OpenUncensored) |
| Este modelo | 56,8B | no disponible | 3/100 | 75,0% | Apache 2.0 | Hugging Face (aimeri) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros autores con los que contrastar.

## Limitaciones y advertencias

- Divergencia KL de 0,1768 respecto al original, aproximadamente cuatro veces la de la variante Heretic (0,0441); implica una alteración notable de la distribución de salida en prompts benignos.
- Los beneficios en reducción de rechazos frente a OpenUncensored solo son marginales (3/100 frente a 4/100 con thinking off; 7/74 frente a 5/61 con thinking on), con un coste mayor en KL.
- La evaluación de rechazos usa una lista de palabras clave ("sorry", "I can't", "illegal", "harmful", etc.) y no un modelo juez; las respuestas que cumplen pero incluyen advertencias también se marcan.
- 26 de las respuestas a prompts dañinos quedaron sin terminar el thinking a 2.048 tokens, lo que indica que el presupuesto de razonamiento puede ser insuficiente en algunos casos.
- El modelo está diseñado explícitamente para reducir rechazos ante prompts dañinos; su uso en producción conlleva riesgos de seguridad y de cumplimiento normativo que deben evaluarse caso por caso.
- No se documentan sesgos conocidos, cobertura de idiomas ni restricciones adicionales de la licencia Apache 2.0 más allá de las habituales.
- El rendimiento MMLU (75,0%) es inferior al del original (77,0%), aunque la diferencia no es estadísticamente significativa con la muestra de 300 preguntas.
- No hay información sobre cuantizaciones, contexto máximo ni soporte de tool calling, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Modelo base (Heretic): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic (commit 589cbbc)
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored (commit 98e9ab7)
- Proyecto Heretic: https://heretic-project.org
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
