# maitrixi/LFM2-2.6B-Exp-ANE

## Resumen

LFM2-2.6B-Exp-ANE es una conversión a Core ML del modelo LiquidAI/LFM2-2.6B-Exp de Liquid AI, publicada por maitrixi AG para su aplicación iOS kouleo. El objetivo es ejecutar un modelo de lenguaje de 2.600 millones de parámetros directamente sobre el Neural Engine (ANE) de los iPhones con iOS 27 o superior y al menos 8 GB de RAM, sin necesidad de servidores externos ni conexión a la nube. Se trata de un artefacto de despliegue, no de un modelo nuevo: no incluye fine-tuning ni adaptadores entrenados.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar un transformer de escala media a la inferencia en dispositivo (on-device) en hardware móvil de Apple, con cuantización a int8 y un pipeline de decodificación optimizado para el ANE. Para desarrolladores que evalúan modelos para aplicaciones iOS con requisitos de privacidad o de funcionamiento offline, este paquete ofrece una vía concreta de integración mediante Core ML.

El paquete se distribuye como un archivo tar de 2,8 GB que contiene el modelo fragmentado en seis trozos más una cabeza de salida, la tabla de embeddings en fp16 y el tokenizador en formato GGUF. La licencia es la LFM Open License v1.0, con umbral de ingresos para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer convertido a Core ML (modelo base LFM2-2.6B-Exp de Liquid AI; detalles internos de la arquitectura original no disponibles en la información proporcionada) |
| Parámetros totales | 2.600 millones (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la conversión añade una función de prefill de 8 tokens y una KV cache troceada; la ventana máxima no se especifica) |
| Tipos de cuantización | int8 para los pesos del modelo; embeddings en fp16 |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de ingresos para uso comercial |
| Formato de pesos | Core ML (`chunk0…5.mlmodelc`, `head.mlmodelc`), embeddings en `embed_fp16.bin`, tokenizador en `tokenizer.gguf`, todo empaquetado en `lfm2-ane.tar` |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2-2.6B-Exp, un modelo de la familia LFM2 de Liquid AI. La información disponible no detalla la arquitectura interna del modelo original (si es transformer denso, MoE o híbrido), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card de esta conversión no reproduce esos datos y solo describe el proceso de conversión.

La conversión realizada por maitrixi AG incluye modificaciones técnicas concretas: división del grafo en seis chunks más una cabeza de salida para ajustarse a las restricciones del ANE, cuantización de pesos a int8, una función de prefill de 8 tokens, una KV cache troceada y entradas para adaptadores LoRA en tiempo de ejecución de rango 16 (que, sin adaptadores cargados, se dejan a cero y el modelo se comporta como el base convertido). La tabla de embeddings se almacena por separado en fp16. Estas modificaciones se declaran conforme a la sección 4(b) de la LFM Open License v1.0.

## Capacidades

- Generación de texto en alemán e inglés, según los idiomas declarados en la model card.
- Inferencia en dispositivo sobre el Neural Engine de iPhone con iOS 27 o superior y 8 GB de RAM.
- Soporte de adaptadores LoRA en tiempo de ejecución (rango 16) mediante entradas dedicadas en el grafo Core ML; sin adaptadores, el comportamiento es el del modelo base convertido.
- Prefill de 8 tokens y KV cache troceada para decodificación incremental.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, modo thinking, visión) no disponibles en la información proporcionada; deben consultarse en la model card de LiquidAI/LFM2-2.6B-Exp.
- No se documentan capacidades multimodales ni de audio en esta conversión.

## Casos de uso

- Asistentes conversacionales offline en iOS: la conversión permite ejecutar generación de texto multi-turno en el propio dispositivo, sin enviar datos a servidores, lo que encaja en aplicaciones con requisitos estrictos de privacidad.
- Aplicaciones de productividad con procesamiento local: resumen, reescritura o clasificación de texto en alemán e inglés dentro de la app, aprovechando la inferencia en el ANE para reducir consumo de batería frente a la GPU.
- Personalización por usuario mediante adaptadores LoRA: las entradas de rango 16 permiten cargar adaptadores específicos (por ejemplo, de estilo o de dominio) en tiempo de ejecución sin recompilar el modelo.
- Funcionalidad de texto en apps sin conectividad: el paquete de 2,8 GB se descarga una vez y el modelo funciona sin red, útil en entornos con cobertura limitada.
- Prototipado de funciones de IA generativa en iOS: los desarrolladores pueden integrar el tar en una app Core ML y validar casos de uso antes de invertir en infraestructura de servidor.
- Distribución controlada con verificación de integridad: el archivo `SHA256SUMS.txt` permite validar la descarga del modelo en el pipeline de la app, un requisito habitual en despliegues móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K u otras) ni medidas de latencia o throughput en el ANE.

## Requisitos de hardware

- Dispositivo: iPhone con iOS 27 o superior y al menos 8 GB de RAM (requisito declarado en la model card).
- Acelerador: Apple Neural Engine; el paquete está compilado específicamente para Core ML y el ANE.
- VRAM/RAM estimada: no disponible de forma explícita; el tamaño del repo es de 2,8 GB y el modelo se reparte en chunks más una cabeza de salida, lo que condiciona el uso de memoria en el dispositivo.
- GPU de escritorio: no aplica; esta conversión no está pensada para A100, H100 ni RTX 4090.
- Opciones de despliegue: Core ML en iOS; el paquete se distribuye como `lfm2-ane.tar` para que la app lo descargue y lo cargue. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B-Exp-ANE (este) | 2.600 M | no disponible | Core ML (int8) | LFM Open License v1.0 | Hugging Face, para iOS/ANE |
| LiquidAI/LFM2-2.6B-Exp | 2.600 M | no disponible en la información proporcionada | safetensors (modelo original) | LFM Open License v1.0 | Hugging Face |
| Otros modelos on-device para iOS | no disponible | no disponible | Core ML | variable | no disponible |

La comparación con alternativas de la misma categoría (modelos convertidos a Core ML para el ANE) no está disponible en la información proporcionada. El modelo original de Liquid AI es la referencia directa, pero no se dispone de sus especificaciones de contexto ni de benchmarks para contrastar.

## Limitaciones y advertencias

- Es una conversión del modelo base: no incorpora fine-tuning ni adaptadores entrenados, por lo que su calidad es la del modelo original convertido, sujeta a posibles degradaciones por la cuantización a int8.
- Solo se declaran alemán e inglés; el rendimiento en otros idiomas no está garantizado.
- La ventana de contexto efectiva no se especifica; el prefill de 8 tokens y la KV cache troceada condicionan el uso en conversaciones largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia LFM Open License v1.0 impone condiciones al uso comercial, incluido un umbral de ingresos; debe revisarse el archivo `LICENSE` antes de un despliegue en producción.
- Requiere hardware específico (iPhone con iOS 27+ y 8 GB de RAM); no es portable a otros aceleradores sin reconversión.
- El paquete tiene 2,8 GB, lo que afecta al tamaño de la app y a la descarga inicial; conviene verificar la integridad con `SHA256SUMS.txt`.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maitrixi/LFM2-2.6B-Exp-ANE
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE`
- Checksums: `SHA256SUMS.txt` en el repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
