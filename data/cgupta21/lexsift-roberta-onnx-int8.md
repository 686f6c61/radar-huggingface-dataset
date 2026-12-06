# cgupta21/lexsift-roberta-onnx-int8

## Resumen

Lexsift-roberta-onnx-int8 es una conversión a ONNX con cuantización dinámica INT8 del modelo `fakespot-ai/roberta-base-ai-text-detection-v1`, un clasificador binario de texto basado en RoBERTa que distingue entre texto escrito por humanos (etiqueta 0) y texto generado por IA (etiqueta 1). Lo publica el usuario cgupta21 como artefacto auxiliar del proyecto LEXSIFT, una herramienta de inferencia local en navegador, y está fijado a la revisión upstream `f9cdb14d1f8b105f597d80fa7b56f20c6ea0e9db` para garantizar reproducibilidad.

El modelo resuelve un problema acotado pero de creciente interés: la detección de contenido sintético en flujos de texto en inglés, ejecutándose íntegramente en el cliente sin enviar datos a un servidor. Al tratarse de una cuantización INT8 de un RoBERTa-base, el resultado es un artefacto de unos 119,67 MB (125.487.506 bytes) que prioriza el tamaño reducido y la portabilidad sobre la precisión máxima del modelo original.

Es relevante ahora porque ejemplifica un patrón de despliegue cada vez más común: modelos pequeños de clasificación empaquetados en ONNX para inferencia local-first en navegador o en el edge, con licencia Apache-2.0 heredada del modelo base. No es un modelo de propósito general ni un generador de texto: es un clasificador de una sola tarea con dos etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder), exportado a ONNX opset 17 |
| Parametros totales | no disponible (arquitectura base RoBERTa-base, ~125 M, no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (`QuantType.QInt8` via `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, 119,67 MB) |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento nuevo. La arquitectura subyacente es RoBERTa-base, un transformer encoder con atención bidireccional orientado a clasificación de secuencias, con una cabeza de clasificación de dos etiquetas (0 = Human, 1 = AI). La conversión se realizó exportando el modelo a ONNX opset 17 con `dynamo=False` y aplicando después cuantización dinámica de pesos a INT8 mediante `onnxruntime.quantization.quantize_dynamic(..., weight_type=QuantType.QInt8)`.

No se dispone de información sobre el dataset de entrenamiento del modelo upstream, el número de tokens utilizados, la composición de los datos ni si hubo ajuste con RLHF o DPO. La model card del artefacto solo documenta el proceso de conversión y la atribución al modelo base, no los detalles de entrenamiento. La innovación técnica destacable aquí es exclusivamente de despliegue: la cuantización dinámica INT8 reduce el peso del artefacto hasta unos 119,67 MB para permitir inferencia en navegador, con un SHA-256 publicado (`b2302357b2e704b66ac5133032169d55b39cf88d068c3244388dab29b22dc051`) que permite verificar la integridad del binario.

## Capacidades

- Clasificación binaria de texto: distingue texto humano (0) de texto generado por IA (1).
- Inferencia local en navegador mediante ONNX Runtime Web, sin dependencia de servidor.
- Procesamiento de texto en inglés exclusivamente.
- Salida de clasificación de una sola etiqueta por entrada; no genera texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Moderación de contenido generado por usuarios: el clasificador puede marcar reseñas, comentarios o publicaciones sospechosas de ser generadas por IA antes de su publicación, ejecutándose en el propio navegador del moderador sin enviar el texto a un backend.
- Verificación de reseñas de producto: dado que el modelo base proviene de Fakespot, encaja en flujos de detección de reseñas sintéticas; la versión INT8 permite integrarlo en una extensión de navegador que puntúe reseñas en tiempo real.
- Filtrado previo en pipelines de curación de datos: clasificar grandes volúmenes de texto en inglés para separar contenido humano de contenido sintético antes de usarlo en entrenamiento o análisis, aprovechando el tamaño reducido del artefacto para procesamiento por lotes en CPU.
- Detección de ensayos o trabajos generados por IA en entornos educativos: integrado en una aplicación web que evalúe submissions del alumno localmente, preservando la privacidad del texto enviado.
- Análisis de integridad en plataformas de contenido: marcar artículos o publicaciones de un CMS como potencialmente generados por IA para revisión editorial posterior, con la ventaja de que la inferencia ocurre en el cliente.
- Herramientas de escritura con verificación de autoría: un editor de texto podría señalar en tiempo real fragmentos que el clasificador identifica como sintéticos, usando el modelo ONNX embebido en la aplicación de escritorio o web.
- Investigación sobre detección de texto sintético: servir como línea base ligera y reproducible (revisión upstream fijada, hash publicado) para comparar contra detectores más grandes en experimentos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del artefacto no incluye métricas de precisión, recall, F1 ni comparaciones con el modelo upstream sin cuantizar, por lo que no es posible cuantificar la degradación introducida por la cuantización INT8.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de inferencia en navegador; el artefacto pesa 119,67 MB y se ejecuta con ONNX Runtime Web sobre CPU (WASM) o WebGPU.
- En servidor, el modelo cabe holgadamente en cualquier GPU con más de 1 GB de memoria; no requiere GPU dedicada.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes en servidor, cualquier GPU consumer (RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (Web, CPU o GPU), integración en aplicaciones JavaScript/TypeScript mediante el proyecto LEXSIFT; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgupta21/lexsift-roberta-onnx-int8 | no disponible (~125 M, no confirmado) | no disponible | Deteccion humano/IA | apache-2.0 | ONNX INT8, 119,67 MB |
| fakespot-ai/roberta-base-ai-text-detection-v1 | no disponible | no disponible | Deteccion humano/IA | apache-2.0 | Pesos originales en HF |
| Detectores de texto IA de mayor tamano (p. ej. basados en DeBERTa o modelos generativos) | no disponible | no disponible | Deteccion humano/IA | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; no se han publicado métricas del artefacto ni del modelo upstream en la model card consultada.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está documentado y previsiblemente será deficiente.
- La cuantización dinámica INT8 puede degradar la precisión respecto al modelo upstream; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de falsos positivos y falsos negativos inherente a la detección de texto generado por IA: textos humanos formales o muy estructurados pueden clasificarse como sintéticos, y textos de IA editados manualmente pueden clasificarse como humanos.
- No se documentan sesgos conocidos del modelo upstream ni del artefacto; la ausencia de información no implica ausencia de sesgos.
- El modelo no genera texto ni razona; usarlo fuera de la tarea de clasificación binaria producirá resultados sin sentido.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar la licencia y condiciones del modelo upstream en su repositorio original antes de desplegarlo en producción.
- La fecha de creación del repositorio (2026-12-06) y el hecho de que tenga 0 descargas y 0 likes sugieren que es un artefacto reciente y poco validado por la comunidad; no hay evidencia de uso en producción.
- Al ser una conversión fijada a una revisión concreta del upstream, cualquier corrección o mejora del modelo base requerirá regenerar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cgupta21/lexsift-roberta-onnx-int8
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Proyecto LEXSIFT: https://github.com/cgupta21/lexsift
- Documentación de cuantización de ONNX Runtime: no disponible en la información proporcionada (referencia genérica: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)
