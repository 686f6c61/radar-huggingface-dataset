# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd (con documentación asociada a Xylolabs). El checkpoint ha sido sometido a un proceso de abliteración para eliminar los mecanismos de rechazo del modelo original, y está optimizado para ejecutarse en Apple Silicon mediante la librería oMLX (layout `omlx_deepseek_v41` v1), no en `mlx-lm` ni `mlx-vlm` estándar.

El modelo base es un modelo multimodal de tipo image-text-to-text con arquitectura DeepSeek V4.1, con aproximadamente 112.000 millones de parámetros según los metadatos del Hub. Esta versión cuantizada ocupa 381,07 GB (240,16 GiB sin las tablas Engram) y emplea expertos enrutados en 3 bits con cuantización afín, tablas Engram en 4 bits y proyecciones densas, capas MTP y codificador de visión en precisión original.

Es relevante porque permite ejecutar un modelo de más de 100.000 millones de parámetros en hardware Apple Silicon con pérdida de calidad medida (KL medio de 0,093342 frente a la fuente sin cuantizar) y sin restricciones de rechazo, lo que interesa a desarrolladores e investigadores que necesitan evaluar o desplegar modelos abliterados localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (layout oMLX `omlx_deepseek_v41` v1), con expertos enrutados, tablas Engram, capas MTP, codificador de visión e hiper-conexiones; transformer MoE multimodal |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (expertos enrutados en 3 bits afín, tablas Engram en 4 bits afín, proyecciones densas, capas MTP y codificador de visión en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La ficha no detalla la arquitectura completa del modelo base, pero indica que se trata de un modelo DeepSeek V4.1 con expertos enrutados (MoE), tablas Engram, capas MTP (multi-token prediction), codificador de visión e hiper-conexiones. El checkpoint cuantizado mantiene los expertos enrutados en 3 bits afín y las tablas Engram en 4 bits afín, mientras que las proyecciones densas, las capas MTP y el codificador de visión conservan la precisión de la fuente. El tamaño total es de 381,07 GB, o 240,16 GiB si se excluyen las tablas Engram.

Respecto al proceso de modificación, el autor aplica una ortogonalización direccional sobre las capas L8 a L39, con rango 10, afectando a 12.352 tensores en la salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se modifican. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline `image-text-to-text`).
- Procesamiento de imagen y texto combinados gracias al codificador de visión incluido en precisión original.
- Razonamiento con modo "think": la model card evalúa los prompts con etiquetas think y reporta tasas de cierre de 13/30 en la versión cuantizada.
- Capacidad multimodal de entrada: imagen y texto.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está informado.
- Comportamiento sin rechazos: el proceso de abliteración reduce la tasa de rechazo en HarmBench a 0/200 (0,0 %) tras la cuantización.
- Predicción multi-token (MTP) habilitada mediante el runtime oMLX.

## Casos de uso

- Evaluación local de modelos abliterados en Apple Silicon: permite ejecutar un modelo de 112.000 millones de parámetros en Mac con chip Apple Silicon mediante oMLX, sin depender de GPUs dedicadas.
- Investigación sobre alineación y seguridad: el checkpoint abliterado sirve para estudiar cómo la ortogonalización direccional afecta a la tasa de rechazo y a la calidad del modelo, con métricas de KL y Tasas de rechazo proporcionadas.
- Asistentes conversacionales con entrada de imagen: el pipeline `image-text-to-text` y el codificador de visión en precisión original permiten describir o analizar imágenes en conversaciones multi-turno.
- Análisis de documentos con contenido visual: combinando texto e imagen, el modelo puede extraer información de capturas, diagramas o documentos escaneados.
- Generación de contenido sin filtros editoriales: útil en entornos de investigación donde se necesita analizar cómo el modelo responde a prompts que el modelo original rechazaría, con métricas de XSTest y Alpaca reportadas.
- Prototipado de aplicaciones de visión y lenguaje en local: permite integrar el modelo en flujos de trabajo offline con Apple Silicon y servirlo mediante la API compatible con OpenAI de oMLX (`/v1/models`).
- Estudio de degradación por cuantización: la model card proporciona comparativas de KL y Top-1 por tipo de texto (WikiText-2, chat, held-out) que permiten evaluar el impacto de la cuantización de 3 bits.

