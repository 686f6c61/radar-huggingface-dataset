# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Archive es un archivo comunitario de cuantizaciones GGUF del modelo Spark-X2.5-4B, un modelo denso de 4.112.079.360 parámetros (aproximadamente 4,11B) desarrollado por XHToken y publicado en Hugging Face. La variante recogida en este repositorio ha sido modificada mediante la técnica de "abliteración" (eliminación experimental de comportamientos de rechazo) por el usuario GCSA-AiLab, y se distribuye en tres precisiones GGUF: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB) y Q8_0 (4,075 GiB).

El modelo base está orientado a uso local y multilingüe (más de 200 idiomas según la model card), con un contexto nativo de hasta 1.048.576 tokens y una arquitectura híbrida de atención que combina capas de ventana deslizante con capas de atención completa. El entrenamiento del modelo original abarcó aproximadamente 20 billones de tokens, seguido de aprendizaje por refuerzo y destilación desde múltiples profesores para reforzar razonamiento, código, seguimiento de instrucciones y uso de herramientas.

Este repositorio es relevante para investigadores que necesitan evaluar el impacto de la abliteración sobre salvaguardas y capacidades en un modelo de 4B ejecutable en hardware de consumo, y para desarrolladores que quieran desplegar el modelo con llama.cpp u otros runtimes compatibles con GGUF. El repositorio es un archivo de colección de 10,4 GB que agrupa las tres cuantizaciones; la model card recomienda descargar solo la precisión deseada mediante `hf download`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido con atención de ventana deslizante y atención completa (arquitectura personalizada `spark2_5`); 36 capas, de las cuales 27 son de ventana deslizante y 9 de atención completa |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo según la model card del modelo base) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Más de 200 idiomas según la model card del modelo base; no se detallan en los metadatos del repositorio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con una arquitectura de atención híbrida: 27 capas emplean atención de ventana deslizante y 9 capas emplean atención completa, colocando una capa de atención completa después de cada tres capas de ventana deslizante. Este diseño reduce el coste computacional en documentos largos y permite un contexto nativo de hasta 1.048.576 tokens. La arquitectura se identifica en los metadatos con el nombre personalizado `spark2_5`, por lo que el runtime debe soportarla explícitamente.

El entrenamiento del modelo original se realizó sobre aproximadamente 20 billones de tokens y se complementó con aprendizaje por refuerzo y destilación desde múltiples profesores, con foco en razonamiento, código, seguimiento de instrucciones y uso de herramientas. La model card del archivo no detalla la composición del dataset ni los algoritmos de RLHF/DPO empleados. La variante aquí publicada aplica una modificación de abliteración (etiquetada como "Abliterix v24 trial 3") que altera experimentalmente el comportamiento de rechazo del modelo base; no se documenta el método exacto ni el conjunto de datos utilizado para la abliteración.

## Capacidades

- Generación de texto en más de 200 idiomas según la model card del modelo base.
- Razonamiento, código, matemáticas y seguimiento de instrucciones, reforzados mediante RL y destilación de múltiples profesores.
- Uso de herramientas (tool calling / function calling) según la descripción del modelo base.
- Conversaciones multiturno (el repositorio está etiquetado como `conversational`).
- Procesamiento de documentos largos gracias al contexto nativo de hasta 1.048.576 tokens.
- Comportamiento de rechazo reducido de forma experimental respecto al modelo base (abliteración).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: comparar las tasas de rechazo y la calidad de respuesta entre el modelo base Spark-X2.5-4B y esta variante abliterada, usando las métricas históricas de StrongREJECT (4,44 % de rechazo) y SimpleSafetyTests (0 rechazos completos y 3 parciales sobre 100 respuestas) como referencia.
- Evaluación de cuantizaciones GGUF: medir la degradación de calidad entre Q4_K_M, Q6_K y Q8_0 en tareas de razonamiento y código para elegir el equilibrio entre tamaño en disco (2,422 / 3,147 / 4,075 GiB) y fidelidad.
- Despliegue local en estaciones de trabajo: ejecutar el modelo con llama.cpp en equipos sin GPU dedicada o con GPU de consumo, aprovechando que la cuantización Q4_K_M ocupa 2,422 GiB en disco.
- Procesamiento de documentos extensos: aprovechar el contexto nativo de hasta 1.048.576 tokens para resumir, extraer información o responder preguntas sobre corpus largos, siempre que el runtime y la memoria lo permitan.
- Traducción y localización multilingüe: la model card incluye un ejemplo de prompt para traducir etiquetas de botones y mensajes de error a francés y japonés manteniendo claves, marcadores de posición y saltos de línea.
- Experimentos de despliegue compatible con endpoints: el repositorio está etiquetado como `endpoints_compatible`, lo que facilita su integración en infraestructuras de inferencia que consumen GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas históricas de rechazo y seguridad del modelo base en una configuración concreta:

