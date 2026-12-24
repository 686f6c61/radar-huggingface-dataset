# Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp

## Resumen
NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp es una cuantización de 4 bits publicada por Hygaard sobre el checkpoint Derisked de Blackfrost Research, un modelo multimodal (image-text-to-text) con arquitectura de mezcla de expertos (MoE) de 422B parámetros totales y 24B parámetros activos. El modelo original combina un backbone de lenguaje de 422B, un codificador de visión, un proyector y pesos MTP (multi-token prediction), todo bajo la licencia del ecosistema Mistral 5.

El uso práctico de este checkpoint es permitir la ejecución completa en memoria de los 422B parámetros en un Mac Apple Silicon de 256 GB, manteniendo todos los expertos electrónicos. Hygaard reporta 57,8 tokens/s de decodificación con un prompt de 128K en un M5 Ultra, y hasta 70,4 tokens/s a 32K en modo monousuario.

El paquete usa quantización affine de 8 bits con grupo de 64 para embeddings, cabeza de salida, expertos compartidos, capas densas y ciertas proyecciones de atención y MTP, manteniendo los expertos enrutados en MXFP4 original. El repositorio ocupa 242,9 GB y contiene 66 archivos de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con encoder de visión, proyector y MTP; base mistral_large5 |
| Parámetros totales | 422B (según el autor y el nombre del modelo) |
| Parámetros activos | 24B |
| Longitud de contexto | Hasta 128K en los benchmarks publicados |
| Tipos de cuantización | oQ4e (4,46 BPW), MXFP4 en expertos enrutados, INT8 affine con grupo 64 en otras capas, BF16 en encoder de visión y proyector |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (66 archivos, 226,20 GiB de pesos totales) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 422B parámetros con 24B activos por token, perteneciente a la familia mistral_large5. Incluye un codificador de visión y un proyector, lo que lo habilita para la tarea image-text-to-text. También conserva los pesos MTP (multi-token prediction), donde la cabeza de predicción auxiliar se usa como mecanismo de decodificación especulativa.

El checkpoint publicado por Blackfrost con sufijo Derisked aplica DWM (Domain Weight Modification) con ponderación por curvatura sobre 80 matrices editadas. Hygaard convirtió estas matrices a INT8: la comparación reportada muestra un 98,84 % de top-1 coincidente sobre 8.192 posiciones y una KL divergencia media de 0,001713 nats, con una pérdida de fidelidad mínima frente al referente BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens consumidos ni si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multilingüe (idiomas exactos no disponibles).
- Capacidad multimodal imagen-a-texto gracias al codificador de visión y proyector.
- Razonamiento y tareas de matemáticas y ciencia según los textos de evaluación del autor.
- Generación de código y documentación técnica, también evaluada en las pruebas de fidelidad de cuantización.
- Decodificación especulativa mediante MTP y cabeza de borrador INT4 según el parche PR 6993 de oMLX.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información.
- Modos de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso
- Ejecución local de un modelo de 422B en estaciones de trabajo Mac: permite mantener los 422B parámetros y todos los expertos en memoria en un M5 Ultra de 256 GB con 57,8 tokens/s a 128K, útil para prototipado sin depender de APIs.
- Análisis de documentos largos con visión: combina el contexto de 128K con el encoder de imagen para revisar informes extensos con gráficos o capturas adjuntas en una sola pasada.
- Revisión de código en pipelines internos: la cuantización fue evaluada sobre código y documentación técnica con alta coincidencia top-1 (98,97 % y 99,02 %) respecto a los pesos BF16, indicando un impacto bajo en tareas de programación.
- Procesamiento de logs y conversión a estructuras: el propio autor midió rendimiento generando JSON Lines a partir de logs de trabajos, lo que lo hace adecuado para pipelines ETL locales con prompts largos.
- Investigación sobre cuantización y derisking: la ficha del autor describe métodos reproducibles (DWM, comparaciones KL, fidelidad de ediciones) que sirven como base para estudiar el efecto de la cuantización en modelos MoE grandes.
- Servicio conversacional de baja concurrencia: con dos slots simultáneos a 128K se obtuvieron 62,1 tokens/s combinados durante el solapamiento, apto para asistentes internos con dos sesiones activas.
- Evaluación de estrategias de decodificación especulativa: el uso de una cabeza INT4 de borrador y verificación con cabeza INT8 ofrece un campo de pruebas para técnicas de aceleración en MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento del runtime MLX oMLX 0.8.9 sobre M5 Ultra con prompts de 2.048 tokens de salida, resumidas a continuación:

