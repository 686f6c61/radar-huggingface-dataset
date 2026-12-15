# IteraCompute/Swift-Qwen4-35B-A3B-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-NVFP4 es una versión cuantizada en precisión mixta NVFP4 del modelo multimodal y MoE ukisai/Swift-Qwen4-35B-A3B, publicada por IteraCompute. El modelo base deriva de la familia Qwen4 y combina una arquitectura híbrida con capas Gated DeltaNet (atención lineal) y capas QSA de atención dispersa, junto con una tabla de embeddings por capa (PLE) de 20B parámetros y un codificador de visión. El objetivo de esta variante es reducir el peso residente en GPU de aproximadamente 67,69 GiB (BF16) a 24,57 GiB, permitiendo su ejecución en una única GPU de 32 GB como la RTX 5090.

La cuantización aplica NVFP4 (E2M1, group_size=16) únicamente a los 80 stacks FusedMoE enrutados (40 capas × 256 expertos), manteniendo en BF16 nativo todas las capas sensibles: atención lineal, atención dispersa, routers, expertos compartidos, codificador de visión, embeddings y las 31 tensores de decodificación especulativa MTP. La tabla PLE de 20B parámetros se comprime a FP8-E4M3 (19,07 GiB) y puede residir en RAM o SSD mediante configuración de offload en vLLM.

Es relevante ahora porque demuestra que un modelo MoE multimodal de 56,8B parámetros totales con modo de razonamiento eficiente puede desplegarse en hardware de consumo de gama alta (RTX 5090) con fidelidad de pesos medida (SQNR medio de 20,476 dB), bajo licencia Apache-2.0 y con artefactos de verificación reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (híbrida: 30 capas Gated DeltaNet + 10 capas QSA sparse attention, MoE con 256 expertos enrutados por capa y expertos compartidos) |
| Parametros totales | 56,8B (35B backbone MoE + 20B tabla PLE + 2B MTP + codificador de visión) |
| Parametros activos | 3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (group_size=16) en FusedMoE enrutados; FP8-E4M3 en tabla PLE; BF16 nativo en el resto de subsistemas |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, w4a16) |
| Tamano del repo | 46,9 GB en disco (43,64 GiB reportados en la model card) |
| Libreria de inferencia | vLLM |

## Arquitectura y entrenamiento

El modelo base ukisai/Swift-Qwen4-35B-A3B utiliza una arquitectura híbrida que alterna 30 capas Gated DeltaNet (atención lineal recurrente) con 10 capas de QSA sparse attention más un Indexer, lo que permite gestionar contexto largo con menor coste computacional. Sobre el backbone MoE de 35B parámetros (con 256 expertos enrutados por capa y expertos compartidos) se añade una tabla PLE de 20B parámetros para embeddings n-gram por capa, un codificador de visión de 333 tensores y 31 tensores MTP para decodificación especulativa.

El modelo base incorpora un modo de razonamiento eficiente ("efficient-thinking") que reduce la mediana de tokens de pensamiento en un 54,2% (media -48,2%) respecto a Qwen4-35B-A3B, con mejoras de +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench. La cuantización NVFP4 de IteraCompute se aplica exclusivamente a los 80 stacks FusedMoE 3D (40 capas × 256 expertos × gate_up_proj y down_proj = 20.480 slices de experto) con escalas por bloque FP8-E4M3 y weight_global_scale FP32 por experto. El resto del modelo permanece en BF16 byte a byte, incluyendo las etiquetas think del modo de razonamiento. No se dispone de datos sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (etiquetas think) que reduce el consumo de tokens intermedios.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de visión integrado.
- Generación de código y tareas de ingeniería, con mejoras reportadas en LiveCodeBench y Terminal-Bench 2.1 sobre el modelo base Qwen4-35B-A3B.
- Razonamiento multi-paso y uso en agentes, respaldado por decodificación especulativa MTP.
- Soporte multilingüe con foco en inglés y chino, y cobertura multilingüe general.
- Capacidad de ejecución en una sola GPU de 32 GB gracias a la cuantización NVFP4 y al offload de la tabla PLE a RAM/SSD.
- Compatibilidad con vLLM y el formato compressed-tensors para despliegue en producción.

## Casos de uso

