# 0xzknw/LFM3-1.7B-EXL3-8bpw

## Resumen

LFM3-1.7B-EXL3-8bpw es una cuantizacion en formato EXL3 a 8 bits por peso (8bpw) del modelo LiquidAI/LFM3-1.7B, desarrollado originalmente por Liquid AI. La conversión, evaluación y empaquetado corre a cargo del usuario 0xzknw, que publica el checkpoint para su uso con runtimes compatibles con EXL3 MCG, principalmente ExLlamaV3 y la aplicación MLXL3 para Apple Silicon. El repositorio sustituye a un repositorio anterior multi-variante ya retirado; los pesos son idénticos a los que se publicaron bajo el subdirectorio `8bpw/`.

El modelo base pertenece a la familia LFM3 de Liquid AI, con 1.258.997.504 parámetros reales según los safetensors del repositorio (comercializado como "1.7B"), y está orientado a generación de texto y uso conversacional. Esta ficha describe exclusivamente el checkpoint cuantizado: no es un modelo nuevo ni un fine-tune, sino una compresión con pérdida del original que requiere un runtime específico capaz de interpretar el formato EXL3, por lo que no puede cargarse con transformers estándar ni con llama.cpp.

Su relevancia práctica es la de permitir ejecutar un modelo de ~1.3B parámetros en hardware modesto, incluidos equipos Apple Silicon, con una fidelidad medida frente a la referencia FP32. El autor reporta una divergencia media de 0,000243 nats/token (KL muestreado) sobre un pasaje bilingüe de 499 tokens, una comprobación limitada que no constituye un benchmark de calidad general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); pesos en formato EXL3 MCG |
| Parámetros totales | 1.258.997.504 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 8 bits por peso (8bpw); el repositorio solo contiene esta variante |
| Idiomas soportados | No disponible (el modelo base se describe como bilingüe en la comprobación de fidelidad, sin detallar idiomas) |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors con checkpoint EXL3 (no son pesos BF16 ordinarios) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo LiquidAI/LFM3-1.7B, cuya arquitectura corresponde a la familia LFM3 de Liquid AI; la información disponible no detalla la composición interna de capas, el número de tokens de entrenamiento ni si el modelo base empleó RLHF o DPO. Lo que sí se especifica es el método de compresión: cuantización EXL3 con 8 bits por peso, un formato propietario de ExLlamaV3 que requiere un runtime con soporte de EXL3 MCG para deserializar y ejecutar los pesos.

El proceso de conversión se documenta en el repositorio mediante la model card archivada del modelo fuente, informes de validación y un manifiesto de origen, que preservan la receta, la metodología y los resultados en bruto. La única métrica de fidelidad publicada es la divergencia KL muestreada frente a la referencia FP32: 0,000243 nats/token sobre un pasaje bilingüe de 499 tokens. El autor advierte explícitamente de que se trata de una comprobación limitada y no de una evaluación general de calidad, y que las afirmaciones de benchmarks del modelo original no validan por sí mismas esta cuantización.

## Capacidades

- Generación de texto y uso conversacional, según la pipeline declarada (text-generation) y las etiquetas del repositorio.
- Conversación multi-turno, coherente con la etiqueta "conversational" del modelo.
- Ejecución en Apple Silicon mediante MLXL3, que ofrece chat, un agente y un servidor compatible con la API de OpenAI.
- Integración con ExLlamaV3 como runtime de referencia para el formato EXL3.
- Capacidades multilingües: no disponibles en detalle; la única evidencia es la comprobación de fidelidad sobre un pasaje bilingüe.
- Tool calling, function calling, modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con MLXL3 se puede desplegar el modelo como chat de escritorio en Apple Silicon, aprovechando el servidor compatible con OpenAI para conectar clientes existentes sin reescribir integraciones.
- Servidor de inferencia compatible con OpenAI en estación de trabajo: ExLlamaV3 y MLXL3 exponen una API compatible, lo que permite sustituir un endpoint remoto por este checkpoint en prototipos y entornos de desarrollo con hardware limitado.
- Pruebas de pipelines de generación de texto: al ocupar 2,5 GB el repositorio completo, es adecuado para validar flujos de prompting, plantillas y formateo de salidas antes de escalar a modelos mayores.
- Evaluación de cuantizaciones: sirve como referencia práctica para medir el impacto de EXL3 a 8bpw frente al modelo FP32 en tareas propias, usando la métrica KL reportada como punto de partida.
- Despliegue en entornos con restricciones de memoria: un modelo de ~1,26B parámetros a 8bpw cabe en GPU de consumo y en memoria unificada de equipos Apple, lo que facilita demos y entornos de investigación sin clúster.
- Experimentación con agentes: la aplicación MLXL3 incluye un modo agente, de modo que el checkpoint puede usarse para probar flujos de razonamiento multi-paso en local, siempre que el modelo base soporte la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad de la cuantización: KL media muestreada de 0,000243 nats/token frente a la referencia FP32 sobre un pasaje bilingüe de 499 tokens.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,5 GB; a 8bpw los pesos rondan 1,26 GB, por lo que la inferencia requiere aproximadamente 2-3 GB de memoria contando caché KV y overhead del runtime, aunque la cifra exacta no está publicada.
- GPU recomendadas: no disponible en la información proporcionada; el formato EXL3 está pensado para ExLlamaV3 sobre GPU NVIDIA y para MLXL3 sobre Apple Silicon.
- GPU de consumo: por tamaño, cabe previsiblemente en GPUs de consumo con 4 GB o más de VRAM, si bien el autor no publica una lista de compatibilidad.
- Apple Silicon: soportado mediante MLXL3 (Rust, MLX y Metal), que requiere una versión superior a 2.4.1 para la integración de descarga directa.
- Opciones de despliegue: ExLlamaV3 y MLXL3. No es compatible con llama.cpp, Ollama ni transformers estándar, ya que el safetensors es un checkpoint EXL3, no pesos BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-EXL3-8bpw (este) | 1.258.997.504 | No disponible | EXL3 8bpw | LFM Open License v1.0 | Hugging Face, 422 descargas |
| LiquidAI/LFM3-1.7B | No disponible | No disponible | BF16 (presumiblemente) | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | LFM Open License v1.0 | El repositorio multi-variante original fue retirado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo es utilizable con runtimes que soporten LFM3 y EXL3 MCG (ExLlamaV3, MLXL3); no funciona con transformers, llama.cpp ni Ollama.
- La comprobación de fidelidad se limita a un pasaje bilingüe de 499 tokens y no constituye una evaluación de calidad general; el propio autor lo advierte.
- Los benchmarks del modelo original no validan esta cuantización; no deben citarse como rendimiento de este checkpoint.
- La licencia LFM Open License v1.0 es de tipo "other": es necesario revisar sus términos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- Se desconoce la longitud de contexto, los idiomas soportados y el comportamiento del modelo base en tareas de razonamiento, código o matemáticas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al modelo base por su tamaño reducido.
- El repositorio tiene 0 likes y 422 descargas, con última actualización en diciembre de 2026; el soporte y mantenimiento por parte del autor no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-8bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Licencia LFM Open License v1.0: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-8bpw/blob/main/LICENSE
- Aviso de modificación: https://huggingface.co/0xzknw/LFM3-1.7B-EXL3-8bpw/blob/main/NOTICE
