# Atlas3D/Qwen4-35B-A3B-GGUF

## Resumen

Atlas3D/Qwen4-35B-A3B-GGUF es una colección de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y capacidades declaradas de imagen-texto-a-texto. El autor, Atlas3D, distribuye cuatro "trunks" cuantizados (Atlas-Q4_K_M, Atlas-IQ4_XS, Atlas-Q3_K_M, Atlas-IQ3_M) junto con tablas PLE separadas, un módulo MTP de decodificación especulativa y un proyector multimodal mmproj en BF16. La licencia es Apache 2.0, lo que facilita su uso comercial, y el repositorio ocupa 116,8 GB.

La propuesta diferencial del autor es lo que denomina "zero-cleaving": preservar los 256 expertos enrutados por capa en las 123 tensores MoE, mantener los 41 routers en F32 y evitar tensores MoE en INT2/IQ2/IQ1, algo poco habitual en cuantizaciones agresivas de modelos MoE. Además, el autor incluye un andamiaje de verificación reproducible (checksums SHA-256, scripts de perplejidad, sondas de aguja y comprobaciones funcionales) con una declaración explícita de qué no certifica el paquete.

Es relevante ahora porque las cuantizaciones GGUF de modelos MoE grandes son el vehículo habitual para desplegar estos modelos en hardware de consumo, y la transparencia del autor sobre los límites de su verificación (cobertura pequeña, pruebas en una sola V100-32GB, visión no probada en inferencia real) ofrece un marco realista para evaluar su idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen/Qwen4-35B-A3B; incluye proyector multimodal mmproj y módulo MTP para decodificación especulativa |
| Parametros totales | 35.896.231.808 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (el número de expertos activos por token no se explicita en la información; se preservan 256 expertos enrutados por capa en 123 tensores MoE) |
| Longitud de contexto | no disponible como cifra oficial; se han ejecutado pruebas de recuperación con aguja a 16K y 44K tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (trunks); PLE-IQ4_NL y PLE-Q8_0 (tablas PLE); MTP-Q8_0; mmproj-BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos de aproximadamente 35,9 mil millones de parámetros totales. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aquí. El paquete GGUF conserva 256 expertos enrutados por capa en los 123 tensores MoE de los bloques 0 a 40, con 41 routers en F32, lo que sugiere una arquitectura MoE densa en expertos con enrutamiento por capa.

La innovación técnica del paquete es la estrategia de cuantización "zero-cleaving" (sin eliminación de expertos) combinada con tablas PLE (per-layer embeddings) separadas, un módulo MTP (multi-token prediction) en Q8_0 para decodificación especulativa y un proyector multimodal mmproj en BF16. El autor acompaña el paquete con un arnés de verificación que incluye comprobaciones de checksum, cabecera GGUF, perplejidad sobre 9 ventanas de 512 tokens, sondas funcionales (10 hechos, 3 funciones Python, 1 comprobación JSON) y pruebas de recuperación con aguja a 16K y 44K tokens. No se dispone de información sobre el proceso de entrenamiento del modelo base más allá de lo indicado.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen-texto-a-texto según el pipeline declarado y el proyector mmproj incluido, aunque el autor advierte que la inferencia multimodal no se ha probado en este repositorio (solo se verificó el digesto SHA-256 y la cabecera GGUF del mmproj).
- Generación de código: las pruebas funcionales incluyen 3 funciones Python y 1 comprobación de JSON crudo.
- Recuperación de información en contexto largo: pruebas de aguja superadas a 16K tokens en los 4 trunks y a 44K tokens en Atlas-Q4_K_M y Atlas-IQ3_M.
- Decodificación especulativa mediante el módulo MTP-Q8_0 (probado solo con una comprobación de humo HTTP 200 y 1 test de código).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: los trunks Atlas-Q3_K_M y Atlas-IQ3_M están diseñados para mantener un pico de VRAM de proceso inferior a 12 GiB (9,426 GiB y 9,609 GiB respectivamente) mediante offload de expertos MoE y per_layer_token_embd a CPU, lo que permite ejecutar un MoE de 35,9B en tarjetas de 12 GB.
- Servicio de chat conversacional con contexto largo: el modelo ha superado pruebas de recuperación con aguja a 16K y 44K tokens, lo que lo hace adecuado para asistentes que necesitan mantener conversaciones multi-turno con documentos extensos.
- Generación de código en pipelines de CI/CD: las pruebas funcionales de Python y JSON, junto con el soporte de llama.cpp, permiten integrarlo en flujos de generación y validación de código, aunque la cobertura de pruebas es reducida.
- Prototipado de aplicaciones multimodal: el proyector mmproj-BF16 incluido permite experimentar con entrada de imagen, si bien el autor advierte que la inferencia imagen-texto no se ha validado en este repositorio y debe probarse antes de usarla en producción.
- Investigación en cuantización de modelos MoE: el paquete incluye scripts de verificación (verify_local_gguf.py), checksums y recibos de ejecución que permiten reproducir y auditar el comportamiento de las cuantizaciones, útil para estudiar el impacto de la cuantización en modelos con 256 expertos por capa.
- Evaluación de decodificación especulativa: el módulo MTP-Q8_0 permite probar decodificación multi-token en llama.cpp, aunque el autor solo reporta una comprobación de humo y no datos de aceleración.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integración comercial sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas internas de verificación:

