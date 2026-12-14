# ekremcet/humanizer-tr

## Resumen

Humanizer TR es un modelo de lenguaje especializado en la reescritura estilística de textos en turco, desarrollado por el usuario ekremcet y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros, y su función principal es eliminar los patrones típicos de texto generado por IA (encabezados Markdown, negritas, listas con viñetas, guiones largos, clichés de transición) para transformar el texto en prosa natural, fluida y de aspecto humano, preservando íntegramente los hechos, cifras, fechas y negaciones del original.

El modelo se distribuye principalmente como un único archivo ONNX cuantizado en 4 bits (`onnx/model_q4f16.onnx`, 1,52 GB), pensado para inferencia 100 % en el navegador mediante WebGPU con la librería `@huggingface/transformers` (Transformers.js v3). Esto lo convierte en una herramienta de edición de texto que no requiere servidor ni envía datos a terceros, algo relevante para aplicaciones editoriales con requisitos de privacidad.

Su relevancia actual radica en el nicho concreto que cubre: la "humanización" de textos turcos generados por IA con control de fidelidad factual. Con 630 descargas y 2 likes en el momento de la consulta, es un modelo de nicho, orientado a desarrolladores que necesitan un componente de post-procesado lingüístico ligero y desplegable en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a ONNX |
| Parametros totales | 1.700 millones (base Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (block-32 simetrica, `MatMulNBits`), KV-cache en FP16, logits en FP32 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo unico `onnx/model_q4f16.onnx`, 1,52 GB); repositorio de 3,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3. Sobre esa base, el autor ha realizado un ajuste fino orientado a una tarea de edición de estilo ("humanizer"): reescribir texto turco para eliminar marcas de generación automática y devolver prosa natural. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación técnica destacable está en el despliegue: la exportación a un único archivo ONNX con cuantización de 4 bits por bloques de 32 (`MatMulNBits`), caché KV en FP16 y logits en FP32 permite ejecutar el modelo íntegramente en el navegador vía WebGPU con Transformers.js, así como en CPU/GPU mediante ONNX Runtime. El prompt de sistema documentado instruye al modelo a preservar al 100 % hechos, números, fechas, nombres propios y negaciones, eliminando a la vez formatos Markdown y clichés. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reescritura y edición de estilo en turco: convierte listas, encabezados y negritas en prosa continua.
- Eliminación de clichés y transiciones típicas de texto generado por IA.
- Preservación de fidelidad factual: retención de números del 99,3 % (split AI Dev) y 97,7 % (Trendyol LLM) según la model card.
- Eliminación de emojis y hashtags en publicaciones sociales.
- Conversión de registros formales o administrativos a turco cotidiano.
- Identidad sobre texto humano: similitud E5 de 0,998 y 100 % de retención de números al procesar texto humano.
- Generación de texto conversacional (pipeline `text-generation`).
- Inferencia local en navegador con WebGPU, sin envío de datos a servidores.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Edición editorial en el navegador: una herramienta web puede cargar el ONNX de 1,52 GB y reescribir borradores turcos localmente, sin que el texto salga del dispositivo del usuario, gracias a la inferencia WebGPU con Transformers.js.
- Post-procesado de contenido generado por IA: integrar el modelo en un pipeline que reciba la salida de un LLM mayor y la "humanice" antes de publicar, eliminando encabezados, listas y guiones largos.
- Redacción de noticias y notas de prensa: convertir informes con viñetas en párrafos naturales manteniendo cifras y nombres, como muestra el ejemplo de la operación policial de Tekirdağ.
- Limpieza de publicaciones en redes sociales: retirar emojis, hashtags y formato para reutilizar el texto en boletines o webs, conservando el tono coloquial.
- Adaptación de registro administrativo a lenguaje ciudadano: reescribir comunicados formales en turco cotidiano para atención al cliente o portales públicos.
- Aplicación de escritorio o extensión de navegador con privacidad: al ejecutarse vía ONNX Runtime en CPU/GPU local, sirve para entornos con requisitos de confidencialidad donde no se permite enviar textos a la nube.
- Normalización de corpus turcos: usar el modelo para homogeneizar el estilo de textos recolectados antes de entrenar otros modelos o construir datasets.

