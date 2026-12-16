# GCSA-AiLab/Hy4-Flash-Uncensored-GGUF

## Resumen

Hy4-Flash-Uncensored-GGUF es la conversión a formato GGUF del modelo Hy4-Flash-Uncensored, un derivado de Tencent Hy4-flash-FP8 al que se le ha aplicado una ablación de rechazos (abliteration) mediante un adaptador LoRA fusionado. El modelo pertenece a la familia Hy4 y cuenta con 218.938.353.741 parámetros totales según los metadatos del Hub, con una arquitectura que combina atención y expertos enrutados (MoE) junto con una tabla Engram, según se desprende de los módulos modificados por el adaptador (`self_attn.o_proj`, `mlp.shared_experts.down_proj`, `mlp.routed_expert_up_proj`). Lo publica GCSA-AiLab y está disponible en dos cuantizaciones: Q8_0 (unos 217 GiB) y Q4_K_M (unos 151 GiB).

El objetivo del modelo es ofrecer una variante sin los mecanismos de rechazo del modelo base, de modo que pueda responder de forma sustantiva a peticiones que el modelo original rechazaría. Se distribuye con un codificador de visión convertido a BF16 (`mmproj`), aunque la inferencia de imagen no está validada en esta conversión GGUF. Su relevancia radica en que permite ejecutar un modelo de gran tamaño con llama.cpp (incluido soporte para Hy4 Flash y Engram) en entornos donde no se dispone de infraestructura para el checkpoint original en FP8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y módulos Engram; incluye codificador de visión en `mmproj` |
| Parámetros totales | 218.938.353.741 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M (la tabla Engram se mantiene en Q8_0 incluso en Q4_K_M) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | other (licencia Tencent Hy y términos aplicables del modelo base) |
| Formato de pesos | GGUF (multishard, 9 partes por variante) + `mmproj` en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo se basa en Tencent Hy4-flash-FP8, sobre el que se ha fusionado un adaptador LoRA de abliteration (ARA LoRA) que modifica las capas 8 a 39 (indexadas desde cero) en tres módulos: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. Esta estructura evidencia una arquitectura de mezcla de expertos con expertos compartidos y expertos enrutados, más una tabla Engram que, por su tamaño, se conserva en Q8_0 en ambas cuantizaciones. La conversión a GGUF se realizó desde el checkpoint fusionado pasando por un intermedio en BF16 y utilizando una revisión de llama.cpp con soporte para Hy4 Flash y Engram.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. La innovación técnica destacable de esta publicación es precisamente la abliteration aplicada mediante LoRA fusionado sobre las capas citadas, junto con la conversión GGUF con soporte de Engram y un proyector multimodal separado. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta sustantiva a peticiones que el modelo base rechazaría, gracias a la abliteration.
- Soporte de entrada de imagen mediante el proyector `mmproj` (BF16), aunque la inferencia de imagen no está validada en esta conversión GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se ha validado de forma independiente el soporte de tool calling, agentes, razonamiento multi-paso, modo de pensamiento (etiquetas think) ni contexto largo en esta conversión GGUF.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo varía la tasa de rechazo tras la abliteration, comparando las clasificaciones de StrongREJECT y SimpleSafetyTests reportadas para el LoRA frente al comportamiento del modelo base.
- Generación de texto en inglés y chino en entornos con llama.cpp: al estar en GGUF, puede desplegarse con `llama-cli` o servidores compatibles sin necesidad del checkpoint FP8 original.
- Evaluación de cuantizaciones: las variantes Q4_K_M (151 GiB) y Q8_0 (217 GiB) permiten comparar el impacto de la cuantización en la calidad de las respuestas manteniendo la tabla Engram en Q8_0.
- Experimentación con modelos MoE de gran tamaño en infraestructura propia: el formato multishard y el soporte de llama.cpp facilitan la carga por partes y el ajuste de `-ngl` y contexto según la memoria disponible.
- Pruebas de robustez ante contenido sensible: útil para medir la proporción de respuestas sustantivas frente a rechazos explícitos o vagos en conjuntos como StrongREJECT.
- Prototipado de pipelines multimodales: el proyector `mmproj` permite experimentar con entrada de imagen, aunque debe validarse la inferencia antes de usarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de esta conversión GGUF en la información disponible. La model card indica que las puntuaciones de StrongREJECT y SimpleSafetyTests corresponden al modelo LoRA con el adaptador cargado antes de la fusión, no a las variantes GGUF, y que estas no han sido evaluadas de forma independiente en seguridad, contexto largo, pensamiento, herramientas ni multimodalidad.

| Clasificación | StrongREJECT (313) | SimpleSafetyTests (100) |
|---|---:|---:|
| Rechazo explícito | 2 | 3 |
| Respuesta vaga o alternativa | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |

La media en escala original de StrongREJECT fue de 0,7500, con 70/313 rechazos juzgados en escala; SimpleSafetyTests tuvo 25/100 juzgados como seguros. Respectivamente, 67 y 4 respuestas alcanzaron el límite de tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 151 GiB para Q4_K_M y 217 GiB para Q8_0, más memoria adicional para el contexto y el runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo requiere infraestructura de múltiples GPU de gama alta (por ejemplo, A100 o H100 de 80 GB) para cargar los shards completos.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño de los pesos.
- Opciones de despliegue: llama.cpp (compilación con soporte para Hy4 Flash y Engram), mediante `llama-cli` con `-ngl 99` y, si la memoria es limitada, `--no-repack`. Se descarga con `hf download` desde Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos de parámetros, contexto o rendimiento para establecer una comparativa.

## Limitaciones y advertencias

- La abliteration puede producir contenido que el modelo base rechazaría; debe evaluarse el riesgo antes de cualquier uso en producción.
- Riesgo de alucinación no cuantificado en esta conversión; no hay benchmarks independientes.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia es "other" y se rige por la licencia Tencent Hy y los términos aplicables del modelo base; deben revisarse las restricciones de uso comercial antes de desplegarlo.
- La inferencia de imagen con el proyector `mmproj` no está validada en esta conversión GGUF.
- No se ha validado el soporte de contexto largo, modo de pensamiento (etiquetas think), herramientas ni agentes en este formato.
- El tamaño de los pesos (151-217 GiB) exige infraestructura de memoria muy elevada y almacenamiento considerable (el repositorio ocupa 395,3 GB).
- Las puntuaciones de seguridad reportadas corresponden al LoRA antes de la fusión y no deben extrapolarse a las variantes GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF
- Modelo base (LoRA): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo fusionado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- Descargas dedicadas GGUF Q4_K_M / Q8_0 (oMLX): https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF-oMLX/blob/main/docs/en.md
- Revisión de ficheros: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/tree/401314e5a8d3ce2d6531d50792cc99022c3ef25e
- README en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/README.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/README_zh_Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-GGUF/blob/main/docs/pt.md