| Prueba | Resultado reportado |
|---|---|
| Perplejidad (9 ventanas de 512 tokens) | 4,133–4,437 en los 4 trunks, sin NaN ni infinitos |
| Python (3 funciones) | 3/3 en los 4 trunks |
| JSON crudo (1 comprobación) | 1/1 en los 4 trunks |
| Aguja a 16K | Superada en los 4 trunks |
| Aguja a 44K | Superada en Atlas-Q4_K_M y Atlas-IQ3_M; no probada en Atlas-IQ4_XS y Atlas-Q3_K_M |
| Atlas-Q4_K_M + PLE-Q8_0 | Perplejidad 4,1385 ± 0,2125 |
| MTP-Q8_0 | HTTP 200 + 1 test de código superado |

Estas cifras provienen de un arnés propio con cobertura pequeña (9 ventanas de perplejidad, 10 hechos, 3 funciones Python) y no equivalen a benchmarks de referencia de la comunidad. El autor advierte que las pruebas funcionales comparten conceptos con el fichero de calibración imatrix (2/3 tareas de código y 3/10 hechos), lo que puede inflar los resultados.

## Requisitos de hardware

- VRAM estimada: los trunks Q3_K_M e IQ3_M mantienen un pico de proceso de 9,426 GiB y 9,609 GiB respectivamente con offload de expertos a CPU; los trunks Q4_K_M e IQ4_XS requieren más VRAM (no se reporta cifra exacta).
- GPU recomendadas: el autor verificó todo en una Tesla V100-PCIE-32GB (sm_70); no se probaron tarjetas RTX de consumo (8, 12, 16, 24 GB) ni WSL2 en Windows 10/11.
- Cabe en GPU de consumo: los trunks Q3_K_M e IQ3_M están diseñados para caber en 12 GB con offload, pero esta configuración no se probó en hardware de consumo real, solo en V100.
- Opciones de despliegue: llama.cpp (commit c3e91d61a262592ee475a3f8fd4c48253a0e4432 verificado); compatible con endpoints según los tags, pero no se detallan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no se reportan cifras de latencia ni throughput; el autor advierte que las mediciones de velocidad de Q4_K_M, IQ4_XS y Q3_K_M se realizaron junto a cuantización en CPU en segundo plano, lo que confunde la comparación entre variantes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B (Apache 2.0, 35,9B parámetros totales, MoE) es la alternativa directa sin cuantizar; las cuantizaciones GGUF de la comunidad para el mismo modelo base serían los comparables naturales, pero no se han proporcionado datos de rendimiento de esas alternativas. No disponible.

## Limitaciones y advertencias

- El autor declara explícitamente `certifies_zero_unknowns: false`: superar los scripts de checksum, cabecera GGUF, perplejidad y sondas de humo no certifica precisión, seguridad, ausencia de regresiones silenciosas ni comportamiento fuera de los prompts y hardware probados.
- La inferencia multimodal (imagen-texto-a-texto) no se ha probado: solo se verificó el digesto SHA-256 y la cabecera GGUF del mmproj, con cero prompts de imagen ejecutados.
- Cobertura de evaluación muy reducida: perplejidad sobre 9 ventanas de 512 tokens, 10 hechos, 3 funciones Python y 1 comprobación JSON; además, estas pruebas comparten conceptos con el fichero de calibración imatrix, lo que puede inflar los resultados.
- Solo 4 trunks con PLE-IQ4_NL ejecutaron la suite completa; PLE-Q8_0 solo ejecutó una ablación de perplejidad y MTP-Q8_0 solo una comprobación de humo.
- Las pruebas de offload a 12 GiB se hicieron con 3.522 tokens de prompt, no con 16K o más.
- Todo se verificó en una única V100-32GB; no se probaron GPU de consumo reales ni WSL2.
- Los pesos cuantizados heredan las alucinaciones del modelo base Qwen/Qwen4-35B-A3B y la deriva propia de la cuantización; no hay garantía de factualidad general.
- Los idiomas soportados no se detallan en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (commit verificado): https://github.com/ggml-org/llama.cpp/commit/c3e91d61a262592ee475a3f8fd4c48253a0e4432
- Repositorio Strata (no probado en este paquete): https://huggingface.co/Niko1221/Strata
