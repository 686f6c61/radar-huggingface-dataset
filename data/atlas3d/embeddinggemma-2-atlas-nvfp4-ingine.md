# Atlas3D/embeddinggemma-2-atlas-nvfp4-ingine

## Resumen

`Atlas3D/embeddinggemma-2-atlas-nvfp4-ingine` es una recuantización en formato NVFP4 del modelo de embeddings `google/embeddinggemma-2`, publicada por el usuario Atlas3D con la herramienta `atlas-ingine/tools/quantize_monotonic_catalog.py`. El objetivo es reducir el tamaño del checkpoint a 1,2337 GiB (1.324.661.412 bytes) manteniendo la fidelidad respecto a la referencia BF16, mediante cuantización FP4 E2M1 con escalas de bloque FP8 E4M3 cada 16 pesos y escala tensorial FP32.

El modelo conserva 694.367.544 parámetros totales según los metadatos del Hub, pero no se especifica en la información disponible la arquitectura exacta, la longitud de contexto ni los idiomas soportados del modelo base. Se trata de un modelo orientado a generación de embeddings, no a generación de texto, y su relevancia inmediata es como experimento de cuantización agresiva de bajo bit para tareas de recuperación y búsqueda semántica.

La cuantización aplica una puerta mono­tónica de tres etapas por bloque de 16 pesos: baseline RTN, búsqueda de redondeo en frontera (`boundary_n=2`) y pulido de escalas E4M3 sin inversión de signo. Solo se acepta un candidato si su MSE de bloque disminuye estrictamente sin valores no finitos ni grupos de escala degenerados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; base `google/embeddinggemma-2`) |
| Parámetros totales | 694.367.544 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (pesos FP4 E2M1, escalas de bloque FP8 E4M3 cada 16 pesos, escala tensorial FP32); 181 tensores lineales cuantizados y 1.195 tensores protegidos en BF16/FP32 (norms, embeddings, pooling, torres de audio/visión) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (tamaño del repo: 1,4 GB; checkpoint: 1,2337 GiB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `google/embeddinggemma-2` en la información proporcionada. Los metadatos indican que el modelo derivado contiene 694.367.544 parámetros y que la recuantización afecta a 181 tensores lineales, mientras que 1.195 tensores (norms, embeddings, pooling y torres de audio y visión) se mantienen en BF16 o FP32 sin cuantizar. La mención a torres de audio y visión sugiere que el modelo base incorpora componentes multimodales, aunque no se detalla su funcionamiento.

El proceso de cuantización se realizó con `atlas-ingine/tools/quantize_monotonic_catalog.py` y aplica una puerta de compromiso o conservación mono­tónica en tres etapas por cada bloque de 16 pesos: etapa 1 con baseline RTN, etapa 2 con búsqueda de redondeo en frontera (`boundary_n=2`) y etapa 3 con pulido de escalas E4M3 sin inversión de signo. Un candidato sustituye al baseline solo si el MSE del bloque disminuye estrictamente, sin valores no finitos y sin grupos de escala degenerados. Los resultados medidos el 2026-12-28 (`att-ea126d76`) indican un MSE medio del baseline RTN de `1,383217e-05` frente a `1,321590e-05` del redondeo mono­tónico, una reducción relativa del 4,4553 %. Se mejoraron estrictamente 1.273.296 de 7.143.424 bloques (17,8247 %), con 0 inversiones de signo en la etapa 3. La auditoría de 24 tensores frente a la referencia BF16 arroja un coseno medio de 0,995689 y un mínimo de 0,995548, con 0 grupos de escala nula y 0 valores no finitos.

## Capacidades

- Generación de embeddings para tareas de recuperación, búsqueda semántica y similitud entre textos; no se indica capacidad de generación de texto.
- Componentes de audio y visión preservados en BF16/FP32 según la descripción de los tensores protegidos, aunque no se detallan las capacidades concretas.
- No se especifica soporte de tool calling, function calling ni uso como agente.
- No se especifica modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica en corpus documentales: el modelo genera vectores de embedding que permiten indexar y recuperar documentos por similitud, con un checkpoint de 1,2337 GiB que reduce los requisitos de memoria frente a la versión BF16.
- Sistemas de recomendación basados en contenido: los embeddings permiten calcular afinidades entre ítems y perfiles de usuario; la cuantización NVFP4 reduce el coste de almacenamiento del índice vectorial.
- Deduplicación y agrupamiento de textos: la similitud coseno entre embeddings permite detectar duplicados y agrupar documentos similares en pipelines de curación de datos.
- Recuperación aumentada para LLM (RAG): el modelo actúa como codificador de consultas y fragmentos de documentos, alimentando un índice vectorial que un LLM consulta después.
- Filtrado de contenido y moderación: comparando embeddings de mensajes con vectores de referencia de categorías prohibidas se pueden detectar contenidos similares sin necesidad de un clasificador específico.
- Búsqueda multimodal si se confirma el uso de las torres de audio y visión: los tensores protegidos de esas torres permiten, en principio, generar embeddings de audio o imagen junto a los de texto, aunque la información disponible no detalla las interfaces concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son los de fidelidad de cuantización:

| Métrica | Valor |
|---|---:|
| Tamaño del checkpoint | 1,2337 GiB (1.324.661.412 bytes) |
| SHA-256 de `model.safetensors` | `e9923aec45bc1ce300b4419596e4a78eb86fdee7ebf070049b63e1009ac3740a` |
| Tensores lineales cuantizados | 181 |
| Tensores protegidos BF16/FP32 | 1.195 |
| MSE medio baseline RTN | 1,383217e-05 |
| MSE medio redondeo mono­tónico | 1,321590e-05 (-4,4553 % relativo) |
| Bloques mejorados estrictamente | 1.273.296 / 7.143.424 (17,8247 %) |
| Inversiones de signo en etapa 3 | 0 |
| Coseno medio de pesos frente a BF16 (auditoría de 24 tensores) | 0,995689 (mín. 0,995548) |
| Grupos de escala nula / valores no finitos | 0 / 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,2337 GiB en NVFP4; con overhead de activaciones y del runtime, una inferencia básica puede caber en GPUs con 4-8 GB de VRAM, aunque no se proporcionan mediciones reales.
- GPU recomendadas: no disponible en la información proporcionada. El formato NVFP4 (FP4 E2M1 con escalas FP8 E4M3) requiere hardware y kernels que soporten FP4; no se indica compatibilidad con GPUs concretas.
- Cabe en GPU de consumo: no confirmado; depende del soporte de NVFP4 en la GPU y en la librería de inferencia.
- Opciones de despliegue: no se mencionan en la información disponible; vLLM, llama.cpp, Ollama o TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Atlas3D/embeddinggemma-2-atlas-nvfp4-ingine` | 694.367.544 | no disponible | NVFP4 | gemma | Hugging Face |
| `google/embeddinggemma-2` (base) | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una recuantización no oficial de `google/embeddinggemma-2`; la fidelidad se ha medido solo con MSE de bloques y una auditoría de coseno de pesos sobre 24 tensores, no con benchmarks de tarea de embeddings.
- El recibo en `quant_redo_receipt.json` declara `certifies_zero_unknowns: false`, lo que indica que la verificación no certifica ausencia total de incertidumbres.
- No se especifican idiomas soportados, longitud de contexto ni comportamiento multilingüe del modelo.
- No hay datos de sesgos, riesgo de alucinación ni evaluación cualitativa de recuperación; al ser un modelo de embeddings, los riesgos se trasladan a los sistemas de búsqueda que lo utilicen.
- Licencia `gemma`: existen restricciones de uso comercial asociadas a la licencia Gemma de Google que deben revisarse antes de desplegar el modelo en producción; la model card no detalla los términos concretos.
- El formato NVFP4 puede no estar soportado por todos los runtimes de inferencia, lo que limita las opciones de despliegue.
- No se proporcionan medidas de latencia, throughput ni requisitos de hardware validados.
- Los metadatos indican 0 descargas y 0 likes en el momento de la consulta, y el modelo fue creado el 2026-12-28, por lo que no existe validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/embeddinggemma-2-atlas-nvfp4-ingine
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Referencias de técnicas citadas en la model card: Unsloth Dynamic Quantization, Nagel et al. (2020) AdaRound, Dettmers et al. (2022) LLM.int8(), Frantar et al. (2022) GPTQ, Lin et al. (2023) AWQ, Xiao et al. (2023) SmoothQuant (sin enlaces directos proporcionados en la información disponible).
