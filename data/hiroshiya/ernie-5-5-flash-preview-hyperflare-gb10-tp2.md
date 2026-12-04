# hiroshiya/ERNIE-5.5-Flash-Preview-HYPERFLARE-GB10-TP2

## Resumen

ERNIE-5.5-Flash-Preview HYPERFLARE GB10 TP2 es un paquete de runtime preparado por el usuario hiroshiya para servir el checkpoint base `baidu/ERNIE-5.5-Flash-Preview` mediante Hyperflare, el stack de inferencia de NVIDIA, sobre dos nodos DGX Spark con GPU GB10 (arquitectura SM121). No se trata de un modelo nuevo ni de un fine-tune de pesos: es un artefacto de despliegue que empaqueta los pesos del modelo de Baidu junto con el núcleo de Hyperflare exportado específicamente para una topología de dos ranks con tensor parallel 2.

El paquete permite servir el modelo con una ventana de contexto completa de 1.048.576 tokens y aproximadamente 3,9 millones de tokens de caché KV, lo que lo sitúa en la categoría de modelos de contexto largo. Incluye decodificación especulativa mediante MTP (multi-token prediction) con anchuras de 1 a 8 tokens, prefill en fragmentos de 4.096 tokens y una concurrencia configurada de 8 peticiones sobre 2 ranks.

Su relevancia es doble: por un lado, documenta cómo llevar un modelo de Baidu de gran tamaño a hardware Blackwell de consumo profesional (GB10) mediante un PR aún no fusionado en la rama principal de Hyperflare; por otro, sirve como referencia reproducible para quien necesite replicar el despliegue. El soporte de ERNIE-5.5-Flash-Preview no está todavía en la mainline de Hyperflare, por lo que el uso en producción requiere compilar desde una pull request abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Baidu ERNIE-5.5-Flash-Preview); paquete de runtime Hyperflare para SM121 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Draft head en NVFP4 y Markov head en FP8 (según configuración de exportación); cuantizaciones adicionales del checkpoint base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de runtime Hyperflare (rama `gb10-preview`); pesos del checkpoint base en formato original de Baidu (no especificado) |
| Vocabulario | 201.216 tokens |
| Prefill chunk | 4.096 tokens |
| Concurrencia | 8 peticiones · 2 ranks |
| Decodificacion especulativa | MTP, anchuras 1 a 8 (configurado a 7 en el export) |
| Cache KV | ~3,9 millones de tokens, paged latent |
| Tamano del repo | 167 GB |

## Arquitectura y entrenamiento

El modelo subyacente es ERNIE-5.5-Flash-Preview, desarrollado por Baidu, del que esta ficha no dispone de detalles de arquitectura interna, número de parámetros ni composición del dataset de entrenamiento. Lo que sí documenta el paquete es la capa de serving: Hyperflare exporta el checkpoint mediante la herramienta `ignition` con una configuración fija de tensor parallel 2, concurrencia 8, prefill chunk de 4.096 tokens, capacidad especulativa de 128 tokens y presupuesto de grafo especulativo de 64.

La innovación técnica destacable es la combinación de decodificación especulativa MTP con cabezas cuantizadas (draft head en NVFP4, Markov head en FP8) y un modo `--mtp-only`, que restringe la especulación al mecanismo MTP del propio modelo. El runtime usa caché de historial de continuación con estado paginado latente, lo que permite mantener conversaciones largas sin recomputar el prefijo. La topología requiere dos DGX Spark conectados por ConnectX7 y drivers NVIDIA R580 o superiores; TP=4 no está soportado en este paquete y exigiría un export propio.

## Capacidades

- Generación de texto con ventana de contexto de 1.048.576 tokens, adecuada para documentos extensos y conversaciones de muchos turnos.
- Decodificación especulativa MTP con hasta 7 tokens de borrador por paso, orientada a reducir latencia en generación.
- Caché KV de aproximadamente 3,9 millones de tokens con estado paginado, que permite reutilizar historial entre peticiones.
- Concurrencia de 8 peticiones simultáneas sobre 2 ranks.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, multilingüismo) no están documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking en el material proporcionado.

