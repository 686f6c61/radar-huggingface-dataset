# litetune/qwen2.5-0.5b-instruct-litert-lm

## Resumen

`litetune/qwen2.5-0.5b-instruct-litert-lm` es una conversión y cuantización del modelo instructivo Qwen2.5-0.5B-Instruct de Alibaba Qwen, empaquetada para el runtime LiteRT-LM 0.21.0 con el objetivo de ejecutarse en dispositivos ("on-device"). El repositorio lo publica litetune y contiene dos paquetes `.litertlm` para CPU (int8 e int4) y cuatro builds compilados para las NPU de Qualcomm Snapdragon (SM8550, SM8650, SM8750 y SM8850).

El modelo base es un transformer de 0,5 mil millones de parámetros con una ventana de contexto de 32.768 tokens y soporte declarado de más de 29 idiomas. Su relevancia ahora es práctica: permite desplegar un modelo instructivo con capacidad de conversación y generación de texto en teléfonos y equipos sin GPU, con paquetes de entre 359 MB y 655 MB, sin depender de la nube.

La conversión incluye mediciones de calidad y rendimiento realizadas por el autor sobre 1.000 frases del conjunto `dair-ai/emotion`, además de cifras de prefill y decodificación en dos teléfonos reales (Galaxy S25 Ultra y Galaxy S23 Ultra). Los paquetes están licenciados bajo Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5, modelo base Qwen/Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (500M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); los paquetes NPU fueron compilados con KV cache de 1024 posiciones y prefill de 128 tokens |
| Tipos de cuantizacion | int8 e int4 (CPU); builds NPU compilados con QAIRT 2.53.0 |
| Idiomas soportados | Más de 29 idiomas según el modelo base; el repositorio no lista idiomas concretos |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se incluyen safetensors ni GGUF |
| Tamano de los paquetes | int8 CPU: 647 MB; int4 CPU: 359 MB; NPU: ~654-655 MB |
| Herramientas de conversion | litetune 0.13.1, litert-lm-builder 0.22.0.dev20261221, ai-edge-litert 2.6.0.dev20261221 |
| Revision del modelo base | 7ae55760 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parámetros ajustado con instrucciones (instruction tuning) por Alibaba Qwen. El repositorio no documenta los datos de entrenamiento, el número de tokens vistos ni si se aplicaron RLHF, DPO u otras técnicas de alineación; esa información corresponde al modelo base y no está incluida en esta ficha.

La aportación técnica de este repositorio es el pipeline de conversión y cuantización de litetune: se transforma el modelo original en paquetes `.litertlm` ejecutables en LiteRT-LM, tanto en CPU como en la NPU de distintos SoC Snapdragon. Cada carpeta incluye un `convert.json` con la longitud de prefill (128 tokens), la KV cache (1024 posiciones), las longitudes de los prompts de calibración, las versiones de las herramientas y el sha256 del archivo. Los builds NPU se compilaron con QAIRT 2.53.0 para cada SoC concreto, por lo que no son portables entre dispositivos.

## Capacidades

- Generación de texto en formato conversacional (el paquete incluye la plantilla de chat y el runtime la aplica).
- Comprensión y seguimiento de instrucciones, heredada del ajuste instructivo de Qwen2.5-0.5B-Instruct.
- Capacidad multilingüe declarada de más de 29 idiomas según el modelo base.
- Ejecución local en CPU (Apple M5 Pro probado) y en NPU de Qualcomm Snapdragon (SM8550 y SM8750 verificados en dispositivo; SM8650 y SM8850 compilados pero no probados).
- No se documentan en el repositorio capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificación y etiquetado de texto en el dispositivo: el propio autor valida el modelo con una tarea de clasificación de emociones (seis categorías) sobre 1.000 frases, lo que demuestra su viabilidad para filtrar o etiquetar contenido localmente sin enviar datos a un servidor.
- Asistente de texto offline en aplicaciones móviles Android: los builds NPU para Snapdragon permiten integrar un chat básico en apps nativas con latencias de decenas de milisegundos por prompt y ~100 tokens/s de decodificación en un Galaxy S25 Ultra.
- Autocompletado y generación de respuestas cortas en teclados o apps de mensajería: con paquetes de 359-647 MB en CPU, cabe en el almacenamiento de un móvil o un portátil modesto.
- Prototipado y pruebas de pipelines LiteRT-LM: útil para desarrolladores que quieran validar el flujo `litert-lm run --from-huggingface-repo` antes de entrenar o convertir su propio modelo con litetune.
- Procesamiento de prompts cortos en dispositivos embebidos: los builds NPU están calibrados para prompts de hasta 896 tokens renderizados, adecuados para consultas breves o resúmenes de fragmentos.
- Evaluación comparativa de cuantización: el repositorio publica métricas de precisión frente al original (int4: 51,2% vs 41,7%), lo que lo convierte en un caso de estudio para medir el impacto de la cuantización en modelos pequeños.

## Benchmarks y rendimiento

Calidad en clasificación de emociones (`dair-ai/emotion`, 1.000 frases, respuesta exacta con una de seis palabras):

| Modelo | Precision | Cambio vs. original |
|---|---|---|
| Original (Qwen2.5-0.5B-Instruct, fp32 en Transformers) | 41,7% | — |
| `int8/` (CPU) | 40,0% | -1,7 puntos (sin diferencia clara) |
| `int4/` (CPU) | 51,2% | +9,5 puntos (claramente superior) |

Rendimiento en dispositivo (mediana sobre 1.000 filas, backend NPU de LiteRT-LM):

| Carpeta | Telefono | Precision | Cambio vs. original | ms por prompt | tokens/s prefill | tokens/s decode |
|---|---|---|---|---|---|---|
| `npu-SM8750/` | Galaxy S25 Ultra | 44,4% | +2,7 puntos | 48 | 3.409 | 102 |
| `npu-SM8550/` | Galaxy S23 Ultra | 44,0% | +2,3 puntos | 97 | 1.563 | 63 |

Los builds `npu-SM8650/` y `npu-SM8850/` no se probaron en dispositivo. El autor indica que la prueba de emociones mide si la conversión altera las respuestas del modelo, no la calidad absoluta del mismo.

## Requisitos de hardware

- CPU: los paquetes `int8/` (647 MB) e `int4/` (359 MB) se probaron en la CPU de un Apple M5 Pro con LiteRT-LM 0.21.0.
- NPU Qualcomm: `npu-SM8550/` (Galaxy S23 Ultra), `npu-SM8650/`, `npu-SM8750/` (Galaxy S25 Ultra) y `npu-SM8850/`; cada build está compilado para un SoC concreto con QAIRT 2.53.0.
- VRAM: no disponible; el despliegue objetivo es en dispositivo, sin GPU dedicada.
- GPU: el backend GPU de LiteRT-LM no se probó según la model card.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`litert_lm.Engine` en Python o el CLI `litert-lm run`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput: 48 ms por prompt y 102 tokens/s de decode en Galaxy S25 Ultra; 97 ms y 63 tokens/s en Galaxy S23 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/qwen2.5-0.5b-instruct-litert-lm` | 0,5B | 32.768 (base); 1024 KV cache en builds NPU | LiteRT-LM (CPU y NPU Snapdragon) | Apache 2.0 | Hugging Face, 63 descargas en el momento de la consulta |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | 32.768 | Transformers, GGUF, vLLM, llama.cpp | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros modelos de 0,5B (p. ej. variantes de Llama 3.2 1B cuantizadas) | no disponible en esta busqueda | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el propio modelo base: el paquete LiteRT-LM reduce el tamaño a 359-655 MB y habilita ejecución en NPU, a cambio de limitar el contexto efectivo en los builds NPU a 1024 posiciones de KV cache y 896 tokens de prompt renderizado.

## Limitaciones y advertencias

- Los builds NPU para SM8650 y SM8850 no se han probado en un dispositivo real; su rendimiento y calidad son desconocidos.
- Los prompts con más de 896 tokens renderizados quedan fuera de la calibración de los paquetes NPU; el `convert.json` indica explícitamente no servirlos.
- El contexto efectivo de los builds NPU está limitado por una KV cache de 1024 posiciones, muy por debajo de los 32.768 tokens del modelo base.
- El backend GPU de LiteRT-LM no se ha probado según la model card; no hay garantía de funcionamiento en GPU.
- La evaluación de calidad se limita a una tarea de clasificación de emociones con 1.000 frases; no hay benchmarks de razonamiento, código ni matemáticas en la información disponible.
- El modelo base de 0,5B tiene riesgo de alucinación y precisión limitada en tareas complejas, inherente a su tamaño.
- El repositorio ocupa 4,9 GB aunque cada paquete individual pesa entre 359 MB y 655 MB; conviene descargar solo la carpeta necesaria con `--include`.
- La licencia Apache 2.0 permite uso comercial y modificación, pero no se documentan restricciones adicionales específicas del autor de la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Página del modelo en litetune.dev: https://litetune.dev/models/qwen2-5-0-5b-instruct
- Mediciones de litetune: https://litetune.dev/measurements#a-fifth-family-and-the-first-where-channelwise-four-bits-answered
- Repositorio litetune en GitHub: https://github.com/DenisovAV/litetune
- Documentación de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Web de litetune: https://litetune.dev
