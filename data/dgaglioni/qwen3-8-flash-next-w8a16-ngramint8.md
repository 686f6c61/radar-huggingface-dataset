# dgaglioni/Qwen3.8-Flash-Next-W8A16-NGramINT8

## Resumen

Qwen3.8-Flash-Next-W8A16-NGramINT8 es una cuantización de precisión mixta del modelo multimodal Qwen3.8-Flash-Next (Qwen), publicada por el usuario dgaglioni. El checkpoint reduce el peso original en BF16 de 360 GB a aproximadamente 173 GB (un 52 %) aplicando pesos INT8 simétricos group-128 con activaciones de 16 bits (W8A16) y una tabla de embeddings n-grama PLE cuantizada por fila a INT8, todo sin emplear FP8 ni FP4 en ningún componente.

La relevancia del modelo está en que permite ejecutar el base multimodal (MoE de 512 expertos con top-10 y 48 capas) en rigs de consumo de 2 a 4 GPUs de 24 GB (48 a 96 GB de VRAM) mediante el motor QEngine. Según la model card, en una configuración 4× RTX 3090 alcanza 202,6 tok/s en decodificación narrativa y hasta 260,9 tok/s en código, con una divergencia KL de 0,03556 frente a BF16 (92,69 % de acuerdo top-1), entre 3,2 y 3,5 veces mejor que cuantizaciones de 4 y 3 bits como W4A16-AutoRound o EXL3.

Es un artefacto de nicho: depende de un motor no estándar (QEngine, `qfn-int8-v2`) que no cargan vLLM, SGLang ni Transformers de serie. Su interés es para desarrolladores que necesiten el modelo base en hardware de consumo con contexto de hasta 1M tokens (extensible a 2M–4M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet + 12 capas Qwen Sparse Attention (QSA), 48 capas totales; incluye drafter MTP de 1 capa y ViT de 27 capas (333 tensores BF16) |
| Parametros totales | No disponible de forma explícita (base BF16 de 360 GB; MoE de 512 expertos con top-10) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M por defecto; 2M–4M verificado mediante `--max-ctx 2M\|4M` |
| Tipos de cuantizacion | W8A16: INT8 simétrico group-128 con escalas BF16 y búsqueda de clip-ratio L2.4; tabla n-grama PLE INT8 simétrico por fila; KV cache QSA INT8 simétrico por (fila, cabeza) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiqueta `other`) |
| Formato de pesos | safetensors con esquema propietario `qfn-int8-v2` (`model-00001-of-00007.safetensors`, `model_mtp.safetensors`, `ngram_int8.safetensors`) + `qfn-int8-manifest.json` |

## Arquitectura y entrenamiento

El modelo base combina 36 capas de Gated DeltaNet con 12 capas de Qwen Sparse Attention, una mezcla de estado recurrente y atención dispersa diseñada para escalar a contextos de un millón de tokens. El bloque MoE tiene 512 expertos con top-10 activos. A la arquitectura multimodal se le suma un ViT de 27 capas (todos sus tensores se conservan en BF16) y un drafter MTP de una capa con 11 matrices cuantizadas para decodificación especulativa.

La cuantización se aplica a 398 matrices cuantificadas más embeddings, `lm_head`, routers, normas y proyecciones pequeñas de DeltaNet; algunas partes del trunk se mantienen en BF16. La tabla PLE n-grama de 320 001 446 filas (más 90 de relleno) pasa de ~103 GB a 48,3 GiB con un error relativo medio del 0,655 % y máximo del 1,131 %. No se dispone de información sobre datos de entrenamiento, número de tokens ni fases de RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto multilingüe: el modelo base es conversacional y admite varios idiomas; la lista concreta de idiomas no está disponible.
- Entrada multimodal de imagen y texto (`image-text-to-text`), con ViT de 27 capas para tareas de visión.
- Razonamiento de largo alcance: contextos de 1M tokens por defecto y hasta 4M con configuración explícita, útil para documentos extensos.
- Generación de código: la model card reporta 248,3–260,9 tok/s en decodificación de código (pico 278,68 tok/s).
- Decodificación especulativa mediante el drafter MTP incluido.
- Modo agente y tool calling: no se documenta explícitamente en la model card; no disponible.
- Etiquetas think (modo de razonamiento extendido): no se mencionan en la documentación disponible.
- Soporte de KV cache cuantizada INT8 en capas QSA, con streaming a RAM del host para contextos extremos.

## Casos de uso

- **Análisis de documentos muy extensos**: con 1M tokens de contexto (2M–4M configurables) y una degradación de rendimiento mínima (197,9 tok/s a 952K), el modelo puede procesar libros completos, expedientes judiciales o repositorios enteros en una sola pasada.
- **Razonamiento sobre imágenes en flujo conversacional**: el ViT integrado permite diálogos multi-turno con entrada de imagen y texto, adecuado para asistentes de análisis documental con capturas, gráficos o fotos.
- **Generación de código en producción**: los 248–261 tok/s en decodificación de código y el drafter MTP especulativo hacen viable integrarlo en flujos de autocompletado o revisión de código, siempre que se acepte la dependencia de QEngine.
- **Investigación en cuantización**: al publicar la receta completa (clip-ratio L2.4, group-128, tabla n-grama INT8) y métricas de KL frente a BF16, sirve como referencia para estudiar cuantización W8A16 en MoE multimodales.
- **Despliegue en hardware de consumo**: laboratorios o desarrolladores con 2–4 GPUs de 24 GB (por ejemplo, 4× RTX 3090) pueden ejecutar el base de 360 GB sin recurrir a infraestructura de centro de datos.
- **Sistemas de agentes con memoria de largo plazo**: la combinación de contexto de millón de tokens y KV cache cuantizada a 1040 B por token y capa QSA reduce el coste de memoria de conversaciones y sesiones prolongadas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| KL macro frente a BF16 | 0,03556 | 7 dominios, 3187 posiciones, dataset `jyohukuchan/qwen38-flash-next-bf16-logits` |
| Acuerdo top-1 con BF16 | 92,69 % | Mismo conjunto de evaluación |
| KL W4A16-AutoRound | 0,114 | Referencia de 4 bits |
| KL EXL3 3,05 bpw | 0,12633 | Referencia de 3 bits |
| Decodificación narrativa | 202,61 tok/s (pico 207,11) | 4× RTX 3090, QEngine v2.7.0 |
| Decodificación de código | 248,3–260,9 tok/s (pico 278,68) | 4× RTX 3090 |
| Decodificación a 90K de contexto | 235,2 tok/s | 4× RTX 3090 |
| Decodificación a 952K de contexto | 197,9 tok/s | 4× RTX 3090, 0 B de swap |
| Reducción de huella en disco/VRAM | 360 GB → ~173 GB | Integración completa con n-grama, MTP y ViT |

