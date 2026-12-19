# alexLam03/Spark-X2.6-1.7B-6bit-mlx

## Resumen

Spark X2.6 1.7B en 6 bits para MLX es una conversión cuantizada del modelo base XHToken/Spark-X2.6-1.7B, publicada por el usuario alexLam03. Se distribuye como checkpoint en formato MLX (safetensors) con cuantización afín de 6 bits y tamaño de grupo 64 aplicada a las 169 matrices de pesos, incluyendo el embedding de tokens atado y las puertas de atención. El repositorio ocupa aproximadamente 1,4 GB e incluye el tokenizador y la plantilla de chat del publicador original.

El modelo está orientado a generación de texto conversacional en inglés y chino, con soporte opcional de razonamiento a través de la plantilla de chat. Su relevancia radica en que permite ejecutar un modelo de 1,7B parámetros en dispositivos Apple (iOS y macOS) mediante el framework MLX, con un runtime compatible con la arquitectura `spark2_5`, como la aplicación LamoMLX.

La ficha se basa únicamente en la información disponible en el repositorio de Hugging Face; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo original no están documentados en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura `spark2_5` (según runtime MLX); detalles internos no disponibles |
| Parametros totales | 1,7B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afín con group-size 64 (MLX 0.32.5); vectores de normalización, escalas y offsets en punto flotante |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (library_name: mlx) |

## Arquitectura y entrenamiento

La model card indica que el checkpoint se cuantiza directamente desde los pesos BF16 originales de XHToken/Spark-X2.6-1.7B. Todas las 169 matrices de pesos se convierten a 6 bits afín con tamaño de grupo 64 usando MLX 0.32.5, incluyendo el embedding de tokens atado y las puertas de atención. Los vectores de normalización, las escalas de cuantización y los offsets conservan precisión en punto flotante. El checkpoint final ocupa aproximadamente 1,4 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas de la arquitectura `spark2_5` más allá de su nombre y del requisito de un runtime MLX compatible.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Soporte opcional de razonamiento mediante la plantilla de chat del publicador (etiquetas think).
- Entrada exclusivamente de texto (no se mencionan capacidades de visión, audio ni multimodalidad).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de razonamiento opcional sugiere capacidad de cadena de pensamiento, pero sin detalles.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.

## Casos de uso

- Asistente conversacional local en dispositivos Apple: el checkpoint está diseñado para ejecutarse en iOS y macOS mediante MLX (por ejemplo, la app LamoMLX), lo que permite desplegar un chatbot de 1,7B parámetros sin conexión a la nube.
- Generación de texto en aplicaciones móviles: el tamaño de 1,4 GB y la cuantización de 6 bits facilitan la integración en apps nativas que requieren inferencia local con consumo de memoria reducido.
- Prototipado de pipelines de razonamiento: la plantilla de chat admite modo de razonamiento opcional, útil para experimentar con cadenas de pensamiento en tareas de análisis breve.
- Procesamiento de texto bilingüe inglés-chino: adecuado para tareas de resumen, traducción asistida o generación de respuestas en entornos donde se manejan ambos idiomas.
- Evaluación de cuantización: sirve como referencia para comparar la calidad de la cuantización 6-bit MLX frente a los pesos BF16 originales en tareas de generación.
- Investigación en eficiencia de inferencia: útil para estudiar el rendimiento de modelos pequeños cuantizados en hardware Apple Silicon con el runtime MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa aproximadamente 1,4 GB en disco; la memoria de inferencia será del orden de esa cifra más el overhead del runtime MLX (estimación no confirmada en la model card).
- GPU recomendadas: hardware Apple Silicon con soporte MLX (Mac con chip M-series, dispositivos iOS); no se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: diseñado específicamente para el ecosistema Apple (iOS y macOS), no para CUDA.
- Opciones de despliegue: runtime MLX con soporte para la arquitectura `spark2_5`, por ejemplo la aplicación LamoMLX en iOS y macOS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Spark X2.6 1.7B 6-bit MLX (este) | 1,7B | No disponible | Apache 2.0 | MLX safetensors, runtime MLX | Hugging Face |
| XHToken/Spark-X2.6-1.7B (base) | 1,7B | No disponible | Apache 2.0 | BF16 original | Hugging Face |
| Alternativas de 1,7B en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría; los únicos datos contrastables son los del modelo base del que deriva este checkpoint.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de seguridad.
- Riesgo de alucinación no cuantificado; al ser un modelo de 1,7B, la fiabilidad factual puede ser limitada.
- Idiomas soportados únicamente inglés y chino; no hay evidencia de rendimiento en castellano.
- Longitud de contexto no disponible, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Requiere un runtime MLX específico con soporte para la arquitectura `spark2_5`; no es portable a otros frameworks sin reconversión.
- La cuantización de 6 bits puede introducir degradación de calidad respecto a los pesos BF16 originales, aunque no se aportan métricas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del tokenizador original.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/alexLam03/Spark-X2.6-1.7B-6bit-mlx
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Aplicación LamoMLX (runtime MLX mencionado): no disponible como enlace en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles
