# cudabenchmarktest/phosphor-voice

## Resumen

Phosphor Voice es un checkpoint acústico de síntesis de voz en formato nativo E2, publicado el 17 de diciembre de 2026 y distribuido de forma aislada por el usuario `cudabenchmarktest`. Se trata de un ajuste fino del modelo base `adventists-ai/Sophon-Realtime-4B-E2E`, del que hereda la pila de síntesis (Talker, HiFT y acondicionamiento de voz) que no se incluye en esta descarga. El paquete aporta únicamente el decodificador acústico fusionado (`model.safetensors`) junto con su configuración y metadatos de reproducibilidad.

El modelo resuelve la parte de generación de audio de una arquitectura de voz en tiempo real de tipo duplex, empleada en los experimentos Phosphor y Phosphor-Prism. Su relevancia radica en que permite reproducir exactamente las salidas PCM y mel del entrenamiento original: los 280 casos de evaluación registrados coinciden bit a bit con el replay de producción. La descarga pesa 3,2 GB y el archivo de pesos principal ocupa 3.173.884.452 bytes con SHA-256 `4f094c2a1f0190eb3fd33a338a9c559c556d13e52c714149f8806a55223fe5e3`.

Los metadatos del Hub declaran 793.452.961 parámetros en los tensores publicados, una cifra que no concuerda con los 4B del nombre del modelo base ni con el tamaño del archivo; la discrepancia no se explica en la documentación disponible. No se publican idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador acustico de voz en tiempo real (stack Sophon: Talker + HiFT + acondicionamiento de voz); arquitectura interna detallada no disponible |
| Parametros totales | 793.452.961 segun metadatos del Hub (modelo base etiquetado como 4B; discrepancia no explicada) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `component-terms` (terminos de componente; enlace en la model card) |
| Formato de pesos | safetensors (`model.safetensors`), 3,2 GB de repo |

## Arquitectura y entrenamiento

El checkpoint corresponde a la interfaz acústica nativa E2 del stack Sophon: un módulo Talker, un vocoder HiFT y un componente de acondicionamiento de voz que, en esta release aislada, no se incluyen y deben obtenerse del bundle completo de Phosphor. Los experimentos de injerto duplex de 9B y 35B modificaron la interfaz acústica hacia el Thinker reutilizando exactamente estos pesos E2 del 17 de diciembre. Durante el entrenamiento, el profesor original de 4B proporcionó probabilidades de turno archivadas; cada Thinker objetivo responde ahora la pregunta de turno de cuatro opciones y genera sus propias respuestas.

La verificación de reproducibilidad es el dato técnico más relevante: el replay de producción coincidió con el PCM y el mel de entrenamiento en los 280 casos de evaluación. El harness puede preparar un primer bloque de habla privado mientras la decisión de turno está pendiente, y delimita la reproducción y las llamadas a herramientas sobre la generación aceptada. No se detallan el número de tokens de audio, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de audio de entrada (pipeline `audio-to-audio`) y de las condiciones de voz del stack Sophon.
- Generación de señal acústica en formato PCM y mel, con coincidencia exacta respecto al entrenamiento en los 280 casos evaluados.
- Integración en arquitecturas duplex de tiempo real con decisión de turno de cuatro opciones.
- Preparación anticipada de un primer bloque de habla mientras se resuelve el turno.
- Delimitación (fencing) de la reproducción y de las llamadas a herramientas sobre la generación aceptada.
- Compatibilidad con los injertos duplex de 9B y 35B de Phosphor-Prism mediante el bloqueo de hashes (`DUPLEX_GRAFT_LOCK.json`).
- Capacidades multilingües: no disponibles.
- No se documentan tool calling, agentes autónomos, visión ni modo de razonamiento propios de este checkpoint.

## Casos de uso

