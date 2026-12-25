# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw es una conversión cuantizada a GGUF v3 mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de la familia Mistral 5 (arquitectura `mistral5`, marcada como `NemoChonk-Nano-95B-A7B-Preview`). El modelo original es un transformer de tipo Mixture-of-Experts multimodal (tarjeta `image-text-to-text`), con una etiqueta de tamaño de 95B y 7B activos según los metadatos del Hub, 40 capas de tronco, 512 expertos enrutados con 10 activos, `D_lat = 768`, `exp_ff = 4096`, contexto declarado de 1M de tokens e idiomas inglés, coreano, chino y japonés. La variante aquí publicada está "abliterated/uncensored", es decir, con las capas de rechazo eliminadas.

La relevancia concreta de esta conversión es su objetivo de despliegue en hardware NVIDIA Volta (`sm_70`: Tesla V100, Titan V) y Turing (`sm_75`), GPUs sin soporte nativo de FP4/MXFP4. Para ello se decodifica el material MXFP4 original a bloques canónicos VTQ de 128 elementos con precisión efectiva de 4.2 bpw en las capas MoE (4.3698 bpw en el núcleo completo, 51.997 GB en 3 shards) y conserva el backbone denso en Q8_0 (SQNR medio 45.27 dB, mínimo 41.07 dB), junto con tensores críticos (`ssm_alpha`, `ssm_beta`, routers, normas RMS) en BF16 o F32 exactos.

El repositorio incluye además dos sidecars: un cabezal MTP de decodificación especulativa de 3 tokens (VTQ_T4, 1.63 GiB) y un codificador de visión Pixtral en BF16 sin pérdida (3.11 GiB, 276 tensores). Con 57.1 GB totales de repositorio, es un modelo pensado para inferencia de alto rendimiento en GPUs de centro de datos Volta y en entornos donde se necesite generación multimodal y decodificación especulativa sin hardware Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (`mistral5`), 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mixer) |
| Parámetros totales | 95B nominales en la etiqueta del modelo; 1.669.615.616 en los metadatos de pesos completos del Hub (parcial, no representativo del total) |
| Parámetros activos | 7B (según `general.size_label = "95B-A7B"`); 10 de 512 expertos enrutados activos |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | VTQ_T4 (4.2 bpw MoE, 4.3698 bpw efectivo en el núcleo), Q8_0 para 323 matrices densas, BF16 exacto para `ssm_alpha`/`ssm_beta`/indexer DSA, F32 exacto para routers, normas y `ssm_conv1d` |
| Idiomas soportados | inglés, coreano, chino, japonés |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | GGUF v3 (3 shards de núcleo) + sidecar MTP GGUF + sidecar de visión BF16 GGUF |

## Arquitectura y entrenamiento

La arquitectura `mistral5` combina bloques MoE con 512 expertos enrutados y 10 activos por token, junto con módulos de tipo mixer (referenciados como `gdn`/`gdp` y `ssm_*` en los tensores, lo que indica componentes híbridos de estado), 4 capas de FFN densas, Capa de embeddings compartida y un índice DSA (`indexer`) preservado en BF16. El modelo incorpora un cabezal de predicción multi-token (MTP) para decodificación especulativa de 3 tokens, proporcionado como sidecar independiente. También incluye un codificador de visión Pixtral en un sidecar BF16 de 276 tensores, lo que habilita entradas de imagen junto con texto.