- Asistente multimodal en estación de trabajo local: el modelo puede procesar imágenes y texto en una RTX 5090 de 32 GB, manteniendo la tabla PLE en RAM del sistema, lo que permite prototipar aplicaciones de visión y lenguaje sin infraestructura cloud.
- Generación de código en pipelines de desarrollo: su rendimiento en LiveCodeBench y Terminal-Bench 2.1 lo hace adecuado para tareas de autocompletado, generación de tests y resolución de problemas de terminal en entornos de CI/CD.
- Agentes autónomos con razonamiento eficiente: el modo de pensamiento reducido (-54,2% de tokens medianos) disminuye el coste por tarea en flujos multi-paso donde el presupuesto de tokens es crítico.
- Atención al cliente multilingüe: el soporte de inglés, chino y otros idiomas permite desplegar un único modelo para interacciones multi-turno en mercados internacionales.
- Análisis de documentos con imágenes: la combinación de codificador de visión y contexto gestionado por capas DeltaNet permite extraer información de capturas, diagramas y documentos escaneados.
- Investigación en cuantización de precisión ultrabaja: el artefacto incluye SQNR medido, SHA256SUMS y scripts de verificación, lo que lo convierte en una referencia reproducible para estudiar la fidelidad de NVFP4 en MoE.
- Despliegue en clústeres con A100 de 40 GB: la reducción a 24,57 GiB de pesos en GPU facilita servir el modelo en GPUs de gama数据中心 con menos memoria que la versión BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos de esta versión cuantizada en la información disponible. La model card reporta métricas del modelo base ukisai/Swift-Qwen4-35B-A3B frente a Qwen4-35B-A3B:

| Metrica | Swift-Qwen4-35B-A3B vs Qwen4-35B-A3B |
|---|---|
| Tokens de pensamiento (mediana) | -54,2% |
| Tokens de pensamiento (media) | -48,2% |
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |

Para la cuantización se reporta una fidelidad de pesos medida: SQNR medio de 20,476 dB (mínimo 20,41 dB) y RMSE de aproximadamente 9,47% en los expertos FusedMoE.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de pesos residentes en GPU con la tabla PLE (19,07 GiB en FP8) descargada a RAM o SSD mediante `--engram-config '{"disk_offload":true}'` en vLLM.
- GPU recomendadas: 1× RTX 5090 (32 GB) o 1× A100 (40 GB). Para la versión BF16 equivalente se requieren ~67,69 GiB en GPU (1× 96 GB o 2× 48/80 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; no en GPUs de 24 GB sin offload adicional de la tabla PLE.
- Opciones de despliegue: vLLM con soporte compressed-tensors y configuración de offload para PLE. No se mencionan otros motores (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: RAM del sistema o NVMe SSD con al menos ~19 GiB libres para alojar la tabla PLE; el repo completo ocupa 43,64 GiB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Memoria GPU |
|---|---|---|---|---|---|
| IteraCompute/Swift-Qwen4-35B-A3B-NVFP4 | 56,8B totales (3B activos) | no disponible | NVFP4 + FP8 PLE | Apache-2.0 | 24,57 GiB |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 56,8B totales (3B activos) | no disponible | BF16 | Apache-2.0 | ~67,69 GiB |
| Qwen4-35B-A3B | ~35B (3B activos) | no disponible | BF16 | no disponible | no disponible |
| IteraCompute/Swift-Qwen4-35B-A3B-MXFP4 | 56,8B totales (3B activos) | no disponible | MXFP4 + FP8 PLE | Apache-2.0 | no disponible |

La ventaja diferencial de esta variante frente al modelo base BF16 es la reducción de memoria GPU (-63,7% en pesos residentes) con una fidelidad de cuantización medida. Frente a la variante MXFP4 hermana, NVFP4 está orientada a GPUs Blackwell (RTX 5090) con escalas FP8 por bloque, mientras que MXFP4 ofrece una alternativa para hardware que soporte ese formato.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce un error de cuantización medido (RMSE ≈ 9,47% en expertos MoE); aunque los subsistemas sensibles permanecen en BF16, el rendimiento en tareas que dependen de los expertos enrutados puede degradarse respecto al modelo BF16.
- El modelo base es un derivado de Qwen4 con licencia Apache-2.0, pero no se detallan en la información disponible las condiciones de uso comercial más allá de la licencia declarada.
- La longitud de contexto no está especificada; las capas DeltaNet y QSA están diseñadas para contexto largo, pero no hay cifra publicada.
- El soporte multilingüe se centra en inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos generativos; no se reportan evaluaciones de seguridad o sesgo en la información disponible.
- El despliegue requiere vLLM con soporte específico de compressed-tensors y configuración de offload para la tabla PLE; no se garantiza compatibilidad con otros motores de inferencia.
- El recuento de parámetros no está verificado por Hugging Face y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Swift-Qwen4-35B-A3B-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
