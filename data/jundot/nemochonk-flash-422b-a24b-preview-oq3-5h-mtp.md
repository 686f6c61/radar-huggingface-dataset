# Jundot/NemoChonk-Flash-422B-A24B-Preview-oQ3.5h-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3.5h-mtp es una cuantización de precisión mixta en formato MLX del modelo Mistral 5 Flash Preview (mistralai/NemoChonk-Flash-422B-A24B-Preview), un modelo de mezcla de expertos (MoE) con 422,1B parámetros totales y 24,1B activos que acepta texto e imágenes. La publica el usuario Jundot mediante la herramienta oQ (oMLX v0.8.7), partiendo directamente del checkpoint original de Mistral.

El modelo combina capas de atención lineal con compuertas (gated linear attention) y atención multi-query dispersa, enruta 512 expertos por capa MoE e incluye el modelo de lenguaje, el codificador de visión y una cabeza de predicción multi-token (MTP). Esta variante comprime el checkpoint original (258,3 GB) hasta 223,3 GB con una media efectiva de 4,103 bits por peso, manteniendo una divergencia KL de 0,159 frente al original en el conjunto Aya y de 0,0020 en código Python.

Es relevante porque permite ejecutar en hardware Apple con MLX un modelo de 422B parámetros con capacidades multimodales y MTP, algo inviable en BF16 en equipos de consumo, a cambio de una degradación medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal con compuertas y atención multi-query dispersa; incluye codificador de visión y cabeza MTP |
| Parametros totales | 422,1B (modelo de lenguaje); 435,472B incluyendo visión y MTP |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3,5-bit, trellis 4-bit, trellis 6-bit, MXFP4 grupo 32, affine 8-bit grupo 64, BF16; media efectiva 4,103 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con LICENSE.md) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamano del repositorio | 223,4 GB (208,001 GiB) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 422,1B parámetros totales y 24,1B activos, que enruta 512 expertos por capa MoE. Alterna capas de atención lineal con compuertas y atención multi-query dispersa, e incorpora un codificador de visión (1,697B parámetros) y una cabeza de predicción multi-token (11,540B parámetros) para decodificación especulativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

Esta cuantización se generó con oQ (oMLX v0.8.7) aplicando un plan de bytes oQ3.5 con códigos trellis rotados por Hadamard (oQh) en las proyecciones del decodificador. En cada capa MoE, las proyecciones up y down de los expertos enrutados comparten un código trellis: 31 capas usan 4 bits y 5 capas usan 3,5 bits, priorizando las capas más sensibles. Las demás proyecciones del decodificador usan trellis de 6 bits o affine de 8 bits. La búsqueda trellis redondea cada capa frente a activaciones de calibración con una matriz de importancia de 128 muestras. La cabeza MTP conserva los expertos MXFP4 del release original.

## Capacidades

- Generación de texto y razonamiento conversacional en modo multimodal (texto e imagen).
- Comprensión de imágenes mediante el codificador de visión incluido en el checkpoint.
- Predicción multi-token (MTP) para acelerar la decodificación mediante decodificación especulativa.
- Capacidades multilingües: el conjunto de evaluación Aya cubre 7 idiomas, aunque la lista oficial de idiomas no está publicada.
- Generación de código (evaluada con 64 documentos Python en la medición de calidad).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento ("thinking"): la evaluación de calidad se realizó con las etiquetas think desactivadas, lo que indica que el modelo base las admite.

## Casos de uso

- Asistente multimodal en local para macOS: al estar en formato MLX, puede ejecutarse con oMLX v0.8.7 o posterior en equipos Apple Silicon, permitiendo consultas sobre imágenes y texto sin depender de servicios en la nube.
- Análisis de documentos con imágenes: el codificador de visión integrado permite extraer información de capturas, diagramas o páginas escaneadas combinadas con preguntas en texto.
- Generación de código asistida: la baja divergencia KL en código (0,0020) indica que la cuantización preserva el comportamiento del modelo original en tareas de programación.
- Decodificación acelerada con MTP: la cabeza de predicción multi-token incluida permite reducir la latencia en generaciones largas mediante decodificación especulativa.
- Evaluación e investigación de cuantización: sirve como referencia reproducible para estudiar el impacto de la cuantización trellis de precisión mixta en modelos MoE de gran escala, con métricas KL publicadas frente al checkpoint original.
- Despliegue con requisitos de memoria estrictos: con 208 GiB de almacenamiento frente a los 258,3 GB del original, reduce el requisito de memoria en aproximadamente un 14 % para entornos con RAM unificada limitada.
- Chat conversacional multi-turno: el pipeline declarado es conversational, adecuado para asistentes con historial de conversación, aunque la longitud de contexto no está publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye métricas de fidelidad de la cuantización frente al checkpoint original:

| Build | Tamano | Aya KL | Code KL |
|---|---|---|---|
| Original release (referencia) | 258,3 GB | 0 | 0 |
| oQ4e | 242,9 GB | 0,103 | 0,0011 |
| oQ3.5h (este modelo) | 223,3 GB | 0,159 | 0,0020 |

Las métricas KL se calcularon frente a los pesos originales (tronco BF16 con expertos enrutados MXFP4 del release), con Aya como conjunto de 304 documentos en 7 idiomas y código como 64 documentos Python, con las etiquetas think desactivadas. Menor es mejor.

## Requisitos de hardware

- VRAM/RAM estimada: el checkpoint ocupa 208,001 GiB en disco; en ejecución se necesita al menos esa cantidad de memoria unificada más el espacio para la caché KV, cuyo tamaño no está disponible.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 256 GB (por ejemplo, Mac Studio o Mac Pro con M3/M4 Ultra de 256 GB o más), dado que el formato es MLX.
- GPU de consumo (RTX 4090, etc.): no es viable, ya que el formato MLX está orientado a Apple Silicon y el tamaño del checkpoint excede la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: oMLX v0.8.7 o posterior (requisito explícito de la model card). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ3.5h-mtp (este) | 422,1B totales / 24,1B activos | MLX, 4,103 bits/peso medio | 223,3 GB | mistral-5-ecosystem-open-weight-license | Aya KL 0,159; Code KL 0,0020 |
| NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | 422,1B totales / 24,1B activos | MLX, 4-bit | 242,9 GB | mistral-5-ecosystem-open-weight-license | Aya KL 0,103; Code KL 0,0011 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422,1B totales / 24,1B activos | BF16 + MXFP4 | 258,3 GB | mistral-5-ecosystem-open-weight-license | Referencia; KL 0 |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL de 0,159 en Aya y 0,0020 en código frente al original, superior a la de la variante oQ4e (0,103 y 0,0011).
- Requiere oMLX v0.8.7 o posterior para cargar el checkpoint; la model card advierte además que construir oQ3.5h para este modelo necesita un cambio en el planificador de oQ que aún no está fusionado.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other": es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- La longitud de contexto y la lista de idiomas soportados no están publicadas.
- El repositorio tiene 0 descargas y 1 like, por lo que no hay evidencia comunitaria de estabilidad en producción.
- Al ser un formato MLX, el despliegue queda restringido a hardware Apple Silicon; no hay soporte documentado para GPUs NVIDIA u otras plataformas.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Jundot/NemoChonk-Flash-422B-A24B-Preview-oQ3.5h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante oQ4e: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
