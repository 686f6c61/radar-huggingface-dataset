# AEmotionStudio/underdog-bark-models

## Resumen

Underdog Bark 3.0 — MAESTRO mirror es un repositorio espejo que empaqueta tres checkpoints de reconocimiento automático del habla (ASR) en inglés de la familia Underdog Bark 3.0, desarrollada originalmente por Conway Research. El espejo, publicado por AEmotionStudio, reúne las variantes Plus (transcripción literal con muletillas), Clean (sin muletillas, falsos arranques ni repeticiones) y Pro (checkpoint literal de mayor tamaño), junto con el extractor de características y el tokenizador compartidos de NVIDIA.

Los modelos se basan en la arquitectura Parakeet-TDT (Token-and-Duration Transducer) de NVIDIA, concretamente en `nvidia/parakeet-tdt-0.6b-v3` a través de `moondream/parakeet-ultra`. El repositorio ocupa 3,9 GB y su relevancia radica en ofrecer una fuente estable, autocontenida y apta para uso offline que la aplicación MAESTRO utiliza para descargar los modelos dentro de la app, con pesos ya convertidos a safetensors y hashes verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627M aproximadamente (604M en fp16 + 23M en fp32 en Plus/Clean); Pro no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16 y fp32 (sin cuantizaciones de menor precisión documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 (copias del espejo); upstream actual CC BY-NC 4.0 desde 2026-11-05 |
| Formato de pesos | safetensors (Plus y Clean convertidos desde `model.bark`; Pro copia byte a byte) |

## Arquitectura y entrenamiento

Los tres checkpoints son instancias de `ParakeetForTDT`, la implementación de transformers del modelo TDT (Token-and-Duration Transducer) de NVIDIA. Esta arquitectura combina un transductor con predicción conjunta de tokens y duraciones, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia frente a transductores clásicos. El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, con unos 600M de parámetros, del que derivan las variantes de Conway Research vía `moondream/parakeet-ultra`.

El repositorio no documenta detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La conversión realizada en el espejo decodificó los ficheros `model.bark` originales (codificación ANS con `constriction`) a safetensors sin alterar valores: los pesos del encoder de 604M parámetros se almacenan en fp16 donde es bit-idéntico y el resto (23M) en fp32. La variante Pro y el procesador son copias byte a byte. El procesador compartido (extractor de características y tokenizador) proviene de `nvidia/parakeet-tdt-0.6b-v3`.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de transcripción.
- Variante Plus: transcripción literal, conserva muletillas y palabras tal como se pronuncian.
- Variante Clean: elimina muletillas, falsos arranques y repeticiones.
- Variante Pro: checkpoint literal de mayor tamaño de descarga.
- Procesamiento offline una vez descargado el repositorio.
- Carga directa con transformers ≥ 5.19 mediante `ParakeetForTDT` y `AutoProcessor`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni multilingüismo más allá del inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas: la variante Clean elimina muletillas y repeticiones, lo que produce actas más legibles sin postprocesado manual.
- Subtitulado y transcripción literal para archivística: la variante Plus conserva cada palabra pronunciada, útil cuando se requiere fidelidad textual completa.
- Integración en aplicaciones de escritorio con descarga offline: el repositorio autocontenido con procesador incluido permite que un downloader interno (como MAESTRO) obtenga un paquete único y verificable por sha256.
- Análisis de llamadas de atención al cliente: la variante Pro, de mayor tamaño, puede emplearse en pipelines donde prima la precisión sobre el coste de descarga.
- Generación de datos para entrenamiento de ASR: las transcripciones literales de Plus sirven como etiquetas de referencia en corpus en inglés.
- Evaluación de paridad de precisión: el repositorio documenta que bf16 altera la transcripción en 3 de 10 clips para Pro, por lo que sirve como banco de pruebas para decidir precisión de despliegue (fp16/fp32).
- Transcripción en entornos sin conectividad: al ser un espejo offline-capaz, encaja en despliegues air-gapped con verificación de integridad mediante `sha256.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en fp16 para Plus/Clean (627M parámetros); Pro no disponible.
- GPU recomendadas: no disponible en la documentación; por tamaño, cualquier GPU con ≥ 2 GB de VRAM en fp16 es suficiente en teoría.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) en fp16.
- Opciones de despliegue: transformers ≥ 5.19 con `ParakeetForTDT`; el grafo Parakeet-TDT incluido en MAESTRO. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda fp16 o fp32; bf16 degrada la transcripción en Pro (3 de 10 clips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Underdog Bark 3.0 (este espejo) | ~627M | No disponible | CC BY 4.0 (espejo) | Hugging Face, offline |
| nvidia/parakeet-tdt-0.6b-v3 | ~600M | No disponible | CC BY 4.0 | Hugging Face |
| moondream/parakeet-ultra | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| Upstream LoyalAI/Underdog-Bark-3.0 | No disponible | No disponible | CC BY-NC 4.0 desde 2026-11-05 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación en ASR: no se documentan métricas de error (WER) ni comportamiento en audio ruidoso.
- Licencia: las copias del espejo se redistribuyen bajo CC BY 4.0, pero el upstream cambió a CC BY-NC 4.0 el 2026-11-05; las descargas posteriores desde LoyalAI quedan restringidas a uso no comercial. Verificar la procedencia antes de uso comercial.
- Requiere transformers ≥ 5.19 para carga directa; versiones anteriores necesitan el grafo Parakeet-TDT de MAESTRO.
- Precisión: usar fp16 o fp32; bf16 puede alterar transcripciones (documentado en Pro).
- Ajuste de entrada: Plus y Pro requieren anteponer 0,25 s de silencio; Clean no.
- El repositorio es un espejo de terceros, no el upstream oficial; la autoría y atribución corresponden a Conway Research, NVIDIA y Moondream.
- Sin datos de benchmarks, latencia ni throughput publicados.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/underdog-bark-models
- Upstream original: https://huggingface.co/ConwayResearch
- Upstream actual: https://huggingface.co/LoyalAI/Underdog-Bark-3.0
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
