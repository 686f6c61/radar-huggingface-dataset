# Lucasgitguy-co/Olmicro-275M-Sentiment

## Resumen

Olmicro 275M Sentiment es un modelo de lenguaje causal en inglés de 275 millones de parámetros, derivado de `allenai/olmicro-275m-base` y ajustado por Lucasgitguy-co para predecir una etiqueta de sentimiento de un solo token (` positive` o ` negative`) a partir de una reseña corta. El ajuste se realizó en local sobre un Apple M4 con 16 GB de memoria unificada y actualiza únicamente 1.280 parámetros de la cabeza de salida (las dos filas de 640 valores correspondientes a los tokens de etiqueta).

El modelo no es un clasificador de sentimiento genérico: está especializado en el formato exacto de prompt `Review: {texto}\nSentiment:` y devuelve el siguiente token más probable sobre el vocabulario completo (100.352 logits). Su principal interés práctico es que se distribuye con exportaciones portables listas para ejecutar sin PyTorch (ONNX, OpenVINO IR, GGUF F16 y MLX), lo que permite desplegarlo en CPU, Apple Silicon o entornos ligeros con un coste de cómputo mínimo.

La versión publicada en el Hub corresponde a un ajuste mínimo y reproducible (receta completa incluida en el repositorio) y el autor indica la existencia de una versión posterior, `Lucasgitguy-co/Olmicro-275M-Sentiment-v2`, que no forma parte de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base Olmicro de Ai2, con gated delta attention; carga en PyTorch mediante el fallback de Ai2) |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 posiciones en la configuración heredada del checkpoint Transformers; los runners portables aceptan prompts de 1 a 64 tokens |
| Tipos de cuantizacion | FP32 (Transformers/ONNX), FP16 (MLX, GGUF F16, constantes OpenVINO) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, OpenVINO IR, GGUF F16, MLX safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `allenai/olmicro-275m-base` (Allen Institute for Artificial Intelligence) y conserva su arquitectura y sus dtypes almacenados. El ajuste posterior (post-training) se aplicó únicamente sobre la cabeza de salida: de los 275.493.760 parámetros se actualizaron 1.280, correspondientes a las dos filas de 640 valores de los tokens ` positive` y ` negative`. El entrenamiento usó entropía cruzada exacta sobre el vocabulario completo para predicción del siguiente token, optimizador AdamW, learning rate 0,003, batch size 16, 12 épocas, 96 pasos de optimizador y semilla 29, ejecutado en CPU con PyTorch 2.15.0 y Transformers 5.15.1.

El conjunto de entrenamiento sintético contiene 128 reseñas balanceadas generadas a partir de 16 palabras de sentimiento, ocho sustantivos y cuatro plantillas; el conjunto de evaluación separado contiene 24 reseñas escritas individualmente y balanceadas por etiqueta. La receta completa se distribuye en el repositorio. Las exportaciones portables (MLX, ONNX, OpenVINO y GGUF) se validaron frente al checkpoint Transformers recargado en cinco prompts de entre 1 y 64 tokens, con coincidencia en el token top en todos los casos; las diferencias de logits completos y las longitudes de entrada se registran en `validation.json`.

## Capacidades

- Predicción del siguiente token sobre un vocabulario de 100.352 entradas, orientada a clasificación binaria de sentimiento.
- Clasificación de reseñas cortas en inglés mediante el wrapper de prompt `Review: {texto}\nSentiment:`.
- Inferencia en modo prompt único de 1 a 64 tokens en los runners portables (ONNX, OpenVINO, MLX, GGUF).
- Generación multi-token y prompts más largos únicamente a través del checkpoint Transformers raíz, que conserva la configuración de 65.536 posiciones.
- Ejecución sin PyTorch mediante ONNX Runtime, OpenVINO (evaluador de referencia), MLX nativo y un runner NumPy para GGUF.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de reseñas de producto en un pipeline por lotes: el modelo devuelve directamente el token ` positive` o ` negative` para textos cortos en inglés, con una latencia mínima al ejecutarse en ONNX Runtime sobre CPU.
- Filtrado de opiniones en un sistema de ingesta: aplicar el modelo como paso previo de etiquetado para enrutar reseñas positivas y negativas antes de un análisis más costoso.
- Monitorización de sentimiento en encuestas abiertas de una sola frase: el formato de prompt fijo permite procesar respuestas breves y obtener una etiqueta consistente sin un clasificador adicional.
- Despliegue en dispositivos con recursos limitados: las exportaciones OpenVINO IR y ONNX permiten ejecutar el modelo en equipos sin GPU y en entornos de borde con presupuesto de memoria reducido.
- Prototipado en Apple Silicon: la exportación MLX y el tamaño de 275 M permiten ejecutar inferencia local en un Mac con memoria unificada de 16 GB, como en el entorno donde se entrenó.
- Evaluación comparativa de técnicas de cuantización y exportación: al incluir los cuatro formatos portables y `validation.json`, sirve como banco de pruebas para medir diferencias de logits entre FP32, FP16 y grafos optimizados.
- Integración en flujos de anotación asistida: usar la etiqueta predicha como preanotación en herramientas de revisión humana de reseñas, con revisión posterior de los casos dudosos.

