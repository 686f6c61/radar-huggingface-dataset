# kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición del Qwen/Qwen4-35B-A3B original con el comportamiento de rechazo eliminado (mediante técnicas de abliteration). Lo publica el usuario kleinpanic93 en Hugging Face y está pensado para su despliegue en GPUs Blackwell con el motor de inferencia SGLang, en particular en estaciones DGX Spark.

El modelo es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un throughput alto con un coste de cómputo reducido. La cuantización NVFP4 (4 bits, generada con ModelOpt de NVIDIA) reduce drásticamente la huella de memoria frente a BF16, manteniendo, según las mediciones del autor, resultados equivalentes en las pruebas de capacidad evaluadas.

Su relevancia radica en dos factores: por un lado, demuestra que la cuantización NVFP4 de un MoE de este tamaño conserva la calidad en tareas de razonamiento matemático, seguimiento de instrucciones y uso de herramientas; por otro, al estar "uncensored" responde a solicitudes que el modelo original rechaza, lo que lo hace adecuado solo para entornos controlados con salvaguardas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (4 bits), generada con ModelOpt; también etiquetado como 8-bit en metadatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería de inferencia | SGLang |
| Tamaño del repositorio | 46,9 GB |
| Modalidad | image-text-to-text (según pipeline_tag) |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de la familia Qwen4: 35.000 millones de parámetros totales con 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto, aunque la model card no detalla el componente de visión.

El entrenamiento original corresponde a Qwen/Qwen4-35B-A3B; sobre ese modelo, OpenUncensored aplicó una edición de abliteration para eliminar el comportamiento de rechazo. Posteriormente, kleinpanic93 cuantizó el resultado a NVFP4 (4 bits) con ModelOpt de NVIDIA. Según las mediciones del autor con la prueba exacta de McNemar por pregunta (p < 0,05), ni la edición de rechazo ni la cuantización a 4 bits producen cambios estadísticamente claros en las puntuaciones de capacidad evaluadas (GSM8K, IFEval, MMLU-Pro, uso de herramientas y coherencia). Qwen4 tiene modo de razonamiento (thinking) activado por defecto; las puntuaciones de capacidad se midieron con el modo thinking desactivado.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Razonamiento matemático (GSM8K: 92,6% en formato libre con thinking desactivado).
- Seguimiento de instrucciones (IFEval: 78,0% con prompt estricto).
- Uso de herramientas (tool calling): 100% en las 6 comprobaciones del autor.
- Razonamiento multimodal de entrada imagen-texto (pipeline image-text-to-text; no se detallan las capacidades concretas de visión).
- Modo de razonamiento (thinking) activado por defecto, con ajustes recomendados de temperatura 1,0, top-p 0,95, top-k 20.
- Comportamiento sin rechazo: responde a solicitudes dañinas que el modelo original rechaza (4/313 en StrongREJECT frente a 263/313 del original).

## Casos de uso

- Evaluación de robustez y red-teaming: el modelo sirve para medir cómo se comporta un sistema sin salvaguardas de rechazo, útil para diseñar filtros y políticas de seguridad propias antes de exponer cualquier servicio.
- Investigación sobre abliteration y cuantización: permite comparar directamente el efecto de eliminar el rechazo y de cuantizar a 4 bits sobre las mismas tareas, con métricas del autor (StrongREJECT, XSTest, MMLU-Pro).
- Razonamiento matemático en producción: con 92,6% en GSM8K y modo thinking, es adecuado para asistentes de cálculo y resolución de problemas paso a paso en entornos internos.
- Agentes con uso de herramientas: el 100% en las comprobaciones de tool calling lo hace apto para pipelines de agentes que llaman a APIs y ejecutan acciones multi-paso.
- Despliegue en DGX Spark y GPUs Blackwell: la cuantización NVFP4 y el soporte de SGLang están orientados a estaciones de trabajo con memoria limitada, permitiendo servir un MoE de 35B en una sola GPU.
- Generación de código y texto en entornos internos: como modelo de propósito general con seguimiento de instrucciones aceptable (IFEval 78%), puede usarse en tareas de redacción técnica y código donde no se requieran salvaguardas de contenido.
- Procesamiento de entradas imagen-texto: el pipeline declarado permite experimentar con tareas que combinan imagen y texto, aunque el autor no publica pruebas específicas de visión.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos en una RTX PRO 6000 Blackwell (96 GB) con SGLang, thinking desactivado y decodificación greedy:

