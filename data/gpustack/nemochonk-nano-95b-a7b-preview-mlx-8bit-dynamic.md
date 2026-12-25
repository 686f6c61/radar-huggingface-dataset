# gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-8bit-dynamic

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-8bit-dynamic es una cuantización de precisión mixta en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por gpustack. El checkpoint original pertenece a la familia `mistral_large5` y combina una torre de visión con un transformer de mezcla de expertos (MoE) de ~95B de parámetros totales y ~7B activos, orientado a tareas image-text-to-text y conversacionales.

La versión de gpustack aplica cuantización dinámica affine de 8 bits (`group_size = 64`, método RTN) sobre la mayoría de proyecciones, mantiene en BF16 la torre de visión, las normas, embeddings y routers MoE, y comprime selectivamente las proyecciones `w1`/`w2` a MXFP4 de 4 bits con grupo 32. El resultado pesa ~55,83 GiB repartidos en 4 shards, lo que permite ejecutar un modelo de ~95B en Apple Silicon con memoria unificada.

Es relevante porque demuestra una estrategia de cuantización híbrida específica para hardware Apple (Metal/Metal 4) donde los parámetros críticos de enrutamiento y visión permanecen en alta precisión y solo se comprimen las matrices con mayor tolerancia al error. El pipeline es `image-text-to-text`, la librería es `mlx` y se recomienda su uso con el motor Genie.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`mistral_large5`), con torre de visión; perfil híbrido con componentes recurrentes (`A_log`, `dt_bias`, `conv1d`) |
| Parámetros totales | ~95B (según el nombre del checkpoint; no verificado) |
| Parámetros activos | ~7B (según el nombre del checkpoint; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit dinámico `Q8G64` (group_size 64, affine, RTN); 4-bit OCP MXFP4 `G32` en `w1`/`w2`; BF16 en `lm_head`, `embed_tokens`, visión, normas, routers y parámetros residuales |
| Idiomas soportados | no disponible |
| Licencia | other (ver `LICENSE.md` del repo y la licencia del modelo base) |
| Formato de pesos | safetensors (MLX, cabeceras alineadas a 64 bytes), 4 shards, ~55,83 GiB |

## Arquitectura y entrenamiento

El checkpoint base `mistral_large5` es un modelo multimodal de tipo MoE con torre de visión acoplada. El nombre indica 95B de parámetros totales y 7B activos por token, lo que implica enrutamiento disperso. La presencia de tensores `A_log`, `dt_bias` y `conv1d` en la lista de módulos preservados sugiere componentes de estado recurrente o convolucional junto a las capas de atención y MoE, aunque la información disponible no detalla el diagrama completo de capas.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset, fases de RLHF/DPO ni innovaciones de decodificación. Lo documentado es exclusivamente el proceso de cuantización: empaquetado affine estándar de MLX con `group_size = 64` y método RTN, 58 overrides de módulos a MXFP4 (`w1`, `w2`), 2 overrides a BF16 (`lm_head`, `embed_tokens`) y overrides de precisión por módulo registrados en `config.json`. La torre de visión (`vision_tower.*`) se conserva íntegramente en BF16 para no degradar la calidad multimodal.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y generación de código en el modelo base (capacidad heredada de `mistral_large5`; rendimiento no disponible).
- Enrutamiento MoE con ~7B parámetros activos, lo que reduce el coste por token frente a un modelo denso de 95B.
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Ejecución nativa en Apple Silicon vía MLX y el motor Genie (kernels Metal/Metal 4, caché de prefijo radix zero-copy, dimensionado automático de contexto en memoria unificada).
- Inferencia con precisión mixta: visión en BF16, proyecciones principales en 8-bit, `w1`/`w2` en MXFP4.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo de ~95B con entrada de imagen y texto en un Mac Apple Silicon con memoria unificada suficiente (~56 GiB de pesos), usando `genie serve` como servidor local para un asistente que describe capturas o documentos escaneados sin salir del equipo.
- Análisis de capturas y diagramas técnicos: la torre de visión en BF16 conserva calidad de codificación de imagen, útil para extraer texto de diagramas de arquitectura o revisar errores en pantallas de terminal.
- Generación de código asistida por contexto visual: a partir de una captura de un error de IDE o de un fragmento de código, el modelo puede razonar sobre la imagen y proponer un parche, aprovechando el bajo coste por token del enrutamiento MoE.
- Prototipado de modelos MoE en investigación: el checkpoint permite estudiar cuantización mixta (BF16 + Q8G64 + MXFP4) y medir el impacto de cada nivel de precisión sobre calidad y latencia en hardware Apple.
- Servicio conversacional de baja concurrencia en equipos de desarrollo: con `genie start` y `genie ps`, exponer un endpoint local para consultas internas de documentación técnica con imágenes adjuntas.
- Evaluación de despliegue MLX frente a GGUF/vLLM: usar este checkpoint como referencia para comparar rendimiento de kernels Metal (Genie) frente a otras rutas de inferencia en el mismo modelo base cuantizado.
- Integración en pipelines de CI con prompts de diagnóstico: invocar `genie generate` de forma no interactiva para analizar artefactos visuales generados por tests (gráficas, capturas) y resumir anomalías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Espacio en disco: ~60,0 GB de tamaño de repo; ~55,83 GiB de pesos en 4 shards safetensors.
- VRAM/memoria: al ser MLX, operar en memoria unificada de Apple Silicon; con los pesos en ~55,83 GiB, un Mac con 64 GB unificados apenas deja margen para contexto y caché KV, así que en la práctica se recomienda 96 GB o 128 GB para uso cómodo (estimación, no dato del autor).
- GPU recomendadas: Apple Silicon (M-series) con Metal 4; el uso de `genie` requiere macOS 14.0+ (recomendado macOS 26.0+) y Node.js 18+ para instalar el binario.
- GPUs CUDA (A100, H100, RTX 4090): el checkpoint es MLX y está orientado a Apple Silicon; no hay información de ejecución en CUDA. Con ~56 GiB de pesos, una RTX 4090 (24 GB) no es viable sin el formato MLX adaptado y cuantización adicional.
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`), instalable con `npm install -g --ignore-scripts @gpustack/genie`; también la librería `mlx` y `mlx-vlm` del ecosistema Apple.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-8bit-dynamic | ~95B / ~7B | no disponible | 8-bit dinámico + MXFP4 + BF16 (mixta) | other | MLX / Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B / ~7B | no disponible | BF16 original | other | general |
| Otras versiones cuantizadas MLX de la misma familia | no disponible | no disponible | no disponible | no disponible | MLX |
| Alternativas GGUF de modelos MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible | llama.cpp / Ollama |

La comparación se limita al checkpoint base, disponible también en BF16: este derivado reduce el peso a ~55,83 GiB y mantiene visión y routers en alta precisión, a cambio de especializarse en MLX/Genie. Para el resto de alternativas no hay datos de referencia en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `other`: hay que revisar `LICENSE.md` en el repo tanto de esta cuantización como del modelo original antes de cualquier uso comercial.
- Es una cuantización mixta no estándar: la combinación de 8-bit, MXFP4 y BF16 puede introducir degradaciones de calidad distintas a las de una cuantización homogénea; no hay benchmarks que las cuantifiquen.
- El checkpoint está fijado a MLX y Apple Silicon (kernels Metal); no es portable directamente a CUDA sin un formato alternativo.
- El tamaño de repo de 60 GB y los ~55,83 GiB de pesos requieren equipos con mucha memoria unificada; en máquinas de 64 GB el contexto disponible será muy reducido.
- El modelo es *Preview*: no se garantiza estabilidad de la API, del esquema de pesos ni del formato de configuración.
- La model card no documenta idiomas soportados, longitud de contexto, ni datos de entrenamiento; cualquier afirmación sobre cobertura multilingüe debe verificarse con el modelo base.
- Riesgo de alucinación y sesgos: no hay información específica del autor; se asume el comportamiento típico de un modelo multimodal de tipo MoE de este tamaño.
- El campo de idiomas listado por Hugging Face aparece vacío; no asumas soporte de idiomas sin comprobación empírica.
- El checkpoint no ha generado tracción en el Hub (0 descargas, 0 likes) y se publicó el 25 de diciembre de 2026: conviene validar su calidad antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-8bit-dynamic
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Genie (gpustack): https://github.com/gpustack/genie
- Licencia del repositorio: https://huggingface.co/gpustack/NemoChonk-Nano-95B-A7B-Preview-MLX-8bit-dynamic/blob/main/LICENSE.md
