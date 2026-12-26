# Aisha-AI-Official/Aisha-NSFW-v5.2-Qwen-Image-2.1-Base

## Resumen

Aisha-NSFW-v5.2-Qwen-Image-2.1-Base es un checkpoint publicado en Hugging Face por el usuario Aisha-AI-Official el 7 de diciembre de 2026. Por su nomenclatura, se trata de un modelo derivado (fine-tune o merge) de la familia Qwen-Image 2.1, orientado a la generación de imágenes para contenidos etiquetados como no aptos para todos los públicos ("not-for-all-audiences"). El repositorio ocupa 39,5 GB, lo que resulta coherente con pesos en precisión de 16 bits de un modelo de generación de imágenes de gran tamaño (del orden de miles de millones de parámetros), aunque no se ha publicado el desglose de archivos en la información disponible.

El modelo no es una ficha técnica oficial de Alibaba/Qwen: es una variante de la comunidad, con 0 descargas y 2 "likes" en el momento de la consulta. Esto implica que prácticamente todos los datos de entrenamiento, arquitectura, licencia y capacidades están sin documentar en la información proporcionada. La ficha refleja fielmente esta escasez de datos en lugar de inferir valores no confirmados.

Su relevancia es limitada y contextual: sirve como ejemplo de ecosistema de fine-tunes no censurados de modelos de difusión/transformers multimodales, un segmento que requiere especial atención legal y de licencias antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nombre sugiere derivado de Qwen-Image 2.1) |
| Parametros totales | no disponible (repo de 39,5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo pesa 39,5 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El nombre del repositorio indica que es una versión 5.2 de la serie "Aisha-NSFW" construida sobre "Qwen-Image-2.1-Base", lo que sugiere un pipeline de fine-tuning iterativo sobre un modelo base de generación de imágenes de la familia Qwen. No hay detalles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas.

Tampoco consta información sobre el proceso de entrenamiento, hiperparámetros, técnicas de adaptación (LoRA, full fine-tune, merge de checkpoints) ni evaluación cuantitativa.

## Capacidades

- Generación de imágenes a partir de texto (inferido del nombre "Image" en el identificador del modelo; no confirmado en la model card).
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidad especial: orientación a contenido NSFW (etiqueta `not-for-all-audiences` en el repositorio).

## Casos de uso

- Generación de ilustraciones para proyectos privados de adultos: el modelo está etiquetado explícitamente como NSFW, por lo que su uso previsto es la creación de imágenes para contenido para adultos en entornos controlados y con verificación de edad.
- Prototipado creativo en estudios que trabajan con contenido sensible: investigadores y artistas pueden evaluar el comportamiento del fine-tune frente al modelo base Qwen-Image antes de decidir si lo adoptan.
- Benchmarking de fine-tunes no censurados: útil como referencia para comparar cómo el ajuste altera la fidelidad a prompts y la diversidad de salidas respecto a la versión base.
- Investigación sobre alineación y seguridad de modelos de difusión: analizar cómo los fine-tunes comunitarios eluden las salvaguardas del modelo original.
- Integración en pipelines internos de generación de imágenes: siempre que se cumplan los requisitos legales del país de despliegue y la licencia del modelo base.
- Evaluación de riesgos antes de desplegar en producción: el modelo sirve como caso de estudio para diseñar filtros de contenido y políticas de uso.

No se recomienda ningún uso en atención al público general ni en aplicaciones donde no exista verificación de edad y consentimiento explícito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 39,5 GB; si los pesos están en fp16, la inferencia requeriría del orden de 40-80 GB de VRAM según el pipeline, pero este dato es una inferencia a partir del tamaño del repo, no una cifra publicada.
- GPU recomendadas: no disponibles. Por el tamaño, no cabe en GPUs de consumo de gama media-alta (RTX 4090, 24 GB) sin cuantización o técnicas de offload.
- Despliegue: no consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI. Al tratarse de un modelo de generación de imágenes (según el nombre), el despliegue habitual sería mediante `diffusers` u librerías similares, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Aisha-NSFW-v5.2-Qwen-Image-2.1-Base | Qwen-Image 2.1 Base (oficial) | Otros fine-tunes NSFW de Qwen-Image |
|---|---|---|---|
| Parámetros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Repo público en HF, 0 descargas | Modelo oficial de Alibaba | Variable según autor |
| Uso previsto | NSFW, no apto para todos | Uso general | Adulto, no apto para todos |

No se dispone de datos suficientes para una comparativa cuantitativa. Se recomienda consultar la ficha de Qwen-Image 2.1 en Hugging Face para los valores de referencia del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; los fine-tunes de contenido para adultos tienden a heredar sesgos del dataset del autor del fine-tune, que aquí no se describe.
- Riesgo de alucinación visual: no evaluado; no hay datos sobre fidelidad a prompts.
- Limitaciones de idioma y contexto: no disponibles.
- **Restricciones de licencia críticas**: la licencia del repositorio figura como "no disponible". Si el modelo base Qwen-Image tiene una licencia restrictiva (por ejemplo, con cláusulas de uso aceptable), el fine-tune podría no ser legalmente utilizable ni siquiera con fines privados; es imprescindible verificar la licencia del modelo base antes de cualquier uso.
- **Contenido para adultos**: el repositorio está etiquetado como `not-for-all-audiences`. Su uso en productos comerciales requiere cumplir normativa de verificación de edad, consentimiento y distribución de contenido sensible, con variaciones importantes por jurisdicción.
- **Riesgo de distribución**: compartir este modelo o sus salidas puede infringir políticas de las plataformas de hosting (Hugging Face, GitHub, etc.) y normativa legal en muchos países.
- Repositorio con 0 descargas y 2 likes: la información disponible es mínima y no hay evidencia de validación comunitaria ni mantenimiento activo.
- Actualización reciente (2026-12-26) frente a creación (2026-12-07): apenas tres semanas de vida, lo que limita el historial de uso e incidencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aisha-AI-Official/Aisha-NSFW-v5.2-Qwen-Image-2.1-Base
- Ficha oficial de Qwen-Image 2.1 (referencia del modelo base): https://huggingface.co/Qwen (no disponible la URL exacta en la información proporcionada)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