## Benchmarks y rendimiento

| Medida en held-out | Base | Post-entrenado |
|---|---:|---:|
| Token siguiente correcto sobre el vocabulario completo | 6 / 24 | 20 / 24 |
| Correcto restringido a las dos etiquetas | 17 / 24 | 20 / 24 |
| Entropía cruzada media sobre vocabulario completo | 2,1490 | 0,3422 |

El checkpoint post-entrenado obtuvo 128/128 en sus propios prompts de entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor indica explícitamente que no se evaluaron benchmarks de sentimiento más amplios, el rendimiento en contexto largo tras el ajuste ni la calidad de chat de propósito general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB en FP32 (275 M parámetros) y unos 0,55 GB en FP16 (MLX, GGUF F16 y constantes OpenVINO). El repositorio completo ocupa 3,3 GB por incluir todas las exportaciones.
- GPU recomendadas: no disponible; el modelo se entrenó y validó en CPU y en un Apple M4 con 16 GB de memoria unificada. Cualquier GPU con al menos 2 GB de VRAM puede alojar el checkpoint en FP16.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque el caso de uso principal es CPU y Apple Silicon.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y atención eager; ONNX Runtime; OpenVINO (evaluador de referencia); MLX; runner NumPy propio para GGUF. La compatibilidad con llama.cpp estándar no está verificada.
- Latencia y throughput: no disponibles. Los runners portables procesan un único prompt de 1 a 64 tokens por llamada y devuelven 100.352 logits; no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmicro 275M Sentiment | 275,5 M | 65.536 (64 en runners portables) | Clasificación de sentimiento en inglés | Apache 2.0 | Hugging Face, con ONNX, OpenVINO, GGUF y MLX |
| allenai/olmicro-275m-base | 275,5 M | 65.536 | Modelo base de lenguaje | Apache 2.0 | Hugging Face |
| Clasificadores tipo DistilBERT para sentimiento | no disponible | no disponible | Clasificación de sentimiento | no disponible | no disponible |

La comparación directa con clasificadores de sentimiento de propósito general no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medible es la mejora en la tarea de etiquetado: de 6/24 a 20/24 de acierto sobre vocabulario completo y de 2,1490 a 0,3422 de entropía cruzada media.

## Limitaciones y advertencias

- El ajuste se realizó sobre un conjunto sintético muy pequeño (128 reseñas generadas con 16 palabras, ocho sustantivos y cuatro plantillas), por lo que la generalización a reseñas reales no está validada.
- La evaluación held-out se limita a 24 reseñas escritas a mano y al formato de prompt exacto `Review: {texto}\nSentiment:`; el rendimiento fuera de ese formato no se ha medido.
- No se evaluaron benchmarks de sentimiento más amplios, el comportamiento en contexto largo tras el ajuste ni la calidad de chat de propósito general.
- Solo soporta inglés; no hay evidencia de funcionamiento en otros idiomas.
- Los runners portables solo aceptan prompts de 1 a 64 tokens; para entradas más largas o generación multi-token hay que usar el checkpoint Transformers raíz.
- Requiere `trust_remote_code=True` y atención eager en Transformers, ya que el repositorio incluye dos módulos Python propios.
- La compatibilidad de la exportación GGUF con llama.cpp estándar no está verificada; debe usarse el runner GGUF incluido.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `LICENSE` y `THIRD_PARTY_NOTICES.md` con los avisos del proyecto upstream de Ai2.
- Riesgo de alucinación y sesgos: no hay documentación específica; al ser un modelo de 275 M entrenado con datos sintéticos, la fiabilidad fuera de la tarea de etiquetado es baja.
- Existe una versión posterior (`Lucasgitguy-co/Olmicro-275M-Sentiment-v2`) que podría sustituir a esta; conviene verificar cuál se despliega.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base
- Checkpoint base fijado (revisión): https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Repositorio de entrenamiento de Ai2: https://github.com/allenai/olmicro
- Versión posterior: https://huggingface.co/Lucasgitguy-co/Olmicro-275M-Sentiment-v2
