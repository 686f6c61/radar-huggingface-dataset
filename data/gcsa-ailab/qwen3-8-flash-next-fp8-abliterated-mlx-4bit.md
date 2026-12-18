# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit es una versión comunitaria cuantizada a 4 bits en formato MLX del checkpoint Qwen/Qwen3.8-Flash-Next-FP8, publicada por GCSA-AiLab. Se trata de un derivado no oficial del modelo multimodal experimental de Qwen, que anticipa la arquitectura de Qwen4: un transformer de mezcla de expertos con atención dispersa que selecciona pasajes relevantes en bloques pequeños para abaratar el procesamiento de entradas largas.

El modelo base combina una columna vertebral de lenguaje de 125B parámetros que activa 6B por token, con componentes adicionales de 51B para embeddings de n-gramas y 4B para predicción multi-token (MTP). Soporta entradas de texto, imagen y vídeo, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN. La variante publicada aplica una modificación de comportamiento de rechazo mediante la herramienta Abliterix y se distribuye cuantizada a 4 bits para ejecución en Apple Silicon con la librería MLX.

Su relevancia radica en que permite probar en hardware de consumo una arquitectura MoE multimodal de gran escala con contexto muy largo, aunque con las cautelas propias de un derivado experimental cuya licencia y salvaguardas difieren del modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) de 48 capas, con atención dispersa por bloques y componente MTP |
| Parametros totales | 125B en la columna vertebral de lenguaje + 51B de embeddings de n-gramas + 4B de MTP (según el modelo base) |
| Parametros activos | 6B por token (columna vertebral de lenguaje) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4 bits (MLX); el checkpoint de origen es FP8 |
| Idiomas soportados | Multilingüe (sin listado detallado en la información disponible) |
| Licencia | qwen-community-license-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors en formato MLX (275 archivos de pesos, aproximadamente 162,139 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 48 capas con una columna vertebral de lenguaje de 125B parámetros que activa 6B por token. A esto se suman dos componentes separados: 51B parámetros de embeddings de n-gramas y 4B dedicados a predicción multi-token (MTP), que habilita decodificación especulativa si el backend lo soporta. La innovación principal es una atención dispersa que selecciona pasajes relevantes en bloques pequeños, lo que reduce el coste computacional de procesar entradas largas y permite la ventana de 262.144 tokens nativos, ampliable a 1.000.000 con YaRN.

El modelo es multimodal: acepta texto, imágenes y vídeo como entrada y produce texto, código o peticiones de llamada a herramientas. El esfuerzo de razonamiento es ajustable. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante publicada por GCSA-AiLab aplica modificaciones de comportamiento de rechazo con Abliterix y cuantización a 4 bits en MLX; el componente MTP se distribuye por separado y conserva su precisión original, aunque el cargador `qwen4_exp` de MLX todavía no lo utiliza.

## Capacidades

- Generación de texto y razonamiento con esfuerzo ajustable.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), con interpretación de gráficos y análisis de código a través de documentos.
- Generación de código y solicitudes de llamada a herramientas (tool calling).
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingües.
- Contexto muy largo: 262.144 tokens nativos, hasta 1.000.000 con YaRN.
- Predicción multi-token (MTP) para decodificación especulativa, sujeta al soporte del backend.
- Comportamiento de rechazo modificado mediante Abliterix (reducción de negativas), con las advertencias de seguridad correspondientes.

## Casos de uso

- Análisis de código en repositorios extensos: el modelo puede comparar documentación de API entre varios clientes y localizar parámetros obsoletos, sus reemplazos y los tests a añadir, aprovechando la ventana de 262.144 tokens para incluir múltiples documentos en una sola pasada.
- Interpretación de gráficos y vídeo: al aceptar imagen y vídeo como entrada, es adecuado para extraer datos de paneles, diagramas o grabaciones y convertirlos en texto estructurado o código.
- Asistentes de desarrollo con tool calling: puede integrarse en pipelines de CI/CD o entornos de edición para solicitar llamadas a herramientas (ejecutar tests, consultar APIs) dentro de flujos multi-paso.
- Procesamiento de documentos largos en Apple Silicon: la cuantización a 4 bits en MLX permite ejecutar localmente un MoE de gran escala en equipos con memoria unificada, útil para resúmenes y preguntas sobre contratos, informes o expedientes extensos.
- Investigación sobre comportamiento de modelos: al ser un derivado con ajustes de rechazo, sirve para estudiar cómo afectan las modificaciones de salvaguardas a las respuestas y a las capacidades generales.
- Evaluación de arquitecturas experimentales: permite probar la atención dispersa y el componente MTP de la arquitectura previa a Qwen4 en entornos controlados antes de adoptar versiones oficiales.
- Atención al cliente o soporte técnico multi-turno: el contexto largo y el soporte multilingüe facilitan conversaciones con historial extenso y documentación adjunta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar, y que no se reportan tasas de rechazo comparables ni puntuaciones de capacidad general para estas versiones modificadas.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 162,139 GiB en disco (275 archivos de pesos); la memoria en ejecución depende del runtime y de la longitud de contexto.
- El formato MLX está orientado a Apple Silicon con memoria unificada; no se proporcionan cifras de VRAM específicas para GPU NVIDIA.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información disponible.
- La ejecución en GPU de consumo no está confirmada; el formato MLX limita el despliegue a entornos Apple.
- Opciones de despliegue: librería MLX con soporte `qwen4_exp` (requerido para este export); el componente MTP se distribuye aparte y el cargador MLX aún no lo aprovecha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (oficial) | 125B MoE (6B activos) + 51B n-gram + 4B MTP | 262.144 nativos / 1.000.000 con YaRN | Qwen Community License 1.0 | Checkpoint oficial FP8 |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit (este) | Igual que el oficial, cuantizado a 4 bits | Igual que el oficial | Qwen Community License 1.0 | MLX 4 bits, derivado comunitario |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive | Igual que el oficial, en GGUF | Igual que el oficial | Qwen Community License 1.0 | GGUF, derivado comunitario sin proyector de visión separado |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado comunitario no oficial de GCSA-AiLab; no cuenta con el respaldo del proveedor del modelo base.
- Incluye ajustes experimentales de comportamiento de rechazo que pueden alterar las salvaguardas del modelo base; es necesario validar las salidas y las medidas de seguridad en el entorno de uso.
- Una reducción del rechazo no implica mayor precisión ni capacidades sin cambios; las salidas pueden ser inexactas.
- Las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar; no hay métricas de capacidad para esta variante.
- El componente MTP se distribuye por separado y el cargador MLX `qwen4_exp` aún no lo utiliza, por lo que la decodificación especulativa no está disponible de forma directa.
- La versión GGUF del mismo proyecto carece de proyector de visión separado; en MLX, las entradas de imagen y vídeo dependen de los archivos y el runtime.
- El uso comercial está sujeto a la Qwen Community License 1.0, que exige conservar avisos de copyright y atribución al redistribuir.
- El tamaño del repositorio (unos 162 GiB) y la dependencia de MLX restringen el despliegue a equipos Apple Silicon con memoria unificada suficiente.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La lista de idiomas soportados no está detallada; solo se indica "multilingual".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Archivo MLX (notas técnicas): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Archivo GGUF (notas técnicas): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/966cd241b5db68d9a8c6e1a47cdb6e49b81c3c58/README.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit/blob/main/docs/en.md
