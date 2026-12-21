# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF es una cuantización en formato GGUF publicada por Joakimpalm-Zen del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer de tipo mezcla de expertos (MoE) con 98.492.739.727 parámetros totales y aproximadamente 7B activos por token (indicado por el sufijo A7B). El archivo único pesa 55,11 GB y combina matrices cuantizadas en Q8_0 (323 matrices) con expertos enrutados repackados en MXFP4, manteniendo el backbone de texto y la cabeza de predicción multi-token (MTP) del modelo original, pero omitiendo el codificador de visión.

La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de ~95B parámetros en un entorno de consumo (16 GB de VRAM en GPU más 64 GB de RAM de sistema) mediante el runner específico xyntetik-runner, que reparte los expertos entre GPU y memoria del host. El autor documenta mediciones reproducibles: 262.144 tokens de contexto en una sola sesión, 12,72 GiB de uso de VRAM con drafting desactivado, y una concordancia del 96,53% en predicciones top-1 (1.976 de 2.047) frente a una implementación float32 del checkpoint original, con divergencia KL media de 0,003425.

Es una pieza pensada para desarrolladores e investigadores que quieran evaluar modelos MoE grandes en hardware modesto, con soporte de decodificación especulativa mediante la cabeza MTP y un tokenizador Tekken v15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza de predicción multi-token (MTP); 40 bloques de texto y 1 bloque MTP |
| Parametros totales | 98.492.739.727 (metadatos del Hub) |
| Parametros activos | ~7B (según el sufijo A7B del nombre; no se detalla el reparto exacto en la model card) |
| Longitud de contexto | 262.144 tokens (verificado en una sesión con recuperación de valores a 32K, 128K y 256K) |
| Tipos de cuantizacion | Q8_0 (323 matrices) + MXFP4 (expertos enrutados); formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other` con enlace a LICENSE.md) |
| Formato de pesos | GGUF (archivo único de 55.111.639.040 bytes, 1.131 tensores) |
| Tokenizador | Tekken v15 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (commit `9cd610c3f4de`) |
| Repositorio | 55,1 GB; 788 descargas; 0 likes |

## Arquitectura y entrenamiento

La model card describe únicamente la conversión, no el entrenamiento del modelo base. La arquitectura es un transformer MoE con 40 bloques de texto y una cabeza adicional de predicción multi-token (MTP) que permite decodificación especulativa: el modelo principal verifica las propuestas generadas por la cabeza MTP (configurada con tres borradores por ronda en el ejemplo de ejecución). La conversión conserva el backbone de texto y la cabeza MTP, omite por completo el codificador de visión y los adaptadores de imagen, y produce un GGUF con 1.131 tensores y el tokenizador Tekken v15.

En cuanto a la cuantización, el proceso aplica Q8_0 a 323 matrices y repackea los expertos enrutados como MXFP4. El autor publica un registro de derivación (`NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf.derive.json`) con recuentos de tensores y huellas, y un archivo `SHA256SUMS` para verificación. La validación frente al checkpoint original se realizó sobre una muestra de 2.048 tokens: 1.976 de 2.047 predicciones top coinciden con una implementación float32 independiente (96,53%) y la divergencia KL media es de 0,003425. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y contexto largo: recuperación verificada de valores plantados a 32K, 128K y 256K tokens dentro de una sesión de 262.144 tokens.
- Decodificación especulativa mediante cabeza MTP (modo `--draft mtp`), con el modelo principal verificando cada propuesta.
- Ejecución en modo servidor (`--serve`) compatible con endpoints.
- Cuantización mixta Q8_0/MXFP4 orientada a inferencia con reparto GPU/host.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Visión: no incluida en esta conversión (el codificador de visión y los adaptadores de imagen se omiten explícitamente).
- Tool calling / function calling y soporte de agentes: no documentado en la información disponible.

## Casos de uso

- Evaluación de modelos MoE grandes en hardware de consumo: el archivo de 55,11 GB se reparte entre una GPU de 16 GB y ~40 GiB de RAM de host, permitiendo probar un modelo de ~95B parámetros sin infraestructura de centro de datos; el runner `fit` estima el reparto antes de ejecutar.
- Procesamiento de documentos largos: con 262.144 tokens de contexto verificado, se pueden analizar contratos, informes o bases de código completas en una sola pasada sin troceado, aprovechando la recuperación comprobada a 256K.
- Asistentes conversacionales de contexto extenso: el pipeline `conversational` y el modo `--serve` permiten desplegar un endpoint de generación de texto para chat multi-turno con historial muy largo.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir el compromiso entre velocidad y coste de memoria (13,78 GiB de VRAM con draft frente a 11,95 GiB con `--no-mtp`), útil para investigar técnicas de aceleración en MoE.
- Investigación sobre cuantización mixta: el par Q8_0 + MXFP4 con registro de derivación y métricas de fidelidad (96,53% de coincidencia top-1, KL 0,003425) sirve como caso de estudio reproducible de pérdida de calidad por cuantización.
- Pruebas de compatibilidad de runners: el archivo está fijado por SHA-256 en el manifiesto de compatibilidad de xyntetik-runner, por lo que es adecuado para validar builds del runner en Linux x86-64 con CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las únicas métricas publicadas son de fidelidad de la cuantización y de ejecución:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 frente a float32 (muestra de 2.048 tokens) | 1.976 de 2.047 (96,53%) |
| Divergencia KL media | 0,003425 |
| Contexto verificado en sesión | 262.144 tokens (recuperación a 32K, 128K y 256K) |
| VRAM con drafting desactivado | 12,72 GiB medidos; 11,95 GiB estimados por `fit` |
| VRAM con cabeza MTP incluida | 13,78 GiB estimados por `fit` |
| Memoria de host estimada | ~39,4 GiB (más SO y otras aplicaciones) |
| Reparto de expertos (configuración probada) | 60 de 512 expertos enrutados por capa en GPU; 452 en RAM |

## Requisitos de hardware

- VRAM estimada: 11,95 GiB con `--no-mtp` (24 hilos) y 13,78 GiB con cabeza MTP incluida; medido 12,72 GiB en GPU durante la prueba de 262.144 tokens con drafting desactivado.
- RAM de host: aproximadamente 40 GiB libres, más lo que consuma el sistema operativo y otras aplicaciones.
- GPU recomendada según la prueba del autor: GeForce RTX 5060 Ti 16 GB (driver 595.112.07, Linux x86-64, AMD Ryzen 9 9900X, 64 GB DDR5). Cualquier GPU CUDA con 16 GB o más de VRAM debería poder alojar la partición probada.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores, siempre que se combine con ~40 GiB de RAM de sistema.
- Opciones de despliegue: xyntetik-runner (soporte desde el commit `d599b4df` de main; el binario publicado 1.25.1 es anterior a este cambio). No hay resultados de inferencia con llama.cpp ni Metal para este archivo.
- Latencia y throughput: no disponibles (la model card no publica cifras de tokens por segundo).
- Nota de concurrencia: el runner procesa una sola secuencia a la vez para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (NemoChonk-Nano-95B-A7B-Preview Q8_0-MXFP4) | 98,49B totales / ~7B activos | 262.144 tokens | Q8_0 + MXFP4 (GGUF) | mistral-5-ecosystem-open-weight-license | Hugging Face, 55,11 GB, runner xyntetik |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 98,49B totales / ~7B activos | No disponible en la información | Checkpoint original (incluye visión) | mistral-5-ecosystem-open-weight-license | Hugging Face (commit `9cd610c3f4de`) |
| Otras alternativas MoE de ~90-100B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base, del que esta conversión omite la visión y del que se mide la fidelidad de cuantización. No se proporcionan datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sin visión: el codificador de visión y los adaptadores de imagen se omiten en esta conversión; no sirve para tareas multimodales de imagen.
- Inferencia validada en un único entorno: solo hay resultados en Linux x86-64 con CUDA (RTX 5060 Ti 16 GB); no hay resultados con Metal ni con llama.cpp.
- Requisito de versión del runner: el soporte llegó en el commit `d599b4df` de xyntetik-runner; el binario publicado 1.25.1 no lo incluye.
- Una sola secuencia simultánea: el runner procesa una secuencia a la vez para este modelo, lo que limita el despliegue con concurrencia.
- Consumo de memoria del host elevado: ~40 GiB de RAM además de la VRAM; en equipos con menos memoria el reparto de expertos fallará.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Decodificación especulativa: en las ocho pruebas de código del autor, la decodificación simple fue más rápida en conjunto que el modo con borradores MTP; conviene medir antes de activarla.
- Idiomas: el campo de idiomas del Hub está vacío, por lo que el soporte multilingüe no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Runner xyntetik: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Commit de soporte en el runner: https://github.com/Joakimpalm-Zen/xyntetik-runner/commit/d599b4dfab3605a71621d878141029dd0e017e6e
- Pull request de la implementación: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1255
- Manifiesto de compatibilidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/d599b4dfab3605a71621d878141029dd0e017e6e/tests/compatibility/models.json#L3209-L3247
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Registro de derivación (en el repo del modelo): ./NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf.derive.json
- Checksums: ./SHA256SUMS
- Licencia: LICENSE.md (en el repo del modelo)
- Perfil del autor: https://huggingface.co/Joakimpalm-Zen
