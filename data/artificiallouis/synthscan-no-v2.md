# artificiallouis/SYNTHSCAN-NO-v2

## Resumen
SYNTHSCAN-NO-v2 es un modelo de clasificación de texto para la detección de texto generado por IA en noruego (tanto bokmål como nynorsk). Lo desarrolla el usuario artificiallouis bajo la licencia propia "synthscan-research" y está marcado explícitamente como "deprecated" en sus etiquetas de Hugging Face, por lo que debe considerarse una versión histórica o de investigación, no una herramienta lista para producción.

Está construido como un fine-tune de FacebookAI/xlm-roberta-large, lo que le aporta una columna vertebral basada en transformer encoder multilingüe con, presumiblemente, 560 millones de parámetros. El modelo se publica con un tamaño de repositorio de 0,2 GB, coherente con pesos en safetensors de esa arquitectura. La tarea declarada en el pipeline es "text-classification".

Su relevancia actual es limitada: fue creado el 17 de diciembre de 2026, con 0 descargas y 0 likes, dentro de un ecosistema de modelos de detección de IA que continúa evolucionando. El acceso está restringido (gated) y la documentación disponible es mínima, por lo que antes de usarlo conviene evaluar si una versión más reciente del proyecto SYNTHSCAN es más adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) |
| Parametros totales | No disponible (arquitectura base XLM-RoBERTa-large: 560 M aproximados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa-large soporta 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego (bokmål y nynorsk) |
| Licencia | "synthscan-research" (licencia propia, tipo "other"; acceso restringido) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
SYNTHSCAN-NO-v2 es un modelo de clasificación de secuencias derivado de XLM-RoBERTa-large, un transformer encoder entrenado originalmente con datos multilingües y comúnmente usado como backbone para tareas de clasificación de texto, incluida la detección de texto generado artificialmente. En la tarjeta de Hugging Face se le asocian dos modelos base, XLM-RoBERTa-large e intfloat/multilingual-e5-large, lo que apunta a un pipeline que posiblemente combina embeddings multilingües del segundo o los usa como referencia para la construcción de datos o la tokenización.

No se dispone de detalles sobre el conjunto de datos de entrenamiento: no se indica número de tokens, composición del corpus, ni si hubo optimización con RLHF, DPO o técnicas similares. Tampoco se documenta la cabeza de clasificación empleada (por ejemplo, número de clases y etiquetas concretas, aunque por la tarea de detección de IA es probable que clasifique entre "humano" y "generado por IA"). Esta incertidumbre, junto con la etiqueta "deprecated", sugiere que el modelo se concibió como una prueba de concepto dentro de una investigación en curso.

## Capacidades
- Detección de texto generado por IA en noruego bokmål y nynorsk.
- Clasificación de secuencias cortas o de longitud intermedia (hasta la ventana típica de 512 tokens de XLM-RoBERTa).
- Reutilización de representaciones multilingües de XLM-RoBERTa, lo que puede favorecer la transferencia entre variantes del noruego.
- No hay evidencia de soporte de tool calling, function calling, agentes o razonamiento multi-paso: es un modelo encoder de clasificación, no de generación.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso
- Moderación de contenidos en plataformas noruegas: puntuar envíos de texto enviados por usuarios para detectar contenido generado con modelos de lenguaje. Adecuado por su especialización en variantes del noruego.
- Revisión editorial interna: filtrar artículos o comentarios redactados automáticamente antes de la revisión humana, mediante una etapa de cribado previo en un pipeline de publicación.
- Investigación académica en detección de IA: comparar la sensibilidad del modelo con otros detectores en corpus noruegos, gracias a su condición de versión "research".
- Monitorización de foros y comentarios: análisis por lotes de grandes volúmenes de texto para cuantificar la proporción de contenido sintético, usando el modelo como clasificador en un batch job offline.
- Filtrado de datasets de entrenamiento: eliminar muestras que probablemente hayan sido generadas por IA en la construcción de corpus de texto en noruego.
- Evaluación de salud pública de la información: analizar campañas de desinformación en texto noruego que pudieran proceder de generadores automáticos.
- Punto de partida para fine-tuning adicional: dado que su acceso es restringido y está marcado como apto para investigación, puede servir como base inicial para experimentos en el equipo que lo solicite.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: un modelo XLM-RoBERTa-large en precisión completa (fp32) ocupa aproximadamente 2,2 GB de pesos (560 M de parámetros), por lo que con overhead de activaciones y batch pequeño se puede operar en torno a 3-4 GB de VRAM.
- En fp16/bf16 la huella de pesos ronda 1,1 GB, con lo que debería caber cómodamente en GPU de consumo medio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en fp32; RTX 3060, RTX 4090, A10, L4, A100 o H100 son opciones válidas para ser usadas ya sea individualmente o para procesamiento masivo por lotes.
- Cabe en GPU de consumo como RTX 3050 (8 GB), RTX 3060, RTX 4060, así como en GPU integradas con suficiente memoria compartida en fp16.
- Opciones de despliegue: infraestructura de Hugging Face Transformers, TGI (Text Generation Inference solo para generación, pero no aplica a clasificación); vLLM soporta modelos encoder de clasificación en versiones recientes; llama.cpp puede ejecutar modelos convertidos a GGUF aunque no es el formato nativo publicado; Ollama sería posible si existiera una versión GGUF del modelo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| artificiallouis/SYNTHSCAN-NO-v2 | ~560 M (base XLM-RoBERTa-large) | no disponible (512 típico en base) | noruego bokmål y nynorsk | synthscan-research (acceso restringido) | deprecated, 0 descargas |
| Otras versiones SYNTHSCAN | no disponible | no disponible | no disponible | no disponible | no disponible |
| Detectores genéricos de texto IA (familia XLM-R) | variable | variable | multilingüe | variable | no verificado |
| Modelos específicos de detección de IA en escandinavo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de alternativas directas en la información proporcionada; la comparativa con otras implementaciones del propio proyecto SYNTHSCAN requeriría consultar la página del autor en Hugging Face.

## Limitaciones y advertencias
- El modelo está marcado como "deprecated": cualquier uso en producción debería ir precedido de la búsqueda de una versión más reciente y no obsoleta.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no se conoce aún el proceso de validación ni los términos completos de la licencia "synthscan-research".
- Licencia personalizada "synthscan-research" (tipo "other"): las condiciones de uso comercial no están documentadas y deben revisarse antes de integrar el modelo en productos.
- Cobertura lingüística limitada a noruego (bokmål y nynorsk); el rendimiento fuera de esos idiomas no ha sido documentado.
- Riesgo de falsos positivos y negativos inherente a los detectores de texto IA, no evaluado en la información disponible.
- Sin benchmarks ni documentación de datos de entrenamiento, no es posible estimar su precisión real ni su robustez ante ataques de evasión.
- Al ser un modelo encoder de clasificación, no sirve para generación de texto ni tareas conversacionales.
- La ficha de Hugging Face puede cambiar en cualquier momento y el acceso puede revocarse, dado que el autor tiene control total sobre la tasa de descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v2
