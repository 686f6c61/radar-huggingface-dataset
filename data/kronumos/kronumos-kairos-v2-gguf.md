# Kronumos/Kronumos-Kairos-v2-GGUF

## Resumen

Kronumos Kairos v2 (GGUF) es la versión cuantizada del modelo Kronumos/Kronumos-Kairos-v2, un modelo de lenguaje de 7.615.616.512 parámetros (~7,6 mil millones) desarrollado por Kronumos y orientado específicamente a la reparación automática de programas (automated program repair, APR) y a tareas de agentes autónomos sobre repositorios de código. La model card lo presenta como un "motor de reparación automática cibernético" con arquitectura "dual-brain" y un submódulo denominado "rust-subcortex", evaluado sobre Princeton SWE-bench Verified. El autor declarado es Muhammad Naufal Daffa.

La relevancia del modelo reside en su propuesta de ejecución local en estaciones de trabajo aisladas (air-gapped) mediante cuantización de 4 y 8 bits, con la promesa de cero coste de API y una reducción del 93,5 % en consumo de tokens frente a enfoques basados en llamadas a servicios externos. Se distribuye en formato GGUF para su uso con llama.cpp y Ollama, lo que permite desplegarlo en hardware de consumo sin depender de infraestructura en la nube.

No obstante, conviene señalar que la información pública disponible es escasa y en gran parte autoafirmada: la model card no detalla la arquitectura interna, el volumen o composición de los datos de entrenamiento, ni publica resultados desglosados por instancia. La etiqueta `qwen2` sugiere una base derivada de la familia Qwen2, pero este extremo no se confirma explícitamente en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen2`; detalles internos no disponibles) |
| Parámetros totales | 7.615.616.512 (~7,6 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits y 8 bits (GGUF; se menciona Q4_K_M) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,4 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema "dual-brain" con un componente llamado "cybernetic sub-cortex" y un submódulo "rust-subcortex", orientado a la reparación de defectos en producción. La etiqueta `qwen2` apunta a una arquitectura transformer derivada de la familia Qwen2, aunque no se especifica el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras innovaciones de inferencia.

En cuanto al entrenamiento, la única referencia es el dataset `princeton-nlp/SWE-bench_Verified`, que se cita como conjunto de evaluación más que como corpus de entrenamiento. No se indica el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La model card menciona una "reducción de tokens del 93,5 %" y "cero diffs sucios" como propiedades del sistema, pero no aporta detalles metodológicos que permitan verificar estas afirmaciones.

## Capacidades

- Generación de texto conversacional con formato de chat basado en etiquetas tipo ChatML (`<|im_start|>`, `<|im_end|>`).
- Reparación automática de programas (program repair) sobre repositorios de código, según la orientación declarada del modelo.
- Razonamiento multi-paso orientado a agentes autónomos (tag `autonomous-agents`).
- Ejecución local en entornos aislados mediante llama.cpp y Ollama.
- Soporte de un canal de "pensamiento" mediante la etiqueta `thought` en el prompt de ejemplo.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- No se documenta soporte de tool calling, function calling, visión, audio ni otras modalidades.

## Casos de uso

- Reparación de regresiones en CI/CD: el modelo puede recibir un fallo de test y un fragmento de código para proponer un parche, integrándose en un pipeline que valide el diff antes de aplicarlo. Su orientación a SWE-bench Verified lo hace adecuado para este escenario.
- Asistencia a desarrolladores en estaciones air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, permite sugerir correcciones de código en entornos sin conexión a internet, algo relevante en sectores regulados.
- Automatización de tareas de mantenimiento de código en Rust: el submódulo "rust-subcortex" declarado sugiere un enfoque específico para detectar y corregir defectos en proyectos Rust.
- Agentes autónomos de resolución de issues: el modelo puede operar en bucles multi-paso que analizan un repositorio, localizan el defecto y generan un parche, siempre que se añada una capa de verificación externa.
- Prototipado de bajo coste: al no requerir API de pago, es adecuado para equipos que quieren experimentar con reparación automática de código sin incurrir en costes por token.
- Evaluación comparativa de técnicas de APR: sirve como referencia local para medir la eficacia de pipelines de reparación frente a modelos comerciales, dado su formato abierto y licencia permisiva.
- Formación y docencia: permite ilustrar el funcionamiento de agentes de reparación de código en un entorno controlado y reproducible.

## Benchmarks y rendimiento

La model card afirma que el modelo resuelve "8 defectos de producción oficialmente resueltos" sobre Princeton SWE-bench Verified, con un 93,5 % de reducción de tokens y coste de API de 0 dólares. No se proporcionan tablas desglosadas por instancia, tasas de resolución porcentuales, ni comparaciones numéricas con otros modelos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| SWE-bench Verified | 8 defectos resueltos | Sin tasa porcentual ni desglose por instancia |
| Reducción de tokens | 93,5 % | Métrica autoafirmada, sin metodología detallada |
| Coste de API | 0 USD | Ejecución local |

## Requisitos de hardware

- VRAM estimada: aproximadamente 4-5 GB para cuantización Q4_K_M y 8-9 GB para cuantización de 8 bits, coherente con un modelo de ~7,6 mil millones de parámetros.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor throughput; A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando cuantización de 4 bits.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/Kronumos/Kronumos-Kairos-v2-GGUF`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kronumos Kairos v2 GGUF | ~7,6 B | No disponible | Reparación automática de código | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-Coder-7B | ~7,6 B | 32K (versión base) | Código general | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-V2-Lite | ~16 B (MoE) | 128K | Código y razonamiento | DeepSeek License | Hugging Face |

La comparación se ofrece a título orientativo: no se dispone de resultados de benchmarks comparables entre Kronumos Kairos v2 y las alternativas citadas, por lo que la superioridad o inferioridad en rendimiento no puede establecerse con los datos proporcionados.

## Limitaciones y advertencias

- La información técnica es escasa: no se documentan arquitectura interna, contexto nativo, datos de entrenamiento ni metodología de evaluación.
- Las métricas declaradas (8 defectos resueltos, 93,5 % de reducción de tokens) no van acompañadas de desglose verificable y deben tratarse con cautela.
- Riesgo de alucinación en la generación de parches: sin validación externa, los diffs propuestos pueden introducir regresiones.
- Soporte limitado al inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto desconocida, lo que dificulta planificar su uso en repositorios grandes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El modelo base y esta versión cuantizada tienen pocas descargas (220) y un único "like", lo que sugiere una validación comunitaria muy limitada.
- No se documenta soporte de tool calling ni de integración con frameworks de agentes estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kronumos/Kronumos-Kairos-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/Kronumos/Kronumos-Kairos-v2
- Documentación oficial: https://kronumos.com/docs
- Sitio web del proyecto: https://kronumos.com
- Preprint (Springer Nature Research Square): https://doi.org/10.21203/rs.3.rs-11205335/v1
- Repositorio GitHub: https://github.com/Tokenectomy-Labs/Kronomus
- ORCID del autor: https://orcid.org/0009-0000-7909-4916
- Dataset de evaluación: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