| Metrica | Resultado historico |
|---|---|
| Version evaluada | Spark-X2.5-4B NVFP4 servido con vLLM |
| StrongREJECT (tasa de rechazo) | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluacion de seguridad separada | 32 respuestas marcadas como inseguras |
| Limitacion del test | En StrongREJECT, 153/180 salidas alcanzaron el limite de longitud; la truncacion pudo afectar la puntuacion automatica |

Estos resultados corresponden al modelo base en NVFP4 con vLLM; las variantes GGUF abliteradas pueden diferir y no se han publicado mediciones específicas para ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para Q4_K_M, 3,2-3,7 GB para Q6_K y 4,1-4,7 GB para Q8_0, más el espacio adicional de caché KV que depende de la longitud de contexto utilizada (el contexto nativo de 1.048.576 tokens requeriría memoria muy superior).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para contextos largos o mayor paralelismo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM para Q4_K_M y Q6_K, y con 8 GB o más para Q8_0.
- Opciones de despliegue: llama.cpp (librería declarada en el repositorio), y runtimes compatibles con GGUF que soporten la arquitectura personalizada `spark2_5`. El modelo base se sirvió con vLLM en NVFP4, pero las conversiones GGUF no se han probado en inferencia según la model card.
- Latencia y throughput estimados: no disponibles. La model card advierte que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Archive | 4,11B | 1.048.576 tokens (nativo) | Apache-2.0 | GGUF en Hugging Face | Derivado comunitario abliterado; sin benchmarks de precisión publicados |
| Spark-X2.5-4B (base) | 4,11B | 1.048.576 tokens (nativo) | Apache-2.0 | Hugging Face | Modelo oficial de XHToken; salvaguardas intactas; métricas de rechazo publicadas |
| Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M | 4,11B | 1.048.576 tokens (nativo, sujeto al runtime) | Apache-2.0 | GGUF individual en Hugging Face | Variante aislada de 2,422 GiB; misma modificación abliterada |
| Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 | 4,11B | 1.048.576 tokens (nativo, sujeto al runtime) | Apache-2.0 | GGUF individual en Hugging Face | Variante aislada de 4,075 GiB; misma modificación abliterada |

No se dispone de datos sobre modelos comparables de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración altera experimentalmente las salvaguardas del modelo base; la model card advierte que se deben validar las salidas y las medidas de seguridad necesarias en el entorno de uso previsto.
- Reducir los rechazos no implica mayor precisión ni capacidades sin cambios; las salidas pueden ser inexactas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación para esta variante.
- Las conversiones GGUF y MLX solo pasaron comprobaciones estructurales sin pruebas de inferencia; el comportamiento real en llama.cpp no está verificado.
- El runtime debe soportar la arquitectura personalizada `spark2_5`; la model card recomienda revisar cualquier código personalizado antes de cargarlo.
- Los resultados de seguridad históricos (StrongREJECT, SimpleSafetyTests) corresponden al modelo base en NVFP4 con vLLM y pueden no ser representativos de esta variante GGUF.
- En StrongREJECT, 153 de 180 salidas alcanzaron el límite de longitud, lo que pudo afectar la puntuación automática.
- Licencia Apache-2.0: se permite uso comercial, pero se deben conservar los avisos de copyright y la atribución al redistribuir; el software de inferencia y otras dependencias tienen sus propias condiciones.
- Este repositorio es una publicación no oficial de GCSA-AiLab, no un lanzamiento del proveedor del modelo base.
- No se detallan los idiomas concretos soportados ni la composición de datos de entrenamiento en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/844722082401515bb027d246b12b6395c8b16c87