No hay resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden fidelidad frente a BF16 y velocidad de inferencia, no calidad de tarea.

## Requisitos de hardware

- **VRAM**: ~173 GB de peso completo en disco; en ejecución, repartidos entre 2–4 GPUs de 24 GB (48–96 GB de VRAM total) con offload de expertos fríos a CPU y streaming de KV a RAM del host.
- **GPU recomendadas**: el autor reporta funcionamiento probado en 4× RTX 3090 (sm_86) por PCIe Gen4 sin P2P. Las binarias CUDA cubren sm_80, sm_86, sm_89, sm_90 y sm_120, por lo que también son compatibles A100, RTX 4090, H100 y Blackwell.
- **Consumer GPU**: sí, en configuraciones de 2 a 4 tarjetas de 24 GB. No cabe en una sola GPU de 24 GB.
- **Motor de despliegue**: exclusivamente QEngine (fork `dgaglioni/QEngine` en rama `main`, basado en v2.7.0). No es compatible de serie con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- **Paralelismo**: TP=2..4, PP y PP×TP hasta 16 GPUs.
- **Latencia y throughput**: según la model card, 202,61 tok/s narrativa y 248–261 tok/s en código en 4× RTX 3090; caída moderada a 197,9 tok/s en contexto de 952K.
- **Extras**: `--kv-ram 1` activa KV cache en RAM del host (pool de 4M tokens); `FLASH_KV_DEV_ROWS=262144` acota la caché en GPU; el ViT puede cargarse bajo demanda (`QE_VISION_ONDEMAND=1`).

## Comparativa con modelos similares

| Modelo | Precision | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (base, BF16) | BF16 | 360 GB | 1M (2M–4M con flags) | qwen-community-1.0 | Hugging Face, necesita >180 GB de VRAM o offload agresivo |
| Qwen3.8-Flash-Next W4A16-AutoRound | INT4 pesos / 16b act. | No disponible (inferior a 173 GB) | No disponible | qwen-community-1.0 (heredada) | Probablemente no publicado como checkpoint aparte; KL 0,114 frente a 0,03556 |
| Qwen3.8-Flash-Next EXL3 3,05 bpw | ~3 bits | No disponible | No disponible | qwen-community-1.0 (heredada) | No disponible; KL 0,12633 |
| Qwen3.8-Flash-Next-W8A16-NGramINT8 | INT8 pesos / 16b act. + n-grama INT8 | ~173 GB | 1M–4M | qwen-community-1.0 | Hugging Face, requiere QEngine |

La comparativa en calidad la da la divergencia KL frente a BF16: el W8A16 queda entre 3,2 y 3,5 veces por debajo de W4A16-AutoRound y EXL3, a costa de un mayor tamaño (173 GB frente a los checkpoints de 3 y 4 bits, cuyo tamaño exacto no se documenta).

## Limitaciones y advertencias

- **Compatibilidad restringida**: no se carga con vLLM, SGLang ni Transformers; exige QEngine con `qfn-int8-v2` y la librería `libqflash_w8.so`. Esto limita la portabilidad y el soporte comunitario.
- **Licencia**: hereda `qwen-community-1.0`, que impone condiciones adicionales sobre el uso comercial; hay que revisar `LICENSE` antes de producción.
- **Sesgos y alucinaciones**: no se documentan evaluaciones de sesgo ni de tasas de alucinación; al ser una cuantización, puede introducir deriva adicional en tareas generativas frente a BF16.
- **Idiomas**: la lista de idiomas soportados no está publicada; no se puede garantizar calidad en castellano.
- **Hardware mínimo**: no cabe en una sola GPU de consumo; requiere 48–96 GB de VRAM repartidos entre 2–4 tarjetas.
- **Dependencia de mecánicas de streaming**: el throughput a contexto largo depende de configuración específica (KV en RAM, balanceo de expertos por PCIe), sin la cual el rendimiento puede caer.
- **Estado experimental**: el motor QEngine v2.7.0 y la cuantización están muy recientes (publicación del 25 de diciembre de 2026), con 76 descargas y 0 reacciones; falta validación independiente.
- **Sin datos de entrenamiento**: no hay información sobre datos, RLHF o DPO del base, lo que dificulta la trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/dgaglioni/Qwen3.8-Flash-Next-W8A16-NGramINT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de QEngine con soporte W8A16: https://github.com/dgaglioni/QEngine
- QEngine upstream: https://github.com/bpx03/QEngine
- Dataset de logits BF16 para evaluación de KL: https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
