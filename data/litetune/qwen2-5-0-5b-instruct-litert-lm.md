# litetune/qwen2.5-0.5b-instruct-litert-lm

## Resumen

Qwen2.5-0.5B-Instruct para LiteRT-LM es una conversión cuantizada del checkpoint `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen, realizada por litetune (versión 0.13.1) y empaquetada en bundles `.litertlm` para el runtime LiteRT-LM 0.21.0. El objetivo es desplegar un modelo de generación de texto de 0,5 mil millones de parámetros directamente en dispositivos (móviles Android/iOS, web, Flutter) con el runtime de Google para edge computing.

La conversión mantiene la naturaleza instruct del modelo base, con plantilla de chat incluida en el bundle, y ofrece varias recetas de cuantización: `dynamic_wi8_afp32` (int8, 647.394.224 bytes), `dynamic_wi4b32_afp32` con GPTQ (int4, 359.285.888 bytes) y cuatro variantes compiladas para NPUs de Qualcomm Snapdragon (SM8550, SM8650, SM8750 y SM8850), de unos 654-655 MB cada una, generadas con QAIRT 2.53.0.

Su relevancia es práctica: permite ejecutar un modelo instruct de Qwen2.5 en hardware móvil sin GPU de datacenter, con verificación de calidad frente al modelo original en transformers. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se publican resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen2.5-0.5B-Instruct) |
| Parametros totales | ~0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 posiciones de KV cache en los ficheros NPU; no disponible para los ficheros CPU/GPU en la informacion proporcionada |
| Tipos de cuantizacion | int8 (`dynamic_wi8_afp32`), int4 (`dynamic_wi4b32_afp32` con GPTQ), y bundles compilados para NPU de Qualcomm |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM; no safetensors ni GGUF) |

Detalle de los ficheros incluidos:

| Carpeta | Receta | Tamano de `model.litertlm` | sha256 (8 primeros) | Verificacion |
|---|---|---|---|---|
| `int8/` | `dynamic_wi8_afp32` | 647.394.224 bytes | `6e74053e` | passed |
| `int4/` | `dynamic_wi4b32_afp32`, GPTQ | 359.285.888 bytes | `2c51b6bb` | passed |
| `npu-SM8550/` | Compilado para NPU de Qualcomm SM8550 (QAIRT 2.53.0) | 654.741.203 bytes | `6305e33f` | no ejecutado en dispositivo |
| `npu-SM8650/` | Compilado para NPU de Qualcomm SM8650 (QAIRT 2.53.0) | 654.708.435 bytes | `9ccf41a3` | no ejecutado en dispositivo |
| `npu-SM8750/` | Compilado para NPU de Qualcomm SM8750 (QAIRT 2.53.0) | 654.315.219 bytes | `4d6889aa` | no ejecutado en dispositivo |
| `npu-SM8850/` | Compilado para NPU de Qualcomm SM8850 (QAIRT 2.53.0) | 655.183.571 bytes | `6dfaf32c` | no ejecutado en dispositivo |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae55760`) de Alibaba Qwen, que emplea una arquitectura transformer decoder-only con atención por query/grouped-query attention estándar de la familia Qwen2.5. Litetune no entrena desde cero: transforma y cuantiza el checkpoint original en bundles `.litertlm` compatibles con LiteRT-LM 0.21.0, manteniendo la plantilla de chat en el propio bundle para que el runtime la aplique al construir las conversaciones.

Dos recetas de cuantización se incluyen: una int8 dinámica (`dynamic_wi8_afp32`, pesos int8 con activaciones fp32) y una int4 dinámica de 4 bits por canal con GPTQ (`dynamic_wi4b32_afp32`). Los ficheros NPU se generaron con `litert-lm-builder` 0.22.0.dev20261221 y `ai-edge-litert` 2.6.0.dev20261221 (builds nightly), compilando el grafo para el backend NPU de LiteRT-LM en cada uno de los SoC Qualcomm indicados; se calibraron con longitudes de prefill de 128 tokens y KV cache de 1024 posiciones.

