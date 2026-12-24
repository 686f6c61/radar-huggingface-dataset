# haiping/Qwen4-velox

## Resumen

Qwen4-velox es un artefacto de cuantización y empaquetado del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B) preparado por el usuario haiping para el motor de inferencia velox. No es un modelo nuevo: redistribuye los pesos del modelo base en el formato propietario `.vi` v1 de velox, con cuantizaciones mixtas (NVFP4 para expertos enrutados y torre de visión, FP8 para la mayoría de matrices de atención, NF4 para la tabla de embeddings n-gram) y con dos borradores (*drafters*) de decodificación especulativa (DSpine2 y DFlash2) más una torre de visión cuantizada.

El objetivo es servir Qwen4-35B-A3B con entrada de imagen en tarjetas de consumo: según la model card, en una RTX 5090 de 24 GB se ejecutan dos contextos de 64K tokens con imágenes, manteniendo en RAM del sistema los expertos que no caben en VRAM. La relevancia de este repositorio es doble: demuestra técnicas de cuantización agresiva (NVFP4/NF4) para modelos MoE grandes y muestra un formato de artefacto de inferencia cerrado al motor velox, lo que restringe su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal y atención dispersa (QSA), torre de visión de 27 capas y tabla de embeddings n-gram por capa (PLE) |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 64K tokens por contexto (se ejecutan dos contextos simultáneos en 24 GB según la model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, torre de visión, borradores), FP8 (embeddings, cabezal de salida, proyecciones de atención y atención lineal, experto compartido), NF4 (tabla n-gram), bf16 (router, normas, proyecciones n-gram), q6 (patch embedding) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.vi` v1 (formato propietario de velox); no compatible con llama.cpp ni NInfer |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos, que incorpora atención lineal, atención dispersa (QSA, *sparse attention*), conexiones hiper-conexión, un experto compartido y una tabla de embeddings n-gram por capa (PLE) además de un cabezal MTP (*multi-token prediction*). La torre de visión tiene 27 capas y un *merger* multimodal; su anchura MLP original es 4304, que se rellena con ceros hasta 4352 para cumplir la restricción de NVFP4 de anchuras múltiplo de 128 (el relleno no altera la salida porque GELU(0) = 0).

Este repositorio no entrena el modelo: deriva de neroued/Qwen4-35B-A3B-NInfer (Apache 2.0) para los pesos de texto, de `mmproj-Qwen4-35B-A3B-BF16.gguf` para la torre de visión y de tencent/Qwen4-35B-A3B-DSpine2-b8 para el borrador DSpine2. La cuantización se realizó con las herramientas de velox (`velox vision-requant --format nvfp4`, `velox import-dspine2 --nvfp4 true`, `velox import-qwen4-gguf`). El borrador DSpine2 propone bloques de 8 tokens (el token elegido por el objetivo más 7 propuestas) leyendo el estado interno del modelo objetivo (filas ocultas de las capas 20, 24, 28, 32 y 36, caché KV de QSA, estados de atención lineal y embeddings/cabezal del objetivo) en lugar de mantener su propio contexto. El borrador DFlash2 proviene de dari-ai/Qwen4-35B-A3B-DFlash2-Agent y se ofrece en dos variantes (v2 con todas las matrices en NVFP4 y v1 solo con el MLP en NVFP4). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Procesamiento de imágenes mediante torre de visión de 27 capas cuantizada a NVFP4, con configuraciones de preprocesado incluidas como recursos.
- Decodificación especulativa con dos borradores alternativos: DSpine2 (por defecto, bloques de 8 tokens, 0,42 GB de VRAM) y DFlash2 (v1 y v2).
- Cabezal MTP (*multi-token prediction*) incluido en el componente `text`.
- Tabla de embeddings n-gram (PLE) cuantizada a NF4 y mantenida en memoria fijada del host, no en VRAM.
- Soporte de contexto largo: dos contextos de 64K tokens simultáneos en una RTX 5090 de 24 GB.
- Soporte de *tool calling*, agentes y razonamiento multi-paso: no disponible en la información proporcionada (aunque el modelo base Qwen4-35B-A3B y el borrador DFlash2-Agent sugieren capacidades de agente, la model card no las detalla).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: servir Qwen4-35B-A3B con entrada de imagen en una RTX 5090 de 24 GB, manteniendo los expertos que no caben en VRAM en RAM del sistema y los más usados en VRAM. Es el caso de uso principal declarado por el autor.
- Asistentes de chat con contexto largo: dos contextos de 64K tokens simultáneos permiten atender dos sesiones de usuario en paralelo con historial extenso y documentos adjuntos.
- Análisis de documentos con imágenes: la torre de visión NVFP4 permite pasar capturas, diagramas o páginas escaneadas junto con texto, adecuado para extracción de información estructurada.
- Aceleración de la generación con decodificación especulativa: el borrador DSpine2 (0,42 GB de VRAM) propone bloques de 8 tokens leyendo el estado del objetivo, lo que reduce el coste por token en despliegues interactivos.
- Despliegue en estaciones de trabajo con RTX PRO 6000 o RTX 4090: velox ofrece ramas de hardware específicas (`rtx-4090`, `rtx-pro-6000`, `rtx-5090-32g`, `rtx-5060-ti`) para adaptar el reparto de VRAM y RAM.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible de cuantización mixta NVFP4/FP8/NF4 sobre un MoE de 35B, útil para investigadores que comparan esquemas de cuantización.
- Integración en pipelines de agentes: el borrador DFlash2 proviene de un modelo orientado a agentes (DFlash2-Agent); aunque la model card no detalla el soporte de *tool calling*, el artefacto está pensado para servir el modelo base en ese tipo de flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos de texto ocupan 21,79 GB en NVFP4/FP8/bf16 (18,1 GB de expertos enrutados en NVFP4, 2,8 GB en FP8, 0,1 GB en bf16); la torre de visión, 0,26 GB; el borrador DSpine2, 0,42 GB de VRAM; el borrador DFlash2 v2, 0,22 GB, y el v1, 0,52 GB. La tabla n-gram (11,70 GB en seis ficheros) se mantiene en memoria fijada del host, no en VRAM. El repositorio completo ocupa 69,4 GB.
- GPU recomendadas: el autor menciona ramas de velox para RTX 5090 (24 GB y 32 GB), RTX 4090, RTX 5060 Ti y RTX PRO 6000. En una RTX 5090 de 24 GB se ejecutan dos contextos de 64K con imágenes, con los expertos no residentes en RAM del sistema.
- Cabe en GPU de consumo: sí, en RTX 5090 de 24 GB (caso validado por el autor) y en las demás tarjetas con rama de velox; el reparto VRAM/RAM es gestionado por el motor.
- Opciones de despliegue: exclusivamente velox (repositorio Oceania2018/velox-inferer, rama `rtx-5090-24g` y equivalentes). llama.cpp y NInfer no pueden leer ficheros `.vi`. La carga del borrador requiere `--draft-artifact` y una compilación con soporte DSpine2 (PR #271 de velox-inferer y sincronizaciones posteriores de las ramas de hardware).
- Latencia y throughput: no disponible. La model card no publica cifras de tokens por segundo ni de aceptación de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haiping/Qwen4-velox | 35B totales, 3B activos | 64K por contexto (dos en 24 GB) | `.vi` v1, solo velox | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | Pesos originales del modelo base | no disponible | Hugging Face (modelo base) |
| neroued/Qwen4-35B-A3B-NInfer | 35B totales, 3B activos | no disponible | Formato NInfer | Apache 2.0 | Hugging Face (fuente de los pesos de texto) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, 3B activos | no disponible | GGUF | no disponible | Hugging Face (fuente citada como base) |
| tencent/Qwen4-35B-A3B-DSpine2-b8 | Borrador de 0,6B | no aplica | Formato propio de DSpine2 | Apache 2.0 | Hugging Face (fuente del borrador) |

La comparativa relevante es frente al modelo base y a sus variantes de cuantización: Qwen4-velox no cambia la arquitectura ni el rendimiento del modelo, sino el formato y el motor de ejecución. Frente a las variantes GGUF (ISTA-DASLab), que son legibles por llama.cpp, este repositorio sacrifica portabilidad a cambio de cuantización NVFP4/NF4 y decodificación especulativa integrada en velox.

## Limitaciones y advertencias

- Formato propietario: solo velox puede leer los ficheros `.vi`; llama.cpp y NInfer no son compatibles. Esto limita la portabilidad y la integración en infraestructuras existentes.
- Dependencia de una rama de hardware concreta de velox (`rtx-5090-24g`, `rtx-4090`, etc.) y de una compilación con soporte DSpine2 (PR #271 y sincronizaciones posteriores) para usar el borrador por defecto.
- Los expertos no caben íntegros en 24 GB de VRAM: parte de ellos reside en RAM del sistema, lo que introduce latencia dependiente del ancho de banda de la memoria del host y del intercambio entre RAM y VRAM.
- La tabla n-gram ocupa 11,70 GB en memoria fijada del host, un requisito de RAM adicional que debe tenerse en cuenta en el dimensionamiento del servidor.
- La cuantización NVFP4 de los expertos y de la torre de visión, y NF4 de la tabla n-gram, introduce pérdida de precisión respecto a los pesos bf16 originales; no se han publicado evaluaciones de esa degradación.
- La torre de visión rellena con ceros la anchura MLP de 4304 a 4352; aunque el autor argumenta que GELU(0) = 0 no altera la salida, es un cambio estructural respecto al modelo original.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponible; la model card no documenta cobertura lingüística.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- La model card está truncada en la sección de comparación de DSpine2, por lo que no se dispone de las cifras de aceptación o aceleración del borrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/Qwen4-velox
- Motor velox: https://github.com/Oceania2018/velox-inferer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de los pesos de texto: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Variante GGUF citada: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Borrador DFlash2: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
- Borrador DSpine2: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
