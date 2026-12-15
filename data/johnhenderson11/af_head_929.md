# johnhenderson11/af_head_929

## Resumen

`johnhenderson11/af_head_929` es un repositorio de pesos en formato safetensors publicado por el usuario `johnhenderson11` bajo el identificador de un "head" del modelo AFFiNE, asociado a la ronda `r000301` y al miner UID `929`, con etiquetas que lo vinculan a `qwen3_5`, `affine` y `sn120`. El repositorio contiene lo que la model card describe como el "fully folded current head model", es decir, una cabeza de modelo ya plegada y lista para inferencia, sin el maestro en fp32.

Los metadatos del Hub indican 9.409.813.744 parámetros de pesos completos y un tamaño de repositorio de 18,8 GB, lo que es coherente con pesos en precisión de 16 bits para un modelo de ese orden de magnitud. La información pública disponible es muy escasa: no se documentan arquitectura interna detallada, datos de entrenamiento, idiomas soportados ni resultados de benchmarks, y el repositorio no registra descargas ni "likes" en el momento de la consulta.

Su relevancia es acotada y de nicho: se trata de un artefacto de una red o proceso de minería (SN120) más que de un modelo generalista documentado para uso directo por desarrolladores. Cualquier evaluación rigurosa exige inspeccionar el manifiesto `affine-head.json` y los propios tensores, ya que la model card no aporta especificaciones funcionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5` sugiere familia Qwen 3.5; no confirmado en la model card) |
| Parametros totales | 9.409.813.744 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el maestro fp32 no se incluye) |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Las únicas pistas son las etiquetas del repositorio (`qwen3_5`, `affine`, `sn120`), que apuntan a una cabeza derivada de la familia Qwen 3.5 dentro de un esquema denominado AFFiNE y asociado al subred SN120. El repositorio se presenta como el "fully folded current head model" de la ronda `r000301`, con un identificador de versión de cabeza (`c3ba4ec015df1b20e2259499a4559dfaf7832930618ef5790a2fce51d685adae`) y un manifiesto público `affine-head.json` que registra hashes SHA-256.

No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se indica si el "folding" implica fusión de capas, cuantización o alguna transformación equivalente; esa información solo podría obtenerse inspeccionando los tensores y el manifiesto.

## Capacidades

- Generación de texto: no confirmada explícitamente en la documentación disponible.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- La única capacidad verificable es la de servir como cabeza plegada de inferencia dentro del esquema AFFiNE SN120, según la model card.

## Casos de uso

- Evaluación de artefactos de minería SN120: el repositorio permite verificar la integridad de la cabeza publicada comparando los hashes SHA-256 del manifiesto `affine-head.json` con los tensores descargados, lo que es útil para auditoría de rondas (`r000301`) y trazabilidad por miner UID.
- Reproducción de inferencia de una cabeza plegada: al incluir el modelo plegado y no el maestro fp32, el repositorio está pensado para ejecutar inferencia directamente sin necesidad de reconstruir el maestro, lo que simplifica despliegues de solo lectura.
- Integración en pipelines de comparación de cabezas: con 9,4 mil millones de parámetros y safetensors, puede cargarse en frameworks estándar para comparar salidas entre cabezas de distintas rondas o UIDs.
- Investigación sobre esquemas de plegado de pesos: el artefacto sirve como caso de estudio para analizar qué transformaciones se aplican al pasar de un maestro fp32 a una cabeza plegada en 16 bits.
- Benchmarking interno de la red SN120: útil para medir latencia y calidad de la cabeza frente a versiones anteriores, siempre que se disponga de un conjunto de evaluación propio, ya que no hay benchmarks publicados.
- Archivado y replicabilidad: el repositorio conserva la versión exacta de la cabeza con su hash, lo que facilita reproducir resultados de una ronda concreta en el futuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,41 mil millones de parámetros, en fp16/bf16 se requieren aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 9,4 GB; en 4 bits, en torno a 4,7-5,5 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: para fp16 completo, GPU con 24 GB o más (RTX 4090, A10G, L4 de 24 GB, A100 40/80 GB, H100). Para cuantizaciones de 8 o 4 bits, GPU de 12-16 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con margen ajustado, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: al ser safetensors y presumiblemente compatible con la familia Qwen, cabría esperar soporte en vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa creación de Modelfile), aunque ninguna de estas integraciones está confirmada en la documentación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `johnhenderson11/af_head_929` | 9,41 mil millones | No disponible | No disponible | other | Hugging Face (0 descargas) |
| Modelos de la familia Qwen 3.5 de ~9B | ~9 mil millones (según etiqueta) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de ~9B de código abierto (p. ej. Llama 3.1 8B, Gemma 2 9B) | 8-9 mil millones | 8K-128K según modelo | Benchmarks públicos disponibles | Licencias abiertas con condiciones | Amplia disponibilidad |

La comparativa es limitada porque no hay datos de rendimiento ni de contexto para `af_head_929`. La única coincidencia estructural es el orden de magnitud de parámetros (~9B) con modelos abiertos como Llama 3.1 8B o Gemma 2 9B, pero sin benchmarks ni documentación funcional no es posible establecer una comparación de calidad.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, contexto, idiomas ni capacidades; cualquier uso en producción exige inspección previa de los tensores y del manifiesto `affine-head.json`.
- Licencia `other`: no se especifican los términos de uso comercial; es imprescindible localizar el texto completo de la licencia antes de cualquier despliegue.
- Sin datos de sesgo ni de alucinación: no hay información sobre evaluación de sesgos, tasas de alucinación ni comportamiento en dominios sensibles.
- Sin benchmarks publicados: no es posible validar calidad frente a alternativas.
- Repositorio sin tracción: 0 descargas y 0 "likes" en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Ausencia del maestro fp32: el repositorio solo contiene la cabeza plegada, por lo que no es posible reentrenar ni ajustar finamente a partir de este artefacto sin el maestro original.
- Fecha de creación futura en los metadatos (2026-12-15): conviene verificar la consistencia de los metadatos del Hub antes de confiar en ellos.
- Etiqueta `qwen3_5` no confirmada: la pertenencia a la familia Qwen 3.5 es una inferencia a partir de tags, no un dato documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnhenderson11/af_head_929
- Manifiesto de la cabeza (referenciado en la model card): `affine-head.json` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
