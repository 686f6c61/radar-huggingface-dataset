# IteraCompute/DT-OCR-1.0-NVFP4

## Resumen

DT-OCR-1.0-NVFP4 es una version cuantizada en NVFP4 del modelo de vision-lenguaje inclusionAI/DT-OCR-1.0, desarrollado por Ant Group (inclusionAI) y empaquetado por IteraCompute. El modelo base es un VLM de 0,8 B de parametros orientado a OCR de documentos, reconocimiento de tablas y transcripcion de formulas LaTeX, construido sobre la arquitectura Qwen3.5 y liberado bajo licencia Apache 2.0.

La aportacion de este repositorio es una cuantizacion protegida con `compressed-tensors` en formato NVFP4 (W4A16, grupo 16, escalado FP8 E4M3 por bloque mas escala global FP32) que reduce el artefacto de pesos de 1,59 GiB en BF16 a 0,92 GiB, un 41,9 % menos. IteraCompute mantiene en BF16 el codificador visual (`visual.*`), las compuertas recurrentes DeltaNet, los embeddings, el `lm_head` y las normas, y cuantiza 150 matrices lineales del LLM.

Es relevante porque permite ejecutar un modelo OCR de documentos en GPU de borde o portatiles con 2 GB de VRAM, un escenario hasta ahora reservado a modelos de OCR especializados mucho mas limitados, manteniendo la fidelidad de reconstruccion de pesos medida en 20,469 dB de SQNR medio sobre 773 tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con DeltaNet y compuertas recurrentes) adaptada a vision-lenguaje; cuantizacion NVFP4 W4A16 |
| Parametros totales | 0,8 B (modelo base); no disponible desglose verificado en este repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`), W4A16, `E2M1` con escala de bloque FP8 `E4M3` (grupo 16) y escala global FP32; modulos protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`compressed-tensors`, un unico shard de 0,92 GiB) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/DT-OCR-1.0 es un VLM de 0,8 B de parametros construido sobre Qwen3.5, con modulos recurrentes DeltaNet junto a la atencion habitual. Combina un codificador visual (`visual.*`) con un LLM que procesa la salida multimodal para tareas de `image-text-to-text`. Esta variante cuantizada mantiene intactos en BF16 el codificador visual, las compuertas DeltaNet, `embed_tokens`, `lm_head` y las capas de normalizacion (0,66 GiB en total), y solo cuantiza 150 matrices lineales del LLM (0,26 GiB empaquetados).

La cuantizacion emplea dos niveles de escalado: escala de bloque en FP8 E4M3 por cada grupo de 16 elementos y una escala global en FP32, con reconstruccion de pesos verificada frente al revision fijada `0ead0a95d2abedcd4de881472d21a8090984bef4` del upstream mediante SHA256SUMS y comprobacion de ausencia de NaN/Inf. El repo no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; en la informacion disponible estas cifras son no disponibles. Tampoco se documenta innovacion tecnica adicional por parte del cuantizador mas alla del esquema de doble escala y de la proteccion selectiva de modulos.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Analisis de estructura de documentos: segmentacion, orden de lectura y extraccion de contenido.
- Reconocimiento de tablas, con reconstruccion de filas y columnas.
- Reconocimiento de formulas matematicas y transcripcion a LaTeX.
- Generacion de texto conversacional multimodal (`pipeline_tag: image-text-to-text`, tag `conversational`).
- Soporte de ingles y chino.
- Compatible con `transformers` y con `vLLM` mediante `compressed-tensors`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo acepta la imagen del documento y devuelve texto estructurado con tablas, aprovechando que los 0,92 GiB caben en una GPU de 2 GB para procesar lotes en un portatil o nodo de borde.
- Extraccion de tablas de informes financieros: su modulo de reconocimiento de tablas permite convertir capturas o escaneos en filas y columnas reutilizables para pipelines de ETL.
- Conversion de articulos cientificos a Markdown con LaTeX: reconoce formulas y las transcribe a codigo LaTeX, util para ingesta de bibliografia tecnica.
- OCR en dispositivos sin conexion: al requerir solo 2 GB de VRAM, puede desplegarse en un portatil con GPU integrada o en un equipo industrial para digitalizar formularios en planta.
- Procesamiento de documentos multilingues en ingles y chino: cubre flujos mixtos en empresas con proveedores o documentacion en ambos idiomas.
- Automatizacion de archivo documental: el modelo convierte historicos escaneados a texto indexable antes de alimentar un indice de busqueda o un RAG.
- Validacion de formularios en aplicaciones web: la etiqueta `conversational` permite respuestas en formato conversacional para confirmar datos extraidos con el usuario.

## Benchmarks y rendimiento

El modelo no publica resultados de benchmarks de tareas finales en el `model-index` (lista de resultados vacia). La unica metrica comunicada es de fidelidad de reconstruccion de pesos:

| Metrica | Upstream BF16 | DT-OCR-1.0-NVFP4 |
|---|---|---|
| Huella del artefacto | 1,59 GiB | 0,92 GiB (-41,9 %) |
| SQNR medio de reconstruccion | Referencia | 20,469 dB (minimo 20,43 dB, RMSE equivalente 9,47 %) |
| Matrices lineales cuantizadas | No aplica | 150 (0,26 GiB) |
| Modulos protegidos en BF16 | No aplica | 0,66 GiB |

No se han publicado resultados de benchmarks (OmniDocBench, MMLU, HumanEval u otros) en la informacion disponible. El propio autor indica que la exactitud OCR extremo a extremo debe validarse en el runtime de destino.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB de pesos en el formato NVFP4, mas memoria para el codificador visual y la cache de activaciones; una GPU de 2 GB es el objetivo minimo declarado.
- GPU recomendadas: tarjetas Blackwell con soporte W4A16 / Marlin para el camino rapido NVFP4; el upstream BF16 requiere una GPU de 4 GB como minimo.
- Cabe en GPU de consumo: si, en portatiles y GPU de borde con 2 GB o mas; el BF16 original cabe desde 4 GB.
- Opciones de despliegue: `vLLM` con `compressed-tensors`, y `transformers` (el repo es de la libreria `transformers`; no se confirma soporte de llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DT-OCR-1.0-NVFP4 | 0,8 B | no disponible | NVFP4 W4A16, safetensors, 0,92 GiB | Apache 2.0 | Hugging Face |
| inclusionAI/DT-OCR-1.0 (BF16) | 0,8 B | no disponible | BF16, safetensors, 1,59 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/DT-OCR-1.0-MXFP4 | 0,8 B | no disponible | OCP MXFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos para comparar con otros modelos de OCR o VLM de tamano comparable; los tres anteriores son variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta validado.
- El cuantizador no reporta exactitud OCR final: la SQNR de 20,469 dB mide reconstruccion de pesos, no calidad de transcripcion. Es imprescindible evaluar sobre documentos reales (por ejemplo OmniDocBench o un corpus propio) antes de produccion.
- Trabajar en NVFP4 requiere hardware o kernels compatibles (Blackwell W4A16/Marlin); en GPU mas antiguas puede degradarse a rutas no optimizadas o no soportarse.
- Riesgo de alucinacion inherente a modelos generativos de OCR: puede ensamblar texto o formulas no presentes en la imagen, en especial en documentos de baja resolucion.
- Documentos con tablas complejas o formulas manuscritas suelen ser puntos debiles de los OCR de 0,8 B; no hay datos de error por tipo de documento.
- No se han publicado resultados de benchmarks; cualquier afirmacion de rendimiento frente a alternativas carece de respaldo verificable en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: comunidad y soporte nulos.
- La licencia Apache 2.0 permite uso comercial, pero heredada del upstream; conviene revisar los terminos del modelo base.
- La model card incluye enlaces comerciales a la API y al producto de escritorio de IteraCompute: no son requisitos tecnicos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/DT-OCR-1.0-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- Variante MXFP4: https://huggingface.co/IteraCompute/DT-OCR-1.0-MXFP4
- Repositorio del formato compressed-tensors: https://github.com/vllm-project/compressed-tensors
- IteraCompute: https://iteracompute.com/
- Plataforma de modelos: https://iteracompute.com/models/
- Precios: https://iteracompute.com/pricing/
- Documentacion de API: https://iteracompute.com/docs.html
- Enrutamiento automatico: https://iteracompute.com/auto/
- IteraBot: https://iteracompute.com/harness/
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Checksums: https://huggingface.co/IteraCompute/DT-OCR-1.0-NVFP4/blob/main/SHA256SUMS