| Contexto | Streams | Prefill por petición (tokens/s) | Prefill combinado | Decode por petición | Decode combinado |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4K | 1 | 1.636 | 1.636 | 63,4 | 63,4 |
| 4K | 2 | 1.055 | 1.222 | 37,4 | 76,7 |
| 8K | 1 | 1.772 | 1.772 | 63,2 | 63,2 |
| 8K | 2 | 1.145 | 1.381 | 35,4 | 73,4 |
| 16K | 1 | 1.755 | 1.755 | 64,3 | 64,3 |
| 16K | 2 | 1.157 | 1.310 | 42,0 | 91,5 |
| 32K | 1 | 1.712 | 1.712 | 70,4 | 70,4 |
| 32K | 2 | 1.168 | 1.337 | 33,3 | 71,9 |
| 64K | 1 | 1.622 | 1.622 | 66,0 | 66,0 |
| 64K | 2 | 1.120 | 1.276 | 34,8 | 78,8 |
| 128K | 1 | 1.441 | 1.441 | 57,8 | 57,8 |
| 128K | 2 | 1.009 | 1.176 | 27,9 | 62,1 |

Fidelidad de la cuantización sobre las 80 matrices DWM editadas:

| Texto | Posiciones | Coincidencia top-1 | KL media (nats) |
| --- | ---: | ---: | ---: |
| Prosa general | 2.048 | 98,19 % | 0,000947 |
| Matemáticas y ciencia | 2.048 | 99,17 % | 0,001421 |
| Software | 2.048 | 98,97 % | 0,001810 |
| Documentación técnica | 2.048 | 99,02 % | 0,002672 |
| Total | 8.192 | 98,84 % | 0,001713 |

## Requisitos de hardware
- VRAM/almacenamiento: el repositorio ocupa 242,9 GB; los 66 archivos de pesos suman 226,20 GiB, por lo que se necesita un equipo con al menos 256 GB de memoria unificada para cargar todo en memoria.
- Plataforma objetivo: Apple Silicon (M5 Ultra de 256 GB según las pruebas del autor); no se documenta uso en GPU NVIDIA.
- Encaje en GPU de consumo: no aplica al formato MLX; en el formato GGUF no se ha publicado una versión equivalente oficial.
- Runtime: oMLX 0.8.9 con el parche PR 6993 que crea una cabeza de borrador INT4 en memoria; también se requiere soporte para cabezas MTP e INT8 de verificación.
- Prefill medido: entre 1.009 y 1.772 tokens/s por petición según contexto y concurrencia.
- Decode medido: 57,8 tokens/s a 128K en un stream; 27,9 tokens/s por petición y 62,1 tokens/s combinados con dos streams a 128K.
- Tiempo hasta el primer token: 92 s para la primera petición y 223 s para la segunda a 128K con dos stream simultáneos.
- Alternativas de despliegue: llama.cpp, vLLM, TGI u Ollama no están documentadas para este checkpoint; ninguna de ellas soporta directamente safetensors MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- |
| NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp | 422B totales / 24B activos | Hasta 128K medidos | mistral-5-ecosystem-open-weight-license | MLX safetensors 4,46 BPW |
| Blackfrost/NemoChonk-Flash-422B-A24B-Derisked (checkpoint base) | 422B totales / 24B activos | 128K (asumido del base) | no disponible | BF16 / MXFP4 en Hugging Face |
| Alternativas de igual tamaño en MoE (por ejemplo, familias Mistral Large o similares) | No disponible en la información | No disponible | No disponible | No disponible |

No se han encontrado otros modelos comparables de mismo tamaño y familia documentados en la información proporcionada.

## Limitaciones y advertencias
- La licencia `mistral-5-ecosystem-open-weight-license` puede contener restricciones de uso comercial o de redistribución; revisar `LICENSE.md` antes de producción.
- Es un checkpoint cuantizado a 4,46 BPW: aunque la fidelidad top-1 respecto al BF16 es alta en las pruebas del autor, puede degradarse en tareas fuera del dominio evaluado.
- Los idiomas soportados no se especifican; el comportamiento multilingüe no está documentado.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K), por lo que las comparativas de rendimiento intelectual son imposibles de verificar.
- El caso de uso está orientado a Mac Apple Silicon MLX; no se ha verificado funcionamiento en CUDA ni en vLLM.
- Para prompts largos interactivos el propio autor recomienda un solo slot: con dos streams a 128K el decode por petición cae hasta 27,9 tokens/s.
- Riesgo de alucinación y sesgos: no documentado; estos rasgos dependen del modelo base y no se han caracterizado.
- El tiempo hasta el primer token con prompts de 128K y dos peticiones es de 223 s, lo que limita su uso en aplicaciones en tiempo real.
- No se dispone de información sobre el dataset de entrenamiento ni sobre si se aplicó RLHF/DPO, lo que dificulta evaluar posibles sesgos heredados.

## Enlaces
- Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp
- Modelo base (Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Runtime oMLX: https://github.com/jundot/omlx
- Parche de cabeza borrador INT4 (PR 6993): https://github.com/jundot/omlx/pull/6993
- Resultados de rendimiento (CSV): https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp/resolve/main/performance.csv
- Gráfico de throughput por contexto: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp/resolve/main/charts/lines.png
- Gráfico de tasas por petición y totales: https://huggingface.co/Hygaard/NemoChonk-Flash-422B-A24B-Unshackled-oQ4e-mtp/resolve/main/charts/bars.png