La verificación (`litetune verify`) compara los ficheros CPU/GPU con `Qwen/Qwen2.5-0.5B-Instruct` en transformers en float32 sobre filas held-out de la tarea emotion, con una instrucción por frase para responder con una de seis palabras de emoción y puntuación por texto exacto. Antes de comparar respuestas, se comprueba que el fichero responde (sin salidas vacías, degeneradas ni tokens especiales) y que el runtime y la referencia renderizan los mismos tokens de prompt. Los ficheros NPU no se ejecutaron en dispositivo porque el backend CPU/GPU de LiteRT-LM no puede ejecutar el grafo compilado.

## Capacidades

- Generación de texto e instrucciones conversacionales en formato instruct (heredado de Qwen2.5-0.5B-Instruct), con plantilla de chat incluida en el bundle.
- Conversación multi-turno mediante `Engine.create_conversation()` del runtime LiteRT-LM.
- Ejecución en dispositivo (on-device) en Android, iOS, web y Flutter a través de LiteRT-LM.
- Ejecución en CPU, GPU y en el NPU de SoC Qualcomm compatibles (SM8550, SM8650, SM8750, SM8850) según el fichero elegido.
- Capacidades de razonamiento, código y matemáticas: heredades del modelo base, aunque no se documentan métricas específicas en la información disponible.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada para esta conversión.
- Capacidades multilingües: no disponible (los idiomas no figuran en la ficha original).
- Capacidad especial: conversión a int4 con GPTQ y compilación a NPU Qualcomm para despliegue móvil.

## Casos de uso