El entrenamiento del modelo base no se describe en la información disponible (no hay datos sobre número de tokens, composición del dataset ni si hubo RLHF/DPO). La conversión VTQ 1.0 es *calibration-free*: los 14.336 expertos enrutados de las 28 capas MoE y los 512 expertos de la capa MTP se decodifican directamente desde MXFP4 a bloques VTQ de 128 elementos en un diseño 3D uniforme (768, 4096, 512) / (4096, 768, 512), sin poda ragged (`--no-ragged-dead-prune`), con SQNR medido de 22.31 dB tanto en `up` como en `down` respecto a la fuente MXFP4. El backbone denso de 323 matrices se cuantiza a Q8_0 con SQNR medio de 45.27 dB y mínimo de 41.07 dB (huella densa de 4.616 GB más 0.856 GB de embeddings). Los tensores sensibles (`ssm_alpha`, `ssm_beta`, `indexer`, routers `ffn_gate_inp`, `exp_probs_b.bias`, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias`, `wide_res_*`) se mantienen en BF16/F32 exactos. La verificación con `vx inspect` reporta `layout check: OK` y `binding: 1048 tensors, 0 unknown, 0 missing`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `conversational`).
- Capacidades multimodales de imagen a texto mediante el codificador de visión Pixtral incluido como sidecar BF16.
- Decodificación especulativa nativa con cabezal MTP de 3 tokens, orientada a reducir latencia en Volta y Turing.
- Capacidad de mezcla de expertos para activar solo 7B de parámetros por token sobre un total de 95B.
- Soporte multilingüe en inglés, coreano, chino y japonés.
- Modelo "abliterated" / "uncensored", con las capas de rechazo eliminadas (orientado a casos de uso sin filtros de moderación).
- Contexto nominal de 1M de tokens (la viabilidad práctica en VRAM depende del hardware y de la cuantización de caché KV).

## Casos de uso

- Análisis de documentos extensos: el contexto de 1M de tokens permite ingerir libros completos, expedientes o repositorios de código en una sola pasada sin troceado.
- Atención al cliente en coreano, chino o japonés: el modelo cubre los cuatro idiomas declarados y puede mantener conversaciones multi-turno largas con historial extenso.
- Procesamiento de imágenes y documentos escaneados: el codificador Pixtral permite extraer texto y descripciones de capturas, formularios o fotografías, útil en pipelines de digitalización.
- Investigación lingüística o análisis de contenido sensible: la variante *abliterated* permite estudiar temas que los modelos alineados rechazan, por ejemplo análisis de discurso o generación controlada de contenido adulto en entornos de investigación.
- Despliegue en parques de Tesla V100: al estar diseñado para `sm_70`/`sm_75`, permite reutilizar GPUs Volta en centros de datos que no pueden adquirir Ampere/Blackwell para inferencia de modelos de 95B.
- Generación asistida con baja latencia: el sidecar MTP de decodificación especulativa de 3 tokens acelera la generación autoregresiva en GPUs Volta/Turing, adecuado para asistentes interactivos.
- Evaluación de cuantizaciones: los informes SQNR y los manifiestos incluidos hacen del checkpoint una referencia reproducible para comparar técnicas de cuantización de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa es la fidelidad de la cuantización: SQNR de 22.31 dB (up y down) en los expertos MoE respecto a la fuente MXFP4, y SQNR medio de 45.27 dB (mínimo 41.07 dB) en las 323 matrices densas Q8_0. No hay mediciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Núcleo completo en disco: 51.997 GB (48.426 GiB) en 3 shards; con sidecars (MTP 1.63 GiB y visión 3.11 GiB) y tokenizer, el repositorio ocupa 57.1 GB.
- VRAM estimada para inferencia: aproximadamente 50 GB de pesos en GPU para el núcleo (más overhead del runtime, caché KV y posibles buffers de activación). Para modo con visión hay que sumar los ~3.1 GiB del codificador BF16; con decodificación especulativa, el 1.63 GiB del MTP.
- GPU objetivo: Tesla V100 (`sm_70`) y Titan V, además de Turing (`sm_75`), que es el hardware para el que se diseñó la cuantización VTQ. Para Blackwell (`sm_120`) con FP4 nativo se recomienda la variante `karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4`.
- No cabe en GPU de consumo: con ~50 GB de pesos y 95B totales, requiere VRAM de gama de centro de datos (V100 32 GB no alcanza en configuración single-GPU; es necesario multi-GPU o memoria unificada/host). No es viable en RTX 4090 (24 GB).
- Opciones de despliegue: runtime VoltaXceed (`sm_70`/`sm_75`) para los tensores VTQ; para ejecución portable en Ampere/Ada/Hopper/Blackwell/Metal existen checkpoints `.fitq` (FITQ 1.0) indicados en la model card. No se confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw (este) | 95B totales / 7B activos | 1M | VTQ_T4 (4.2 bpw) + Q8_0 | mistral-5-ecosystem-open-weight-license | Volta (`sm_70`), Turing (`sm_75`) | 0 descargas, 0 likes (recién publicado) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B / 7B activos | 1M (según arquitectura) | MXFP4 (origen) | no disponible | no disponible | disponible en el Hub como modelo base |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (origen) | 95B / 7B activos | 1M (según arquitectura) | BF16/MXFP4 según familia | mistral-5-ecosystem-open-weight-license | Ampere/Hopper y posteriores | disponible en el Hub |
| BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B / 7B activos | 1M (según arquitectura) | MXFP4 nativo | misma familia | Blackwell (`sm_120`) | citado en la model card |

No hay datos de rendimiento comparado entre variantes en la información disponible.

## Limitaciones y advertencias

- Variante "abliterated/uncensored": la eliminación de capas de rechazo puede degradar la calidad general, el razonamiento y la seguridad del modelo; no se recomienda en producción expuesta a usuarios finales sin moderación adicional.
- Riesgo de alucinación típico de modelos de 95B/7B activos; no hay benchmarks públicos que confirmen capacidades reales ni razonamiento avanzado.
- Idiomas: solo inglés, coreano, chino y japonés; el español no está en la lista de idiomas declarados.
- Licencia: `mistral-5-ecosystem-open-weight-license` (campo `other` en el Hub); hay que revisar `LICENSE.md` para conocer las restricciones de uso comercial y de redistribución. No se confirma que sea permisiva para productos comerciales cerrados.
- Discrepancia en metadatos: los pesos completos del Hub reportan 1.669.615.616 parámetros, muy por debajo de los 95B nominales; probablemente se trate de un subconjunto de tensores o de una etiqueta no coherente. Conviene validar la integridad antes de confiar en la cifra de 95B.
- Es una conversión cuantizada a 4.2 bpw de un modelo ya modificado (abliterated), por lo que la pérdida acumulada (cuantización + abliteración) puede ser apreciable; el SQNR de 22.31 dB en expertos MoE es tolerable pero no despreciable.
- Requiere el runtime VoltaXceed: los tensores VTQ_T4 no son GGUF estándar; herramientas como llama.cpp o Ollama no los interpretan en principio.
- El repositorio tiene 0 descargas y 0 likes en la fecha de creación: no hay evidencia de uso en comunidad ni de validación independiente.
- La decodificación especulativa MTP necesita el sidecar adicional y un runtime que lo soporte; sin él se pierde esa aceleración.
- Repositorio de 57.1 GB: implica costes de descarga y de almacenamiento considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo origen (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Variante MXFP4 para Blackwell: https://huggingface.co/karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4
