# DokoAi/Doko-Qwen3-4B-ANE-ctx4096

## Resumen

Doko-Qwen3-4B-ANE-ctx4096 es una conversión a Core ML del ajuste fino de Qwen3-4B que DokoAi ha preparado para ejecutarse íntegramente en la Apple Neural Engine (ANE) de los iPhone. El modelo deriva del fine-tune publicado en formato MLX de 4 bits (DokoAi/Doko-Qwen3-4B-MLX-4bit), que a su vez parte de Qwen/Qwen3-4B, el modelo denso de 4 mil millones de parámetros del equipo Qwen de Alibaba Cloud. La conversión se ha realizado con ANEMLL 0.3.5, una herramienta de código abierto (licencia MIT) especializada en llevar transformers a Core ML con soporte de la Neural Engine.

La motivación es concreta: iOS no permite a las aplicaciones usar la GPU en segundo plano, pero sí autoriza la Neural Engine. Por eso esta variante existe para que la app Doko pueda seguir respondiendo con el teléfono bloqueado, mientras que la versión MLX se reserva para la inferencia en pantalla. El modelo mantiene la ventana de contexto en 4.096 tokens, suficiente para conversaciones multi-turno típicas de un asistente móvil.

Se distribuye como bundles `.mlmodelc` compilados junto con `meta.yaml` y el tokenizador, listos para el runtime Swift o Python de ANEMLL. La licencia es Apache 2.0, heredada de Qwen3-4B, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Palettizacion LUT de 4 bits para FFN, 6 bits para LM head (dividida en 16), embeddings sin cuantizar |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del Qwen3-4B base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundles `.mlmodelc` compilados (Core ML) + `meta.yaml` + tokenizador |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parámetros. Sobre él, DokoAi aplicó un ajuste fino con LoRA (sobre la revisión `1cfa9a7208912126459214e8b04321603b3df60c` de Qwen/Qwen3-4B) orientado a uso conversacional en la app Doko. La model card remite a la página del fine-tune MLX para los detalles de entrenamiento y evaluación, y no reproduce aquí ni el número de tokens de entrenamiento ni la composición del dataset.

La conversión a Core ML se realizó con ANEMLL 0.3.5 (tag `0.3.5_beta`) partiendo de los pesos bf16 fusionados del fine-tune, antes de la cuantización MLX de 4 bits. Los parámetros de conversión son: contexto de 4.096 tokens, batch de prefill de 64 y 2 chunks para la FFN. La compresión aplica palettizacion LUT de 4 bits a la FFN y de 6 bits a la LM head (esta dividida en 16 partes), dejando los embeddings sin cuantizar. El resultado son bundles `.mlmodelc` compilados con un `meta.yaml` que describe el layout, pensados para el runtime Swift o Python de ANEMLL. En iOS, el sistema optimiza el modelo para el dispositivo en la primera carga (unos 2 minutos); las cargas posteriores tardan segundos.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML de Qwen3.
- Modo de razonamiento con etiquetas think: el modelo se entrena y ejecuta iniciando cada turno del asistente con un bloque think vacío, tal como indica la model card.
- Razonamiento y matemáticas heredados de Qwen3-4B (sin datos de benchmark específicos en esta conversión).
- Generación de código, en la medida en que lo soporte el modelo base Qwen3-4B.
- Ejecución en la Neural Engine de iPhone, incluida la inferencia en segundo plano con el teléfono bloqueado.
- Sin soporte declarado de tool calling, function calling, visión ni audio en esta conversión.
- Capacidades multilingües: no detalladas en la model card; dependen del modelo base.

## Casos de uso

- Asistente conversacional en segundo plano en iOS: la app Doko lo usa para seguir respondiendo mientras el iPhone está bloqueado, aprovechando que la Neural Engine sí puede ejecutarse en background a diferencia de la GPU.
- Chat multi-turno en dispositivos Apple: con 4.096 tokens de contexto y formato ChatML, cubre conversaciones de decenas de turnos sin truncar el historial en la mayoría de interacciones móviles.
- Procesamiento de texto local sin conexión: al ejecutarse en el dispositivo, permite responder a consultas sin enviar datos a servidores externos, útil para notas o borradores con información sensible.
- Razonamiento ligero en el dispositivo: el modo think permite tareas de lógica o cálculo sencillas sin depender de la nube, a costa de mayor latencia por los tokens de razonamiento.
- Prototipado de apps iOS con modelos locales: sirve como referencia para integrar un LLM de 4B en una app mediante ANEMLL y su runtime Swift.
- Generación de texto asistida en movilidad: redacción de respuestas, resúmenes cortos o reformulación de texto dentro de una app, con el modelo residente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la página del fine-tune MLX (DokoAi/Doko-Qwen3-4B-MLX-4bit) para las puntuaciones, pero no incluye cifras en esta ficha.

## Requisitos de hardware

- Diseñado exclusivamente para la Apple Neural Engine de iPhone; no es un modelo para GPU de escritorio ni para servidores.
- Tamaño del repositorio: 2,9 GB, lo que da una idea del espacio en disco necesario para los bundles `.mlmodelc`.
- No cabe ni está pensado para GPUs consumer tipo RTX 4090 ni para A100/H100: el formato Core ML con palettizacion LUT está orientado al hardware de Apple.
- Despliegue mediante el runtime Swift o Python de ANEMLL; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- La primera carga en iOS conlleva una optimización para el dispositivo de unos 2 minutos; las cargas posteriores tardan segundos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| Doko-Qwen3-4B-ANE-ctx4096 | 4B (denso) | 4.096 | Core ML / ANE de iPhone | Apache 2.0 |
| Doko-Qwen3-4B-MLX-4bit | 4B (denso) | No disponible | MLX / GPU de Apple en pantalla | Apache 2.0 |
| Qwen/Qwen3-4B | 4B (denso) | No disponible en esta ficha | Safetensors / GPU genérica | Apache 2.0 |

La comparativa se limita a las variantes del mismo fine-tune y al modelo base, que son los únicos datos disponibles. No se dispone de cifras de rendimiento comparadas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens, adecuada para chat móvil pero insuficiente para documentos largos o análisis de repositorios completos.
- Exclusivo de hardware Apple con Neural Engine; no se puede ejecutar en GPU NVIDIA, AMD ni en CPU convencional mediante los runtimes habituales.
- Depende del runtime ANEMLL y de su formato `meta.yaml`; cambios de versión de la herramienta o de iOS pueden requerir reconversión.
- El modo de razonamiento exige iniciar cada turno con un bloque think vacío; omitirlo puede degradar la calidad de las respuestas.
- Riesgo de alucinación inherente a un modelo de 4B, mayor que en modelos de mayor tamaño en tareas de conocimiento factual.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen3-4B y los del ajuste fino, sin evaluación publicada.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Sin soporte declarado de tool calling ni de agentes multi-paso en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de licencia y la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DokoAi/Doko-Qwen3-4B-ANE-ctx4096
- Fine-tune MLX de referencia: https://huggingface.co/DokoAi/Doko-Qwen3-4B-MLX-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio ANEMLL: https://github.com/Anemll/Anemll
- App Doko: https://doko.chaoticneutral.cafe
