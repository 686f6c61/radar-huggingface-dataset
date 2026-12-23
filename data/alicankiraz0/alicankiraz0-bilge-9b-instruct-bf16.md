# AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16

## Resumen

AlicanKiraz0-Bilge-9B-Instruct-BF16 es un ajuste fino (fine-tuning) de instrucciones en turco del modelo BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El autor, AlicanKiraz0, adaptó el modelo base mediante un adaptador LoRA orientado al seguimiento de instrucciones en turco y lo fusionó con los pesos originales en precisión BF16. El resultado es un modelo de 9.031.693.312 parámetros (aproximadamente 9B) con arquitectura Qwen3, empaquetado en formato safetensors y con un tamaño de repositorio de 18,1 GB.

El modelo está especializado exclusivamente en turco (código de idioma `tr`) y su propósito principal es la generación de texto conversacional y el seguimiento de instrucciones en ese idioma. Según la model card, obtiene una media macro del 69,55 % en un conjunto de cuatro benchmarks traducidos al turco (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR), frente al 59,29 % del modelo base, aunque el propio autor advierte que los métodos de medición no están verificados como idénticos y que la diferencia no demuestra por sí sola el efecto del entrenamiento.

Su relevancia radica en que cubre un nicho poco atendido: modelos de instrucciones en turco de tamaño medio (9B) con licencia comunitaria específica (Bilge Community License 1.0) y variantes de cuantización publicadas (MLX 8-bit y GGUF Q8_0). El modelo y sus pruebas son independientes y no cuentan con el respaldo oficial de TÜBİTAK ni de BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only; detalles de capas y cabezas no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (modelo principal), MLX 8-bit, GGUF Q8_0 |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`) |
| Formato de pesos | safetensors |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Tamano del repositorio | 18,1 GB |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, una familia de transformers decoder-only de generación de texto. No se dispone de información sobre el número de capas, cabezas de atención, dimensión oculta ni mecanismos específicos de atención. El modelo base, Bilge-9B-base, fue desarrollado por TÜBİTAK BİLGEM y posteriormente adaptado por AlicanKiraz0 para el seguimiento de instrucciones en turco.

El proceso de adaptación consistió en un ajuste fino con LoRA sobre el modelo base, seguido de la fusión del adaptador con los pesos originales en BF16. No se especifica el número de tokens de entrenamiento, la composición del dataset de instrucciones, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. Tampoco se detalla la innovación técnica del proceso de ajuste. La model card indica explícitamente que el modelo y los tests realizados son independientes y no están avalados oficialmente por TÜBİTAK o BİLGEM.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en turco.
- Razonamiento de sentido común y resolución de problemas de opción múltiple (evaluado en ARC-Challenge-TR, HellaSwag-TR y PIQA-TR).
- Razonamiento matemático elemental (evaluado en GSM8K-TR, con problemas de aritmética y solución paso a paso).
- Formato de chat mediante `apply_chat_template` con roles de usuario y asistente.
- Generación determinista (`do_sample=False`) para tareas que requieren respuestas consistentes.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al turco según los metadatos; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno mediante el formato de chat de `apply_chat_template`, generando respuestas en turco para consultas de usuarios. Es adecuado por su ajuste específico al seguimiento de instrucciones en ese idioma, aunque la longitud de contexto no está documentada.
- Resolución de problemas matemáticos escolares: con GSM8K-TR como referencia (56,79 %), puede resolver problemas aritméticos de varios pasos y mostrar el desarrollo, útil en herramientas educativas de refuerzo en turco.
- Clasificación y respuesta a preguntas de opción múltiple: su rendimiento en ARC-Challenge-TR (71,93 %) y HellaSwag-TR (76,71 %) lo hace apto para cuestionarios automáticos y sistemas de evaluación de conocimiento en turco.
- Generación de contenido en turco: redacción de textos conversacionales y respuestas a instrucciones abiertas, aprovechando el ajuste de instrucciones frente al modelo base.
- Prototipado de asistentes conversacionales locales: la disponibilidad de GGUF Q8_0 y MLX 8-bit permite desplegar el modelo en entornos con recursos limitados mediante llama.cpp o MLX en Apple Silicon.
- Evaluación comparativa de ajustes finos en turco: el modelo sirve como referencia reproducible para investigar el efecto del ajuste LoRA sobre modelos base de 9B en un idioma de recursos medios, dado que se publican los conjuntos de test y los resultados.
- Integración en pipelines de generación de texto con TGI: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegues estándar de Hugging Face, útil para servir el modelo como API en turco.

## Benchmarks y rendimiento

| Test | Preguntas | AlicanKiraz0-Bilge-9B-Instruct | Base |
|---|---:|---:|---:|
| ARC-Challenge-TR | 1.172 | 71,93 % | 54,35 % |
| GSM8K-TR | 1.319 | 56,79 % | 51,48 % |
| HellaSwag-TR | 1.554 | 76,71 % | 58,40 % |
| PIQA-TR | 1.838 | 72,80 % | 72,91 % |
| Media macro | 5.883 | 69,55 % | 59,29 % |

Metodología: en la evaluación Instruct (BF16) cada pregunta se formuló como un mensaje de usuario independiente, sin ejemplos. En las preguntas de opción múltiple se evaluó la etiqueta de la opción; en GSM8K-TR, el número de la última línea de la solución corta. Se contaron como incorrectas 53 respuestas que no seguían el formato exigido. Los cuatro tests tienen el mismo peso. Los resultados del modelo Base se tomaron de la model card de TÜBİTAK BİLGEM; el autor advierte que no se ha verificado que los métodos de medición sean idénticos, por lo que la diferencia de puntos no demuestra por sí sola el efecto del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos más overhead de activaciones y KV-cache; se recomienda al menos 24 GB de VRAM para contexto moderado.
- VRAM estimada en GGUF Q8_0: aproximadamente 9-10 GB de pesos, viable en GPUs de 12 GB o superiores.
- VRAM estimada en MLX 8-bit: aproximadamente 9 GB, orientado a Apple Silicon con memoria unificada.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB) para BF16; RTX 3090/4080 o superiores para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con BF16 y en GPUs de 12 GB o más con GGUF Q8_0.
- Opciones de despliegue: transformers (probado con `transformers==5.27.1` y `torch`), text-generation-inference (tag `text-generation-inference`), llama.cpp para GGUF, MLX para Apple Silicon y endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card advierte de que la generación en CPU puede ser más lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media macro en benchmarks TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16 | ~9B | No disponible | 69,55 % | Bilge Community License 1.0 | Hugging Face (BF16, MLX 8-bit, GGUF Q8_0) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | 59,29 % | No disponible | Hugging Face |
| Modelos Qwen3 de ~9B en turco | ~9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (modelos de instrucciones en turco de ~9B). La única comparación documentada es con el modelo base Bilge-9B-base, del que deriva, con una diferencia de 10,26 puntos en la media macro, sujeta a las salvedades metodológicas indicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la model card recomienda no introducir datos personales, sensibles o confidenciales sin autorización y respetar los derechos de terceros.
- Riesgo de alucinación: la model card advierte de que las respuestas pueden ser erróneas o sesgadas y recomienda supervisión humana y verificación independiente en decisiones críticas.
- Limitaciones de idioma: el modelo está entrenado y evaluado únicamente en turco; no se documenta soporte de otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: la Bilge Community License 1.0 es de tipo "other"; deben revisarse las condiciones de uso comercial y las reglas de uso aceptable antes de producción. Existen además un aviso (NOTICE) y una política de marca y nomenclatura (TRADEMARK.md) que restringen el uso del nombre y la marca.
- Independencia del modelo: no cuenta con el respaldo oficial de TÜBİTAK ni de BİLGEM; las salidas no reflejan la opinión de estas entidades.
- Metodología de evaluación no verificada: el autor advierte de que los métodos de medición del modelo Instruct y del Base no se han confirmado como idénticos, por lo que la mejora de 10,26 puntos debe interpretarse con cautela.
- Formato de respuesta: en la evaluación se contabilizaron 53 respuestas que no seguían el formato exigido, lo que indica sensibilidad al formato de las instrucciones.
- Acceso al repositorio: la model card indica que es necesario iniciar sesión con una cuenta de Hugging Face con acceso al repositorio.
- Madurez: el modelo tiene 2 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX 8-bit: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-MLX-8Bit
- Variante GGUF Q8_0: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-GGUF-Q8_0
- Licencia Bilge Community 1.0: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/blob/main/LICENSE
- Aviso (NOTICE): https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/blob/main/NOTICE
- Marca y nomenclatura: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/blob/main/TRADEMARK.md
- Sumas SHA-256: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/blob/main/SHA256SUMS
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.25545823
- Sitio de licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
