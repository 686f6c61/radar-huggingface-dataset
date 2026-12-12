# AndrPixel/NousResearch_Hermes-4-14B-GGUF-mirror

## Resumen

NousResearch Hermes-4-14B es un modelo de lenguaje conversacional de 14.768.307.200 parámetros, desarrollado originalmente por Nous Research, una organización conocida por sus familias de modelos Hermes afinadas para instrucciones, tool calling y razonamiento multi-paso. Esta ficha describe el repositorio `AndrPixel/NousResearch_Hermes-4-14B-GGUF-mirror`, que no es una publicación oficial sino un espejo no oficial (mirror) de un único archivo GGUF cuantizado en Q4_K_M generado por bartowski a partir de los pesos originales.

El repositorio contiene una copia byte a byte del archivo `NousResearch_Hermes-4-14B-Q4_K_M.gguf` de la revisión `0693c8f45031215d6734406947e6b43d1b3ee0de` del repositorio `bartowski/NousResearch_Hermes-4-14B-GGUF`, con SHA-256 idéntico (`7ad9be1e446e3da0c149fdf55284c90be666d3e13c6e2581587853f4f9538073`). El espejo se publica con fines de prueba de una aplicación concreta («Mой сервер с ИИ») y declara licencia apache-2.0 heredada del original.

La relevancia de este repositorio es logística más que técnica: ofrece una vía alternativa de descarga del GGUF Q4_K_M de Hermes-4-14B sin modificaciones. Cualquier evaluación técnica del modelo debe remitirse al repositorio original de Nous Research y a la model card oficial, ya que esta ficha solo dispone de los metadatos del espejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base Hermes-4-14B; no detallada en la información del espejo) |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (único archivo incluido en el espejo) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del original) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible en el espejo no detalla la arquitectura interna, el corpus de entrenamiento ni las fases de alineación (RLHF/DPO) del modelo original. El espejo solo confirma que se trata de una copia sin modificaciones del GGUF Q4_K_M de bartowski, de modo que la arquitectura subyacente corresponde al checkpoint Hermes-4-14B publicado por Nous Research, pero sus detalles concretos no están documentados en esta fuente.

El proceso relevante aquí es la cuantización: bartowski aplicó una cuantización Q4_K_M (bloques de 4 bits con escalas de 6 bits para determinados tensores) sobre los pesos originales, generando un archivo de aproximadamente 9 GB en el repositorio. No hay evidencia en la información proporcionada de que se hayan aplicado técnicas adicionales como decodificación especulativa, atención lineal o variantes híbridas; cualquier afirmación al respecto requeriría consultar la model card oficial.

## Capacidades

- Generación de texto conversacional multi-turno, según la naturaleza del modelo base Hermes-4.
- Capacidades de instrucción y seguimiento de directrices propias de la familia Hermes, aunque no se detallan en esta fuente.
- Soporte de tool calling / function calling: no confirmado en la información del espejo; debe verificarse en la model card oficial.
- Razonamiento multi-paso y uso como agente: no confirmado en esta fuente.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp u Ollama: el GGUF Q4_K_M de ~9 GB permite ejecutar el modelo en GPUs de consumo con 12-16 GB de VRAM, útil para prototipos conversacionales sin infraestructura cloud.
- Evaluación comparativa de cuantizaciones: al ser una copia byte a byte con SHA-256 verificado, sirve como referencia reproducible para medir la degradación de calidad de Q4_K_M frente a los pesos originales en tareas de instrucción.
- Pruebas de integración de aplicaciones cliente: el espejo se publicó explícitamente para testear una aplicación de servidor de IA, por lo que encaja en pipelines de validación de endpoints compatibles.
- Asistentes conversacionales offline: para entornos con requisitos de privacidad donde no se puede enviar tráfico a APIs externas, un GGUF local de 14B ofrece una alternativa desplegable en hardware propio.
- Generación de texto y resumen en lote: con llama.cpp se puede procesar grandes volúmenes de documentos en CPU/GPU mixtas, aunque el rendimiento y la calidad deben validarse contra el modelo original.
- Fine-tuning ligero o LoRA sobre la base cuantizada: no recomendable directamente sobre GGUF, pero el espejo facilita obtener el archivo de referencia para comparar con adaptadores entrenados sobre los pesos fp16/bf16 originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 9 GB, por lo que se necesitan al menos 10-12 GB de VRAM para cargarlo completo en GPU con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM; en GPUs de 8 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que habría que convertir o usar los pesos originales.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hermes-4-14B (este espejo, Q4_K_M) | 14,77 B | no disponible | apache-2.0 | GGUF | Copia no oficial de bartowski |
| Hermes-4-14B (original Nous Research) | 14,77 B | no disponible | apache-2.0 | safetensors (presumiblemente) | Fuente oficial; consultar model card |
| Modelos de ~14B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en esta fuente |

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial; no debe citarse como publicación del desarrollador original.
- Solo contiene una cuantización (Q4_K_M); no hay versiones Q5, Q8 ni fp16 en este repo.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; la degradación exacta no está documentada aquí.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones idiomáticas del modelo base en esta fuente.
- La licencia apache-2.0 se hereda del original, pero conviene verificar el archivo LICENSE de la revisión citada antes de uso comercial.
- El SHA-256 permite verificar integridad, pero no sustituye la revisión de la model card oficial para decisiones de producción.
- No se garantiza soporte ni mantenimiento del espejo por parte del autor original.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/NousResearch_Hermes-4-14B-GGUF-mirror
- Repositorio original de la cuantización: https://huggingface.co/bartowski/NousResearch_Hermes-4-14B-GGUF
- Revisión citada: `0693c8f45031215d6734406947e6b43d1b3ee0de` en el repositorio de bartowski
- Modelo base oficial de Nous Research: no disponible en la información proporcionada
