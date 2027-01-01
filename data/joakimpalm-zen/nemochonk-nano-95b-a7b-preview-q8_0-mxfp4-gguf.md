# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview (GGUF, Q8_0 y MXFP4) es una cuantización de tercera parte del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Joakimpalm-Zen dentro del ecosistema Xyntetik. El modelo original es un transformer de mezcla de expertos (MoE) con 98.492.739.727 parámetros totales y 7.000 millones aproximados activos por token (denominación A7B), pensado para generación de texto conversacional. Esta conversión conserva el backbone de texto y la cabeza de predicción multi-token (MTP), pero omite el codificador de visión y los adaptadores de imagen.

La relevancia de esta ficha radica en que empaqueta un MoE de ~98B en un único archivo GGUF de 55,11 GB (55.111.639.040 bytes) y demuestra que puede ejecutarse con 12,72 GiB de VRAM en una GPU CUDA de 16 GB más host de 64 GB, gracias a una división explícita de expertos entre GPU y memoria de sistema (60 de 512 expertos enrutados por capa en GPU y 452 en RAM). El autor reporta además una sesión de 262.144 tokens con recuperación de tres valores plantados a 32K, 128K y 256K.

Se distribuye con la licencia `mistral-5-ecosystem-open-weight-license` y está validado específicamente para su ejecución con Xyntetik Runner (v1.26.0 en adelante, recomendado v1.31.0), no siendo un GGUF genérico de llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 40 bloques de texto y un bloque de predicción multi-token (MTP) |
| Parámetros totales | 98.492.739.727 |
| Parámetros activos | 7B aproximados (denominación A7B; valor exacto no disponible) |
| Longitud de contexto | 262.144 tokens (verificado en una sesión con Xyntetik Runner) |
| Tipos de cuantización | Q8_0 (323 matrices) y MXFP4 (expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | GGUF (1.131 tensores, tokenizador Tekken v15) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques de texto, cada uno con 512 expertos enrutados, más una cabeza de predicción multi-token (MTP) que habilita decodificación especulativa. La conversión mantiene la cabeza MTP y el tokenizador Tekken v15, y descarta por completo el codificador de visión y los adaptadores de imagen, por lo que la variante GGUF es estrictamente de texto. El archivo resultante contiene 1.131 tensores y combina dos esquemas de cuantización: Q8_0 para 323 matrices y MXFP4 para el repack de los expertos enrutados.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens vistos, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco consta información sobre innovaciones de atención (linear attention, decodificación especulativa nativa más allá del MTP). El proceso de conversión, documentado en el registro de derivación, se ejecutó con una versión de desarrollo de Xyntetik Runner mediante el cambio fusionado en el PR 1255.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Razonamiento y generación de código, inferido del uso declarado en pruebas de prompts de programación; no hay benchmarks publicados que lo cuantifiquen.
- Decodificación especulativa mediante la cabeza MTP (tres borradores por ronda, verificados por el modelo principal).
- Procesamiento de contexto largo verificado hasta 262.144 tokens en una única sesión.
- Capacidades multilingües: no disponibles en la información publicada.
- Capacidades de visión: explícitamente omitidas en esta conversión.
- Tool calling, function calling y modo agente: no disponibles en la información proporcionada.

## Casos de uso

- Recuperación de información en documentos extensos: con 262.144 tokens de contexto verificado y 12,72 GiB de VRAM estables a 32K, 128K y 256K, el modelo puede cargar manuales técnicos, expedientes o bases de código completos y responder consultas puntuales sobre ellos sin troceado.
- Asistente de programación en estación de trabajo: el modelo consume ~40 GiB de RAM de host más GPU de 16 GB, por lo que puede convivir con el IDE en equipos de desarrollo con 64 GB de RAM, generando parches y explicaciones en contextos de miles de líneas.
- Análisis de contratos y documentación legal: la ventana de 256K permite procesar contratos completos con anexos y anotar cláusulas cruzadas en una sola pasada, evitando pérdidas de contexto por chunking.
- Resumen de actas y transcripciones extensas: sesiones de reunión de varias horas pueden entrar en una única ventana, produciendo resúmenes jerárquicos sin fragmentar el discurso.
- Servicio conversacional con despliegue híbrido: el runner sirve una API (`--serve`) compatible con endpoints, de modo que un equipo con GPU de 16 GB y 64 GB de RAM puede ofrecer un modelo de 98B en modo conversacional interno.
- Investigación sobre decodificación especulativa con MTP: el archivo es un banco de pruebas reproducible para medir aceleración de decodificación y verificar degradación de calidad (KL divergencia de 0,003425 frente a float32).
- Evaluación de cuantización híbrida Q8_0/MXFP4: útil para grupos que estudien el compromiso memoria-precisión en MoE de gran tamaño, con la evidencia de coincidencia del 96,53% en 1.976 de 2.047 predicciones top frente a la implementación float32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni similares.

Los únicos datos cuantitativos publicados por el autor se refieren a fidelidad de la cuantización y comportamiento en memoria:

| Métrica | Valor |
|---|---|
| Coincidencia con float32 (top-1 sobre 2.047 posiciones) | 1.976 de 2.047 (96,53%) |
| Divergencia KL media frente a float32 | 0,003425 |
| VRAM en GPU de 16 GB (RTX 5060 Ti, driver 595.112.07) | 12,72 GiB, estable a 32K, 128K y 256K |
| Contexto verificado | 262.144 tokens en una sesión |
| Troceado de expertos por capa | 60 en GPU / 452 en RAM (de 512) |

## Requisitos de hardware

- VRAM: 12,72 GiB efectivos en GPU de 16 GB según la medición del autor con el reparto 60/452 de expertos; en GPU de 24 GB o superior cabe mayor proporción de expertos.
- Memoria de host: aproximadamente 40 GiB libres para el modelo, más lo necesario para el sistema operativo y otras aplicaciones; recomendable un equipo de 64 GB de RAM.
- GPU recomendadas: el autor midió con GeForce RTX 5060 Ti 16 GB. No constan mediciones en A100, H100 ni RTX 4090; el runner está validado en CPU, Linux CUDA y Apple Silicon Metal.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (con 16 GB los expertos restantes van a RAM), y en Mac con 64 GB de memoria unificada mediante el binario `runner-macos-arm64`.
- Despliegue: Xyntetik Runner v1.31.0 (Linux x86-64 y macOS ARM64), con modo servidor `--serve`. No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona que la decodificación simple fue más rápida que la especulativa con MTP en ocho prompts de código, sin cifras concretas.
- Concurrencia: el runner procesa una única secuencia a la vez en este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización / formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview (esta ficha, GGUF) | 98,49B totales / ~7B activos (MoE) | 262.144 tokens verificado | mistral-5-ecosystem-open-weight-license | GGUF Q8_0 + MXFP4, 55,11 GB | 1.067 descargas en Hub |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 98,49B totales | no disponible | mistral-5-ecosystem-open-weight-license | pesos originales + visión incluida | disponible en Hub (commit 9cd610c3f4de) |
| Alternativas de igual tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones de uso comercial vienen determinadas por el acuerdo de ecosistema de Mistral, no por una licencia permisiva; conviene revisar el archivo `LICENSE.md` antes de desplegar en producción.
- El modelo base puede incorporar sesgos propios del corpus con que se entrenó; no se documenta análisis de sesgo ni mitigaciones.
- Existe riesgo de alucinación habitual en modelos de generación libre; no se reportan evaluaciones de veracidad (TruthfulQA ni similares) que lo acoten.
- Cobertura de idiomas no declarada; el uso en castellano de España no está garantizado explícitamente.
- Sin capacidades de visión: el codificador visual y los adaptadores de imagen fueron eliminados en la conversión, por lo que cualquier tarea multimodal fallará.
- No hay evidencia publicada de soporte de tool calling, function calling ni uso en modo agente; no debe asumirse si no se valida.
- Compatibilidad restringida de motor: el GGUF está pinneado por SHA-256 para Xyntetik Runner; su uso en llama.cpp u otros runtimes no está soportado ni verificado.
- Concurrencia limitada a una secuencia simultánea, lo que restringe el uso como servicio multiusuario.
- Solapamiento entre el proceso y la RAM del host: con el reparto recomendado la huella de memoria de host ronda los 40 GiB, inservible en equipos de 32 GB o menos.
- La decodificación especulativa con MTP puede resultar más lenta que la decodificación simple en cargas de código, según la propia medición del autor.
- El registro de derivación declara la versión `1.25.1` porque la conversión se hizo con un build de desarrollo; la reproducibilidad exacta depende de esa versión no publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Repositorio de Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Release v1.31.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.31.0
- Commit de soporte inicial: https://github.com/Joakimpalm-Zen/xyntetik-runner/commit/d599b4dfab3605a71621d878141029dd0e017e6e
- Pull request de la conversión: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1255
- Documentación de niveles de soporte: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#overview
- Manifiesto de compatibilidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/d599b4dfab3605a71621d878141029dd0e017e6e/tests/compatibility/models.json
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Solicitud de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reporte de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
- Repositorio de archivos del autor: https://huggingface.co/Joakimpalm-Zen
