# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt

## Resumen

ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt es un pack de inferencia cuantizado del modelo ThinkingCap-Qwen4-35B-A3B, un modelo de lenguaje y vision de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4. Lo publica johnlockejrr como un unico fichero autocontenido para Basalt, un motor de inferencia local disenado especificamente para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El pack integra pesos, tokenizador, protocolo de chat, torre de vision y dos drafters de decodificacion especulativa (MTP propio y DFlash 2 de RadixArk).

El modelo base incorpora la innovacion "ThinkingCap" de BottleCap AI, orientada a reducir el numero de tokens de salida en tareas de razonamiento y agentes: segun las cifras publicadas por BottleCap sobre los pesos BF16 originales, reduce los tokens generados en torno a un 29% de media (rango del 19% al 47% segun benchmark) manteniendo una precision macro de 76,7% frente al 77,9% del Qwen4 stock. Sobre esos pesos se aplica una ablacion direccional bilingue de estilo Heretic (metodo de yanauto), que reduce los rechazos del modelo, y despues una cuantizacion agresiva a NVFP4 en expertos, int8 en proyecciones densas y cabeza de salida, IQ4_NL en la tabla n-gram y FP8 en las filas de hyper-connection.

Su relevancia practica es que permite ejecutar un MoE de 35B parametros totales en una sola tarjeta Blackwell de 16 o 32 GB, con ventana de contexto configurable hasta 1.048.576 tokens, soporte de imagen y video, y hasta 64 peticiones concurrentes. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de vision; derivado de Qwen4 |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, valor por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4 calibrados, proyecciones densas int8, cabeza de salida int8, tabla n-gram IQ4_NL, filas hyper-connection FP8, drafter cuantizado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts de la familia Qwen4, con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Incluye una torre de vision que lo habilita para tareas image-text-to-text, y una cabeza de prediccion multi-token (MTP) que actua como drafter especulativo nativo. El pack anade ademas el drafter DFlash 2 de RadixArk, que genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas objetivo 19, 23, 27, 31 y 35, almacenado con proyecciones Q8_0.

