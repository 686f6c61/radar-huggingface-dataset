# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all

## Resumen

WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all es un espejo de preservación de una conversión a formato NInfer v3 del modelo Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35 mil millones de parámetros totales y 3 mil millones activos, según la nomenclatura del identificador. El autor original es el equipo Qwen; la conversión a NInfer v3 fue realizada por WaveCut a partir de los pesos GGUF de Unsloth, y LOPATA-AI-Hub publica este snapshot con el único contenido de la tabla PLE cuantizada IQ4_NL y su informe de conversión.

El repositorio se distribuye con licencia Apache 2.0 y contiene un único archivo binario de 11.520.262.144 bytes (aproximadamente 11,5 GB) con SHA-256 `3e80ff27db61a06ada8e8357b68be81318159396b86e38254c9fa235d56c7c24`, además de checksums e informe de conversión. Su propósito declarado es servir como respaldo para el escenario de guionista «Песня → клип» del proyecto LOPATA, un flujo de generación de vídeos musicales.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación general: no es un checkpoint original y se ha procesado para una única librería de inferencia (ninfer). No obstante, el modelo subyacente Qwen4-35B-A3B es un MoE compacto que interesa a quien despliega modelos de razonamiento y generación con requisitos de VRAM moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (según nomenclatura del base model; no disponible en detalle) |
| Parametros totales | 35B (inferido del identificador; no confirmado en la model card) |
| Parametros activos | 3B (inferido del identificador; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (tabla PLE) y par IQ4_XS en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 ( `.ninfer` ), conversión desde GGUF de Unsloth |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada: la model card de este espejo no incluye descripción de capas, atención, ni parámetros de entrenamiento. Por la convención del identificador, se trataría de un transformer Mixture-of-Experts con 35B parámetros totales y unos 3B activos, lo que encaja con la familia Qwen de la generación «4».

Tampoco hay datos sobre tokens de entrenamiento, composición del dataset, fases de alineación (RLHF/DPO/RLVR) ni innovaciones técnicas. El proceso documentado en este repo es únicamente de conversión de formato: WaveCut transformó los pesos GGUF de Unsloth a NInfer v3, y LOPATA-AI-Hub sustituyó la model card el 20 de diciembre de 2026 reteniendo solo la tabla IQ4_NL y el informe de conversión. El binario, el informe, la licencia y el aviso de atribución se conservan sin cambios según el texto del autor.

## Capacidades

- Generación de texto y continuaciones largas en el flujo de guionización del proyecto LOPATA.
- Capacidad de razonamiento y de seguimiento de instrucciones según el modelo base Qwen4-35B-A3B (no confirmado con benchmarks en esta información).
- Uso como guionista en flujos de continuidad narrativa: la model card lo describe como «escritor principal» en experimentos de partitura, verificando anclajes de imágenes, límites de planos y transmisión de acciones entre escenas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad multimodal: no disponible; se menciona uso para «análisis preliminar de imágenes» en un estudio relacionado, pero no se especifica si esas capacidades corresponden a este modelo o a un encoder distinto.
- Capacidades multilingües: no disponibles; la documentación está en ruso e inglés, pero no se especifican idiomas soportados por el modelo.
- Etiquetas think / modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Guionización de vídeos musicales («canción → clip»): el modelo se emplea como planificador de guion en el escenario del proyecto LOPATA, recibiendo la letra o la partitura y produciendo secuencias de planos con instrucciones para un generador de vídeo tipo MiniMax H3.
- Continuidad narrativa entre escenas: en los experimentos de «screenwriting and continuity», el modelo actúa como escritor principal comprobando anclajes de imagen, límites de planos y consistencia de acciones. Adecuado por el formato NInfer que reduce el coste de inferencia en GPU de consumo.
- Preparación de instrucciones para modelos de vídeo: las pruebas miden cómo el modelo prepara las instrucciones que consumirá un generador posterior (H3), lo que resulta útil para pipelines multietapa de generación audiovisual.
- Razonamiento previo en código o tareas agénticas: si el modelo base Qwen4-35B-A3B conserva las capacidades habituales de la familia Qwen, serviría para agentes multi-paso; no obstante, no está verificado en esta ficha y debe validarse empíricamente.
- Despliegue en entornos con VRAM limitada: al ser un MoE con ~3B activos y estar cuantizado IQ4_NL (~11,5 GB en disco), es candidato para ejecución en una GPU consumer de gama alta (24 GB) con contexto moderado.
- Reproducibilidad de experimentos de investigación: al incluir informe de conversión, SHA-256 y checksums, es útil para trabajos que necesiten reproducir resultados de LOPATA sobre el análisis de referencias (estudio MiniMax H3 × Qwen4).
- Archivado y preservación de un checkpoint upstream concreto: el mirror fija una revisión (f11ba7adcab2d13907ca6d264c7428484bf76ff3) por si el repo original cambia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 11,5 GB para el archivo `.ninfer` IQ4_NL (11.520.262.144 bytes); el repositorio completo ocupa 74,2 GB.
- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un MoE de 35B activando ~3B cuantizado a ~4 bits requiere aproximadamente 12-14 GB para los pesos, más KV cache y buffers de contexto; el total depende de la longitud de contexto, que no está confirmada.
- GPUs recomendadas: no especificadas por el autor. Por peso, cabría en una RTX 4090 (24 GB) con contextos moderados; para contextos largos se recomendaría A100 40/80 GB o H100 80 GB.
- ¿Cabe en consumer GPU?: probablemente sí en tarjetas de 24 GB (RTX 4090 / L40S), siempre que el runtime NInfer-all lo permita.
- Opciones de despliegue: el repo indica usar NInfer-all (release `2026-12-19.9` para Windows, https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9) o la app LOPATA, que verifica el kit y descarga los archivos necesarios. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.ninfer`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all (este) | 35B / ~3B activos | no disponible | Apache 2.0 | NInfer v3 (IQ4_NL) | Mirror por LOPATA-AI-Hub |
| WaveCut Qwen4-35B-A3B (repo original) | 35B / ~3B activos | no disponible | Apache 2.0 | NInfer (IQ4_NL + IQ4_XS) | Fuente del conversion |
| Unsloth Qwen4-35B-A3B GGUF | 35B / ~3B activos | no disponible | Apache 2.0 (upstream) | GGUF | Formato de origen de la conversión |
| LOPATA-AI-Hub IQ4_XS (par de pesos) | 35B / ~3B activos | no disponible | Apache 2.0 | NInfer v3 (IQ4_XS) | Repo hermano citado en la model card |

No hay datos de rendimiento ni de benchmarks para comparar numéricamente; la comparación se limita a parámetros, formato, licencia y disponibilidad. Otras alternativas MoE (por ejemplo, familias Mixtral, DeepSeek-MoE o modelos Qwen de generaciones anteriores) no están documentadas en la información disponible y no se comparan aquí.

## Limitaciones y advertencias

- No es un modelo original: es un espejo de preservación de una conversión de terceros (WaveCut sobre pesos de Unsloth). Cualquier problema de cuantización o de conversión se hereda del proceso.
- Formato propietario/experimental: los pesos están en `.ninfer` (NInfer v3), lo que restringe el despliegue a NInfer-all o LOPATA; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Sin benchmarks públicos: no existen cifras de MMLU, HumanEval, GSM8K u otras que permitan medir calidad; se desconoce el impacto de la cuantización IQ4_NL y de la conversión.
- Contexto desconocido: se desconoce la ventana real de contexto tras la conversión; tareas que requieran documentos largos deben validarse antes de producción.
- Idiomas desconocidos: no hay declaración oficial de idiomas soportados; el uso principal documentado está en ruso e inglés.
- Riesgo de alucinación no evaluado: al no haber datos de evaluación, no puede descartarse; debe asumirse en tareas de generación abierta.
- Licencia Apache 2.0 permite uso comercial con atribución y sin restricciones adicionales sobre el peso redistribuido, pero el usuario debe conservar el NOTICE y la atribución del modelo original Qwen.
- Sidetone de contexto de aplicación: el repositorio fue creado para un flujo muy concreto (guionista de vídeo en LOPATA); la model card no describe un uso generalista validado.
- Fecha de snapshot: 20 de diciembre de 2026; conviene verificar si el repo original `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all` sigue en la misma revisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio del modelo base: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Historial de la revisión original f11ba7adcab2d13907ca6d264c7428484bf76ff3: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all/tree/f11ba7adcab2d13907ca6d264c7428484bf76ff3
- Descarga directa del binario IQ4_NL: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all/resolve/main/Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer
- Repo hermano con pesos IQ4_XS: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Releases de NInfer-all (Windows, 2026-12-19.9): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9
- Aplicación LOPATA: https://github.com/PiTrolKun/LOPATA
- Estudio relacionado (MiniMax H3 × Qwen4, informe en inglés): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.en.md
- Estudio relacionado (informe en ruso): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.ru.md
- Estudio de guionización y continuidad (inglés): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-screenwriting-study/blob/main/report.en.md
- Estudio de guionización y continuidad (ruso): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-screenwriting-study/blob/main/report.ru.md
