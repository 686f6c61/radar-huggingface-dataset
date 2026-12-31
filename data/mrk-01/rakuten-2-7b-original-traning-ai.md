# MrK-01/Rakuten-2-7B-original-traning-AI

## Resumen

Human Wisdom 7B JA es una derivación cuantizada en formato GGUF (Q4_K_M) del modelo Rakuten/RakutenAI-7B-instruct, publicada por el usuario MrK-01 bajo licencia Apache 2.0. El modelo base es de arquitectura Mistral-7B (transformer denso de 7.000 millones de parámetros), ajustado por Rakuten para instrucciones en japonés e inglés, y aquí se redistribuye en una versión cuantizada a 4 bits de 4,15 GB para su uso con llama.cpp y Ollama.

La relevancia práctica de esta ficha es doble: por un lado demuestra el flujo de derivación comunitaria de un modelo japonés bajo licencia permisiva con cuantización estándar; por otro, incorpora artefactos de verificación automatizada (sumas SHA-256, informe de evaluación de 5 pilares y métricas de QLoRA) que pretenden dar trazabilidad a la publicación. La ventana de contexto, los parámetros activos y el número exacto de idiomas no están documentados de forma explícita en la información disponible.

El modelo está etiquetado como text-generation y soporta japonés e inglés, con un template de chat tipo Mistral (USER/ASSISTANT). Su uso principal es inferencia local o en servidores modestos: con 4,15 GB en Q4_K_M cabe en tarjetas de 6-8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-v0.1 según la model card) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `human-wisdom-7b-ja-q4_k_m.gguf`) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Rakuten/RakutenAI-7B-instruct |
| Tamano del archivo | ~4,15 GB (Q4_K_M) |
| Libreria de inferencia | llama.cpp, Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7.000 millones de parámetros, heredado de la familia Mistral-7B-v0.1 y posteriormente ajustado por Rakuten (RakutenAI-7B-instruct). La model card indica que el derivado se ha entrenado/ajustado con QLoRA, según la etiqueta `qlora` y el artefacto `reports/optimal_epoch_report.json` (métricas de un optimizador automático de épocas). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta la longitud de contexto original del modelo base.

La innovación declarada no es arquitectónica, sino de proceso: la publicación incluye una pasada de verificación "Fail-Closed 5-Pillar Gate" que comprueba integridad criptográfica (SHA256SUMS), entropía/morfología en 2D, perplejidad, 14 casos de red-teaming anti-abuso/anti-militar, capacidad funcional y rendimiento con `llama-bench`. Todo ello se publica como artefactos JSON junto al GGUF. Es un enfoque de trazabilidad poco común en derivados comunitarios.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Ajuste a instrucciones (instruct) mediante un template de chat estilo Mistral (`USER: ... ASSISTANT:`).
- Respuestas detalladas y formales, según el prompt de sistema sugerido en la model card.
- Evaluación de capacidad funcional y red-teaming documentada en el informe de 5 pilares.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Modo thinking, visión o audio: no disponibles.
- Capacidad de integración en pipelines RAG por la etiqueta `graph-rag`.

## Casos de uso

- Asistencia conversacional en japonés: el modelo hereda el ajuste de instrucciones de RakutenAI-7B-instruct, por lo que puede atender conversaciones con el template USER/ASSISTANT en local o en servidores pequeños.
- Prototipado de aplicaciones RAG sobre documentos en japonés: la etiqueta graph-rag sugiere su uso en pipelines de recuperación; el tamaño de 4,15 GB permite desplegar múltiples instancias en una sola GPU.
- Chat de atención al cliente en empresas japonesas: al ser Apache 2.0 y derivado de Rakuten, puede integrarse en productos sin restricciones de licencia comercial, siempre cumpliendo las cláusulas de atribución.
- Generación y resumen de texto técnico en inglés y japonés: útil para documentación bilingüe y traducciones asistidas con el modelo base instruct.
- Experimentación académica sobre cuantización: el repositorio publica artefactos de evaluación de perplejidad y `llama-bench`, lo que permite reproducir el impacto de Q4_K_M frente al modelo original.
- Auditoría de seguridad en despliegues: el informe de 14 casos de red-teaming anti-abuso y anti-militar sirve como referencia previa antes de desplegar el modelo en entornos corporativos.
- Inferencia en portátiles o estaciones sin GPU dedicada: al requerir ~6 GB de RAM/VRAM, puede ejecutarse en dispositivos con 16 GB de RAM usando llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo menciona que se generan artefactos de evaluación propios (perplejidad, 14 casos de red-teaming y `llama-bench`), pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: ~6 GB o más para el archivo Q4_K_M de 4,15 GB (según la propia model card).
- GPU recomendadas: tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4090); en servidores, A100/H100 son sobredimensionadas para 7B en Q4.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB en adelante (RTX 3060 12 GB, RTX 4070, RTX 4090) con contextos moderados; también en Apple Silicon con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli` / `llama-completion`), Ollama (`ollama run hf.co/MrK-01/Rakuten-2-7B-original-traning-AI:Q4_K_M`), y cualquier runtime compatible con GGUF (LM Studio, KoboldCpp). vLLM y TGI no están documentados para este archivo GGUF.
- Latencia/throughput estimados: no disponibles en la información proporcionada; el repositorio incluye resultados de `llama-bench` pero no se han transcrito a la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Human Wisdom 7B JA (este) | 7B denso | No disponible | ja, en | Apache 2.0 | GGUF Q4_K_M en HF |
| Rakuten/RakutenAI-7B-instruct | 7B denso | No disponible | ja, en | Apache 2.0 | Pesos originales en HF |
| mistralai/Mistral-7B-v0.1 | 7B denso | 8k (original Mistral v0.1) | en | Apache 2.0 | Pesos y múltiples cuantizaciones |
| Mistral-7B-Instruct-v0.2 | 7B denso | 32k | en | Apache 2.0 | Pesos y GGUF |

## Limitaciones y advertencias

- Solo se publica una cuantización Q4_K_M; la pérdida de calidad frente a los pesos originales no se cuantifica en la model card.
- El modelo está optimizado para japonés e inglés; su rendimiento en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0 con requisitos de atribución: es obligatorio conservar el archivo NOTICE, el aviso de modificación (sección 4(b)) y la cláusula de no endoso (sección 6, "no avalado por Rakuten ni Mistral AI").
- Riesgo de alucinación típico de modelos de 7B en instrucciones complejas; no hay benchmarks públicos que lo acoten.
- La verificación de 5 pilares es un proceso interno del autor; los resultados concretos de los 14 casos de red-teaming no se detallan en la información disponible.
- El repositorio no documenta la longitud de contexto real soportada en la cuantización GGUF, lo que puede afectar a pipelines de RAG con documentos largos.
- Descargas y likes registrados: 0 en el momento de la consulta; se trata de una publicación muy reciente (2026-12-31) sin validación externa.
- No se recomienda su uso en producción crítica sin una evaluación propia en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/MrK-01/Rakuten-2-7B-original-traning-AI
- Modelo base: https://huggingface.co/Rakuten/RakutenAI-7B-instruct
- Modelo upstream de Mistral (citado en la model card): https://huggingface.co/mistralai/Mistral-7B-v0.1
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
- Artefactos de evaluación dentro del repo: `SHA256SUMS.txt`, `reports/gguf_enterprise_eval_report.json`, `reports/optimal_epoch_report.json`