- Asistente conversacional offline en aplicaciones móviles: usando `int8/model.litertlm` o `int4/model.litertlm` con el backend CPU de LiteRT-LM, la app puede mantener conversaciones multi-turno sin conexión en Android o iOS, con el bundle cargando su propia plantilla de chat.
- Clasificación ligera de texto en el dispositivo: la propia verificación del repo usa la tarea emotion con respuesta de una palabra, un patrón replicable para etiquetado de sentimiento, intención o categorías sobre frases cortas sin enviar datos a la nube.
- Integración en apps Flutter multiplataforma: LiteRT-LM expone API para Flutter, web y móvil, de modo que un mismo modelo puede integrarse en un cliente multiplataforma para funciones de resumen, reescritura o respuesta a instrucciones breves.
- Inferencia en NPU de móviles de gama alta: los bundles `npu-SM8750/` o `npu-SM8850/` permiten descargar la inferencia del CPU a la NPU en dispositivos con esos Snapdragon, útil para ahorrar batería en tareas de chat o autocompletado.
- Prototipado de asistentes de voz o dictado: el modelo puede actuar como capa de corrección, formateado o generación de respuestas cortas a partir de transcripciones en el propio dispositivo, reduciendo la latencia frente a llamadas a un servidor.
- Edge computing en dispositivos embebidos Linux/Android: LiteRT-LM y el bundle `.litertlm` permiten desplegar el modelo en dispositivos con recursos limitados para tareas de análisis de texto en local (logs, formularios, mensajes) sin depender de infraestructura cloud.
- Evaluación comparativa de cuantizaciones: el par `int8/` e `int4/` permite medir el coste de calidad y la reducción de tamaño (647 MB frente a 359 MB) al elegir entre ambos para un producto móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad publicada es la verificación `litetune verify` sobre filas held-out de la tarea emotion, con puntuación por texto exacto frente a `Qwen/Qwen2.5-0.5B-Instruct` en transformers float32, y que el repo reporta como "passed" para `int8` e `int4`; no se incluyen los valores numéricos de acierto.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el bundle `int4` ocupa 359.285.888 bytes (~359 MB) y el `int8` 647.394.224 bytes (~647 MB); el modelo cabe en memoria de móviles de gama media y alta, según backend.
- GPUs recomendadas: no disponible en la información proporcionada (la orientación del repo es on-device, no datacenter).
- Cabida en GPU consumer: no aplica directamente; el runtime LiteRT-LM está pensado para CPU/GPU/NPU de dispositivo. En un PC con GPU consumer se podría ejecutar con LiteRT-LM si el runtime lo soporta, pero no hay datos de rendimiento.
- Aceleradores alternativos: NPUs de Qualcomm Snapdragon SM8550, SM8650, SM8750 y SM8850 mediante los bundles `npu-*` (compilados con QAIRT 2.53.0); no se han probado en dispositivo según el autor.
- Opciones de despliegue: LiteRT-LM 0.21.0 (CLI `litert-lm run` y API Python `litert_lm.Engine`), con backends CPU y GPU; integración en Android, iOS, web y Flutter vía la API de LiteRT-LM. vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato `.litertlm` en la información disponible.
- Límites de contexto en NPU: los ficheros NPU se calibraron con prefill de 128 tokens y KV cache de 1024 posiciones; prompts superiores a 896 tokens renderizados quedan fuera de la calibración y el propio `convert.json` indica que no se sirvan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/qwen2.5-0.5b-instruct-litert-lm` | ~0,5B | 1024 en NPU; no disponible en CPU/GPU | `.litertlm` | Apache-2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | no disponible en la informacion de esta busqueda (consultar model card oficial) | safetensors | Apache-2.0 | Hugging Face, modelo upstream |
| Otras conversiones de Qwen2.5-0.5B-Instruct a formatos de borde (GGUF/ONNX) | 0,5B | no disponible | GGUF/ONNX | Apache-2.0 | no disponible |

El modelo base `Qwen/Qwen2.5-0.5B-Instruct` es el principal punto de comparación: esta ficha es el mismo checkpoint convertido a un formato ejecutable por LiteRT-LM, cuantizado y empaquetado para on-device. La ventaja diferencial frente al modelo base en safetensors es la ejecución en CPU/GPU/NPU de dispositivo; como contrapartida, los ficheros NPU no han sido probados en hardware real.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (26\\\\47/12/2026) sin validación comunitaria.
- Los bundles `npu-*` no se han ejecutado en dispositivo: `litetune verify` no pudo medirlos porque el backend CPU/GPU de LiteRT-LM no ejecuta el grafo compilado. Se compilaron con builds nightly de `litert-lm-builder` y `ai-edge-litert`, lo que añade riesgo de incompatibilidad de versión.
- En los ficheros NPU, prompts superiores a 896 tokens renderizados quedan fuera de la calibración y el `convert.json` desaconseja servirlos; el KV cache se compiló con 1024 posiciones.
- El modelo hereda los sesgos, el riesgo de alucinación y las limitaciones lingüísticas de `Qwen2.5-0.5B-Instruct`, de 0,5 mil millones de parámetros; no es adecuado para razonamiento complejo ni tareas que exijan precisión factual alta sin verificación.
- Licencia Apache-2.0: permite uso comercial, pero los ficheros están modificados respecto al original (convertidos y cuantizados) y se debe conservar la copia de `LICENSE` incluida.
- Al ser una cuantización int8/int4, la calidad de las respuestas puede degradarse frente al modelo base en fp32; la verificación se limitó a la tarea emotion y no cubre todos los dominios.
- No hay datos de benchmarks estándar, latencia, throughput ni consumo energético, por lo que la evaluación de rendimiento en producción requiere pruebas propias.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue queda restringido al ecosistema LiteRT-LM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/qwen2.5-0.5b-instruct-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Herramienta litetune: https://litetune.dev y https://github.com/DenisovAV/litetune
- Documentación de `litetune verify`: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Mediciones de la familia (MEASUREMENTS.md): https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Uso de los ficheros en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- API de LiteRT-LM: https://developers.google.com/edge/litert-lm/api_overview
