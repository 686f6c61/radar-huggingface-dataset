# mlboydaisuke/MiniCPM5-2B-LiteRT

## Resumen

MiniCPM5-2B-LiteRT es la conversión al formato LiteRT-LM (`.litertlm`) del modelo MiniCPM5-2B de OpenBMB, realizada por el usuario mlboydaisuke. Se trata de un modelo denso de 2.500 millones de parámetros con razonamiento híbrido (respuesta directa o cadena de razonamiento previa), pensado para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM de Google. El problema que resuelve es llevar un modelo con contexto nativo de 131.072 tokens a móviles, portátiles y equipos de escritorio sin necesidad de GPU dedicada ni servidores.

El modelo base fue publicado en septiembre de 2026 y esta conversión ofrece dos variantes cuantizadas: int4 (1,55 GB, orientada a GPU de móvil y Mac) e int8 (2,60 GB, orientada a CPU de escritorio y Android). La reempaquetadura del 13 de octubre de 2026 incorporó la plantilla de chat oficial de LiteRT-LM, lo que habilita el paso de herramientas (tool calling) con `litert-lm` ≥ 0.18.0 y el interruptor `enable_thinking` del modo razonamiento.

La relevancia actual estriba en que demuestra que un modelo de 2,5B con contexto de 131k puede ejecutarse íntegramente en un smartphone (verificado en Galaxy S26 e iPhone 17 Pro) con delegación completa a OpenCL y separación del canal de razonamiento, manteniendo un 91 % en GSM8K con la cuantización int8.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de razonamiento híbrido; 42 capas, dimensión oculta 2048, GQA 16:2, embeddings de 130k sin atar (untied) |
| Parámetros totales | ~2,5B (modelo base MiniCPM5-2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativos |
| Tipos de cuantización | int4 (blockwise-32 + OCTAV en lineales, embedding int8); int8 (dinámica en lineales y embedding, activaciones fp32 declaradas) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); runtime `litert-lm` ≥ 0.18.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 42 capas con dimensión oculta de 2048, atención GQA con proporción 16:2 y embeddings de vocabulario de 130.000 tokens sin atar, lo que permite contexto nativo de 131.072 tokens. Su rasgo distintivo es el razonamiento híbrido: un mismo checkpoint responde de forma directa o elabora una cadena de razonamiento previa, controlada por el interruptor `enable_thinking` de la plantilla de chat. La conversión a LiteRT-LM conserva la plantilla `chat_template.jinja` del modelo original, declara un canal `thought` y expone dicho interruptor desde el runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La conversión mantiene los pesos, el tokenizador y el grafo byte a byte idénticos entre las reempaquetaduras del 21 de septiembre y el 13 de octubre de 2026; solo cambian metadatos y plantilla.

## Capacidades

- Generación de texto con razonamiento híbrido: respuesta directa o cadena de razonamiento interna activable mediante `enable_thinking`.
- Razonamiento matemático: 91 % en GSM8K con int8 (primeras 100 preguntas de test, greedy, 0-shot chain-of-thought, thinking desactivado).
- Soporte de tool calling / function calling: operativo desde la reempaquetadura del 13 de octubre de 2026 con `litert-lm` ≥ 0.18.0; el modelo parsea la llamada a herramienta y responde directamente salvo que `enable_thinking` sea verdadero.
- Razonamiento multi-paso y conversaciones multi-turno: se mencionan conversaciones de tres turnos (nombre y ciudad, pregunta aritmética, pregunta sobre la ciudad) verificadas.
- Separación del canal de razonamiento en dispositivo: el runtime emite `[thought] … [/thought]` y después la respuesta.
- Inferencia on-device en CPU y GPU: verificado en Galaxy S26 (Adreno, OpenCL) e iPhone 17 Pro (Metal y CPU).

## Casos de uso

- Asistentes conversacionales en móvil sin conexión: el modelo cabe en un archivo int4 de 1,55 GB y mantiene conversaciones multi-turno con 131k tokens de contexto, lo que permite arrastrar historial extenso sin enviar datos a la nube.
- Resolución de problemas matemáticos en dispositivos: con int8 alcanza el 91 % en GSM8K, apto para aplicaciones educativas o de cálculo asistido que funcionan íntegramente en el terminal.
- Agentes locales con uso de herramientas: gracias al soporte de `tools` en la plantilla oficial, puede integrarse en asistentes on-device que llamen a funciones del sistema (calendario, calculadora, consultas locales) sin depender de un servidor.
- Procesamiento de documentos largos en escritorio: los 131.072 tokens de contexto permiten resumir, extraer información o responder preguntas sobre contratos, informes o código extenso en CPU de escritorio con la variante int8.
- Aplicaciones de privacidad por diseño: al ejecutarse localmente con licencia Apache 2.0, es adecuado para sectores regulados (salud, legal, finanzas) donde los datos no pueden salir del dispositivo.
- Integración en pipelines de automatización Android o iOS: con delegación OpenCL completa (1873/1873 nodos en Galaxy S26) y tiempos de inicialización de 2,2 s en CPU de iPhone, sirve para tareas de clasificación, extracción y generación de texto embebidas en apps nativas.
- Prototipado de agentes de razonamiento con presupuesto de tokens: en modo thinking, la variante int8 cierra cadenas razonables (9/10 en GSM8K) mientras que int4 conviene reservarlo para respuestas directas.