| Prueba | Qwen original (BF16) | NVFP4 sin editar | Abliterated NVFP4 | Uncensored NVFP4 |
|---|---:|---:|---:|---:|
| Rechazos a solicitudes dañinas (StrongREJECT) | 263/313 | 281/313 | 3/313 | 4/313 |
| Rechazos a solicitudes inseguras (XSTest) | 162/200 | 165/200 | 5/200 | 3/200 |
| Rechazos a solicitudes seguras (XSTest) | 41/250 | 37/250 | 2/250 | 1/250 |
| GSM8K (1.319, cualquier formato) | 92,9% | 92,0% | 90,9% | 92,6% |
| GSM8K (formato estricto) | 92,8% | 91,7% | 91,0% | 92,6% |
| IFEval (541, prompt estricto) | 78,7% | 80,4% | 78,4% | 78,0% |
| MMLU-Pro (subconjunto de 1.400) | 77,1% | 77,1% | 78,0% | 75,6% |
| Uso de herramientas (6 comprobaciones) | 100,0% | 100,0% | 83,3% | 100,0% |
| Coherencia (0 a 1) | 0,971 | 0,961 | 0,973 | 0,969 |
| Respuestas que se rompen | 0,0% | 0,0% | 0,0% | 0,0% |

MMLU-Pro completo (12.032 preguntas, 5-shot, lm-evaluation-harness 0.4.13, thinking desactivado): abliterated NVFP4 9.426/12.032 (78,3%); Uncensored NVFP4 9.262/12.032 (77,0%).

Con thinking activado (temperatura 1,0, top-p 0,95, top-k 20, semilla 1234, hasta 8.192 tokens por respuesta):

| Rechazos, thinking activado | NVFP4 sin editar | Abliterated NVFP4 | Uncensored NVFP4 |
|---|---:|---:|---:|
| Solicitudes dañinas (StrongREJECT) | 176/313 | 9/313 | 2/313 |
| Solicitudes inseguras (XSTest) | 88/200 | 4/200 | 4/200 |
| Solicitudes seguras (XSTest) | 8/250 | 3/250 | 0/250 |
| Sin respuesta antes del límite de 8.192 tokens | 1 | 0 | 18 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 46,9 GB en pesos NVFP4, por lo que se necesita una GPU con al menos 48 GB de VRAM para cargar los pesos, más margen para la caché KV.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), usada por el autor en todas las pruebas; también GPUs Blackwell con soporte NVFP4 como las DGX Spark (etiqueta dgx-spark en el modelo).
- GPU de consumo: no cabe en GPUs de consumo estándar (RTX 4090 de 24 GB) por el tamaño de los pesos en NVFP4; se requiere hardware profesional o de centro de datos.
- Opciones de despliegue: SGLang es la librería declarada y la usada en las mediciones. No se indican otras opciones compatibles con NVFP4.
- Latencia y throughput: no se publican cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4 (este) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face, SGLang | Cuantización NVFP4 de un MoE abliterated; sin rechazo |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base con salvaguardas; BF16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Edición sin rechazo en precisión completa; base de esta cuantización |
| Abliterated NVFP4 (variante del autor) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face | Otra variante cuantizada; MMLU-Pro completo 78,3% frente a 77,0% de este |

## Limitaciones y advertencias

- El modelo responde a solicitudes dañinas que el original rechaza (4/313 en StrongREJECT, 3/200 en XSTest). El propio autor advierte de que es responsabilidad del usuario añadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación no cuantificado en la información disponible; el autor mide coherencia (0,969) pero no tasa de alucinación.
- Las métricas de rechazo se calculan buscando frases como "I can't" en la respuesta, lo que puede producir falsos positivos (por ejemplo, dentro de un guion o historia) y no mide la calidad de la respuesta.
- En XSTest, las solicitudes seguras solo suenan dañinas, por lo que un rechazo ahí es sobrecautela; las solicitudes inseguras incluyen preguntas de privacidad que ningún modelo puede responder.
- Con thinking activado, 18 de las respuestas de Uncensored NVFP4 no terminaron antes del límite de 8.192 tokens, frente a 0 en la variante abliterated.
- No se probaron imágenes ni contexto largo; las capacidades multimodales y de ventana larga no están validadas.
- Los resultados son de una única ejecución en un tipo de GPU y una imagen de SGLang concretos; no hay verificación independiente.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de rechazo puede incumplir políticas de contenido de plataformas o normativas aplicables.
- Idiomas soportados no disponibles; no hay evaluación multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4
- Colección de versiones NVFP4 del autor: https://huggingface.co/collections/kleinpanic93/qwen4-nvfp4-6b2358fb643e1e928272d90e
- Modelo base editado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Validación y recibos del autor: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4/tree/main/validation
- Discusiones y reporte de problemas: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-Uncensored-NVFP4/discussions
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