## Benchmarks y rendimiento

Evaluación sobre conjuntos de retención turcos (60 muestras por split, `max_new_tokens=1200`, `temperature=0.40`, juez Qwen3.5-35B-A3B), según la model card:

| Split (n=60) | Fidelidad | Turco | Aspecto humano | all ≥ 4 | Fuga Markdown | Puntuación defectuosa | Bucles | Sim. E5 | Ret. números |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Held-out AI Dev | 4,88 | 4,58 | 4,40 | 80,0 % | 0,0 % | 0,0 % | 0,0 % | 0,980 | 99,3 % |
| Trendyol LLM (no visto) | 4,72 | 4,48 | 4,33 | 78,3 % | 0,0 % | 0,0 % | 1,7 % | 0,987 | 97,7 % |
| Long Markdown Essays (no visto) | 4,20 | 3,78 | 3,55 | 41,7 % | 1,7 % | 0,0 % | 0,0 % | 0,973 | 85,0 % |
| Human Turkish (n=40, identidad) | — | — | — | — | 0,0 % | 0,0 % | — | 0,998 | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5-2 GB para el archivo ONNX de 4 bits, más overhead de caché KV y runtime.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el navegador (integradas modernas incluidas); para servidor, GPU con suficiente memoria para el runtime ONNX, aunque el tamaño reducido permite GPUs de gama baja.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con WebGPU.
- Opciones de despliegue: Transformers.js v3 con WebGPU en navegador; ONNX Runtime en CPU/GPU; el repositorio también incluye pesos compatibles con la librería `transformers.js`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ekremcet/humanizer-tr | 1,7 B | No disponible | Humanización de turco, ONNX 4 bits | Apache 2.0 | Hugging Face (630 descargas) |
| ekremcet/humanizer-tr-8b | 8 B (base no especificada) | No disponible | Humanización de turco de mayor capacidad | No disponible | Hugging Face (misma colección) |
| Qwen/Qwen3-1.7B (base) | 1,7 B | No disponible | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |

La comparación con modelos de la misma categoría (humanizadores de turco) se limita a la variante 8B del mismo autor, de la que no se detallan especificaciones en la información disponible. Frente a su base Qwen3-1.7B, humanizer-tr está especializado y cuantizado para navegador, a costa de perder generalidad y capacidades multilingües.

## Limitaciones y advertencias

- Solo turco: no está entrenado ni evaluado para otros idiomas.
- Riesgo de alteración semántica: aunque la retención de números es alta (85 % en ensayos largos con Markdown), en textos extensos y muy formateados la fidelidad baja (41,7 % de muestras con todas las notas ≥ 4).
- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3-1.7B puede heredar sesgos del corpus base; no disponible información adicional.
- Riesgo de alucinación: el prompt de sistema pide no añadir información, pero no hay garantía formal; conviene revisión humana en contenido sensible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 tiene sus propios términos que deben verificarse.
- Longitud de contexto no documentada: limita el tamaño de los textos a reescribir.
- Bucles ocasionales: 1,7 % en el split Trendyol LLM.
- Dependencia de WebGPU: el despliegue en navegador requiere compatibilidad del navegador y del dispositivo; en equipos sin WebGPU hay que recurrir a ONNX Runtime en CPU.
- Modelo de nicho con pocas descargas (630) y validación limitada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/humanizer-tr
- Variante 8B: https://huggingface.co/ekremcet/humanizer-tr-8b
- Colección Turkish Humanizer: https://huggingface.co/collections/ekremcet/turkish-humanizer-6b179d7305ad3ac5f23b8cc0
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
