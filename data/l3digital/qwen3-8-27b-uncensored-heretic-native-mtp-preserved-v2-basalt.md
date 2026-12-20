# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt es un pack de inferencia en formato NVFP4 para el motor Basalt, derivado de la edición sin censura (abliterated) de Qwen3.8-27B publicada por llmfan46 y convertido por L3Digital. El modelo subyacente es un transformer denso de 27.000 millones de parámetros con 64 capas, soporte de texto e imágenes, una ventana de contexto de 262.144 tokens y modo de razonamiento activado por defecto. La edición "Heretic" elimina los mecanismos de rechazo del modelo original mediante ablación, de modo que el modelo responde a peticiones que el Qwen3.8-27B estándar declinaría.

El pack agrupa en un único archivo de 19,7 GiB (unos 21,15 GB) los pesos cuantizados a NVFP4, el bloque de predicción multi-token (MTP), la torre de visión y un drafter DFlash 2, lo que permite a Basalt decodificar de forma especulativa sin cargar un segundo archivo. La cuantización se realizó a partir de los pesos BF16 de la edición con `model_free_ptq` de llm-compressor 0.15.0, sin datos de calibración, lo que implica un error relativo medio de redondeo del 8,2 % en una muestra de 40 tensores.

Es relevante porque ofrece un punto de partida listo para producción para quien necesite inferencia de alto rendimiento con contexto muy largo sobre GPU Blackwell, con un modelo sin restricciones de contenido y con licencia Apache 2.0. No obstante, el motor Basalt exige GPU NVIDIA Blackwell y el proyecto no está respaldado por Qwen, Alibaba ni el autor original del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas gated-DeltaNet (atención lineal) y 16 capas de atención completa; 64 capas en total |
| Parámetros totales | 27.000 millones (aproximado; 24,3 B en pesos NVFP4 + 3,45 B en BF16) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4A16 (E2M1 4-bit con escala E4M3 por grupo de 16 valores y escala FP32 por tensor) para proyecciones MLP y de atención; BF16 para torre de visión, embeddings, head, normas y bloque MTP; FP8 (E4M3) para la head de salida en el pack; Q8_0 para proyecciones del bloque MTP y del drafter |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt, 21.149.508.198 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas que combina dos mecanismos de atención: 48 capas de gated-DeltaNet, un mecanismo de atención lineal de estado recurrente, y 16 capas de atención completa estándar. Esta hibridación reduce el coste computacional en contextos largos (hasta 262.144 tokens) manteniendo la capacidad de recuperación precisa de la atención completa. El modelo incorpora además un bloque de predicción multi-token (MTP) y un drafter DFlash 2 que habilitan la decodificación especulativa dentro de Basalt.

