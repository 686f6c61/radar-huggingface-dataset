# cudabenchmarktest/phosphor-voice

## Resumen

Phosphor Voice es un checkpoint de síntesis de voz (pipeline `audio-to-audio`) publicado por el usuario `cudabenchmarktest`, derivado mediante fine-tuning del modelo base `adventists-ai/Sophon-Realtime-4B-E2E`. Se trata de un componente acústico concreto, denominado E2, extraído del ecosistema Phosphor y Phosphor-Prism, con fecha de aprobación de operador del 17 de diciembre de 2026. El repositorio aísla los pesos fusionados exactos del checkpoint E2, junto con su configuración y metadatos de reproducibilidad.

El modelo no funciona de forma autónoma: está pensado para insertarse como `speech/e2/model.safetensors` dentro del stack de voz Phosphor, que aporta los componentes Talker, HiFT y de acondicionamiento de voz. Los metadatos del Hub declaran 793.452.961 parámetros en los pesos completos, mientras que la model card indica un tamaño de fichero de 3.173.884.452 bytes con un SHA-256 concreto. La licencia es `other` con nombre `component-terms`, lo que condiciona su uso comercial.

Su relevancia es acotada: se trata de un artefacto de reproducibilidad para un despliegue interno concreto, con muy poca tracción pública (7 descargas, 0 likes) y sin idiomas declarados. Resulta útil para quien necesite reconstruir exactamente el checkpoint acústico aprobado en producción, no como modelo generalista de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint acustico E2 dentro del stack Phosphor; requiere Talker, HiFT y acondicionamiento de voz) |
| Parametros totales | 793.452.961 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / component-terms (enlace a LICENSE.md en el repo Phosphor) |
| Formato de pesos | safetensors (`model.safetensors`) |

Datos adicionales de reproducibilidad:

| Parametro | Valor |
|---|---|
| Tamano del checkpoint E2 | 3.173.884.452 bytes |
| SHA-256 | `4f094c2a1f0190eb3fd33a338a9c559c556d13e52c714149f8806a55223fe5e3` |
| Tamano del repo | 3.2 GB |
| Modelo base | adventists-ai/Sophon-Realtime-4B-E2E |
| Pipeline | audio-to-audio |
| Fecha de creacion | 2026-12-22 |
| Fecha de actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del checkpoint E2. Por el contexto de la model card se deduce que forma parte de un sistema de síntesis de voz por etapas: un componente Talker, un componente HiFT (vocoder neuronal) y un módulo de acondicionamiento de voz, con el checkpoint E2 como etapa acústica. El modelo base es `adventists-ai/Sophon-Realtime-4B-E2E`, lo que sugiere un diseño orientado a síntesis en tiempo real de extremo a extremo, aunque no se detallan capas, mecanismos de atención ni tipo de transformer.

No se publican datos sobre volumen de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. La model card sí menciona una validación de reproducibilidad: el replay de producción coincidió con la salida PCM y mel de entrenamiento en los 280 casos de evaluación. También se enlaza un `checkpoint.json` de la release de origen que registra la aprobación y las puertas de evaluación pendientes. No se documentan innovaciones técnicas específicas más allá de la integración en el stack Phosphor.

## Capacidades

- Síntesis de voz (speech synthesis) como etapa acústica dentro de un pipeline mayor.
- Conversión audio-a-audio según el `pipeline_tag` declarado.
- Reproducción determinista verificada: coincidencia exacta con PCM y mel de entrenamiento en 280 casos de evaluación.
- Integración con los componentes Talker, HiFT y de acondicionamiento de voz del bundle Phosphor completo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio de entrada adicional): no disponible.

## Casos de uso

- Reproducción exacta de un despliegue en producción: el checkpoint permite reconstruir bit a bit la etapa acústica aprobada el 17 de diciembre de 2026, útil para auditoría y para comparar resultados frente a versiones posteriores.
- Validación de regresiones en pipelines de TTS: al disponer de SHA-256 y de 280 casos de referencia con salida PCM y mel, se puede usar como línea base para detectar cambios no deseados en el stack.
- Integración en el stack Phosphor: sustituyendo `speech/e2/model.safetensors` en una instalación existente de Phosphor o Phosphor-Prism se obtiene la variante de voz aprobada por el operador.
- Investigación sobre vocoders y etapas acústicas: el aislamiento del checkpoint E2 facilita estudiar el comportamiento de la etapa acústica sin arrastrar el resto del sistema.
- Desarrollo de harness de inferencia: el repositorio Phosphor Harness documenta el runtime, por lo que este checkpoint sirve como caso de prueba para validar la configuración del entorno.
- Archivado de artefactos regulatorios o de cumplimiento: el hash y los metadatos de reproducibilidad permiten conservar evidencia verificable de qué modelo exacto se desplegó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación es la coincidencia del replay de producción con la salida PCM y mel de entrenamiento en 280 casos, sin métricas objetivas de calidad (MOS, WER, latencia) ni comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 3.2 GB en disco en safetensors; en FP16 rondaría unos 1.6 GB de pesos, pero no se especifica precisión de despliegue ni memoria adicional para Talker, HiFT y acondicionamiento de voz.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos sugiere que podría caber en GPUs de consumo con 8 GB o más, pero es una estimación no confirmada por el autor.
- Opciones de despliegue: el autor remite a Phosphor Harness (https://github.com/robit-man/phosphor-harness) para la configuración del runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. El modelo base `adventists-ai/Sophon-Realtime-4B-E2E` sería el candidato natural de comparación, pero no se han proporcionado sus especificaciones ni métricas. Tampoco se conocen alternativas de la misma categoría (checkpoints acústicos E2 para TTS en tiempo real) con datos públicos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phosphor Voice | 793.452.961 (metadatos Hub) | no disponible | other / component-terms | Hugging Face, 7 descargas |
| Sophon-Realtime-4B-E2E (base) | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Alternativas de TTS en tiempo real | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autónomo: requiere los componentes Talker, HiFT y de acondicionamiento de voz del bundle Phosphor para funcionar.
- Licencia `other` con nombre `component-terms`: las condiciones de uso comercial no están resumidas en la ficha y deben consultarse en el LICENSE.md enlazado.
- No se declaran idiomas soportados, por lo que no se puede asumir cobertura multilingüe.
- No hay métricas de calidad subjetiva ni objetiva (MOS, WER) publicadas; la única validación es de reproducibilidad numérica.
- El modelo tiene muy poca tracción pública (7 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que reduce la evidencia externa sobre su comportamiento.
- No se documentan sesgos, riesgos de alucinación ni límites de contexto, al tratarse de un modelo de audio y no de texto generativo.
- La fecha de creación (diciembre de 2026) y la referencia a un checkpoint aprobado por un operador sugieren un contexto de despliegue interno; conviene verificar la vigencia de los enlaces antes de reutilizarlo.
- No se especifican requisitos de hardware ni opciones de cuantización, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/phosphor-voice
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Repositorio Phosphor: https://huggingface.co/cudabenchmarktest/Phosphor/tree/855bddee8638207b4e7805592d2f6742f54a8790
- Repositorio Phosphor-Prism: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/tree/cb9f26d60cfe78211d2ca7c6b467f52a2d50c781
- Licencia (LICENSE.md): https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/LICENSE.md
- Checkpoint de evaluación: https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/speech/checkpoints/2026-12-17-provider-rich/checkpoint.json
- Phosphor Harness (runtime): https://github.com/robit-man/phosphor-harness
