# elhenro/Agent-Venus-35BA3B-Heretic-MLX-PLE2bit

## Resumen

Agent-Venus-35BA3B-Heretic-MLX-PLE2bit es una cuantización de 4 bits en formato MLX del modelo pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP, publicada por el usuario elhenro en Hugging Face. El nombre indica un modelo de arquitectura MoE (tag `qwen4_moe`) con un tamaño nominal de 35 000 millones de parámetros en su variante A3B (previsiblemente 3 000 millones activos por token), adaptado para ejecutarse en el framework MLX de Apple Silicon mediante una técnica de cuantización por capas que el autor denomina PLE2bit.

El modelo deriva de una línea de variantes "abliterated"/"uncensored", orientada a eliminar mecanismos de rechazo en la generación de texto conversacional. El repositorio está etiquetado como de acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga, y ocupa 28,8 GB en disco. La ficha se publica el 1 de enero de 2027 y en el momento de la consulta registraba 0 descargas y 0 likes, lo que indica un lanzamiento reciente y sin validación comunitaria todavía.

La relevancia práctica de esta variante es permitir inferencia local de un MoE de 35B en equipos Apple Silicon con memoria unificada, a costa de una cuantización agresiva (4 bits y capas PLE a 2 bits) cuyos efectos sobre calidad aún no están documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`, familia Qwen); número de expertos y detalles de capas no disponibles |
| Parametros totales | ~35B según nomenclatura del repositorio; recuento sin verificar |
| Parametros activos | ~3B según nomenclatura "A3B"; recuento sin verificar |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (oQ4e) sobre el modelo base, con capas PLE cuantizadas a 2 bits |
| Idiomas soportados | No disponible |
| Licencia | mitnc-1.1 (etiquetada también como "other", con restricciones) |
| Formato de pesos | MLX safetensors (requiere el runtime MLX) |
| Tamano del repositorio | 28,8 GB |
| Libreria | MLX |
| Pipeline | text-generation |
| Acceso | Gated (requiere aceptar condiciones) |
| Modelo base | pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP |

## Arquitectura y entrenamiento

El repositorio no incluye model card con detalles de entrenamiento. La información disponible se limita al campo `base_model` y a las etiquetas: se trata de un transformer MoE de la familia Qwen 4, con aproximadamente 35B parámetros totales y una configuración "A3B" que sugiere 3B activos, pero ni el número de expertos, ni el ratio de top-k routing, ni la dimensión de los embeddings están documentados en la información proporcionada. El modelo base tiene la variante Vision-MTP, lo que indica una variante multimodal (visión) con Multi-Token Prediction, aunque estas capacidades no pueden confirmarse tras la recuantización MLX-PLE2bit sin pruebas empíricas.

No se dispone de información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni sobre procesos de RLHF o DPO. La etiqueta `abliterated`/`uncensored` sugiere una modificación posterior al entrenamiento mediante técnicas de abliteración (dirección de rechazo), pero el proceso no está documentado en la información disponible. La innovación técnica destacable del repositorio es la combinación de cuantización 4-bit oQ4e con capas PLE (Probabilistic Layerwise Embedding o similar) a 2 bits, que reduce el tamaño de 35B por debajo de los 30 GB para caber en equipos Apple con memoria unificada razonable.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline text-generation y las etiquetas `conversational`.
- Razonamiento y generación de agentes: el nombre "Agent-Venus" indica orientación a agentes, aunque no hay documentación que verifique tool calling, function calling ni multi-step reasoning en esta variante.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Visión: el modelo base incluye "Vision" en el nombre, pero no se confirma que la recuantización MLX-PLE2bit la preserve.
- Multi-Token Prediction: presente en el nombre del modelo base; no confirmado en esta cuantización.
- Modo sin censura ("uncensored"): la abliteración reduce los rechazos del modelo, con las implicaciones de calidad y seguridad que ello conlleva.
- Capacidades especiales (think mode, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: es el caso de uso principal del repositorio; el formato MLX y la cuantización PLE2bit están diseñados para ejecutar un MoE de 35B en un Mac con memoria unificada de 32-64 GB, permitiendo uso offline sin GPU dedicada.
- Prototipado de agentes conversacionales sin censura: para equipos de investigación que necesitan generar respuestas sin restricciones de negativa en entornos controlados, la versión abliterated elimina rechazos que interrumpen flujos de análisis.
- Evaluación de cuantización agresiva: este repositorio sirve como caso de estudio del impacto de PLE2bit sobre un MoE de 35B; el equipo puede comparar perplejidad y calidad de salida contra el modelo base oQ4e para decidir si la compresión es tolerable.
- Desarrollo de apps macOS/iOS con MLX: el pipeline text-generation y el formato MLX permiten integrar el modelo en aplicaciones nativas de Apple mediante la librería `mlx-lm`, aunque el acceso gated obliga a un paso de autenticación.
- Generación de texto creativo y role-play en local: el carácter conversacional y la ausencia de refusals lo hacen adecuado para asistencia creativa sin filtros, siempre que el usuario asuma la responsabilidad del uso.
- Experimentos de investigación sobre abliteración: comparar los efectos de la abliteración aplicada a un MoE grande frente a modelos densos para estudiar cómo el routing de expertos afecta a la retención de capacidades tras la modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 28,8 GB, con lo que la inferencia weighted en memoria unificada requiere previsiblemente 32 GB o más de RAM, incluyendo overhead de KV cache; para contextos largos se recomienda 48-64 GB.
- GPU recomendadas: Apple Silicon exclusivamente (M1/M2/M3/M4 en versiones Pro, Max o Ultra), dado que el formato MLX no se ejecuta en GPU NVIDIA sin conversión previa.
- GPU de consumo: sí cabe en Apple Silicon de consumo con 32 GB o más de memoria unificada (p. ej., MacBook Pro M3 Max 36 GB, Mac Studio M2 Max 32 GB); no cabe en configuraciones de 16 GB.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX), `mlx_lm.server` para exponer una API compatible con OpenAI, y conversión a GGUF si se desea usar llama.cpp sobre CPU, aunque perdería la ventaja de MLX.
- Latencia y throughput: no disponibles; depende del chip, del tamaño de KV cache y de la longitud de contexto efectiva.
- Acceso: requiere autenticación en Hugging Face (`huggingface-cli login` con token aceptado en la página gated).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Acceso |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Heretic-MLX-PLE2bit | ~35B totales / ~3B activos (sin verificar) | No disponible | mitnc-1.1 | MLX safetensors | Gated |
| pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP (base) | ~35B / ~3B | No disponible | No disponible | oQ4e (no disponible detalle) | No disponible |
| Qwen MoE 30B-A3B (referencia de familia) | ~30B / ~3B | No disponible | Apache 2.0 en algunas variantes | Safetensors, GGUF | Abierto |

No se han encontrado modelos directamente comparables en la información proporcionada; la comparativa se limita al modelo base y a la referencia genérica de la familia Qwen 4 MoE, cuyos datos concretos no están disponibles en la información de la búsqueda.

## Limitaciones y advertencias

- Sesgos: no disponibles; el proceso de abliteración puede alterar el comportamiento y la calidad, pero no hay datos de evaluación.
- Riesgo de alucinación: la cuantización agresiva (PLE2bit) sobre un MoE grande puede degradar la coherencia, especialmente en tareas de razonamiento y código; no hay benchmarks que lo cuantifiquen.
- Contexto: longitud no declarada; no apto para tareas que requieran ventanas largas sin verificación previa.
- Idiomas: no disponibles; el soporte multilingüe no está confirmado.
- Licencia: "mitnc-1.1" y "other" indican restricciones no estándar; conviene leer los términos antes de uso comercial. El acceso gated implica condiciones adicionales aceptadas en HF.
- Modelo "uncensored": es responsable de las salidas el usuario; puede producir contenido inapropiado en producción sin filtros adicionales.
- Confianza baja: el repositorio tiene 0 descargas y 0 likes; no hay validación comunitaria, ni benchmarks, ni model card detallada. La nomenclatura "35BA3B" y "A3B" sugiere un MoE de 35B/3B activos, pero el recuento de parámetros no está verificado.
- Formato MLX: la vinculación a Apple Silicon limita la portabilidad; no funciona en NVIDIA sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/elhenro/Agent-Venus-35BA3B-Heretic-MLX-PLE2bit
- Modelo base: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
