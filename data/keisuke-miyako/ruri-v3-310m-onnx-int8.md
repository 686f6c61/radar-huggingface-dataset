# keisuke-miyako/ruri-v3-310m-onnx-int8

## Resumen

`keisuke-miyako/ruri-v3-310m-onnx-int8` es una conversión a ONNX con cuantización INT8 del modelo `cl-nagoya/ruri-v3-310m`, un encoder basado en la arquitectura ModernBERT y entrenado específicamente para japonés. Lo publica el usuario `keisuke-miyako` en Hugging Face y su propósito es facilitar la ejecución del modelo en entornos de inferencia ligeros (ONNX Runtime, CPU, dispositivos con recursos limitados) sin necesidad de depender de PyTorch.

El modelo original, `ruri-v3-310m`, pertenece a la familia Ruri v3 de cl-nagoya, orientada a tareas de representación de texto en japonés (embeddings para recuperación, similitud semántica y clasificación). Con 310 millones de parámetros y una ventana de contexto propia de ModernBERT, es una opción intermedia entre modelos pequeños y modelos de varios miles de millones de parámetros.

Su relevancia actual radica en que ofrece una versión cuantizada y portable para pipelines de búsqueda semántica o RAG en japonés, aunque la información pública disponible sobre esta conversión concreta es muy limitada: la model card no incluye detalles de entrenamiento, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 310 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (ModernBERT soporta hasta 8192 tokens en su configuración estándar) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado INT8) |
| Modelo base | cl-nagoya/ruri-v3-310m |
| Tamano del repositorio | 0,3 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `cl-nagoya/ruri-v3-310m`. ModernBERT es un encoder transformer que incorpora mejoras sobre BERT clásico: atención con rotary positional embeddings (RoPE), alternancia entre atención local y global, y normalización mejorada, lo que permite contextos más largos y mayor eficiencia computacional. Al tratarse de un encoder, no es un modelo generativo: produce representaciones vectoriales (embeddings) del texto de entrada.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada (número de tokens, composición del dataset, técnicas de ajuste como contrastive learning o RLHF). Tampoco se detalla el procedimiento exacto de cuantización aplicado en esta conversión ONNX INT8 (calibración, método de cuantización, operandos cuantizados). El autor no incluye notas técnicas en la model card más allá de los metadatos YAML.

## Capacidades

- Generación de embeddings de texto en japonés para tareas de similitud semántica y recuperación de información.
- Codificación de consultas y documentos para sistemas de búsqueda semántica y RAG.
- Clasificación de texto y clustering basados en representaciones vectoriales.
- Ejecución en ONNX Runtime, lo que permite inferencia en CPU y en entornos sin PyTorch.
- Cuantización INT8 para reducir el tamaño del modelo (0,3 GB en el repositorio) y acelerar la inferencia en hardware modesto.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales (es un encoder, no un modelo generativo).
- Capacidades multilingües limitadas al japonés según los metadatos.

## Casos de uso

- Búsqueda semántica en japonés: el modelo genera embeddings de consultas y documentos para un motor de recuperación vectorial; su tamaño compacto (0,3 GB en INT8) permite desplegarlo en servidores modestos o incluso en local.
- Sistemas RAG sobre documentación en japonés: se usa como encoder para indexar y recuperar fragmentos relevantes antes de pasarlos a un LLM generador, aprovechando su naturaleza de encoder ModernBERT.
- Clasificación de texto en producción: embeddings del modelo como entrada a un clasificador ligero (regresión logística, MLP) para categorización de tickets, correos o reseñas en japonés.
- Deduplicación y clustering de documentos: similitud coseno entre embeddings para agrupar contenidos duplicados o temáticamente cercanos en corpus japoneses.
- Detección de similitud y recomendación de contenido: comparación de embeddings para recomendar artículos, productos o preguntas frecuentes en japonés.
- Inferencia en entornos sin GPU o sin PyTorch: al estar en formato ONNX INT8, puede ejecutarse con ONNX Runtime en CPU, lo que facilita su integración en servicios ligeros, funciones serverless o dispositivos edge.
- Evaluación de calidad de recuperación en pipelines existentes: sustitución del encoder por esta versión cuantizada para reducir latencia y huella de memoria en fases de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: al tratarse de un modelo de 310M de parámetros en INT8, el peso ronda los 0,3 GB; en CPU se necesita aproximadamente 1-2 GB de RAM incluyendo el runtime de ONNX.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en cualquier GPU consumer actual y en la mayoría de CPUs modernas con AVX2.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS), posible integración con servidores de embeddings propios; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos y este es un encoder).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keisuke-miyako/ruri-v3-310m-onnx-int8 | 310M | no disponible | ONNX INT8 | no disponible | Conversión cuantizada del modelo base |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | safetensors (PyTorch) | no disponible | Modelo base original en japonés |
| cl-nagoya/ruri-v3-70m | 70M | no disponible | safetensors | no disponible | Variante más pequeña de la misma familia |
| cl-nagoya/ruri-v3-130m | 130M | no disponible | safetensors | no disponible | Variante intermedia de la misma familia |

No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinación; al ser un encoder, no genera texto, pero los embeddings pueden heredar sesgos del corpus de entrenamiento del modelo base.
- El modelo está entrenado únicamente para japonés; su uso en otros idiomas no está soportado y probablemente degrade la calidad de las representaciones.
- La licencia no está indicada en la información disponible, lo que impide confirmar si se permite uso comercial; es necesario consultar la licencia del modelo base `cl-nagoya/ruri-v3-310m` antes de usarlo en producción.
- Al ser una cuantización INT8, puede haber una pérdida de calidad en las representaciones respecto al modelo base en precisión completa; no se han publicado evaluaciones que cuantifiquen esta degradación.
- No se especifica el método de cuantización ni si se calibró con datos representativos, lo que introduce incertidumbre sobre el comportamiento en dominios específicos.
- El modelo tiene muy pocas descargas y likes (5 y 0 en el momento de la consulta), por lo que no hay evidencia comunitaria de su robustez en producción.
- El repositorio no incluye pipeline declarado ni documentación de uso, por lo que la integración requiere inspeccionar los archivos del repositorio.
- No es apto para tareas generativas, razonamiento multi-paso ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-310m-onnx-int8
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Organización cl-nagoya: https://huggingface.co/cl-nagoya
