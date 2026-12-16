# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX

## Resumen

LFM3-VL-2B-Uncensored-MLX es una derivación comunitaria del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. Se trata de un modelo de 2.000 millones de parámetros (según el nombre del modelo base) que acepta entradas de imagen y texto y genera texto, empaquetado en formato MLX (Apple) con cuantización de 4 bits. La modificación principal respecto al modelo original consiste en ajustes de tipo "Abliterix" sobre las proyecciones de atención, orientados a reducir los comportamientos de rechazo (refusal).

El modelo está pensado para despliegue en el borde (edge) sobre hardware Apple Silicon mediante el framework MLX, con variantes adicionales publicadas en 4, 6 y 8 bits, así como en BF16. Su relevancia radica en ofrecer una alternativa multimodal ligera y de baja cuantización para entornos locales, aunque con las advertencias habituales de los derivados "uncensored": los cambios pueden alterar los mecanismos de seguridad del modelo original.

La ficha se basa únicamente en los metadatos y la model card disponibles; no se han publicado detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: LiquidAI/LFM3-VL-2B; tag de pipeline `lfm3_vl`) |
| Parametros totales | No disponible (el identificador indica 2B, dato no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (este repo); variantes publicadas en 4-bit, 6-bit, 8-bit y BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B en la documentación proporcionada. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con el tag `lfm3_vl`, derivado del modelo base de LiquidAI, y que esta versión aplica modificaciones "Abliterix" sobre las proyecciones de atención. Dichas modificaciones tienen como objetivo alterar el comportamiento de rechazo del modelo.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) en la información disponible. El formato de despliegue es MLX, el framework de Apple para ejecución de modelos en Apple Silicon, y el repositorio ocupa 9,2 GB.

## Capacidades

- Generación de texto e interpretación de imágenes (pipeline `image-text-to-text`).
- Conversación multi-turno (tag `conversational`).
- Procesamiento de entradas combinadas de imagen y texto.
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento de rechazo reducido respecto al modelo original (efecto de las modificaciones Abliterix).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni capacidades de audio en la información disponible.

## Casos de uso

- **Descripción y etiquetado de imágenes en local (Apple Silicon):** el modelo acepta imagen y texto y puede ejecutarse vía MLX en equipos Mac con memoria unificada, lo que permite generar descripciones o etiquetas sin enviar datos a la nube.
- **Asistente conversacional multimodal en el borde:** su tamaño reducido (identificador de 2B) y su cuantización de 4 bits lo hacen apto para asistentes integrados en aplicaciones de escritorio que combinen preguntas sobre imágenes con diálogo multi-turno.
- **Análisis de capturas y documentos escaneados:** para extraer texto o resumir contenido visual en flujos de trabajo locales, siempre que el idioma de trabajo sea inglés o chino.
- **Prototipado de pipelines visión-lenguaje:** útil como modelo de referencia rápido para validar prompts y flujos de image-text-to-text antes de escalar a modelos mayores.
- **Investigación sobre alineación y comportamiento de rechazo:** las modificaciones Abliterix lo convierten en un objeto de estudio para comparar tasas de rechazo frente al modelo base LiquidAI/LFM3-VL-2B.
- **Aplicaciones con requisitos de privacidad:** al ejecutarse íntegramente en local con MLX, evita la exposición de imágenes sensibles a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada. El repositorio ocupa 9,2 GB; las variantes cuantizadas (4-bit, 6-bit, 8-bit) y BF16 tienen tamaños distintos que no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (chips de la serie M).
- Compatibilidad con GPU de consumo: no confirmada; el formato MLX no está pensado para GPU NVIDIA/AMD.
- Opciones de despliegue: framework MLX de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX (este) | No verificado (identificador 2B) | No disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face (MLX, 4/6/8-bit, BF16) |
| LiquidAI/LFM3-VL-2B (base) | No verificado (identificador 2B) | No disponible | Imagen + texto | LFM Open License v1.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las modificaciones Abliterix pueden alterar el comportamiento de rechazo y los mecanismos de seguridad; la propia model card recomienda validar el formato exacto en la tarea antes de usarlo.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- La licencia LFM Open License v1.0 (`other`) puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no hay evidencia de soporte en otros ecosistemas.
- No se documentan la longitud de contexto ni el número exacto de parámetros; el dato "2B" proviene del identificador y no está verificado.
- El recuento de descargas (55) y de likes (0) es bajo, lo que indica una validación comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/README_zh-CN.md
- Notas técnicas (inglés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/technical-en.md
- Notas técnicas (chino): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/LICENSE
- Variante MLX 4-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-8bit
- Variante MLX BF16: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/tree/main