La edición "Heretic" es una versión abliterated: se han modificado los pesos para suprimir la tendencia del modelo a rechazar peticiones. Sobre esos pesos BF16, L3Digital aplicó una cuantización post-entrenamiento sin datos de calibración mediante `model_free_ptq` de llm-compressor 0.15.0, con el esquema NVFP4A16 y el observador `nvfp4_expanded_mse`, que busca el rango de grupo que minimiza el error cuadrático medio entre 1,8 y 0,8 veces el valor máximo. Se comparó con `memoryless_mse` (8,9 % de error medio) y se publicó la variante con menor error (8,2 %). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think).
- Comprensión de imágenes mediante la torre de visión incluida en el pack.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa nativa gracias al bloque MTP y al drafter DFlash 2 integrados.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo sin censura (abliterated): responde a peticiones que el modelo original rechazaría.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede procesar informes completos, contratos o bases de código en una sola pasada sin fragmentación, lo que reduce la pérdida de información entre chunks.
- Atención al cliente automatizada: la ventana de contexto larga permite mantener conversaciones multi-turno con historial extenso y el modo de razonamiento activado por defecto mejora la coherencia en consultas complejas.
- Investigación sobre seguridad y alineación: la naturaleza abliterated del modelo lo convierte en un objeto de estudio para analizar cómo la ablación de rechazos afecta al comportamiento y a los sesgos residuales.
- Generación de contenido sin restricciones editoriales: útil en entornos donde el filtrado del modelo base resulta demasiado restrictivo, como ficción, guiones o análisis de temas sensibles, siempre con revisión humana.
- Inferencia de alto rendimiento en GPU Blackwell: el pack NVFP4 con decodificación especulativa integrada está diseñado para maximizar el throughput en una sola RTX PRO 6000 Blackwell (96 GB), que mantuvo el pack en 20.492 MiB de VRAM tras la carga.
- Procesamiento multimodal de imágenes: la torre de visión incluida permite tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes, aunque no se detallan benchmarks específicos de visión.
- Evaluación comparativa de cuantizaciones: el pack sirve como referencia para medir el coste de fidelidad de la cuantización NVFP4 sin calibración frente a los pesos BF16 originales (8,2 % de error relativo medio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de rendimiento proporcionada es el error de redondeo de la cuantización: 8,2 % de error relativo medio (máximo 8,25 %) en una muestra de 40 de los 400 tensores cuantizados, frente al 8,9 % de la variante `memoryless_mse`. En cuanto a memoria, el pack ocupó 20.492 MiB de VRAM tras la carga y 24.476 MiB al final de una prueba de temporización de diez preguntas con salidas de hasta 24.829 tokens (razonamiento incluido) en una RTX PRO 6000 Blackwell (96 GB) con 125 GiB de RAM, usando Basalt 0.10.0.

## Requisitos de hardware

- VRAM estimada para inferencia: 20.492 MiB tras la carga del pack en Basalt 0.10.0; la caché crece con las conversaciones, alcanzando 24.476 MiB tras una prueba de diez preguntas con salidas largas.
- GPU recomendadas: NVIDIA Blackwell obligatoriamente (Basalt requiere GPU Blackwell). La prueba se realizó en una RTX PRO 6000 Blackwell de 96 GB.
- ¿Cabe en GPU de consumo? No disponible; el requisito de arquitectura Blackwell excluye las RTX 40 y anteriores, y no se han publicado pruebas en RTX 50.
- RAM del sistema: aproximadamente 2,4 GiB de RAM paginada para el token embedding según la página de Basalt; la prueba usó 125 GiB de RAM totales.
- Opciones de despliegue: motor Basalt 0.10.0 compilado con la familia de modelos `qwen35` (incluir `qwen35` en `BASALT_MODELS` o usar `all`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se conoce el volumen de salida de la prueba de temporización (hasta 24.829 tokens en diez preguntas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt (este) | 27 B denso | 262.144 | NVFP4 pack `.basalt` | Apache 2.0 | Cuantización post-entrenamiento sin calibración; proyecciones DeltaNet `a` y `b` en BF16 |
| jesdga/Qwen3.8-27B-Basalt (`Qwen3.8-27B-QUASAR-NVFP4.basalt`) | 27 B denso | 262.144 | NVFP4 pack `.basalt` | No disponible | Pack oficial de Basalt para el modelo stock; derivado de QUASAR-QAT con cuantización en el bucle de entrenamiento; incluye proyecciones DeltaNet `a` y `b` en NVFP4 |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | 27 B denso | 262.144 | BF16 (safetensors) | No disponible | Modelo base del que se deriva este pack; sin cuantizar |
| Qwen3.8-27B (stock) | 27 B denso | 262.144 | No disponible | No disponible | Modelo original de Qwen; con mecanismos de rechazo activos |

## Limitaciones y advertencias

- La edición abliterated suprime los rechazos, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; requiere filtros y supervisión en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual del modelo base ni de la edición.
- La cuantización NVFP4 sin calibración introduce un error relativo medio del 8,2 % en los tensores cuantizados, lo que puede degradar la precisión en tareas sensibles respecto a los pesos BF16.
- El formato `.basalt` solo es compatible con el motor Basalt, que exige GPU NVIDIA Blackwell; no hay soporte documentado para vLLM, llama.cpp u otros motores.
- La conversión no fue verificada byte a byte contra el checkpoint: el flag `--verify` del convertidor no cubre esta familia de modelos en Basalt 0.10.0.
- Se modificó la estructura de carpetas antes de la conversión (renombrado de `model-auxiliary.safetensors` y creación de `preprocessor_config.json`), aunque sin tocar pesos.
- El proyecto es una conversión independiente no respaldada por Qwen, Alibaba, llmfan46, z-lab ni el autor de Basalt.
- Idiomas soportados no disponibles; no se puede garantizar el rendimiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la edición de llmfan46 no tienen licencia documentada en la información disponible, lo que puede afectar a la cadena de derechos.
- La caché de VRAM crece con el número de conversaciones mantenidas, por lo que contextos muy largos o muchas sesiones simultáneas pueden exceder la memoria disponible.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt
- Modelo base (edición de llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Pack oficial de Basalt para el modelo stock: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Checkpoint QUASAR-QAT: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Colección de packs de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
