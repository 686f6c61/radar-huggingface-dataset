# linroex/Muse-Glimmer-1.5-30B-INT4-MLX

## Resumen

Muse-Glimmer-1.5-30B-INT4-MLX es una conversión al formato MLX del checkpoint cuantizado INT4 `meta-models/Muse-Glimmer-1.5-30B-INT4`, un modelo multimodal de tipo image-text-to-text de aproximadamente 30.000 millones de parámetros desarrollado por Meta. La conversión la firma el usuario linroex y está orientada a la inferencia en Apple Silicon mediante `mlx-vlm` y oMLX, conservando los códigos de 4 bits entrenados por Meta en lugar de descomprimir y volver a cuantizar.

El modelo cubre la tarea de generación de texto e imagen a texto con un codificador de visión integrado. Su relevancia práctica reside en que permite ejecutar un modelo multimodal de 30B en hardware de Apple con un peso total de 17,38 GB repartido en cuatro shards de safetensors, algo imposible en FP16 en equipos de consumo.

La ficha se basa en la información disponible en la model card de la conversión; los datos sobre entrenamiento, benchmarks y rendimiento no están documentados en ella.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + codificador de visión), 52 capas de atención/MLP en el modelo de lenguaje |
| Parámetros totales | 30B (según el nombre del checkpoint; recuento de parámetros sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 affine (grupo 64 en el LLM, grupo 32 en visión), INT8 affine en módulos concretos de visión, BF16 en tensores no cuantizados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine 4-bit empaquetado en `uint32`, escalas y sesgos en BF16) |

## Arquitectura y entrenamiento

La model card describe la estructura de la conversión, no la del entrenamiento original. El modelo de lenguaje contiene `embed_tokens`, `lm_head` y 52 capas de atención/MLP, con 418 módulos cuantizados en el origen con `fractional_q4` y tamaño de grupo 256. La torre de visión tiene 200 módulos en `int4_affine` (grupo 32) y 100 módulos en `int8_symmetric` (grupo 32); el resto de tensores (normas, gates, `vision_adapter`, `vision_projection`, patch embedder y sesgos de visión) permanecen en BF16 sin cuantizar.

El checkpoint base es producto de un proceso de destilación consciente de la cuantización (QAD, quantization-aware distillation) según los tags y el nombre del repositorio de origen. La conversión MLX preserva bit a bit los códigos de 4 y 8 bits originales, recomputando escalas y sesgos en FP32 y almacenándolos en BF16; las comprobaciones de paridad frente a la fórmula de descompresión FP32 de Meta muestran un error relativo medio de entre 0,09% y 0,86% en módulos muestreados. Se incluye un drafter especulativo DFlash-2 en un repositorio separado para decodificación especulativa.

## Capacidades

- Generación de texto conversacional con modo de razonamiento configurable (`reasoning_effort` en `low`, `medium`, `high`, `xhigh`).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante torre de visión integrada.
- Decodificación especulativa con el drafter DFlash-2 companion.
- Muestreo recomendado por Meta: `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Soporte de tool calling y agentes: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades de audio: no disponible en la información.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo de 30B con visión en un Mac con Apple Silicon usando `mlx-vlm`, aprovechando los 17,38 GB de pesos cuantizados para caber en memoria unificada de 24-32 GB.
- Análisis de documentos con imágenes: extraer información de capturas, diagramas o páginas escaneadas combinando el codificador de visión con la generación de texto, con la cautela de que las imágenes no cuadradas pueden sufrir un muestreo posicional incorrecto en `mlx-vlm` 0.8.5.
- Razonamiento con esfuerzo configurable: ajustar `reasoning_effort` entre `low` y `xhigh` según la tarea, usando niveles bajos para respuestas rápidas y altos para problemas complejos.
- Generación acelerada con decodificación especulativa: emparejar el modelo con el drafter DFlash-2 para reducir la latencia en aplicaciones interactivas.
- Prototipado de pipelines VLM en investigación: validar flujos image-text-to-text en local sin depender de GPUs NVIDIA ni de servicios en la nube.
- Evaluación de cuantización QAD: comparar el comportamiento del checkpoint INT4 de Meta frente a otras cuantizaciones, ya que la conversión conserva los códigos originales sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 17,38 GB (16,18 GiB) en cuatro shards de safetensors; la VRAM o memoria unificada necesaria para inferencia será superior a esa cifra por el estado de activaciones y caché KV, cuyo tamaño exacto no está disponible.
- Hardware objetivo: Apple Silicon (tags `apple-silicon`, `mlx`); no está pensado para GPUs NVIDIA.
- Cabe en equipos Mac con memoria unificada de 24 GB o superior, aunque el margen exacto no está documentado.
- Despliegue mediante `mlx-vlm` (probado con 0.8.5) y oMLX 0.8.7 o superior.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash-2 está soportada pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| linroex/Muse-Glimmer-1.5-30B-INT4-MLX | 30B (sin verificar) | no disponible | MLX safetensors INT4 | Apache 2.0 | Conversión MLX para Apple Silicon |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (sin verificar) | no disponible | safetensors INT4 (origen) | Apache 2.0 | Checkpoint original de Meta |
| seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B (sin verificar) | no disponible | MLX safetensors INT4 | Apache 2.0 | Conversión previa que sirvió de base al conversor |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de otras familias.

## Limitaciones y advertencias

- La torre de visión de `mlx-vlm` 0.8.5 no implementa `use_ij_pos_encoding` de Muse Glimmer 1.5; las imágenes no cuadradas pueden tener un muestreo posicional intercambiado hasta que llegue soporte upstream. La generación de texto no se ve afectada.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o la VRAM a partir del nombre del modelo.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia es Apache 2.0, pero el repositorio incluye un `USAGE_POLICY.md` adicional que conviene revisar antes de un uso comercial.
- La conversión depende de `mlx-vlm` y oMLX; versiones distintas de las probadas pueden no cargar el mapa de cuantización por módulo correctamente.
- El modelo está restringido a Apple Silicon; no es desplegable en vLLM, TGI, llama.cpp ni Ollama en su formato actual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linroex/Muse-Glimmer-1.5-30B-INT4-MLX
- Checkpoint base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter DFlash-2: https://huggingface.co/linroex/Muse-Glimmer-1.5-30B-INT4-assistant-MLX
- Conversión de referencia: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Script de conversión: `convert_glimmer15_mlx.py` (incluido en el repositorio)
- Script de verificación: `verify_mlx_conversion.py` (incluido en el repositorio)
- Checksums: `SHA256SUMS` (incluido en el repositorio)
