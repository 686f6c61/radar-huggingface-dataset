# meltingfeet/Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF

## Resumen

Repositorio de cuantización GGUF del modelo Qwen4-35B-A3B-Hermes, una variante afinada de tipo Hermes sobre la arquitectura MoE Qwen4 de 35B de parámetros totales con aproximadamente 3B activos por token. Lo publica el usuario `meltingfeet` como copia de seguridad (backup) de una cuantización IQ4_XS generada con la herramienta de cuantización de Unsloth a partir del repositorio base `AtomicChat/Qwen4-35B-A3B-Hermes-GGUF`.

El modelo es multimodal (pipeline `image-text-to-text`), soporta inglés, chino y multilingüe, y se distribuye bajo licencia Apache 2.0. El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargarlo. Por su tamaño (36,4 GB en el repo) y su formato GGUF cuantizado a IQ4_XS, está pensado para inferencia local en GPUs de consumo o en servidores con VRAM moderada mediante llama.cpp, Ollama o motores compatibles con GGUF.

La relevancia de esta ficha radica en que documenta una cuantización concreta de un modelo MoE de última generación con capacidades de visión, útil para quienes necesitan desplegar un modelo multimodal de ~35B en hardware limitado sin renunciar a tool calling ni a razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (GGUF), generada con imatrix |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 35B de parámetros totales y unos 3B activos por token según la nomenclatura del nombre (`Qwen4-35B-A3B`). Los metadatos del Hub reportan 56.376.690.560 parámetros en los pesos completos, cifra que no coincide con el nombre del modelo; se desconoce la causa de la discrepancia (posiblemente incluya pesos de visión o metadatos adicionales). El modelo es multimodal, con capacidad de entrada imagen-texto (`image-text-to-text`).

El repositorio es una cuantización IQ4_XS con imatrix generada mediante el pipeline de Unsloth a partir de `AtomicChat/Qwen4-35B-A3B-Hermes-GGUF`, que a su vez es una variante afinada de estilo Hermes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Los tags incluyen `harness-adapter` y `genesis`, lo que sugiere adaptadores o configuraciones específicas de harness, pero no se detalla su función.

## Capacidades

- Generación de texto conversacional multi-turno (`conversational`).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`): descripción de imágenes y razonamiento sobre contenido visual.
- Razonamiento y matemáticas (capacidad esperada en la familia Qwen4, aunque no se documenta explícitamente en la información disponible).
- Generación de código (capacidad esperada, no documentada explícitamente).
- Soporte multilingüe: inglés, chino y otros idiomas (`multilingual`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita el despliegue en infraestructuras de inferencia estándar.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener conversaciones multi-turno con entrada de imágenes, adecuado para aplicaciones de escritorio o servidores privados donde no se quiere enviar datos a la nube.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o diagramas combinada con texto, aprovechando la entrada `image-text-to-text`.
- Atención al cliente bilingüe (inglés/chino): el soporte multilingüe permite gestionar consultas en ambos idiomas con un único modelo desplegado.
- Generación de código asistida en entornos con recursos limitados: al ser un MoE con ~3B activos, la inferencia es más rápida que un modelo denso de 35B, lo que lo hace viable para autocompletado y revisión de código en estaciones de trabajo.
- Prototipado de agentes y pipelines de razonamiento: la naturaleza MoE reduce el coste por token, facilitando iteraciones rápidas en desarrollo de agentes.
- Despliegue en edge o on-premise con GGUF: la cuantización IQ4_XS permite ejecutar el modelo en GPUs de consumo mediante llama.cpp u Ollama, útil para entornos con requisitos de privacidad.
- Evaluación comparativa de cuantizaciones: al ser un backup de una cuantización concreta, sirve para medir la degradación de calidad de IQ4_XS frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 36,4 GB en GGUF IQ4_XS; la VRAM necesaria ronda ese tamaño más el overhead de contexto (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs con 40-48 GB (A100 40GB, A6000, L40S) o en configuraciones multi-GPU de consumo.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en una sola tarjeta con IQ4_XS completo; requeriría offload a CPU/RAM o cuantizaciones más agresivas no presentes en este repo.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints estándar.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- Repositorio restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Es una copia de seguridad (`Backup2026-12-08`) con 0 descargas y 0 likes; no hay evidencia de validación comunitaria ni de mantenimiento.
- Discrepancia entre el nombre del modelo (35B-A3B) y los parámetros reportados por el Hub (56,4B); conviene verificar antes de planificar el despliegue.
- La cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; no se han publicado evaluaciones de degradación.
- No se documentan datos de entrenamiento, sesgos ni mitigaciones; riesgo de alucinación no cuantificado.
- Longitud de contexto no disponible, lo que limita la planificación de aplicaciones con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivación (`AtomicChat/Qwen4-35B-A3B-Hermes-GGUF`) deben verificarse por si imponen condiciones adicionales.
- Soporte de tool calling y modo thinking no confirmado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen4-35B-A3B-Genesis-Hermes-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Hermes-GGUF
