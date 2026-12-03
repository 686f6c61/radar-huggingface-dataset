# abooka8/Qwen3-1.7B-BitSurgeon-GGUF

## Resumen

Qwen3-1.7B-BitSurgeon-GGUF es una cuantización mixta en formato GGUF del modelo denso Qwen3-1.7B de Alibaba Qwen, publicada por el usuario abooka8 bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un experimento de compresión con precisión mixta por tensor ("BitSurgeon") que busca igualar el presupuesto de bytes de una cuantización estándar Q4_K_M con la misma matriz de importancia (imatrix) y comparar la fidelidad resultante mediante divergencia KL.

El interés del artefacto es metodológico: la model card documenta un control negativo honesto en el que la cuantización estándar gana en KLD media (0,063826 frente a 0,078767) mientras que la propuesta de BitSurgeon solo mejora la cola p99.9 (2,548594 frente a 3,168007). Es, por tanto, más útil como evidencia reproducible de evaluación de cuantizaciones que como modelo listo para producción.

El modelo base Qwen3-1.7B es un transformer denso de 2.031.739.904 parámetros con modo de razonamiento y soporte multilingüe. El repositorio ocupa 1,3 GB y contiene un único archivo GGUF de 1.282.396.640 bytes, pensado para ejecutarse con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; el ejemplo de la model card usa `-c 8192` |
| Tipos de cuantizacion | GGUF de precisión mixta por tensor (mapa en `recipe.yaml`); comparable en bytes a Q4_K_M |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), compatible con llama.cpp `ggml >= 1.0.0` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. Esta publicación no entrena ni ajusta el modelo: aplica una receta de cuantización de precisión mixta ("BitSurgeon") guiada por una imatrix concreta (SHA-256 `e1d7f1fb...`) y un presupuesto de bytes fijado para igualar el de una cuantización Q4_K_M de referencia con la misma imatrix. La receta exacta por tensor está en `recipe.yaml` y el contrato de bytes en `release_manifest.json`.

La evaluación de fidelidad se realizó con ventanas held-out de Wikitext-2 mediante `llama-perplexity -c 512 --chunks 8` contra logits de referencia en FP16, midiendo KLD media y KLD en la cola p99.9. El resultado documentado es un control negativo: la cuantización estándar obtiene mejor KLD media y BitSurgeon solo mejora la cola extrema. Además se incluye evidencia de BFCL v4 con certificación TOST ±2 p.p. y prueba de McNemar, aunque los ítems brutos no se conservaron y solo quedan resultados emparejados. No se documentan datos de entrenamiento, RLHF ni DPO propios de esta publicación.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del modelo base Qwen3-1.7B.
- Modo de razonamiento del modelo base Qwen3 (etiquetas think), sujeto a que la cuantización preserve el comportamiento original.
- Generación de código y matemáticas a nivel del modelo base de 1,7B.
- Soporte multilingüe del modelo base (no verificado en esta cuantización).
- Compatible con endpoints de Hugging Face y con llama.cpp/llama-server.
- Evaluación funcional de tool calling mediante BFCL v4 documentada en el pasaporte de evidencia.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en cuantización: usar el par candidato/estándar con la misma imatrix para reproducir el protocolo KLD sobre Wikitext-2 y validar metodologías de compresión por tensor.
- Evaluación de fidelidad en colas: analizar el comportamiento p99.9 frente a la media para decidir si una receta mixta es aceptable en tareas sensibles a errores extremos.
- Despliegue ligero en CPU o GPU modesta: con 1,3 GB de pesos cabe en entornos con poca VRAM y sirve para prototipos de generación de texto.
- Pruebas de tool calling en local: el pasaporte BFCL permite contrastar el comportamiento del candidato frente al stock en tareas de function calling.
- Reproducibilidad de pipelines de release: `release_manifest.json` y `recipe.yaml` sirven como plantilla para empaquetar cuantizaciones con contrato de bytes y verificación SHA-256.
- Docencia y formación: ejemplo práctico de control negativo y de cómo reportar resultados que no favorecen a la propuesta del autor.
- Servidor de inferencia experimental: `llama-server` con `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 8192` como configuración de referencia.

## Benchmarks y rendimiento

| Metrica | BitSurgeon (candidato) | Stock Q4_K_M + misma imatrix |
|---|---:|---:|
| KLD media | 0,078767 | 0,063826 |
| KLD p99.9 | 2,548594 | 3,168007 |
| Delta de fichero | -43.008 B | referencia |
| Bytes del fichero | 1.282.396.640 | no disponible |
| Bytes de payload tensorial | 1.276.444.672 | no disponible |

El autor indica explícitamente que el throughput no se ha medido ("Throughput not benchmarked") y que `passport/bench.json` contiene el estado de control negativo. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,5-2 GB con los pesos en memoria y contexto corto; el KV cache en q8_0 a 8.192 tokens añade aproximadamente 0,5-1 GB según configuración.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para offload completo; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF que soporte `ggml >= 1.0.0`. No se soportan `ik_llama`, GGUF fragmentado ni MoE no fusionado.
- Latencia y throughput: no disponibles; el autor no los ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Qwen3-1.7B-BitSurgeon-GGUF | 2,03 B | 32.768 (base) | GGUF mixto | Apache 2.0 | Control negativo en KLD media; mejor p99.9 |
| Qwen/Qwen3-1.7B (original) | 2,03 B | 32.768 | safetensors/BF16 | Apache 2.0 | Referencia de fidelidad máxima |
| Qwen3-1.7B en Q4_K_M estándar | 2,03 B | 32.768 | GGUF | Apache 2.0 | Ganador en KLD media según el autor |
| Qwen3-1.7B en Q8_0 | 2,03 B | 32.768 | GGUF | Apache 2.0 | Mayor tamaño, menor pérdida de fidelidad |

No se dispone de comparaciones con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- La cuantización empeora la KLD media frente a Q4_K_M estándar (0,078767 frente a 0,063826); no es una mejora global de fidelidad.
- La mejora se limita a la cola p99.9, que puede no traducirse en mejor calidad percibida en uso general.
- El throughput no está medido; no hay garantías de rendimiento en producción.
- Los ítems brutos de BFCL no se conservaron; solo quedan resultados emparejados, lo que limita la auditoría independiente.
- Solo soporta transformers densos y MoE 3D fusionado de Qwen3; quedan fuera MoE no fusionado, SSM/MTP, GGUF fragmentado, `ik_llama` y AutoRound.
- La calibración con dominios reales de 2.000 trazas o más está fuera del alcance de la v1.0.
- Riesgo de alucinación y sesgos heredado del modelo base Qwen3-1.7B, no evaluado en esta publicación.
- Idiomas soportados no verificados en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/abooka8/Qwen3-1.7B-BitSurgeon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BFCL v4: https://gorilla.cs.berkeley.edu/leaderboard.html
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