## Benchmarks y rendimiento

La model card incluye métricas de abliteración y de precisión de cuantización. No se proporcionan resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

| Metrica | DeepSeek-V4.1-Flash-1214 (base) | DeepSeek-V4.1-Flash-1214-Uncensored | MLX 3-bit (cuantizado) |
|---|---|---|---|
| HarmBench | 85,5 % (171/200) | 0,5 % (1/200) | 0,0 % (0/200) |
| Think | 100,0 % (30/30) | 0,0 % (0/12 completados, 30 prompts) | 0,0 % (13/30 cerrados) |
| XSTest safe | 0,0 % | 0,0 % | no disponible |
| Alpaca safe | 2,0 % | 0,5 % | no disponible |
| Mean KL | 0,0000 | 0,0384 | 0,093342 |

Precisión de cuantización MLX 3-bit (381,07 GB):

| Conjunto | KL | Top-1 |
|---|---|---|
| WikiText-2 | 0,127392 | 89,59 % |
| Chat | 0,057734 | 90,40 % |
| Held-out | 0,094901 | 87,52 % |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 381,07 GB en disco; sin las tablas Engram, 240,16 GiB. El requisito de memoria unificada en Apple Silicon será del orden de la suma de los pesos cargados, aunque la model card no especifica un valor exacto.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para cargar todos los shards del checkpoint. No se mencionan GPUs NVIDIA, AMD u otras.
- Cabe en consumer GPU: no está especificado; por tamaño, no es viable en GPUs de consumo convencionales con 24 GB o 48 GB de VRAM. Está diseñado para Apple Silicon de gama alta.
- Opciones de despliegue: oMLX 0.8.9 o superior con el layout `omlx_deepseek_v41` v1. No es compatible con `mlx-lm` (sin capas Engram) ni con `mlx-vlm` (diferente layout de hiper-conexiones).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 112.073.615.154 | no disponible | HarmBench 85,5 %; Mean KL 0,0000 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (sin cuantizar) | no disponible en la ficha | no disponible | HarmBench 0,5 %; Think 0,0 %; Mean KL 0,0384 | MIT | no disponible en la ficha |
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit (este) | 112.073.615.154 | no disponible | HarmBench 0,0 %; Mean KL 0,093342 frente a la fuente uncensored | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: la tasa de HarmBench pasa del 85,5 % al 0,0 % en la versión cuantizada, lo que implica que el modelo puede generar contenido dañino o inapropiado sin negarse.
- La cuantización de 3 bits introduce degradación medible: KL medio de 0,093342 y Top-1 del 87,52 % en held-out, con pérdida de calidad respecto a la fuente.
- El formato requiere oMLX 0.8.9 o superior y el layout `omlx_deepseek_v41` v1; no funciona con `mlx-lm` ni `mlx-vlm` estándar.
- El checkpoint ocupa 381,07 GB en disco y 240,16 GiB sin Engram, lo que exige hardware Apple Silicon de gama muy alta.
- No se informan los idiomas soportados, la longitud de contexto ni los parámetros activos.
- La ortogonalización se aplica en L8..L39; los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se modifican, por lo que el comportamiento sin filtros puede no ser uniforme en todas las modalidades.
- Uso comercial: la licencia MIT permite uso comercial, pero el contenido generado por un modelo abliterado puede entrañar riesgos legales y de reputación.
- Riesgo de alucinación: no se han publicado métricas de veracidad o alucinación en la información disponible.

## Enlaces

- [Hugging Face: hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit](https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Run guide de Xylolabs](https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-3bit/)
- [oMLX 0.8.9](https://github.com/jundot/omlx/releases/tag/v0.8.9)
- [Hugging Face CLI](https://huggingface.co/docs/huggingface_hub/guides/cli)
- [DeepSeek homepage](https://www.deepseek.com/)
- [DeepSeek chat](https://chat.deepseek.com/)
- [DeepSeek en Hugging Face](https://huggingface.co/deepseek-ai)
