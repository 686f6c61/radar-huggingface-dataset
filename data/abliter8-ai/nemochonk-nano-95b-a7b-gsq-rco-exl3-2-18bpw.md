# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw es una cuantización EXL3 de 2,18 bits por peso (bpw) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por abliter8-ai. El modelo base es un Mixture-of-Experts multimodal de Mistral (familia Mistral 5) con 95,2B parámetros totales y 6,7B parámetros activos, ventana de contexto de 1M tokens y entrada de texto e imagen. Esta variante comprime los pesos a EXL3 para reducir el espacio en disco y la huella de VRAM respecto al checkpoint BF16/MXFP4 original.

El interés de esta ficha radica en que permite ejecutar un MoE de ~95B con solo 6,7B activos en hardware de consumo o GPU única, a costa de la pérdida de precisión inherente a una cuantización de 2,18 bpw. El repositorio ocupa 30,6 GB, frente a los 61,25 GB del formato nativo BF16+MXFP4 del modelo base.

Es relevante ahora porque combina tres tendencias: arquitecturas híbridas con atención lineal (Gated DeltaProduct), MoE de gran número de expertos (512 enrutados, top-10) y cuantizaciones extremas (EXL3) que hacen viable el despliegue local de modelos de frontera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal Gated DeltaProduct (GDP) y atención dispersa NoPE Sparse MQA; vision encoder Pixtral |
| Parámetros totales | 95,2B (según model card del modelo base) |
| Parámetros activos | 6,7B (MoE, 512 expertos enrutados, top-10 + 1 compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | EXL3 a 2,18 bpw (esta variante); el base usa BF16 + MXFP4 (OCP E2M1 + UE8M0, bloque 32) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (14 shards, 1.444 tensores en el base; repo de 30,6 GB en esta variante) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida con tres componentes destacables: conexiones residuales de tres flujos (3-stream Wide Residual) con logits de lectura/escritura/retención aprendidos; atención lineal Gated DeltaProduct (GDP) con `num_householder=3`, conv1d causal y RMSNorm por cabeza al estilo Mamba2, con inferencia recurrente cacheada; y atención dispersa NoPE Sparse MQA con un indexador DSA Lightning (topk=2048). El bloque MoE usa 512 expertos enrutados con top-10 más un experto compartido, activación Clamped ReLU² y descompresión MXFP4 al vuelo de los expertos activos. La parte de visión es un encoder Pixtral con PatchMerger channel-major y VisionLanguageAdapter.

El tokenizador es un BPE rápido HF (262.144 tokens de vocabulario) convertido desde Mistral Tekken v15, con plantilla de chat Jinja que expone el parámetro `reasoning_effort` con valores "low", "high" y "max". No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. Esta variante EXL3 de abliter8-ai es una cuantización posterior del modelo base; no se documentan detalles del proceso de cuantización EXL3 ni de la calibración empleada.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max) mediante etiquetas think en la plantilla de chat.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text) mediante el encoder Pixtral.
- Capacidades multilingües en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Arquitectura MoE con solo 6,7B parámetros activos, lo que reduce el coste computacional por token frente a un denso de 95B.
- Atención lineal GDP con estado recurrente cacheado, adecuada para secuencias muy largas.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de audio en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: el contexto de 1M tokens permite analizar libros completos, expedientes o repositorios de código en una sola pasada, con la atención lineal GDP evitando el coste cuadrático de la atención estándar.
- Análisis de imágenes con texto asociado: el encoder Pixtral habilita tareas de descripción, extracción de información de capturas o revisión de diagramas técnicos combinados con preguntas en lenguaje natural.
- Asistente multilingüe en producción: los diez idiomas soportados permiten atender consultas en español, francés, alemán, japonés o chino con un único modelo desplegado.
- Razonamiento con presupuesto de cómputo ajustable: el parámetro `reasoning_effort` permite usar "low" para respuestas rápidas y "max" para problemas complejos de matemáticas o lógica, controlando latencia y coste.
- Despliegue en GPU única: con 30,6 GB en EXL3 cabe en una RTX 4090 de 24 GB solo si se aplica descarga parcial o en una GPU de 48 GB o superior; en H100/H200 cabe con holgura, útil para prototipado local de un MoE de 95B.
- Investigación sobre cuantización extrema: la variante a 2,18 bpw sirve para estudiar la degradación de calidad de EXL3 en arquitecturas MoE híbridas frente al checkpoint BF16+MXFP4 original.
- Generación creativa y conversacional: la plantilla Jinja con niveles de razonamiento y el formato conversacional permiten integrarlo en aplicaciones de chat con control de estilo de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 30,6 GB en EXL3 a 2,18 bpw; el modelo base BF16+MXFP4 requiere 61,25 GB (verificado en H200, carga en ~12,6 s).
- GPU recomendadas: H100 (80 GB) o H200 (141 GB) para el formato base; para esta variante EXL3, GPU de 40-48 GB (A100 40GB, L40S, A6000) o superiores.
- GPU de consumo: no cabe completo en una RTX 4090 de 24 GB; requeriría descarga parcial a CPU/RAM o una GPU de 32 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código de modelado propio en PyTorch puro, sin kernels CUDA personalizados); existe un fork de `llama.cpp` (rama `nemochonk`) y cuantizaciones GGUF en mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de carga del base en H200 (~12,6 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw (esta variante) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, formato BF16+MXFP4 |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF | 422B totales / 24B activos | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Cuantización a 2,18 bpw: la compresión EXL3 extrema puede degradar la calidad de generación, el razonamiento y la fidelidad multimodal respecto al checkpoint BF16+MXFP4; no se han publicado evaluaciones de la pérdida de calidad.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Licencia restrictiva: la mistral-5-ecosystem-open-weight-license impone condiciones para uso comercial; es necesario revisar LICENSE.md antes de desplegar en producción.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `configuration_nemochonk.py` y `modeling_nemochonk.py`.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- Recuento de parámetros sin verificar según la propia Hugging Face; el tamaño de pesos y la VRAM no deben inferirse del recuento de parámetros.
- Sin benchmarks publicados: no hay datos objetivos de rendimiento de esta variante.
- Soporte de tool calling y agentes no documentado; no asumir su disponibilidad en producción.
- El modelo base es una preview; puede haber cambios de comportamiento o retirada del checkpoint.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión HF del base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Cuantizaciones GGUF: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Fork de llama.cpp (rama nemochonk): https://github.com/fakerybakery/llama.cpp/tree/nemochonk
- Hermano Flash 422B: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-HF
