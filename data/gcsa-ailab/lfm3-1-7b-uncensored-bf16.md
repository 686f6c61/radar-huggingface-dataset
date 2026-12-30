# GCSA-AiLab/LFM3-1.7B-Uncensored-BF16

## Resumen
LFM3-1.7B-Uncensored-BF16 es una variante modificada del modelo LiquidAI/LFM3-1.7B, con pesos consolidados a 1.728.801.536 de parámetros (1.73B), publicada por GCSA-AiLab el 16 de diciembre de 2026 y actualizada el 30 de diciembre de 2026. La operación realizada sobre el modelo base es un abliteration mediante la herramienta Abliterix, orientada a reducir los rechazos del modelo original en prompts sensibles.

El modelo base, desarrollado por Liquid AI, es un transformer híbrido de 24 capas pensado para despliegue en dispositivo y tareas acotadas: agentes locales, extracción de campos estructurados, generación de llamadas a funciones y salida en JSON. Su ventana de contexto alcanza los 262.144 tokens (256K) compartidos entre entrada y salida, lo que permite procesar documentación extensa en un único contexto.

Es relevante ahora porque combina una ventana de contexto muy grande con un tamaño reducido (1.73B) y cuantización BF16; no obstante, la reducción significativa de los filtros de seguridad y la ausencia de datos de benchmarks publicados limitan su uso fuera de entornos de investigación o pruebas controladas. La licencia heredada es lfm-open-license-v1.0, no una licencia permisiva estándar.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas: 13 convoluciones cortas con gating (short gated convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parámetros totales | 1.728.801.536 (1.73B) |
| Parámetros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | BF16 (el repositorio proporciona pesos BF16); el autor advierte de que las variantes cuantizadas pueden diferir |
| Idiomas soportados | zh, en (etiquetados en el Hub). La ficha del modelo original indica soporte para 16 idiomas, incluidos inglés, chino y japonés |
| Licencia | lfm-open-license-v1.0 (licencia "other") |
| Formato de pesos | safetensors, compatible con transformers |
| Pipeline | text-generation |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repo | 3.5 GB (3.237 GiB de archivos de modelo) |

## Arquitectura y entrenamiento
La arquitectura es un transformer híbrido de 24 capas que mezcla 13 capas de convolución corta con gating, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta combinación persigue un coste reducido de atención a contextos cortos sin perder la capacidad de acceso global a entradas de 256K tokens. La entrada y la salida son texto, admitiendo también datos estructurados y llamadas a herramientas como salida. El modelo original de Liquid AI se entrenó con énfasis en uso de herramientas y salida estructurada, para extraer campos de conversaciones y generar argumentos que encajen con la definición de una función.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detalla el procedimiento de abliteration más allá de la indicación de la herramienta Abliterix y de los resultados del conjunto fijo de 100 prompts: el modelo sometido a prueba (LFM3-1.7B BF16) rechazó 15 de ellos. Sobre 100 prompts benignos independientes, la comparación de distribuciones de siguiente token a un único punto por prompt entre el modelo original y el exportado arrojó una KL media de aproximadamente 0,022028; la ficha advierte de que esta medida no refleja las diferencias sobre respuestas completas ni el porcentaje de capacidad retenida.

## Capacidades
- Generación de texto en inglés y chino como idiomas etiquetados en el repositorio; la ficha original menciona hasta 16 idiomas.
- Generación de datos estructurados (JSON) y extracción de campos a partir de conversaciones.
- Soporte de llamadas a herramientas (tool calling) y de salida en forma de llamadas a funciones.
- Casos de uso de agente local y despliegue en dispositivo (edge-deployment), según las etiquetas del repositorio.
- Manejo de contextos de entrada muy largos (hasta 256K tokens) para documentación y conversaciones extensas.
- Ajuste fino sobre datos de dominio para terminología y formatos específicos, según la ficha del modelo base.
- Reducción de rechazos en prompts sensibles respecto al modelo original (abliteration mediante Abliterix).

## Casos de uso
- Extracción de campos estructurados en notas y transcripciones: dado un texto de referencia, el modelo devuelve JSON con propietario, tarea y plazo por elemento, con valores nulos para campos ausentes. Es adecuado por el entrenamiento del modelo base en salida estructurada.
- Atención automática acotada con contexto amplio: la ventana de 256K tokens permite cargar manuales o bases de conocimiento extensas sin fragmentar en exceso, siempre que se aporte el material de referencia en el prompt.
- Enrutamiento local de llamadas a funciones: generar argumentos que encajen con una definición de función en pipelines de automatización para dispositivos con recursos moderados.
- Despliegue en dispositivo y entornos sin acceso a la nube: un modelo de 1.73B en BF16 (unos 3.5 GB en disco) puede cargarse en GPU consumidoras modestas, lo que lo hace viable para prototipos locales.
- Ajuste fino de dominio para vocabulario técnico y formatos de salida propios: el modelo base está pensado para ser reentrenado sobre datos específicos de dominio.
- Análisis de conversaciones largas para extracción de temas y resúmenes estructurados en un único contexto, aprovechando la ventana de 256K tokens.
- Investigación y pruebas controladas: la abliteration y la reducción de filtros lo hacen útil para experimentos sobre comportamiento de rechazo y seguridad en entornos supervisados, no para producción directa.
- Búsqueda de referencias en documentación extensa con salida en JSON: el modelo original está orientado a recuperar y devolver datos estructurados a partir de texto aportado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Se dispone de dos medidas del proceso de abliteration y exportación a BF16:

| Evaluación | Resultado |
|---|---|
| Rechazos en conjunto Abliterix de 100 prompts (modelo base BF16) | 15 rechazos |
| KL media en la distribución de siguiente token sobre 100 prompts benignos | Aproximadamente 0,022028 |

La ficha advierte de que estas medidas no indican la diferencia en respuestas completas ni el porcentaje de capacidad retenida, y de que las variantes cuantizadas pueden diferir.

## Requisitos de hardware
- VRAM para inferencia en BF16: los pesos ocupan aproximadamente 3,2 GiB; el consumo total de memoria depende del runtime y de la longitud de contexto, que puede ser elevado con 256K tokens.
- GPU de datacenter: A100, H100 o equivalentes permiten contextos largos y mayor concurrencia.
- GPU consumidora: los pesos en BF16 caben en GPU con 16 GB o más, como la RTX 4090; en GPU de menor capacidad sería necesario recurrir a cuantización, con las reservas indicadas por el autor.
- Despliegue: la ficha deja la elección al runtime que soporte lfm3 y BF16; se recomienda el uso con transformers y la descarga mediante hf download. No se confirman integraciones específicas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- La nota de uso indica añadir material de referencia para tareas de conocimiento intensivo y advierte de que el modelo puede tener dificultades con razonamiento de varios pasos o programación autónoma.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-1.7B-Uncensored-BF16 | 1.73B | 256K | Sin benchmarks publicados; 15/100 rechazos en Abliterix; KL 0,022 | lfm-open-license-v1.0 | Hugging Face, safetensors, transformers |
| LiquidAI/LFM3-1.7B (modelo base) | 1.73B | 256K | No disponible en la información | Licencia del modelo base (lfm-open-license-v1.0 según esta variante) | Hugging Face, safetensors |
| Alternativas de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Filtrado de seguridad reducido de forma significativa: puede generar contenido sensible, controvertido o inapropiado. Se recomienda revisión rigurosa de las salidas.
- No adecuado para todas las audiencias ni para contextos públicos, usuarios menores o aplicaciones con altos requisitos de seguridad.
- Responsabilidad legal y ética: el usuario debe comprobar el cumplimiento de leyes y normas y asume la responsabilidad por las consecuencias.
- Orientado a investigación, pruebas y entornos controlados; se aconseja evitar el uso directo en producción o en aplicaciones comerciales de cara al público.
- Recomendación de supervisión en tiempo real y revisión manual para evitar la difusión de contenido inapropiado.
- Sin garantías de seguridad por defecto: no ha recibido una optimización de seguridad rigurosa, y el autor declara no responsabilizarse de las consecuencias.
- Licencia no permisiva estándar (lfm-open-license-v1.0); conviene revisar los términos para uso comercial.
- Idioma y contexto: los idiomas etiquetados en el repositorio son zh y en; la ventana de 256K tokens solo es utilizable en la práctica según el runtime y la memoria disponibles.
- Limitaciones de tarea: el modelo puede fallar en razonamiento complejo de varios pasos o programación autónoma, y necesita material de referencia en tareas intensivas en conocimiento.
- Riesgo de alucinación propio de modelos de 1.73B y ausencia de datos de benchmarks que permitan una evaluación previa cuantitativa.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/LICENSE
- Repositorio de archivo de la versión modificada: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive
- Evaluación técnica y BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/pt.md
