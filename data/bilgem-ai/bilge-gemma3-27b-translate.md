# BILGEM-AI/Bilge-gemma3-27b-translate

## Resumen

Bilge-gemma3-27b-translate es un ajuste fino (fine-tuning) del modelo google/gemma-3-27b-pt desarrollado por BILGEM-AI, el centro de investigación en tecnologías de la información y comunicaciones dependiente del TÜBİTAK turco. El modelo está especializado en tareas de traducción entre turco (tr) e inglés (en), partiendo de la arquitectura multimodal Gemma 3 de Google, que combina procesamiento de texto e imagen.

Con 27.432.406.640 parámetros (aproximadamente 27,4 mil millones) y un repositorio de 54,9 GB en formato safetensors, el modelo hereda la ventana de contexto larga y las capacidades multimodales de la familia Gemma 3, pero orienta su entrenamiento hacia la traducción bilingüe turco-inglés. Su pipeline declarado es image-text-to-text, lo que indica que conserva la capacidad de procesar entradas de imagen junto con texto.

Es relevante ahora porque representa uno de los primeros ajustes finos publicados por una institución pública turca sobre un modelo abierto de gran tamaño, con foco en un par de idiomas poco representados en los modelos generalistas. El acceso es restringido (gated) y requiere aceptar las condiciones de uso en Hugging Face, y la licencia es la Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 3), derivada de google/gemma-3-27b-pt |
| Parametros totales | 27.432.406.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 54,9 GB |
| Pipeline | image-text-to-text |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-27b-pt, un transformer multimodal de la familia Gemma 3 que procesa texto e imágenes. El ajuste fino realizado por BILGEM-AI se orienta a traducción turco-inglés, manteniendo la arquitectura base y los pesos preentrenados de Gemma 3 como punto de partida. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas introducidas por este ajuste (por ejemplo, decodificación especulativa o atención lineal) más allá de las que ya incorpora la arquitectura Gemma 3 subyacente. La información pública del repositorio no detalla la metodología de entrenamiento ni los hiperparámetros empleados.

## Capacidades

- Traducción bidireccional entre turco e inglés, tarea principal para la que fue ajustado.
- Generación de texto conversacional en turco e inglés, heredada del modelo base.
- Procesamiento de entradas de imagen junto con texto (pipeline image-text-to-text), según los tags del repositorio.
- Soporte de conversación multi-turno (tag conversational).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión avanzada o audio: no disponible en la información proporcionada más allá del procesamiento image-text-to-text.

## Casos de uso

- Traducción de documentación técnica turco-inglés: el modelo puede traducir manuales y guías manteniendo terminología especializada, aprovechando el ajuste específico sobre el par de idiomas.
- Localización de productos y software: integración en pipelines de localización para convertir cadenas y contenidos de interfaz entre turco e inglés con coherencia terminológica.
- Traducción de correspondencia y comunicaciones institucionales: adecuado para entidades públicas turcas que necesiten versiones en inglés de comunicados, dado el origen institucional del modelo.
- Atención al cliente bilingüe: gestión de conversaciones multi-turno en turco e inglés, con la ventaja de que el modelo mantiene el contexto conversacional del modelo base.
- Traducción de contenido con soporte de imagen: al conservar el pipeline image-text-to-text, puede emplearse en escenarios donde el texto a traducir venga acompañado de capturas o documentos escaneados.
- Investigación en traducción automática de bajos recursos: útil como punto de partida para experimentos académicos sobre pares de idiomas poco representados, dado que parte de un modelo abierto de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 55 GB solo para pesos, más memoria para el contexto y las activaciones; se recomienda al menos 80 GB.
- GPU recomendadas para precisión completa: NVIDIA A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantización: no se documentan cuantizaciones publicadas en el repositorio; para uso en GPU de consumo sería necesario generar versiones GGUF/AWQ/GPTQ a partir de los safetensors.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en precisión completa; requeriría cuantización agresiva (4 bits) no disponible de forma oficial.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles según los tags; llama.cpp u Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate | 27,4B | no disponible | tr, en | Gemma | Restringido (gated) |
| google/gemma-3-27b-pt | 27B | no disponible en esta ficha | multilingue | Gemma | Abierto con condiciones |
| Modelos de traduccion especializados de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que imponen restricciones y obligaciones de atribución.
- Idiomas limitados: el ajuste está orientado a turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos de gran tamaño, especialmente en traducción de terminología muy especializada.
- No se documentan datos sobre sesgos del ajuste fino ni sobre la composición del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios sensibles.
- Longitud de contexto efectiva para traducción no documentada en la información disponible.
- Sin cuantizaciones oficiales publicadas, el despliegue en hardware de consumo requiere trabajo adicional de conversión.
- Fecha de creación del repositorio (2026-07-07) y última actualización (2026-12-11) según los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Modelo base: https://huggingface.co/google/gemma-3-27b-pt
- Organización BILGEM-AI en Hugging Face: https://huggingface.co/BILGEM-AI
