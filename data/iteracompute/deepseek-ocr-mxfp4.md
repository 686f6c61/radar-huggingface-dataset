# IteraCompute/DeepSeek-OCR-MXFP4

## Resumen

DeepSeek-OCR-MXFP4 es una versión cuantizada en OCP MXFP4 del modelo DeepSeek-OCR original de DeepSeek, preparada por IteraCompute. Se trata de un modelo vision-language de arquitectura MoE dispersa (sparse MoE) orientado a OCR (reconocimiento óptico de caracteres), con capacidad de compresión óptica de contexto: el modelo procesa imágenes de documentos y genera texto a partir de ellas.

La cuantización reduce el tamaño del checkpoint de 6,21 GiB en BF16 a 2,87 GiB (−53,9 %), manteniendo en BF16 nativo los módulos críticos para la calidad de percepción visual: el vision transformer de 24 capas, el codificador SAM de 12 capas, el proyector, las 12 capas de self-attention, los 11 expertos compartidos, los routers MoE y los embeddings/RMSNorms. El resultado es un modelo desplegable en una única GPU de 4-6 GB (Blackwell, Marlin o ROCm), pensado para escenarios de OCR de alta resolución con recursos limitados.

Su relevancia actual radica en que permite ejecutar un VLM especializado en OCR con un footprint de memoria muy reducido, manteniendo fidelidad numérica razonable (SQNR medio de 19,007 dB, mínimo 18,71 dB en las proyecciones cuantizadas) y compatibilidad con vLLM, Marlin y ROCm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language MoE dispersa (DeepseekOCRForCausalLM, `deepseek_vl_v2`), con vision transformer de 24 capas, codificador SAM de 12 capas, proyector y 12 capas de self-attention |
| Parámetros totales | 3,3B (modelo base DeepSeek-OCR) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | OCP MXFP4 (group_size=32, escalas E8M0 con búsqueda MSE de 3 candidatos por bloque); cuantizados 2.115 projections; resto en BF16 nativo |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca vllm; 1 shard, 4.825 tensores) |

## Arquitectura y entrenamiento

El modelo deriva de `deepseek-ai/DeepSeek-OCR` (arXiv:2510.18234), un VLM con backbone MoE dispersa y un módulo de visión compuesto por un vision transformer de 24 capas y un codificador SAM de 12 capas, ambos conectados mediante un proyector al espacio de tokens del modelo de lenguaje. El modelo emplea 11 expertos compartidos y routers MoE en las capas `mlp.gate`.

La versión MXFP4 fue generada mediante cuantización en streaming desde el commit fijado `9f30c71f441d010e5429c532364a86705536c53a`. Se cuantizaron 2.115 proyecciones (expertos MoE enrutados y MLP densos) a MXFP4 con bloques de 32 pesos y escalas E8M0 seleccionadas por búsqueda MSE entre tres candidatos (`E_base − 1`, `E_base`, `E_base + 1`). Se preservaron 100 % en BF16 el vision transformer, el SAM, el proyector, las self-attentions, los expertos compartidos, los routers, `embed_tokens`, `lm_head`, tokens especiales (`image_newline`, `view_seperator`) y todas las RMSNorms. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, mediante compresión óptica de contexto.
- Generación de texto a partir de imágenes (pipeline `image-text-to-text`).
- Comprensión de documento con alta resolución gracias a la preservación en BF16 del vision transformer y el codificador SAM.
- Capacidades multilingües para inglés, chino y otros idiomas.
- Soporte de cuantización MXFP4 con ejecución en vLLM, Marlin y ROCm.
- Capacidad de ejecución en GPU de consumo de 4-6 GB.
- No se dispone de información sobre tool calling, function calling, modo agente o razonamiento multi-paso.

## Casos de uso

- Digitalización de facturas y documentos financieros: el modelo procesa imágenes de alta resolución y devuelve el texto estructurado, adecuado para pipelines contables donde el presupuesto de VRAM es limitado (4-6 GB).
- Extracción de texto de formularios escaneados: la preservación en BF16 del vision transformer y el SAM mantiene la calidad de tokenización visual, permitiendo extraer campos de formularios con un modelo compacto.
- OCR multilingüe en entornos de borde: el soporte de inglés, chino y multilingüe permite procesar documentos mixtos en dispositivos con GPU de consumo (Blackwell, Marlin o ROCm).
- Procesamiento de archivos escaneados en servidores con presupuesto de memoria ajustado: con 2,87 GiB de checkpoint, el modelo puede co-alojarse con otros servicios en una única GPU de 4-6 GB mediante vLLM.
- Digitalización de artículos y libros en chino e inglés: el modelo está optimizado para documentos con múltiples idiomas y layouts complejos.
- Pipelines de OCR por lotes en ROCm/AMD: la compatibilidad con ROCm permite desplegar el modelo en aceleradores AMD sin reentrenamiento.
- Indexación de archivos históricos escaneados: el modelo puede procesar grandes volúmenes de documentos en hardware de gama media gracias a la reducción del 53,9 % en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,87 GiB de pesos en MXFP4, más KV cache y overhead de ejecución; el autor indica una GPU de 4-6 GB como objetivo práctico.
- GPU recomendadas: NVIDIA Blackwell (formato MXFP4 nativo), GPU con soporte Marlin (Ampere/Hopper/Blackwell), y AMD con ROCm.
- Cabe en GPU de consumo: sí, en GPUs de 4-6 GB con soporte MXFP4/Marlin o ROCm.
- Opciones de despliegue: vLLM (biblioteca declarada), Marlin, ROCm; no se especifican otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño de checkpoint | Formato | VRAM práctica | SQNR medio | Licencia |
|---|---|---|---|---|---|
| `deepseek-ai/DeepSeek-OCR` (BF16) | 6,21 GiB | BF16 | 1x 12 GB GPU | Referencia | MIT |
| `IteraCompute/DeepSeek-OCR-MXFP4` (este) | 2,87 GiB | MXFP4 + BF16 | 1x 4-6 GB GPU | 19,007 dB | MIT |
| `IteraCompute/DeepSeek-OCR-NVFP4` | ~3,0 GiB | NVFP4 + BF16 | 1x 4-6 GB GPU (Blackwell) | Medido en su repo (~+1,5 dB vs MXFP4) | MIT |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización MXFP4, las proyecciones de los expertos MoE y MLP densos introducen pérdida de precisión (SQNR medio 19,007 dB, RMSE ~11,21 %); la calidad de OCR puede degradarse frente al modelo BF16 en tareas exigentes.
- El modelo está orientado a OCR; no se dispone de información sobre capacidades más amplias de razonamiento o generación general.
- Riesgo de alucinación en la transcripción de documentos con baja calidad de imagen o layouts complejos; no se ha documentado este aspecto en la información disponible.
- La longitud de contexto no está especificada en la información proporcionada.
- Los idiomas soportados se limitan a inglés, chino y multilingüe; el rendimiento en otros idiomas no está cuantificado.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas.
- No se dispone de benchmarks publicados para validar la calidad de OCR tras la cuantización.
- El modelo requiere vLLM y código personalizado (`custom_code`) para su carga; la compatibilidad con otros motores de inferencia no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-OCR-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Build hermana NVFP4: https://huggingface.co/IteraCompute/DeepSeek-OCR-NVFP4
- Colección IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Paper: arXiv:2510.18234