- Reproducción exacta de evaluaciones acústicas: usar el checkpoint como referencia para comparar salidas PCM y mel de nuevos pipelines frente a los 280 casos de aprobación, gracias a los hashes y metadatos de reproducibilidad incluidos.
- Integración en un stack de voz duplex en tiempo real: sustituir `speech/e2/model.safetensors` en el bundle Phosphor para habilitar la síntesis del Talker con las condiciones de voz originales.
- Experimentos de injerto de Thinker: emplear los pesos E2 como interfaz acústica fija mientras se varía el Thinker (9B o 35B) en los grafts de Phosphor-Prism, seleccionando el stack mediante los hashes del lock.
- Agentes de voz con herramientas: el harness delimita las llamadas a herramientas sobre la generación aceptada, lo que permite construir asistentes que solo ejecutan acciones tras confirmar el turno.
- Investigación en decisión de turno: entrenar o evaluar modelos que respondan la pregunta de turno de cuatro opciones usando las probabilidades archivadas del profesor de 4B como referencia.
- Validación de despliegue en producción: verificar que una instalación concreta reproduce el checkpoint aprobado comparando el SHA-256 del archivo y el replay de los casos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la coincidencia exacta de PCM y mel en 280 casos de evaluación frente al replay de producción; la tabla de tiempos del bundle completo mide rutas de replay completas, pero no se incluye en esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el archivo de pesos ocupa 3,17 GB, por lo que en fp16 el decodificador rondaría los 3-4 GB, pero faltan Talker, HiFT y acondicionamiento de voz del bundle completo.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado; el tamaño del checkpoint aislado es compatible con GPUs de 8-12 GB, pero el stack completo no está cuantificado.
- Opciones de despliegue: el runtime indicado es Phosphor Harness (repositorio `robit-man/phosphor-harness`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño apunta a tiempo real duplex, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phosphor Voice (este) | 793.452.961 (metadatos Hub) | No disponible | Replay exacto en 280 casos | component-terms | Hugging Face, 32 descargas |
| adventists-ai/Sophon-Realtime-4B-E2E (base) | Etiquetado 4B en el nombre | No disponible | No disponible | No disponible | Hugging Face |
| Phosphor (bundle completo) | No disponible | No disponible | Incluye Talker, HiFT y voz | No disponible | Hugging Face |
| Phosphor-Prism | Injertos de 9B y 35B | No disponible | No disponible | No disponible | Hugging Face |

No hay datos suficientes para comparar con modelos de síntesis de voz de terceros.

## Limitaciones y advertencias

- El checkpoint no es autosuficiente: requiere Talker, HiFT, embeddings de voz y configuración del bundle completo de Phosphor para funcionar.
- La licencia `component-terms` remite a un documento externo; las restricciones de uso comercial no están resumidas en la model card y deben revisarse antes de producción.
- Discrepancia entre los 793.452.961 parámetros declarados en el Hub, el nombre del modelo base (4B) y el tamaño del archivo (3,17 GB); conviene verificar antes de planificar recursos.
- Solo existe verificación en los 280 casos de evaluación del checkpoint original; el comportamiento fuera de esa distribución no está medido.
- Los benchmarks de los injertos duplex de 9B y 35B no se publican en esta release.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- El modelo procede de un usuario con muy poca tracción (32 descargas, 0 likes) y fecha de creación reciente (22 de diciembre de 2026), por lo que la reproducibilidad externa es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cudabenchmarktest/phosphor-voice
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Bundle Phosphor: https://huggingface.co/cudabenchmarktest/Phosphor/tree/855bddee8638207b4e7805592d2f6742f54a8790
- Bundle Phosphor-Prism: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/tree/cb9f26d60cfe78211d2ca7c6b467f52a2d50c781
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/LICENSE.md
- Evaluación del checkpoint: https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/speech/checkpoints/2026-12-17-provider-rich/checkpoint.json
- Runtime: https://github.com/robit-man/phosphor-harness
- Código de entrenamiento: https://github.com/robit-man/fine_tuning_suite/tree/19c8baf6986f2e928487c011d0a9d9d8a4eda650/experiments/phosphor-prism
