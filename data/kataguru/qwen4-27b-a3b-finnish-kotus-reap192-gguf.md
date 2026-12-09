# kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF

## Resumen

Kataguru Qwen4-27B-A3B Finnish-Kotus REAP-192 es una cuantización GGUF podada del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptada al finlandés y al inglés por Jari Katajisto (Kataguru Research). El modelo parte del checkpoint BF16 Qwen4-35B-A3B (Apache-2.0) y aplica una poda estructurada de expertos denominada Bilingual REAP-192, que reduce de 256 a 192 expertos enrutados por capa en las 40 capas del decodificador más la capa MTP, eliminando únicamente los 64 expertos de menor saliencia asociados a idiomas distintos del finlandés y el inglés. El resultado es un MoE con arquitectura híbrida (GDN/QSA/GR) que conserva visión nativa (ViT con proyector mmproj) y decodificación especulativa MTP.

El objetivo declarado es ejecutar el modelo completo, con las 40 capas en GPU, en tarjetas de consumo de 12 GB de VRAM (RTX 3060 12 GB, 4070, 4070 Super, 5070), manteniendo calidad estadísticamente equivalente al modelo completo de 35B en pruebas de código ejecutable. La tabla N-gram PLE de la capa 1 (20,48B parámetros) se mantiene en CPU mediante mmap con cuantización IQ4_NL, de modo que no consume VRAM. El autor reporta 27,6B parámetros no PLE con 3,0B activos.

La relevancia actual reside en la combinación de tres factores: poda de expertos con preservación de capacidades bilingües y de código, cuantización agresiva (hasta IQ2XS) con imatrix específica, y soporte de visión y MTP dentro del mismo presupuesto de VRAM. El modelo está pensado para automatización industrial (PLC, CNC, IEC 61131-3) y generación de código en finlandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (GDN/QSA/GR) con visión ViT y MTP; poda REAP-192 (192/256 expertos enrutados por capa) |
| Parametros totales | 48.116.926.336 (safetensors reportados); 27,6B no PLE + 20,48B PLE en capa 1 según el autor |
| Parametros activos | 3,0B (no PLE) |
| Longitud de contexto | 16K–32K verificados en las tablas de VRAM (no se especifica máximo oficial) |
| Tipos de cuantizacion | GGUF IQ2S, IQ2XS (perfiles APEX-12GB); imatrix bilingüe REAP-192; PLE en IQ4_NL; proyector de visión Q8_0 |
| Idiomas soportados | Inglés (en), finlandés (fi) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj separado en Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos dispersa con componentes híbridos GDN (gated delta network), QSA y GR, más una tabla N-gram PLE en la capa 1 y una cabeza MTP en la capa 40 para decodificación especulativa. La variante Finnish-Kotus parte de ese checkpoint y se adapta al finlandés; el autor indica que 384 expertos entrenados en BF16 para finlandés quedan bloqueados sin modificar durante la poda.

