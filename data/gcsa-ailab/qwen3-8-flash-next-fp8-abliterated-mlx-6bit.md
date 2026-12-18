# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo multimodal Qwen3.8-Flash-Next-FP8, publicada por la comunidad GCSA-AiLab. Se trata de un derivado no oficial del checkpoint de Qwen que incorpora ajustes experimentales de "abliteration" (modificación del comportamiento de rechazo) mediante la herramienta Abliterix, y que está empaquetado específicamente para ejecutarse en Apple Silicon a través de la librería MLX.

El modelo base es un transformer de mezcla de expertos (MoE) de 48 capas con un backbone de lenguaje de 125B parámetros que activa 6B por token, complementado con 51B adicionales en embeddings de n-gramas y 4B en un módulo de predicción multi-token (MTP). Su ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN, y admite entradas de texto, imagen y vídeo con salidas de texto, código o llamadas a herramientas.

Su relevancia radica en que permite ejecutar un modelo multimodal de gran escala en hardware Apple con cuantización de 6 bits, aunque con caveats importantes: el repositorio ocupa 205,5 GB en disco, requiere soporte `qwen4_exp` en el runtime MLX, y el componente MTP no está integrado todavía en el loader. Además, al ser una versión abliterated, sus salvaguardas originales han sido alteradas, lo que exige validación adicional antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 48 capas con atención dispersa (sparse attention) y soporte multimodal; backbone de lenguaje de 125B con 6B activos por token, más 51B en embeddings de n-gramas y 4B en MTP |
| Parametros totales | 180B aproximados (125B backbone + 51B n-gram embeddings + 4B MTP); el recuento del repositorio no está verificado |
| Parametros activos | 6B por token (backbone de lenguaje) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 6 bits (MLX); el checkpoint fuente era FP8 |
| Idiomas soportados | Multilingüe (sin lista detallada en la documentación) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX safetensors (275 archivos de pesos, ~191,401 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con atención dispersa que selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas. El backbone de lenguaje tiene 48 capas y 125B parámetros con 6B activos por token. A esto se suman dos componentes separados: 51B parámetros en embeddings de n-gramas y 4B en un módulo de predicción multi-token (MTP) pensado para decodificación especulativa.

La documentación disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base incluye un "reasoning effort" ajustable, lo que sugiere un entrenamiento orientado a razonamiento configurable, pero no se aportan más detalles. Esta versión concreta ha sido modificada con Abliterix para alterar el comportamiento de rechazo del modelo original, y cuantizada a 6 bits en MLX. El componente MTP se distribuye por separado y conserva su precisión original, aunque el loader `qwen4_exp` de MLX todavía no lo utiliza.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable.
- Procesamiento multimodal: entrada de texto, imágenes y vídeo; salida de texto, código o peticiones de llamada a herramientas.
- Análisis de código a través de múltiples documentos.
- Interpretación de gráficos y vídeos.
- Soporte de tool calling / function calling.
- Capacidades multilingües (lista de idiomas no detallada).
- Contexto largo de hasta 262.144 tokens nativos (1.000.000 con YaRN) para procesar documentos extensos.
- Comportamiento de rechazo modificado (abliterated) que reduce las negativas del modelo original.

## Casos de uso

- Análisis de código en repositorios grandes: el modelo puede comparar documentación de API con clientes reales y listar parámetros obsoletos, sus reemplazos y los tests a añadir, aprovechando su contexto de 262.144 tokens para abarcar múltiples archivos en una sola pasada.
- Interpretación de gráficos y vídeos: al aceptar entradas de imagen y vídeo, es adecuado para extraer datos de visualizaciones, resumir contenido audiovisual o generar descripciones estructuradas en pipelines de análisis documental.
- Asistentes de desarrollo con tool calling: su soporte de llamadas a herramientas permite integrarlo en agentes que consultan APIs, ejecutan búsquedas o encadenan pasos multi-turno con razonamiento ajustable según la complejidad de la tarea.
- Procesamiento de documentos extensos en Apple Silicon: la cuantización MLX de 6 bits permite desplegar el modelo en equipos Mac con memoria unificada, útil para resúmenes y preguntas sobre contratos, informes o bases de conocimiento largas.
- Investigación sobre comportamiento de modelos: al ser una versión abliterated publicada explícitamente para "model-behavior research", sirve para estudiar cómo la modificación de rechazos afecta a las respuestas sin alterar (presuntamente) las capacidades generales.
- Evaluación comparativa de cuantizaciones: el repositorio documenta los ajustes de cuantización y los archivos MTP, lo que lo convierte en un caso de estudio para medir el impacto de 6 bits frente a FP8 en un MoE multimodal de gran escala.
- Prototipado de agentes multimodales en local: combinando visión, tool calling y contexto largo, puede usarse para construir prototipos de agentes que analizan capturas de pantalla, documentación y datos tabulares sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar, y que no se reportan tasas de rechazo comparables ni puntuaciones de capacidad general para estas versiones abliterated.

## Requisitos de hardware

- El repositorio ocupa 205,5 GB en disco (275 archivos de pesos, ~191,401 GiB), por lo que se necesita espacio de almacenamiento considerable.
- El uso de memoria depende del runtime y de la longitud de contexto; no se proporcionan cifras de VRAM ni de memoria unificada estimada.
- Diseñado para Apple Silicon mediante MLX; requiere soporte `qwen4_exp` en el backend de MLX.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; el formato MLX apunta a hardware Apple.
- Opciones de despliegue: librería MLX con el loader `qwen4_exp`; el componente MTP se distribuye aparte y el loader actual no lo utiliza, por lo que la decodificación especulativa no está operativa de serie.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (base oficial) | 125B backbone MoE (6B activos) + 51B n-gram + 4B MTP | 262.144 nativos / 1M con YaRN | Sí (texto, imagen, vídeo) | Qwen Community License 1.0 | Hugging Face, checkpoint FP8 |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit (este) | Mismo backbone, cuantizado a 6 bits MLX | Igual que el base | Sí, según especificación upstream | Qwen Community License 1.0 | Hugging Face, MLX 6 bits |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF (variante hermana) | Mismo backbone en GGUF | Igual que el base | Sin proyector de visión separado (solo texto y código) | Qwen Community License 1.0 | Hugging Face, GGUF |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP | Componente MTP aislado (4B) | No aplica | No aplica | Qwen Community License 1.0 | Hugging Face, MLX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial publicado por la comunidad (GCSA-AiLab), no una versión oficial del proveedor del modelo base.
- La modificación con Abliterix altera el comportamiento de rechazo y puede reducir las salvaguardas del modelo original; es obligatorio validar las salidas y las medidas de seguridad antes de usar en producción.
- No se reportan tasas de rechazo ni puntuaciones de capacidad para esta versión; una menor tasa de rechazo no implica mayor precisión ni capacidades intactas.
- Riesgo de alucinación: la documentación advierte de que las salidas pueden ser inexactas.
- El componente MTP se distribuye por separado y el loader `qwen4_exp` de MLX todavía no lo utiliza, por lo que la decodificación especulativa no funciona de serie.
- La variante GGUF hermana no incluye proyector de visión separado, por lo que solo admite texto y código; conviene verificar qué entradas soporta la variante MLX en el runtime concreto.
- El tamaño del repositorio (205,5 GB) exige almacenamiento y memoria considerables; el uso de memoria depende del runtime y del contexto.
- La licencia Qwen Community License 1.0 impone condiciones de uso y atribución; es necesario conservar los avisos de copyright al redistribuir.
- La lista de idiomas soportados no está detallada; la etiqueta indica "multilingual" sin más precisión.
- Los archivos se ofrecen "AS IS", sin garantías.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit/blob/main/docs/pt.md
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Archivo técnico MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Archivo técnico GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Archivos fuente (commit 966cd241): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58
- Carpeta MTP en el archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/tree/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/MTP
