# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF es una conversión experimental a GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Joakimpalm-Zen. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de aproximadamente 98.500 millones de parámetros totales, con unos 7.000 millones activos por token según la nomenclatura A7B del nombre, orientado a generación de texto conversacional. La conversión cuantiza 323 matrices a Q8_0 y reempaqueta los expertos enrutados en formato MXFP4, lo que reduce el peso del repositorio a 55,1 GB.

El archivo GGUF contiene un backbone de texto de 40 bloques más un bloque de predicción multi-token, y omite el codificador de visión y los adaptadores de imagen presentes en el modelo original, por lo que esta conversión es exclusivamente de texto. El autor la marca explícitamente como no verificada: no se han validado la corrección de la inferencia, la fidelidad respecto al modelo fuente, la compatibilidad con runtimes ni la velocidad de generación. La relevancia de esta ficha reside en documentar una conversión temprana de un modelo MoE de gran tamaño bajo una licencia de pesos abiertos de Mistral, con implicaciones prácticas claras en cuanto a requisitos de memoria y compatibilidad de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `nemochonk`, 40 bloques de texto + 1 bloque de predicción multi-token |
| Parametros totales | 98.492.739.727 (metadatos del Hub) |
| Parametros activos | ~7B (según nomenclatura A7B del nombre; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (323 matrices) y MXFP4 (expertos enrutados) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | GGUF (55.111.639.040 bytes; 51,33 GiB) |
| Tokenizador | Tekken v15 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura declarada es `nemochonk`, una variante MoE con 40 bloques de texto y un bloque adicional de predicción multi-token (multi-token prediction), técnica que permite predecir varios tokens por paso y suele emplearse para acelerar la decodificación o como objetivo auxiliar de entrenamiento. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta conversión hereda la estructura, pero no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión GGUF reempaqueta los expertos enrutados en MXFP4 (formato de coma flotante de 4 bits con escala compartida por bloque) y cuantiza 323 matrices a Q8_0. El archivo incluye un registro de derivación (`NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf.derive.json`) con recuentos de tensores y huellas por tensor, y los 1.131 payloads de tensores fueron verificados individualmente con SHA-256 antes de la corrección de metadatos. Esta verificación cubre únicamente la integridad del archivo, no la calidad de la inferencia.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: no confirmado en la información disponible.
- Generación de código: no confirmado en la información disponible.
- Visión: no disponible en esta conversión; el codificador de visión y los adaptadores de imagen fueron omitidos del GGUF.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Predicción multi-token: el archivo incluye un bloque de predicción multi-token, pero no se documenta su uso en inferencia.
- Modo thinking: no disponible.

## Casos de uso

- Chat conversacional de texto en local: el modelo puede emplearse como backend de un asistente conversacional mediante runtimes compatibles con GGUF, siempre que el runtime soporte la arquitectura `nemochonk`, el tokenizador Tekken v15 y el diseño de expertos divididos.
- Evaluación de conversiones GGUF: este archivo sirve como material de referencia para estudiar el impacto de cuantizar matrices a Q8_0 y expertos a MXFP4 en un MoE de ~98,5B parámetros totales.
- Investigación sobre arquitecturas MoE con predicción multi-token: el bloque adicional de predicción multi-token permite experimentar con decodificación especulativa o técnicas de aceleración similares.
- Benchmarks de fidelidad de cuantización: comparando las salidas de esta conversión con el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` se puede medir la degradación introducida por Q8_0 + MXFP4.
- Despliegue en entornos con memoria limitada: el tamaño de 51,33 GiB permite ejecutar un modelo de ~98,5B parámetros totales en hardware con 64 GB de memoria o más, algo inviable con pesos en precisión completa.
- Integración en pipelines de generación de texto offline: para tareas por lotes sin requisitos de visión, la conversión de solo texto reduce el footprint frente al modelo original con codificador de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 51,33 GiB; se necesita al menos esa cantidad de memoria más overhead para el contexto y las estructuras del runtime. Con contexto largo, se recomienda 64 GB o más.
- GPU recomendadas: no disponible. Por tamaño, el modelo requiere GPUs de gama alta con 64 GB o más (por ejemplo, A100 80GB, H100 80GB) o configuraciones multi-GPU; no se han documentado pruebas concretas.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni en GPUs de consumo habituales sin offloading a RAM del sistema.
- Opciones de despliegue: el archivo declara compatibilidad con `xyntetik-runner`; no se confirma compatibilidad con llama.cpp, vLLM, Ollama o TGI, y el autor advierte de que hay que comprobar que el runtime soporte la arquitectura `nemochonk`, el tokenizador Tekken v15 y el diseño de expertos divididos.
- Latencia y throughput: no disponibles; el autor indica que la velocidad de generación aún no ha sido verificada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF | ~98,5B | ~7B (no confirmado) | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~98,5B | ~7B (no confirmado) | no disponible | Mistral 5 Ecosystem Open-Weight License | safetensors (presumible, no confirmado) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión no verificada: el autor advierte explícitamente de que la corrección de la inferencia, la fidelidad respecto al modelo fuente, la compatibilidad con runtimes y la velocidad de generación no han sido validadas.
- Solo texto: el codificador de visión y los adaptadores de imagen del modelo original fueron omitidos; no hay capacidades multimodales.
- Compatibilidad de runtime restringida: requiere soporte para la arquitectura `nemochonk`, el tokenizador Tekken v15 y el diseño de expertos divididos; la mayoría de runtimes GGUF populares no lo soportan por defecto.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia `other`; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el Hub, y la conversión es experimental; no se recomienda para producción sin validación previa.
- La verificación SHA-256 documentada cubre solo la integridad de los tensores, no la calidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Licencia: LICENSE.md (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Registro de derivación: NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4.gguf.derive.json (en el repositorio del modelo)
