# johnhenderson11/af_head_223

## Resumen

`johnhenderson11/af_head_223` es un repositorio de pesos publicado por el usuario `johnhenderson11` bajo la etiqueta de proyecto AFFiNE SN120, correspondiente a la ronda r000297 y al UID de minero 223. Según la model card, contiene la "cabeza" (head) actual del modelo completamente plegada (fully folded), junto con un manifiesto `affine-head.json` que registra hashes SHA-256. El maestro en fp32 se omite de forma deliberada porque, según el autor, no es necesario para inferencia.

El repositorio se etiqueta con `qwen3_5` y `affine`, lo que sugiere que la cabeza se construye sobre una arquitectura de la familia Qwen 3.5, aunque la model card no documenta la arquitectura base, el entrenamiento ni los datos utilizados. Los metadatos del Hub indican 9.409.813.744 parámetros en los pesos completos y un tamaño de repositorio de 18,8 GB, coherente con pesos en precisión alta (fp16/bf16) en formato safetensors.

Su relevancia es limitada y contextual: se trata de un artefacto de un pipeline distribuido o de minería (SN120, probablemente subnet 120 de Bittensor), sin descargas ni likes en el momento de la consulta. No es un modelo listo para uso general y debe tratarse como un componente experimental de un sistema mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `qwen3_5`; cabeza plegada sobre modelo base no especificado) |
| Parametros totales | 9.409.813.744 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el maestro fp32 no se incluye) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de la etiqueta `qwen3_5`, que apunta a un transformer de la familia Qwen 3.5, y de la etiqueta `affine`, que sugiere algún tipo de transformación afín o plegado de capas/cabezas. La model card indica que el repositorio contiene la cabeza actual completamente plegada y que el maestro en fp32 se omite intencionadamente por no ser necesario para inferencia.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. El único artefacto adicional mencionado es `affine-head.json`, que contiene el manifiesto público de la cabeza y hashes SHA-256 para verificación de integridad.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se indican capacidades multilingües.
- No se indican capacidades especiales (modo thinking, visión, audio).
- Por la etiqueta `qwen3_5` cabría esperar capacidades de generación de texto y código propias de la familia Qwen, pero no hay confirmación en la model card.

## Casos de uso

- Verificación de integridad de pesos: el repositorio incluye `affine-head.json` con hashes SHA-256, lo que permite validar que los pesos descargados coinciden con el manifiesto publicado antes de cargarlos en un pipeline.
- Integración en un pipeline de minería SN120: el artefacto está asociado a un UID de minero y a una ronda concreta (r000297), por lo que su uso natural es alimentar el nodo de evaluación o agregación de esa subnet.
- Reproducción de una ronda concreta: al estar etiquetado con ronda y versión de cabeza, permite reproducir el estado exacto de un experimento o comparación entre rondas.
- Investigación sobre plegado de cabezas (affine folding): útil para estudiar cómo se comporta una cabeza plegada frente a su maestro fp32 en tareas de inferencia.
- Base para experimentos de ajuste sobre Qwen 3.5: si se confirma la arquitectura base, podría servir como punto de partida para fine-tuning, aunque requeriría documentación adicional.
- Auditoría de artefactos de terceros: el tamaño (18,8 GB) y los hashes permiten incorporar el modelo a un catálogo interno con control de versiones y verificación criptográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9.409.813.744 parámetros, en fp16/bf16 se necesitarían aproximadamente 18-19 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, encajaría en GPUs con 24 GB o más (RTX 4090, A6000, L40S) en fp16, y en GPUs de 40-80 GB (A100, H100) para mayor margen y throughput.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en fp16 con contexto corto, y en GPUs de 12-16 GB solo con cuantización agresiva; no confirmado.
- Opciones de despliegue: no disponible. Al ser safetensors y estar etiquetado como `qwen3_5`, cabría esperar compatibilidad con vLLM, TGI o transformers si la arquitectura base se confirma, pero no hay documentación al respecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables ni ofrece datos de rendimiento que permitan una comparación rigurosa. La etiqueta `qwen3_5` sugiere relación con la familia Qwen 3.5, pero no se dispone de especificaciones del modelo base para contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entrenamiento, datos, idiomas ni capacidades; cualquier uso en producción requiere inspección directa de los pesos y del manifiesto.
- Licencia `other`: no se especifican los términos de uso comercial; es imprescindible revisar el archivo de licencia del repositorio antes de cualquier despliegue.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación: no evaluado; al no conocerse el entrenamiento ni el ajuste, no puede descartarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no disponibles; la longitud de contexto no se indica.
- Artefacto de pipeline: el repositorio parece un componente de un sistema de minería (SN120), no un modelo autónomo listo para uso general; cargarlo sin el resto del pipeline puede no producir resultados útiles.
- Maestro fp32 omitido: el autor indica que no es necesario para inferencia, pero esto impide reproducir el entrenamiento o auditar el proceso de plegado con precisión total.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnhenderson11/af_head_223
- Manifiesto de la cabeza (referenciado en la model card): `affine-head.json` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