## Casos de uso

- Análisis de documentación técnica extensa: con 1.048.576 tokens de contexto, el modelo puede ingerir manuales completos, bases de código o expedientes legales en una sola pasada sin truncamiento, algo inviable en modelos de 32K o 128K.
- Asistentes conversacionales de larga duración: la caché de historial de continuación con estado paginado permite mantener sesiones multi-turno prolongadas reutilizando el prefijo computado, reduciendo coste por turno.
- Procesamiento por lotes en laboratorio: dos DGX Spark con GB10 ofrecen un entorno de inferencia local para experimentación con modelos de gran tamaño sin depender de la nube.
- Evaluación y benchmarking de stacks de inferencia: el paquete sirve como referencia reproducible para medir Hyperflare frente a vLLM o TGI en hardware Blackwell, con resultados en `BENCH.md` mediante llama-benchy.
- Investigación en decodificación especulativa: la configuración MTP con anchuras 1-8 y cabezas cuantizadas permite estudiar el impacto de la especulación en latencia y calidad.
- Réplica de despliegues multi-nodo: el procedimiento documentado (compilación de `flare`, export con `ignition`, descarga por revisión) sirve de plantilla para llevar otros checkpoints a topologías TP2 sobre GB10.

## Benchmarks y rendimiento

El autor remite a `BENCH.md` para resultados de llama-benchy, pero no se incluyen cifras en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dos nodos DGX Spark (FE o variantes) con GPU GB10 (SM121), conectados mediante ConnectX7.
- Drivers NVIDIA R580 o superiores en ambos nodos.
- Al menos ~170 GiB de almacenamiento libre: ~10 GiB para compilar Hyperflare y ~168 GiB para el paquete de pesos.
- Tensor parallel fijo a 2; TP=4 requiere export propio.
- Concurrencia máxima configurada de 8 peticiones.
- Despliegue mediante `flare` compilado desde fuente (rama con PR498, PR499 y PR500), no mediante vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- No cabe en GPU de consumo convencional (RTX 4090, etc.); el paquete está diseñado exclusivamente para GB10 en configuración de dos nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview (via Hyperflare GB10 TP2) | no disponible | 1.048.576 | Apache 2.0 | Paquete de runtime para 2x DGX Spark; requiere PR no fusionado |
| baidu/ERNIE-5.5-Flash-Preview (checkpoint base) | no disponible | no disponible | Apache 2.0 | Pesos en Hugging Face |
| Alternativas de contexto largo comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El soporte de ERNIE-5.5-Flash-Preview no está en la mainline de Hyperflare; requiere clonar el repositorio, aplicar PR498, PR499 y PR500, y compilar desde fuente, con un conflicto de merge conocido en `runtime_core_pb2.py`.
- Las propiedades del runtime están fijadas en el export (concurrencia 8, prefill chunk 4.096, `--mtp-draft-tokens` 7); no se pueden modificar sin exportar un paquete propio con `ignition`.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validación comunitaria.
- El paquete depende de hardware muy específico (2x GB10, ConnectX7, driver R580+); no es portable a otras configuraciones sin reexportar.
- El modelo base es un checkpoint "Preview" de Baidu, lo que implica posible inestabilidad o cambios futuros.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el stack Hyperflare y el PR no fusionado pueden introducir restricciones adicionales no detalladas.
- El repositorio principal no contiene los pesos; es imprescindible especificar `--revision gb10-preview` al descargar.

## Enlaces

- Hugging Face (paquete): https://huggingface.co/hiroshiya/ERNIE-5.5-Flash-Preview-HYPERFLARE-GB10-TP2
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio GitHub del paquete: https://github.com/hiroshi-ya/ERNIE-5.5-Flash-Preview-HYPERFLARE-GB10-TP2
- Hyperflare Inference (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Pull request de soporte ERNIE: https://github.com/NVIDIA/hyperflare-inference/pull/500
- llama-benchy: https://github.com/eugr/llama-benchy
- Resultados de benchmark (referenciados, no incluidos): `BENCH.md` en el repositorio del paquete
