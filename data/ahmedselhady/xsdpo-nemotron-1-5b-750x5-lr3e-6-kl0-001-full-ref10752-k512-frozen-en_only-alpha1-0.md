# ahmedselhady/XSDPO-Nemotron-1.5B-750x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1.0

## Resumen

XSDPO-Nemotron-1.5B es un ajuste fino (fine-tuning) del modelo de razonamiento Nemotron-Research-Reasoning-Qwen-1.5B de NVIDIA, publicado por el usuario ahmedselhady en Hugging Face. Se trata de un checkpoint intermedio (paso 200) de una ejecución de entrenamiento con SDPO (una variante de optimización de preferencias directas, DPO) sobre un modelo base de 1.5B parámetros con arquitectura Qwen2. El nombre del repositorio codifica la mayor parte de la configuración del experimento: 750 pasos por 5 épocas, tasa de aprendizaje 3e-6, coeficiente KL de 0.001, referencia completa de 10752 tokens, K=512, congelado y entrenamiento solo en inglés con alpha 1.0.

El modelo resuelve un problema de investigación: explorar cómo se comporta el ajuste por preferencias sobre un modelo pequeño ya entrenado para razonamiento, en lugar de partir de un modelo generalista. Al derivar de Nemotron-Research-Reasoning-Qwen-1.5B, hereda la capacidad de generar cadenas de razonamiento largas y su tokenizador Qwen2, lo que lo hace interesante para experimentos de alineación de bajo coste computacional.

Es relevante ahora porque los modelos de razonamiento pequeños (1-2B) están ganando tracción para despliegues locales y para investigación reproducible en alineación. Sin embargo, la información publicada es mínima: la model card apenas describe la ejecución de entrenamiento, y no hay datos de benchmarks, licencia explícita ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (configuracion de referencia de 10752 tokens en el entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede cuantizar a GGUF/AWQ con herramientas externas |
| Idiomas soportados | no disponible en metadatos; el entrenamiento se etiqueta como "en_only" (solo ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-Research-Reasoning-Qwen-1.5B de NVIDIA, un transformer decoder-only de la familia Qwen2 con 1.78B parámetros. Sobre él se aplica un entrenamiento SDPO (variante de optimización de preferencias) descrito en el nombre del repositorio: 750 pasos de entrenamiento repetidos durante 5 épocas, tasa de aprendizaje 3e-6, coeficiente de divergencia KL de 0.001 frente a un modelo de referencia, longitud de referencia de 10752 tokens, K=512 y un modo "frozen". La etiqueta "en_only" indica que los datos de preferencia empleados son exclusivamente en inglés, y "alpha1.0" sugiere un peso unitario en la combinación de la pérdida.

El checkpoint publicado corresponde al paso 200 de esa ejecución, no al modelo final. El autor indica que la rama por defecto apunta al último paso publicado y que se puede cargar un checkpoint concreto mediante `revision="step-200"`. No se documentan en la model card la composición del dataset de preferencias, el número de pares de preferencia, ni detalles sobre RLHF adicional, decodificación especulativa o innovaciones de atención. La información técnica disponible es, por tanto, limitada a los hiperparámetros codificados en el nombre del repositorio.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Nemotron-Research-Reasoning-Qwen-1.5B.
- Razonamiento multi-paso con cadenas de pensamiento largas, propia de la familia Nemotron-Research-Reasoning.
- Razonamiento matemático y de tipo STEM, presumiblemente reforzado por el entrenamiento de preferencias sobre datos de razonamiento.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modelo base está orientado a razonamiento.
- Capacidades multilingües: limitadas, ya que el ajuste se realizó solo en inglés ("en_only").
- Capacidades especiales (visión, audio, modo thinking explícito): no disponible en la información publicada.

## Casos de uso

- Investigación en alineación de modelos pequeños: el checkpoint permite reproducir y analizar el efecto del entrenamiento SDPO sobre un modelo de razonamiento de 1.5B, comparando el paso 200 con el modelo base y con pasos posteriores.
- Experimentos de razonamiento matemático en local: al ser un modelo de 1.78B parámetros, puede ejecutarse en una GPU de consumo para probar la calidad de las cadenas de razonamiento en problemas de matemáticas y lógica.
- Evaluación de métodos de preferencia: sirve como punto de comparación frente a DPO estándar u otras variantes, dado que el nombre del repositorio documenta los hiperparámetros exactos.
- Generación de texto en inglés para prototipos: útil para tareas de generación y conversación en inglés donde no se requiera una licencia comercial clara, siempre que se resuelva la ambigüedad de licencia.
- Base para nuevos ajustes finos: el checkpoint puede servir como punto de partida para fine-tuning adicional en dominios específicos, con la ventaja de su reducido tamaño.
- Docencia y divulgación: permite ilustrar en un aula o taller cómo se entrena un modelo de razonamiento con preferencias sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,6 GB solo para los pesos, más la caché KV; en la práctica, unos 5-6 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits: alrededor de 1 GB de pesos, más caché KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); para cuantización 4 bits basta con 4-6 GB (RTX 3050, GTX 1660 con 6 GB).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM, especialmente cuantizado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (TGI) según los tags, y herramientas externas como llama.cpp, Ollama o vLLM tras conversión a los formatos correspondientes.
- Latencia y throughput estimados: no disponible en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XSDPO-Nemotron-1.5B (este) | 1,78B | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 190 descargas |
| nvidia/Nemotron-Research-Reasoning-Qwen-1.5B | 1,78B | no disponible | modelo base de referencia | no disponible en esta ficha | Hugging Face (NVIDIA) |
| Qwen2.5-1.5B | 1,54B | 32K (versión estándar) | benchmarks públicos de Qwen | Apache 2.0 (versión estándar) | Hugging Face, amplia adopción |

La comparación con Qwen2.5-1.5B es pertinente por compartir arquitectura y tamaño, pero los datos de rendimiento de este checkpoint no están publicados, por lo que no es posible una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- Sesgos conocidos: no documentados; al entrenarse solo en inglés, los sesgos culturales y lingüísticos del corpus de preferencias en inglés pueden estar acentuados.
- Riesgo de alucinación: presente como en cualquier modelo de 1.5B; el tamaño reducido aumenta la probabilidad de errores factuales en dominios especializados.
- Limitaciones de idioma: el ajuste se realizó solo en inglés ("en_only"), por lo que el rendimiento en castellano u otros idiomas puede degradarse respecto al modelo base.
- Checkpoint intermedio: el paso 200 no es necesariamente el mejor checkpoint de la ejecución; el autor indica que la rama por defecto apunta al último paso publicado, pero no hay evaluación comparativa entre pasos.
- Documentación escasa: la model card no detalla el dataset de preferencias, los criterios de evaluación ni las métricas de entrenamiento, lo que dificulta la reproducibilidad.
- Uso en producción: no se recomienda sin una evaluación propia de calidad, latencia y seguridad, dado que no hay benchmarks ni garantías de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedselhady/XSDPO-Nemotron-1.5B-750x5-lr3e-6-kl0.001-full-ref10752-k512-frozen-en_only-alpha1.0
- Modelo base: https://huggingface.co/nvidia/Nemotron-Research-Reasoning-Qwen-1.5B
- Perfil del autor: https://huggingface.co/ahmedselhady
