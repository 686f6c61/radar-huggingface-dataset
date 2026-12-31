# kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 4 bits del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE híbrido derivado de Qwen3.5, con 40 capas que alternan atención lineal y atención completa (una de cada cuatro), 256 expertos enrutados con 8 activos por token más un experto compartido, y una ventana de contexto de 262.144 tokens. El checkpoint original tiene aproximadamente 34.660 millones de parámetros.

El paquete está optimizado específicamente para el formato ROCmFP4 (ROCmFPX) y para el motor de inferencia Super Roc sobre AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). El objetivo es ofrecer una variante de 4 bits (4,32 bits por peso de media, 17,46 GiB) que quepa en la memoria unificada de 128 GB de esa plataforma con un rendimiento medido de 73,7 tok/s de generación y 1.786,7 tok/s de procesamiento de prompt.

Es relevante porque circula en un nicho concreto: inferencia local de modelos MoE grandes en GPU integradas AMD con cuantización de 4 bits nativa y una receta de calidad concreta (cabeza LM protegida en Q6_K, embeddings en Q5_K, routers y capas recurrentes en FP32). No obstante, es un artefacto de un solo autor, sin benchmarks publicados y con recortes explícitos: solo texto, sin torre de visión y sin cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE híbrido: atención lineal + atención completa cada 4 capas), 40 capas |
| Parametros totales | 34.660.610.688 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados de 256 por token + experto compartido |
| Longitud de contexto | 262.144 tokens (cargado a 131.072 en la medición del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso), Q4_0_ROCMFP4_FAST, Q6_K (cabeza LM), Q5_K (embeddings), F32 (routers y capas recurrentes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ftype 106, Q4_0_ROCMFP4_STRIX_LEAN), 733 tensores, 18.744.343.808 bytes |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido derivado de Qwen3.5 con 40 capas en las que la atención lineal recurrente se combina con atención completa cada cuatro capas. El MoE tiene 256 expertos enrutados con 8 activos por token y un experto compartido adicional; la configuración declara `tie_word_embeddings: false`, por lo que la cabeza de salida es un tensor independiente (`output.weight`). Se desconoce el detalle del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO): no está en la información proporcionada.

La cuantización se realizó con ROCmFP4, un formato de 4 bits desarrollado para GPUs AMD por el proyecto ROCmFPX, con 4,25 bits por peso (una escala por cada 32 pesos) o 4,5 bits por peso (dos escalas por cada 32 pesos). La receta STRIX_LEAN aplica ROCmFP4 al cuerpo (expertos, atención, capas recurrentes y expertos compartidos), mantiene en FP32 los routers y las capas recurrentes (301 tensores), conserva la cabeza LM en Q6_K sin cuantizar más (argumento `--output-tensor-type q6_K`, verificado por nombre exacto en el fichero final) y rebaja los embeddings a Q5_K para ahorrar tamaño. El histograma de tipos del fichero es: Q4_0_ROCMFP4_FAST x380, F32 x301, Q4_0_ROCMFP4 x50, Q6_K x1, Q5_K x1. La conversión se hizo con `--no-mtp` porque la ruta de fusión MTP fallaba con los tensores `mtp.layers.0.mlp.experts.*`.

## Capacidades

- Generación de texto conversacional en formato chat, con `chat_template_kwargs.enable_thinking` para activar el modo de razonamiento (etiquetas think).
- Razonamiento y generación de código; el autor midió 74,0 tok/s en dos prompts de código.
- Tool calling: 7 de 8 pruebas superadas tanto en modo requerido como en modo automático, según la medición del autor.
- Prompt caching: 6.962 de 6.986 tokens cacheados en el segundo turno.
- Capacidades multilingües: no disponible (no declaradas en la model card ni en los metadatos).
- Visión: NO soportada. El GGUF es solo texto; el repositorio original es multimodal pero no se incluye mmproj.
- Decodificación especulativa MTP: NO disponible en este fichero (`--no-mtp`).
- Agentes y razonamiento multi-paso: no verificado más allá del resultado de tool calling.

## Casos de uso