Sobre los pesos BF16 de ThinkingCap-Qwen4-35B-A3B se aplica primero una ablacion direccional bilingue de rango 3 que preserva la norma de columna, actuando sobre las proyecciones de salida de atencion y sobre los expertos enrutados (el experto compartido queda a fuerza 0 en la receta por defecto de yanauto). Despues se recogen estadisticas de entrada de expertos con vLLM sobre smoltalk, aya y sc2, y se convierte al formato Basalt en cuatro pasos: expertos NVFP4 calibrados, proyecciones densas int8, cabeza int8 con hyper-connection FP8, e integracion del drafter DFlash 2 en una sola copia. La decodificacion especulativa verifica los tokens propuestos, de modo que la salida greedy es identica bit a bit con o sin drafting.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activable mediante `reasoning_effort` (los valores publicados de BottleCap usan `xhigh`; el valor por defecto de la plantilla de chat suele ser `high`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con imagenes de hasta 16.384 tokens fusionados.
- Procesamiento de video, con 12.288 tokens por defecto y configurable hasta 262.144 (`--video-max-tokens`).
- Eficiencia de tokens en modo pensamiento: el modelo base ThinkingCap reduce el consumo de tokens de salida en torno al 29% de media frente a Qwen4 stock.
- Capacidad agentica y de resolucion de tareas multi-paso, segun la documentacion del modelo base.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa con dos drafters (MTP y DFlash 2), con verificacion de tokens.
- Compatibilidad de API con OpenAI y Anthropic a traves del motor Basalt.
- Hasta 64 peticiones concurrentes en una sola tarjeta Blackwell.

## Casos de uso

- Asistente local de codigo y razonamiento en estacion de trabajo: el modelo puede ejecutarse en una unica GPU Blackwell de 32 GB con contexto de hasta 1.048.576 tokens, lo que permite cargar repositorios completos o historiales largos de conversacion en una sola sesion.
- Analisis de documentos con imagenes y video: la torre de vision y el soporte de video (hasta 262.144 tokens configurable) permiten procesar capturas de pantalla, diagramas tecnicos o clips cortos junto con texto en un mismo flujo.
- Atencion al cliente multilingue ingles-chino: el modelo soporta ambos idiomas de forma nativa y el modo de razonamiento eficiente en tokens reduce el coste por respuesta en despliegues de alto volumen.
- Agentes autonomos con tool calling: la compatibilidad con API de OpenAI y Anthropic en Basalt permite conectar el modelo a frameworks de agentes existentes sin adaptadores propios, y la ventana de contexto larga favorece tareas multi-paso con estado extenso.
- Pipelines de evaluacion y prototipado con cuantizacion NVFP4: investigadores que necesitan reproducir resultados de ThinkingCap en hardware Blackwell pueden usar este pack como referencia cuantizada con drafter incluido y salida greedy verificada bit a bit.
- Despliegue en GPU de 16 GB con offload de expertos a RAM: Basalt mantiene en RAM los expertos que no caben en la tarjeta, lo que permite servir el modelo en equipos de gama media con menor throughput pero sin necesidad de GPU de 32 GB.
- Generacion de resumenes y extraccion estructurada sobre corpus largos: el contexto de hasta 1M tokens y la cuantizacion KV int8 (`--kv int8`) reducen el coste de memoria en tareas de lectura extensiva.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible corresponden al modelo base ThinkingCap en BF16 (medido por BottleCap con vLLM y `reasoning_effort=xhigh`), antes de la ablacion Heretic y no medidos sobre este pack Basalt:

| Metrica | ThinkingCap BF16 | Qwen4 stock |
|---|---|---|
| Precision macro | 76,7% | 77,9% |
| Reduccion de tokens de salida (media) | ~29% | referencia |
| Reduccion de tokens de salida (rango) | 19% - 47% | referencia |

No se han publicado resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) ni mediciones de throughput o latencia del pack Basalt en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 32,0 GiB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) de 32 GB o 16 GB. El motor Basalt esta disenado exclusivamente para Blackwell; no se indica soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB con offload parcial de expertos a RAM; no hay datos de funcionamiento en GPUs no Blackwell.
- Opciones de despliegue: Basalt 0.7.0 o superior (unico motor soportado segun la model card), con API compatible OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Latencia y throughput: no disponibles. La model card indica hasta 64 peticiones concurrentes y decodificacion especulativa con DFlash 2 (bloques de 8 tokens, 7 nuevos por pasada) o MTP, pero sin cifras de tokens por segundo.
- Cache KV: opcion `--kv int8` para reducir el consumo de memoria del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt (este) | 35B totales / ~3B activos | Hasta 1.048.576 tokens | Apache-2.0 | Pack Basalt para Blackwell | Cuantizado NVFP4/int8, con ablacion Heretic y dos drafters |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible en la informacion | No disponible en la informacion | Pesos BF16 en Hugging Face | Modelo base sin ablacion; precision macro 76,7% |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / ~3B activos | No disponible en la informacion | No disponible en la informacion | Pesos en Hugging Face | Aplica Heretic sobre Qwen4 stock, no sobre ThinkingCap |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter (no modelo completo) | No aplica | Apache-2.0 | Hugging Face | Drafter especulativo incluido en este pack |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion Heretic reduce los rechazos del modelo, lo que implica que puede generar contenido que el modelo original filtraria; debe revisarse el uso en produccion con politicas de contenido propias.
- Los datos de calidad publicados (76,7% de precision macro, ~29% de reduccion de tokens) son del modelo base ThinkingCap en BF16, no de este pack cuantizado ni tras la ablacion; el rendimiento real del pack Basalt no esta medido en la informacion disponible.
- La cuantizacion NVFP4 en expertos e int8 en proyecciones densas introduce perdida de precision frente a BF16, aunque no se cuantifica en la model card.
- Soporte idiomatico limitado a ingles y chino; no se declara cobertura de castellano ni de otros idiomas.
- Dependencia exclusiva del motor Basalt 0.7.0 o superior y de GPUs NVIDIA Blackwell (sm_120); no hay soporte documentado para otros motores ni para GPUs Ampere, Hopper o consumer no Blackwell.
- En tarjetas de 16 GB, el offload de expertos a RAM penaliza la latencia; no se publican cifras de throughput en ese modo.
- La ventana de contexto por defecto es de 8.192 tokens; usar el maximo de 1.048.576 requiere configuracion explicita y consumo de memoria adicional (mitigable con `--kv int8`).
- El modelo es un derivado de Qwen4 con licencia Apache-2.0; deben revisarse las obligaciones de atribucion del modelo base y de los componentes de terceros (DFlash 2 de RadixArk, metodo Heretic de yanauto).
- La model card incluye avisos de donaciones y servicios de pago del autor; no afectan a la licencia del modelo pero conviene separarlos de la documentacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Blog de BottleCap sobre ThinkingCap: https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/
- Web de BottleCap AI: https://www.bottlecapai.com/
- Motor Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Heretic sobre Qwen4 (yanauto): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio Heretic de yanauto: https://github.com/yanauto/qwen4-heretic
- Apoyo al autor: https://ko-fi.com/johnlockejrr