La poda REAP-192 aplica saliencia exacta en BF16 calculada como p_e * ||h_e||_2 sobre el tronco y la capa MTP-40, eliminando los 64 expertos de menor saliencia por capa correspondientes a idiomas extranjeros distintos del finlandés y el inglés. No hay fusión de expertos y se preservan íntegros los 512 neuronas intermedias de cada experto conservado. La cuantización usa una imatrix bilingüe nueva (100 chunks, con --nextn y --process-output), limitada a Q6_K como máximo, con hyper-conexiones GR de 4 flujos en BF16. El autor reporta retención del 96,76% de la energía REAP BF16 bilingüe/código/STEM/visión y del 97,54% en la capa MTP. También se menciona una "selective uncensoring" descrita en el Paper I del autor, sin detalle técnico en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés y finlandés.
- Razonamiento y generación de código, con énfasis declarado en Python y en automatización industrial (PLC, CNC, IEC 61131-3).
- Visión nativa mediante proyector ViT (mmproj-Q8_0), con OCR verificado (PASS) en las pruebas del autor.
- Decodificación especulativa MTP en la capa 40, con velocidades reportadas de 254,2–273,9 tok/s en generación.
- Capacidad multimodal image-text-to-text (pipeline declarado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Contexto largo de 16K–32K verificado en perfiles de VRAM.

## Casos de uso

- Generación de código Python en producción: el autor reporta 80,43% en 184 tests unitarios ejecutables (HumanEval 87,20%, HumanEval+ 82,32%), lo que lo hace adecuado para asistentes de código integrados en pipelines de CI/CD donde se requiere validación automática de las salidas.
- Automatización industrial y programación de PLC: las etiquetas del modelo incluyen plc, cnc e iec-61131-3, por lo que se orienta a generar y revisar lógica de control industrial en entornos con documentación técnica en finlandés o inglés.
- Asistencia en finlandés para documentación técnica: con 66,00% en Kotus-Unseen-200 (IQ2S), supera en 13 puntos porcentuales al modelo completo de 35B según el autor, lo que lo hace útil para redacción y revisión de textos finlandeses.
- OCR y extracción de información de imágenes: el proyector de visión Q8_0 permite procesar capturas, planos o documentos escaneados dentro de 12 GB de VRAM (11,52 GiB con visión en el perfil IQ2XS).
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en RTX 3060 12 GB, 4070 y 5070, permite ejecutar localmente un MoE multimodal sin depender de la nube, útil en entornos con requisitos de privacidad.
- Prototipado rápido con llama.cpp, LM Studio u Ollama: los perfiles GGUF y la inclusión de mmproj facilitan pruebas locales de asistentes multimodales con contexto de 16K–32K.
- Generación de código asistida en finlandés: la combinación de FI-Coder-Exec-20 (65,0% en nivel bajo) y soporte bilingüe permite asistentes de programación para equipos que trabajan en finlandés.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| HumanEval | 87,20% | Perfil REAP192-12GB-IQ2S |
| HumanEval+ | 82,32% | Perfil REAP192-12GB-IQ2S |
| Código ejecutable (n=184) | 80,43% (148/184) | IQ2S; 81,52% en APEX-16GB completo, McNemar p=0,845 |
| FI-Coder-Exec-20 (low) | 65,0% | IQ2S; empatado con APEX-Medium (p=1,000) |
| Kotus-Unseen-200 (off) | 66,00% (132/200) | IQ2S; +13,0 pp sobre 35B completo (53,0%) |
| Kotus-Unseen-200 (off) | 65,00% (130/200) | IQ2XS |
| pp512 / tg128 | 5.460 / 182,9 tok/s | IQ2S, llama.cpp b13029, RTX 5090 |
| pp512 / tg128 | 5.218 / 184,6 tok/s | IQ2XS |
| MTP generación | 254,2 tok/s (IQ2S) / 273,9 tok/s (IQ2XS) | Decodificación especulativa capa 40 |

## Requisitos de hardware

- VRAM en inferencia: 10,97 GiB (IQ2S a 16K), 11,17 GiB (IQ2S a 32K), 11,99 GiB (IQ2S a 32K con visión); 10,51 GiB (IQ2XS a 16K), 10,71 GiB (IQ2XS a 32K), 11,52 GiB (IQ2XS con visión).
- La tabla PLE de la capa 1 (10,73 GiB en IQ4_NL) reside en CPU/mmap y no consume VRAM.
- GPU objetivo: RTX 3060 12 GB, RTX 4070, RTX 4070 Super, RTX 5070. Verificado por el autor en RTX 5090.
- Cabe en GPU de consumo de 12 GB; requiere que el escritorio se ejecute en iGPU o en modo headless para el perfil IQ2S.
- Despliegue: llama.cpp (b13029 verificado), LM Studio, Ollama.
- Tamaño en disco: 20,84 GiB (IQ2S) y 20,37 GiB (IQ2XS), más 586 MiB del proyector de visión.
- Throughput reportado: pp512 de 5.460 tok/s y tg128 de 182,9 tok/s en RTX 5090 (IQ2S); MTP de 254,2–273,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kataguru Qwen4-27B-A3B REAP-192 (este) | 27,6B no PLE / 3,0B activos | 16K–32K | Apache-2.0 | GGUF en HF | Poda REAP-192, visión, MTP, 12 GB VRAM |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF | 35B (256/256 expertos) | no disponible | Apache-2.0 | GGUF en HF | Modelo completo, 16–32 GB VRAM, 81,52% en n=184 |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4 | 35B | no disponible | Apache-2.0 | NVFP4 en HF | Flagship para SGLang, Sigma_15 = 71,02% |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache-2.0 | HF | Modelo base original de Alibaba Qwen |

## Limitaciones y advertencias

- La poda elimina 64 expertos por capa; aunque el autor reporta equivalencia estadística en código (p=0,845), puede haber degradación en dominios no cubiertos por los benchmarks publicados.
- Los benchmarks son autoinformados por el autor en la model card; no se han verificado de forma independiente en la información disponible.
- El modelo está adaptado a finlandés e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea inferior tras la poda de expertos extranjeros.
- La cuantización IQ2S/IQ2XS es muy agresiva; puede introducir artefactos en tareas de razonamiento complejo o generación larga no evaluadas.
- El modelo incluye "selective uncensoring" según el autor; conviene revisar el Paper I antes de usarlo en producción con requisitos de moderación.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de Qwen; verificar la trazabilidad de la cadena de modelos base.
- El perfil de 12 GB requiere gestionar el escritorio en iGPU o headless; en configuraciones con dGPU dedicada a pantalla puede no caber.
- No hay datos publicados sobre tool calling, agentes o modo thinking en esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Variante GGUF completa: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Paper I (Zenodo, concepto): https://doi.org/10.5281/zenodo.24850888
- Paper I (versión v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concepto): https://doi.org/10.5281/zenodo.24967282
- Paper II (versión v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
