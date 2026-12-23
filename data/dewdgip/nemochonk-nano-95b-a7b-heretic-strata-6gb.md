# DewDgiP/NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb es un paquete de pesos cuantizados en formato `.strata` del modelo `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, publicado por el usuario DewDgiP. El modelo subyacente es una variante con ablation de rechazos (refusal ablation) del `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de arquitectura Mixture of Experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token. Esta ficha se centra en los packs cuantizados preparados para el motor `Strata-nemochonk-6gb`, un fork de Strata que permite ejecutar el modelo en GPUs con tan solo 6 GB de VRAM, manteniendo los expertos calientes en VRAM y el resto en RAM del sistema.

La propuesta técnica es relevante porque demuestra una estrategia de despliegue para modelos MoE de gran tamaño en hardware de consumo: en lugar de requerir una GPU de datacenter, los expertos se distribuyen entre VRAM y RAM, con hasta 1.048.576 tokens de contexto. El modelo es solo de texto, no es compatible con `llama.cpp` ni con Strata estándar, y requiere el motor específico `grigoriitropin/Strata-nemochonk-6gb`. Se ofrece en dos variantes de cuantización (Speed y Quality) con distintos compromisos de tamaño y precisión.

La licencia declarada es la `mistral-5-ecosystem-open-weight-license`, etiquetada como `other` en Hugging Face. El repositorio ocupa 96,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (no se detalla la variante exacta) |
| Parámetros totales | 95,2 B (95.2B) |
| Parámetros activos | 6,7 B (6.7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (512k por defecto en `python3 -m server` con `--kv q8_0 --idx bf16`) |
| Tipos de cuantización | MXFP4_R1D2, S3_K, MXFP4_W2_R1D2; embeddings en BF16 (variante Quality) |
| Idiomas soportados | No disponible (la model card no los especifica) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | `.strata` (packs Speed y Quality) + tokenizer `tekken.json` en `tokenizer-serve/` |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura Mixture of Experts con 95,2 B parámetros totales y 6,7 B activos. El checkpoint de origen es `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, descrito como una "subspace-protected refusal ablation" del `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La ablation de rechazos (refusal ablation) modifica el comportamiento del modelo para reducir las negativas integradas, lo que también debilita las salvaguardas de confirmación en acciones destructivas o irreversibles cuando se usan herramientas conectadas.

Los packs `.strata` son cuantizaciones del checkpoint Heretic preparadas para el motor `Strata-nemochonk-6gb`. La variante Speed usa `W1 MXFP4_R1D2` y `W2 S3_K` (45,10 GB / 42,00 GiB), mientras que la variante Quality usa `W1 MXFP4_R1D2` y `W2 MXFP4_W2_R1D2` con embeddings en BF16 (51,25 GB / 47,73 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card indica que los pipelines de cuantización y las optimizaciones del motor de 6 GB fueron desarrollados por agentes LLM bajo dirección humana, con recetas reproducibles publicadas en el repositorio de GitHub.

## Capacidades

- Generación de texto en modalidad solo texto (no soporta visión ni audio).
- Razonamiento y generación de código (capacidades inferidas del pipeline `text-generation`; no se detallan benchmarks específicos de código o matemáticas).
- Soporte de tool calling / function calling, con la advertencia de que la ablation de rechazos debilita las salvaguardas de confirmación en acciones destructivas o irreversibles.
- Soporte de agentes y razonamiento multi-paso (inferido del soporte de tool calling y del contexto largo).
- Contexto extendido de hasta 1.048.576 tokens, con opciones de indexador `--idx bf16`, `--idx bf16-offload` o `--idx q8_0`.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- No dispone de modo de pensamiento (thinking mode) documentado ni de capacidades de visión o audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1.048.576 tokens, manteniendo el historial completo de la conversación sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de generación y revisión de código, aunque la ausencia de benchmarks específicos de código recomienda validación previa.
- Agentes autónomos con herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que ejecutan acciones encadenadas; debe tenerse en cuenta la advertencia sobre salvaguardas debilitadas en acciones destructivas.
- Procesamiento de documentos largos: con 1M de tokens de contexto, el modelo puede analizar contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en hardware de consumo: gracias a los packs cuantizados y al motor Strata-nemochonk-6gb, puede ejecutarse en una RTX 4050 Laptop (6 GB VRAM) con 64 GB de RAM, lo que lo hace adecuado para prototipado local y entornos con presupuesto limitado.
- Investigación sobre ablation de rechazos: el modelo sirve como caso de estudio para evaluar el impacto de la refusal ablation en el comportamiento y la seguridad de modelos MoE.
- Evaluación de cuantización: los dos packs (Speed y Quality) permiten comparar el compromiso entre tamaño, velocidad y fidelidad de distribución (KLD, PPL, Top-1) en un mismo modelo.

## Benchmarks y rendimiento

La model card incluye evaluaciones sobre un corpus público reproducible (`tools/eval/corpora/public_corpus.json`, 8 bloques, 4.132 tokens, 4.124 posiciones) y un corpus privado held-out (5 bloques, 2.767 tokens, 2.762 posiciones). El testbed es una RTX 4050 Laptop (6 GB VRAM, PCIe Gen4 x8), driver 620.85.02, CUDA 13.5 (sm_89), Intel Core i5-12450H, 64 GB DDR4-3200 y `ncx 0.1.85`.

Corpus público (referencia Heretic BF16: NLL 1.988383 / PPL 7.303712 / GT Top-1 Acc 62.08%; Original BF16: NLL 2.006702 / PPL 7.438746 / GT Top-1 Acc 62.25%):

| Modelo | Referencia | KLD micro | KLD macro | NLL / PPL | ΔPPL% | Top-1 % | GT Top-1 Acc % | Flip50 | Flip80 |
|---|---|---|---|---|---|---|---|---|---|
| Heretic-Speed | vs Heretic (quant) | 0,061990 | 0,055046 | 1,978592 / 7,232549 | -0,97% | 92,73% | 62,25% | 36/2856 (1,261%) | 5/2070 (0,242%) |
| Heretic-Quality | vs Heretic (quant) | 0,023921 | 0,020774 | 1,992843 / 7,336361 | +0,45% | 95,47% | 62,15% | 14/2856 (0,490%) | 1/2070 (0,048%) |
| Heretic (BF16) | vs Original (ablation) | 0,038135 | 0,033843 | 1,988383 / 7,303712 | -1,82% | 94,74% | 62,08% | 18/2842 (0,633%) | 1/2060 (0,049%) |
| Heretic-Speed | vs Original (total) | 0,078920 | 0,071271 | 1,978592 / 7,232549 | -2,77% | 91,27% | 62,25% | 38/2842 (1,337%) | 1/2060 (0,049%) |
| Heretic-Quality | vs Original (total) | 0,046310 | 0,041072 | 1,992843 / 7,336361 | -1,38% | 93,62% | 62,15% | 24/2842 (0,844%) | 1/2060 (0,049%) |

Corpus privado held-out (referencia Heretic BF16: NLL 2.520004 / PPL 12.428643 / GT Top-1 Acc 55.94%; Original BF16: NLL 2.529321 / PPL 12.544979 / GT Top-1 Acc 56.12%): la tabla está incompleta en la información proporcionada. Se dispone de la fila de Heretic-Speed vs Heretic (quant): KLD micro 0,031687, KLD macro 0,032825, NLL/PPL 2,516369/12,383545, ΔPPL% -0,36%, Top-1 93,08%, GT Top-1 Acc 55,97%, Flip50 6/1639 (0,366%), Flip80 2/1183 (0,169%). El resto de filas no está disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6 GB VRAM en el testbed oficial, con expertos calientes en VRAM y el resto en RAM del sistema.
- GPU recomendadas: RTX 4050 Laptop (6 GB VRAM) validada; cualquier GPU con al menos 6 GB de VRAM y PCIe Gen4 debería ser compatible según el diseño del motor, aunque no se han publicado pruebas en otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 4050 Laptop de 6 GB, siempre que se acompañe de 64 GB de RAM del sistema.
- Opciones de despliegue: exclusivamente `grigoriitropin/Strata-nemochonk-6gb` (`ncx` + `python3 -m server`). No es compatible con `llama.cpp` ni con Strata estándar.
- Latencia y throughput: no disponibles (no se publican cifras de tokens por segundo).
- Configuración de contexto: 512k por defecto con `--kv q8_0 --idx bf16`; para 1M en 6 GB VRAM se usa `--idx bf16-offload` (indexador BF16 en RAM + anillo en VRAM) o `--idx q8_0` (en VRAM, más rápido, con cierta degradación en contexto profundo). Con la variante Quality a 1M se recomienda `--park-mib 2048`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb | 95,2 B | 6,7 B | Hasta 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (packs .strata) |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95,2 B | 6,7 B | No disponible | No disponible | Hugging Face (checkpoint BF16) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2 B | 6,7 B | No disponible | No disponible | Hugging Face (modelo base) |
| DewDgiP/NemoChonk-Nano-95B-A7B-Preview-Strata-6gb | 95,2 B | 6,7 B | No disponible | No disponible | Hugging Face (packs .strata sin ablation) |

No se dispone de datos de rendimiento de los modelos comparables más allá de las métricas de fidelidad de cuantización de la tabla de benchmarks.

## Limitaciones y advertencias

- La ablation de rechazos (refusal ablation) debilita las salvaguardas integradas de rechazo y confirmación en acciones destructivas o irreversibles cuando se usan herramientas conectadas; debe revisarse antes de desplegar en entornos con tool calling.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Idiomas soportados no especificados: no hay garantía de calidad multilingüe fuera de los idiomas de entrenamiento del modelo base.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) impone condiciones específicas de uso comercial que deben consultarse en `LICENSE.md` antes de producción.
- Compatibilidad restringida: requiere el motor `grigoriitropin/Strata-nemochonk-6gb`; no funciona con `llama.cpp` ni con Strata estándar.
- El contexto de 1M en 6 GB VRAM implica compromisos: `--idx q8_0` degrada ligeramente el contexto profundo, y `--idx bf16-offload` es más lento.
- Los pipelines de cuantización y las optimizaciones del motor fueron desarrollados por agentes LLM bajo dirección humana; las métricas de evaluación también fueron generadas por agentes LLM, aunque con scripts reproducibles publicados.
- El repositorio no registra descargas ni likes, y el modelo fue creado en diciembre de 2026; el ecosistema de soporte puede ser limitado.
- El tamaño del repositorio (96,3 GB) requiere espacio de almacenamiento considerable para descargar ambos packs.

## Enlaces

- Hugging Face: https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Heretic-Strata-6gb
- Modelo base (checkpoint Heretic): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base original (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Packs sin ablation: https://huggingface.co/DewDgiP/NemoChonk-Nano-95B-A7B-Preview-Strata-6gb
- Motor Strata-nemochonk-6gb (fork): https://github.com/grigoriitropin/Strata-nemochonk-6gb
- Strata original: https://github.com/Niko1221/Strata
