# ChangyuLiu/qwen4-vision-large

## Resumen

Qwen4 Vision (Large) es un codificador de visión independiente extraído del modelo multimodal Qwen/Qwen4-35B-A3B. Lo publica el usuario ChangyuLiu en Hugging Face como un componente aislado (encoder más patch merger), no como un modelo generativo completo. Su función es convertir imágenes en representaciones vectoriales de parches, aptas para tareas de extracción de características visuales o para integrarse en pipelines de visión-lenguaje propios.

El modelo conserva los pesos originales del encoder del checkpoint base, por lo que reproduce fielmente las representaciones visuales de Qwen4 sin necesidad de cargar el modelo MoE completo de 35B parámetros. Esto lo hace útil para desarrolladores que quieren reutilizar el front-end visual de Qwen4 en sistemas de recuperación, clasificación o como encoder en un VLM de construcción propia.

Se distribuye en safetensors bajo licencia Apache 2.0, con 446.571.248 parámetros y un tamaño de repositorio de 0,9 GB en BF16. Es un modelo de nicho, recién publicado (diciembre de 2026) y sin descargas ni valoraciones, orientado a un uso técnico muy concreto: la extracción de features de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (encoder de Qwen4) con patch merger espacial |
| Parametros totales | 446.571.248 |
| Parametros activos | no aplica (no es MoE; es un encoder denso extraído de un modelo MoE) |
| Longitud de contexto | no disponible (depende del numero de parches de la imagen, no de tokens de texto) |
| Tipos de cuantizacion | no disponible (distribucion en BF16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un encoder de visión de 27 capas que procesa parches de 16 × 16 píxeles y devuelve features de 1.152 dimensiones por parche. Incluye el merger espacial original de Qwen4, que agrupa cada bloque de 2 × 2 parches en una única feature de 2.048 dimensiones, reduciendo la secuencia espacial a una cuarta parte. Se carga en Transformers como `Qwen4MoeVisionModel` y expone dos salidas: `last_hidden_state` (features por parche, para VLMs que aplican su propio merger) y `pooler_output` (features fusionadas con la proyección entrenada de Qwen4).

No se ha reentrenado ni ajustado el modelo: los pesos son los valores originales del checkpoint Qwen/Qwen4-35B-A3B, extraídos del modelo multimodal. Por tanto, hereda el entrenamiento del encoder visual del modelo base, aunque la model card no detalla el volumen de datos, la composición del dataset ni si hubo etapas de alineación específicas para el encoder. La innovación práctica es la separación limpia del componente visual para reutilizarlo de forma aislada.

## Capacidades

- Extracción de características de imagen: genera representaciones por parche y representaciones fusionadas listas para tareas posteriores.
- Salida dual: `last_hidden_state` para integrar en VLMs con merger propio y `pooler_output` para reutilizar el merger entrenado de Qwen4.
- Procesamiento de imágenes RGB mediante `AutoImageProcessor`, con gestión de rejilla (`grid_thw`) para imágenes de distinto tamaño.
- Compatible con el ecosistema Transformers 5.26.0 y con `dtype="auto"` para BF16.
- No genera texto, no hace tool calling ni razonamiento multi-paso: es exclusivamente un encoder visual.
- Capacidades multilingües: no aplica (sin salida textual).

## Casos de uso

- Recuperación de imágenes (image retrieval): usar `pooler_output` como embedding global de imagen para indexar y buscar en bases vectoriales; la proyección entrenada de Qwen4 facilita la comparabilidad entre imágenes.
- Búsqueda multimodal texto-imagen: combinar las features visuales con un encoder de texto y un espacio compartido para construir un sistema de búsqueda semántica sobre catálogos de producto.
- Clasificación y etiquetado de imágenes: congelar el encoder y entrenar una cabeza ligera sobre `pooler_output` para clasificación de dominios específicos (moda, documentos, industria).
- Construcción de un VLM propio: usar `last_hidden_state` como front-end visual de un modelo de lenguaje, aplicando un merger y una proyección propios, sin cargar el MoE de 35B parámetros.
- Detección y segmentación asistida: las features por parche conservan resolución espacial suficiente (parches de 16 × 16) para alimentar cabezas de detección o segmentación.
- Preprocesamiento en pipelines de visión industrial: extraer embeddings de imágenes de inspección y compararlos contra referencias para detectar anomalías, aprovechando el bajo coste de un encoder de 0,45B parámetros frente al modelo completo.
- Filtrado y deduplicación de datasets visuales: calcular embeddings para agrupar imágenes similares y eliminar duplicados antes del entrenamiento de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 0,9 GB de pesos más memoria de activaciones; en la práctica, entre 2 y 4 GB según la resolución de imagen y el tamaño de lote.
- Cabe sobradamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores.
- GPU de datacenter (A100, H100) solo necesarias para lotes muy grandes o procesamiento masivo en paralelo.
- Despliegue mediante Transformers (recomendado, es la vía documentada); al ser un encoder de visión, no aplican vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; con 27 capas y 0,45B parámetros se espera un coste por imagen bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChangyuLiu/qwen4-vision-large | 446,6 M | Encoder visual (extraido de Qwen4) | Parches 16 × 16, features 1.152/2.048 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales (MoE) | Multimodal completo | No disponible | No disponible en la informacion | Hugging Face |
| Encoders visuales tipo CLIP ViT-L/14 | ~428 M | Encoder visual contrastivo | Parches 14 × 14 | Licencia propia de OpenAI | Ampliamente disponible |

La comparación con CLIP es orientativa por tamaño, no por rendimiento: no hay datos de benchmarks que permitan establecer una comparación cuantitativa. Frente al modelo base Qwen4-35B-A3B, este encoder supone una reducción de dos órdenes de magnitud en parámetros a cambio de perder toda la capacidad generativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, etiquetas ni respuestas; solo features visuales.
- Sin benchmarks publicados, por lo que su calidad relativa frente a otros encoders no está verificada de forma independiente.
- Repositorio con 0 descargas y 0 valoraciones: sin validación de la comunidad y con riesgo de errores de extracción no detectados.
- Depende de Transformers 5.26.0 y de la clase `Qwen4MoeVisionModel`; versiones anteriores pueden no cargar el modelo.
- El procesamiento requiere gestionar `grid_thw` correctamente; un uso incorrecto de la rejilla puede degradar las features.
- Sin información sobre sesgos del encoder visual ni sobre el dataset de entrenamiento original; no se puede evaluar su comportamiento en dominios poco representados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE del repositorio y las condiciones del modelo base Qwen4-35B-A3B del que se extrajo.
- Al ser un componente extraído, no hay garantía de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChangyuLiu/qwen4-vision-large
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del checkpoint base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia: https://huggingface.co/ChangyuLiu/qwen4-vision-large/blob/main/LICENSE