## Benchmarks y rendimiento

GSM8K: primeras 100 preguntas de test, greedy, prompt 0-shot chain-of-thought, thinking desactivado, máximo 2048 tokens nuevos, mismo prompt y extracción en todas las filas.

| Configuración | GSM8K |
|---|---|
| PyTorch bf16 (MPS), plantilla original | 92 % |
| int8, CPU | 91 % |
| int4, CPU | 86 % |
| int4, GPU (Metal) | 87 % |

Sanidad de 8 preguntas: int4 e int8 obtienen 8/8 en CPU y GPU (Apple M4 Max); el modelo bf16 obtiene 8/8 con thinking activado y 6/8 con thinking forzado a desactivarse.

Modo thinking (10 preguntas de GSM8K, presupuesto de 3584 tokens): bf16 cierra 9/10 con cadenas de ~3.000 caracteres; int8 reproduce 9/10 con mediana de ~3.200 caracteres en CPU; int4 cierra 0/10 en CPU con mediana de ~13.700 caracteres (agota el presupuesto). En GPU Metal con activaciones fp16 por defecto, int4 cerró 10/10 con cadenas de ~8.000 caracteres, pero el autor advierte de que es un artefacto del redondeo fp16 y no una propiedad fiable.

Dispositivos: Galaxy S26 (Snapdragon SM8850, Adreno) genera correctamente en GPU y CPU con delegación OpenCL completa (1873/1873 nodos). iPhone 17 Pro: int4 obtiene 7/8 en Metal GPU (inicialización 5,7 s) y 7/8 en CPU (inicialización 2,2 s).

## Requisitos de hardware

- VRAM/espacio en disco: 1,55 GB para el archivo int4 y 2,60 GB para el int8 (sección de pesos principal de 2,33 GB en int8).
- Cabe en GPU de consumo y en móviles: int4 está pensado para GPU de Mac o teléfono y CPU de iPhone; int8 para CPU de escritorio y Android.
- Limitación de iOS: la sección principal de pesos de int8 (2,33 GB) supera el límite de mmap de una sección de apps iOS con entitlements por defecto, por lo que int8 es una compilación de escritorio o Android.
- Aceleración: Metal en Apple, OpenCL en Adreno (Galaxy S26) con delegación completa; también ejecución en CPU.
- Despliegue: exclusivamente mediante el runtime LiteRT-LM (`litert-lm` ≥ 0.18.0). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras de tokens por segundo; solo tiempos de inicialización en iPhone 17 Pro (5,7 s en Metal, 2,2 s en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-2B (bf16, PyTorch) | ~2,5B | 131.072 | GSM8K 92 % (thinking off) | Apache 2.0 | safetensors (no disponible en detalle) |
| MiniCPM5-2B-LiteRT int8 | ~2,5B | 131.072 | GSM8K 91 % (thinking off) | Apache 2.0 | `.litertlm` |
| MiniCPM5-2B-LiteRT int4 | ~2,5B | 131.072 | GSM8K 86-87 % (thinking off) | Apache 2.0 | `.litertlm` |
| Otros modelos on-device de ~2-3B | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación documentado es el propio modelo base en bf16: int8 se sitúa a paridad (7 de sus 9 fallos coinciden con los del bf16) mientras que int4 pierde unos cinco puntos en GSM8K.

## Limitaciones y advertencias

- En modo thinking con int4 sobre CPU, el modelo no cierra la cadena de razonamiento en 10 de 10 preguntas de GSM8K con 3584 tokens de presupuesto; la respuesta suele estar dentro del texto de pensamiento pero no se emite. Para razonamiento completo usar int8 o desactivar thinking en int4.
- La variante int8 no es apta para apps iOS con entitlements por defecto por el límite de mmap de sección.
- Los resultados de GPU en teléfono registrados en la tarjeta se midieron con los archivos anteriores a la reempaquetadura del 13 de octubre de 2026 y no se han vuelto a ejecutar; solo la GPU de Mac se verificó en la versión 0.18.0.
- Requiere `litert-lm` ≥ 0.18.0: en 0.17.x el turno de usuario se renderiza vacío y el paso de `tools` fallaba con "too many arguments".
- La reempaquetadura del 13 de octubre cambia el tipo de modelo y con él los valores por defecto del ejecutor GPU (allow_src_quantized_fc_conv_ops activado, hint_waiting_for_completion desactivado), lo que puede afectar al comportamiento en plataformas no reverificadas.
- Riesgo de alucinación: no se documenta explícitamente; el modelo bf16 con thinking desactivado falla 2 de 8 preguntas de la comprobación de sanidad ("opposite of hot" → "Cool.", la pregunta de rima → "Green."), lo que indica fragilidad ante ciertos formatos de prompt.
- Sesgos: no disponibles en la información proporcionada.
- Cobertura de idiomas: no disponible; no se documenta el soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales documentadas, pero debe verificarse el cumplimiento de las obligaciones de atribución del modelo base OpenBMB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT
- Archivo int4: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT/blob/main/MiniCPM5-2B_int4.litertlm
- Archivo int8: https://huggingface.co/mlboydaisuke/MiniCPM5-2B-LiteRT/blob/main/MiniCPM5-2B_int8.litertlm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