- Asistente local en Ryzen AI Max+ 395: ejecutar un MoE de ~35B con contexto largo en memoria unificada de 128 GB usando Super Roc y el fichero STRIX_LEAN, sin depender de GPU dedicada.
- Programación asistida en escritorio: generar y revisar código con tool calling y hasta 131.072 tokens de contexto cargados, midiendo 74,0 tok/s de generación en código según el autor.
- Procesado de documentos extensos: aprovechar la ventana de 262.144 tokens (cargada a 131.072 en la medición) y el prompt cache (6.962/6.986 tokens cacheados en el segundo turno) para resumir o consultar repositorios y expedientes largos.
- Automatización de agentes con herramientas: usar las 7/8 pruebas de tool calling como indicador de fiabilidad básica en flujos con invocación de funciones requerida, aunque conviene validar en el caso propio.
- Integración en Lemonade: usar `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull` y `lemonade chat` para desplegar el modelo en el stack local de Lemonade con el backend de Super Roc.
- Experimentación con cuantización en AMD: servir como referencia de cuantización ROCmFP4 en formatos que Hugging Face aún no etiqueta correctamente, útil para quien evalúe ROCmFPX en Strix Halo.
- Preview en otras GPUs AMD: probar el build en RDNA 3/3.5 y RDNA 4 con el release amd-preview-1, sabiendo que no hay velocidades publicadas y puede haber capas en memoria del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Sí hay mediciones de rendimiento de inferencia del autor, sobre Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0 y una petición a la vez:

| Metrica | Valor |
|---|---:|
| Tiempo de carga (s) | 10 |
| Prompt tok/s (p1k) | 1.786,7 |
| Prompt tok/s (p8k) | 1.860,6 |
| Generación tok/s (p1k) | 73,7 |
| Generación tok/s (p8k) | 67,37 |
| Generación de código tok/s | 74,0 |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cached / prompt tokens) | 6.962 / 6.986 |
| Contexto cargado (tokens) | 131.072 |
| Drafter | off |

## Requisitos de hardware

- VRAM/memoria: el fichero ocupa 18.744.343.808 bytes (17,46 GiB); hace falta memoria unificada o VRAM de al menos unos 20 GB para cargarlo completo con margen.
- Plataforma objetivo: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada; es donde están medidas las cifras de arriba.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el release amd-preview-1; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, el motor mantiene capas en memoria del sistema a menor velocidad.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible. El formato ROCmFP4 es específico de AMD y esta card no ofrece ruta para CUDA.
- Motores de despliegue: Super Roc (principal) y Lemonade (integración documentada); llama.cpp/ggml como base (MIT). vLLM, TGI y Ollama no están mencionados.
- Latencia y throughput: 10 s de carga; 1.786,7 tok/s de prompt y 73,7 tok/s de generación en p1k a una petición concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF | 34.660.610.688 (MoE, 8 activos de 256) | 262.144 | GGUF ROCmFP4, 4,32 bpw, 17,46 GiB | Apache 2.0 | Hugging Face, 858 descargas |
| apodex/Apodex-1.1-mini (upstream) | no disponible en la información | no disponible | no disponible | no disponible (la cuantización declara Apache 2.0) | Hugging Face |
| Otros tiers del mismo autor (COHERENT) | mismos parámetros, embeddings en Q6_K en lugar de Q5_K | 262.144 | Mayor tamaño que STRIX_LEAN | no disponible en la información | Hugging Face |
| Modelos comparables de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: no incluye torre de visión ni mmproj, pese a que el repositorio original es multimodal.
- Sin MTP: el fichero no permite decodificación especulativa con cabeza MTP, por lo que no se puede reducir la latencia con drafter.
- Cuantización de 4 bits: aunque la cabeza LM y los embeddings están protegidos (Q6_K y Q5_K) y routers/capas recurrentes en FP32, el cuerpo en ROCmFP4 a 4,25-4,5 bpw puede degradar calidad respecto al modelo original; el autor no publica comparación cuantitativa.
- Sin benchmarks publicados: no hay MMLU, HumanEval ni GSM8K; las únicas cifras son de velocidad y de tool calling, medidas por el propio autor.
- Rendimiento solo medido en Strix Halo con Super Roc 0.20.0 y una petición a la vez; en otras GPUs AMD no hay velocidades y el soporte es preview; la concurrencia multipetición no está evaluada.
- Etiquetado del Hub: Hugging Face no reconoce los tipos ROCmFP4, por lo que su etiqueta de tamaño puede diferir de los 4,32 bpw reales declarados en la tabla del autor.
- Idiomas soportados no disponibles: no hay lista oficial de idiomas; noconviene asumir cobertura multilingüe.
- Licencia: Apache 2.0 declarada en esta cuantización, pero la licencia del modelo base no está detallada en la información proporcionada; verificar antes de uso comercial.
- Sesgos conocidos: no disponible; no se ha documentado análisis de sesgos.
- Riesgo de alucinación: no evaluado; un MoE de 4 bits sin benchmarks no permite estimar su fiabilidad.
- Reputación: repositorio con 0 likes y 858 descargas; mantener un chequeo de sha256 (`e515d8b9bf3acb0937547c6ff35de775cbf70b0fbe088c1ae9ae4d1d726b553d`) tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Release de preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportar resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
