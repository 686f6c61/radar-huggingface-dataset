# Bottega-Alu/Gemma-4-26B-A4B-it-Basalt

## Resumen

Gemma-4-26B-A4B-it-Basalt es un empaquetado en formato Basalt del modelo Gemma 4 26B-A4B-it de Google DeepMind, un transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El pack lo publica Bottega Alu, un desarrollador independiente que ha convertido los pesos originales a cuantizacion NVFP4 para poder ejecutarlos en una unica tarjeta Blackwell de 16 GB (sm_120), manteniendo en la GPU los expertos mas utilizados y transmitiendo el resto desde RAM por PCIe.

El modelo resuelve un problema concreto de despliegue: ejecutar un MoE de 26B en hardware de consumo sin recurrir a cuantizaciones extremas que degraden la calidad. Los expertos enrutados se cuantizan a NVFP4 (escala tensorial por matriz y escalas UE4M3 por cada 16 valores), mientras que atencion, MLP densa y embedding atado se almacenan en Q8_0. El resultado es un fichero de 14,45 GiB que alcanza una tasa de acierto top-1 del 96-98,5 % frente a la referencia BF16 en pruebas de teacher forcing.

Es relevante ahora porque demuestra que un modelo MoE de ultima generacion puede servirse en una RTX 5080 con velocidades de decodificacion de 113-133 tok/s y prefill de unos 3.870 tok/s en prompts de 12.700 tokens. No obstante, el autor marca el pack como obsoleto desde el 30 de noviembre de 2026: el repositorio upstream de Basalt ya soporta Gemma 4 de forma oficial y ofrece lecturas de prompt unas 4,5 veces mas rapidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 128 expertos por capa |
| Parametros totales | 26.000 millones |
| Parametros activos | Aproximadamente 4.000 millones por token |
| Longitud de contexto | 32.768 tokens (configurado con `--max-context 32768`) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; Q8_0 para atencion, MLP densa y embedding; F32 segun almacenamiento original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |
| Tamano del fichero | 14,45 GiB |
| SHA-256 | `0aec10ccc421813534b08ed5dbf8f075c2ac79f15ac42e319d3ffc151532018d` |
| Modalidad | Solo texto (sin torre de vision) |
| Hardware objetivo | Blackwell sm_120, 16 GB VRAM |

## Arquitectura y entrenamiento

La arquitectura subyacente es el Gemma 4 26B-A4B-it de Google DeepMind, un transformer con mezcla de expertos que activa unos 4.000 millones de parametros por token sobre un total de 26.000 millones. Cada capa dispone de 128 expertos enrutados, de los cuales el pack mantiene 86 en la GPU (8,04 GiB) y el resto se transmite desde RAM, con una tasa de acierto en decodificacion del 97-99,8 %. El router incorpora una escala por experto que el conversor pliega exactamente en la proyeccion down.

El proceso de conversion lo realiza Bottega Alu: los expertos se redondean una sola vez desde los pesos BF16 a NVFP4 con escala tensorial por matriz y escalas UE4M3 por cada 16 valores, minimizando el error cuadratico. El tokenizador y la plantilla de chat son los originales de Gemma, verificados token a token contra el tokenizador de Hugging Face. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las fases de RLHF o DPO aplicadas por Google DeepMind. La innovacion tecnica del pack es el motor Basalt: atencion con tensor cores fp16 por teselas en la ruta de prompt, CUDA graphs en decodificacion y atencion de decodificacion dividida por posiciones (flash-decoding) para sostener el rendimiento en contextos largos.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Generacion de codigo: resuelve tareas de especificacion en Python (parsers, estructuras de datos, algoritmos de grafos, evaluadores de expresiones).
- Soporte de tool calling y function calling a traves de las APIs de OpenAI y Anthropic.
- Modo thinking activable y desactivable; el modelo tiende a responder sin fase larga de razonamiento.
- Salida estructurada (fixture de structured output validado con 98,5 % de acierto top-1).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Sin vision: la torre de vision no esta incluida en este pack.
- Sin audio.

## Casos de uso

- Asistente de codigo en local: con 113-133 tok/s de decodificacion en una RTX 5080, el modelo puede integrarse en un IDE o CLI para autocompletado y generacion de funciones sin depender de la nube, manteniendo el codigo fuente en la maquina del desarrollador.
- Automatizacion de tareas de scripting: su rapidez por tarea (85 s para 12 tareas frente a 703-1.101 s de alternativas) lo hace adecuado para pipelines que generan y validan scripts cortos de forma iterativa.
- Atencion al cliente con contexto largo: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial extenso, y la decodificacion se mantiene en torno a 100 tok/s tras un prompt de 15.000 tokens.
- Extraccion de datos estructurados: el alto acierto en el fixture de structured output (98,5 %) lo respalda para convertir texto libre en JSON validado en procesos ETL.
- Agentes con tool calling: la compatibilidad con las APIs de OpenAI y Anthropic permite conectarlo a frameworks de agentes existentes sin adaptadores propietarios.
- Prototipado e investigacion en hardware de consumo: sirve para experimentar con un MoE de 26B en una unica GPU de 16 GB, util en entornos academicos con presupuesto limitado.
- Generacion de prosa y documentacion tecnica: el fixture de prosa alcanza un 94 % de acierto top-1, suficiente para redaccion asistida con revision humana.

## Benchmarks y rendimiento

Calidad (teacher forcing contra referencia BF16 en transformers, tres fixtures):

| Fixture | Posiciones | Acierto top-1 | Token de referencia en top-5 |
|---|---|---|---|
| Conversacion | 100 | 96,0 % | 100 % |
| Structured output | 65 | 98,5 % | 100 % |
| Prosa | 84 | 94,0 % | 100 % |

Velocidad en RTX 5080 16 GB (limite 360 W), Ryzen 9 9950X3D, 4x32 GB DDR5 a 3600 MT/s, Windows 11, driver 610.88, decodificacion greedy:

| Metrica | Valor |
|---|---|
| Decodificacion, 400 tokens | 113-118 tok/s |
| Decodificacion, respuestas cortas | 120-133 tok/s |
| Decodificacion tras prompt de 15k tokens | ~100 tok/s |
| Prefill, prompt de 12,7k tokens | ~3.870 tok/s (3,3 s) |
| Decodificacion a 16k de contexto (flash-decoding activo) | 106 tok/s (frente a 22 sin el) |
| Decodificacion a 2k de contexto (flash-decoding activo) | 128 tok/s (frente a 57 sin el) |

Comparativa de codigo (12 tareas Python con tests ocultos, temperatura 0, mismo hardware):

| Modelo (pack Basalt) | Resueltas | Tiempo total |
|---|---|---|
| Gemma 4 26B-A4B-it (este pack) | 10 / 12 | 85 s |
| Qwen3.8-Flash-Next NVFP4-DQ6_K | 12 / 12 | 1.101 s |
| Qwen3.8-Flash-Next UD-IQ3_XXS | 12 / 12 | 703 s |
| Inkling 2 Mini NVFP4-MX8 | 10 / 12 | 796 s |

Comparativa con el pack oficial upstream de Basalt (misma RTX 5080 y mismo harness): el pack upstream lee prompts unas 4,5 veces mas rapido (12-17k tok/s en 2k-16k), decodifica unas 1,9 veces mas rapido sin drafter (139-171 frente a 78-88 tok/s) y hasta 3 veces con su drafter, con calidad top-1 de 96,0 / 98,5 / 90,5 % frente a 97,0 / 98,5 / 92,9 % de este pack.

## Requisitos de hardware

- VRAM: 16 GB en una unica tarjeta Blackwell; 8,04 GiB retenidos en GPU para 86 de los 128 expertos por capa, el resto en RAM.
- GPU recomendadas: RTX 5080 16 GB (sm_120) es el objetivo validado. Otras tarjetas Blackwell de 16 GB o mas deberian funcionar; no hay datos para Ampere, Ada ni Hopper.
- Memoria del sistema: 128 GB DDR5 a 3600 MT/s en la configuracion de referencia; la RAM aloja los expertos no residentes.
- No cabe en GPUs consumer sin soporte sm_120 (por la cuantizacion NVFP4 y el motor Basalt).
- Despliegue: exclusivamente mediante el motor Basalt, con el comando `basalt serve --model Gemma-4-26B-A4B-it-NVFP4.basalt --max-context 32768`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 113-133 tok/s de decodificacion, ~3.870 tok/s de prefill en prompts de 12,7k tokens, ~100 tok/s tras prompt de 15k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (12 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it (este pack) | 26B totales / 4B activos | 32.768 | 10/12 en 85 s | Apache 2.0 | Pack Basalt de Bottega Alu (obsoleto) |
| Gemma 4 Basalt upstream (jesdga) | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Pack Basalt oficial |
| Qwen3.8-Flash-Next NVFP4-DQ6_K | no disponible | no disponible | 12/12 en 1.101 s | no disponible | Pack Basalt |
| Qwen3.8-Flash-Next UD-IQ3_XXS | no disponible | no disponible | 12/12 en 703 s | no disponible | Pack Basalt |
| Inkling 2 Mini NVFP4-MX8 | no disponible | no disponible | 10/12 en 796 s | no disponible | Pack Basalt |

## Limitaciones y advertencias

- Pack marcado como obsoleto por el propio autor desde el 30 de noviembre de 2026; no recibe mantenimiento. El soporte oficial de Gemma 4 en Basalt upstream es mas rapido y deberia preferirse.
- Solo texto: la torre de vision ha sido eliminada, por lo que no puede procesar imagenes.
- Requiere hardware Blackwell (sm_120) y el motor Basalt; no es portable a otros runtimes de inferencia.
- El rendimiento depende fuertemente de la memoria del sistema: los expertos no residentes se transmiten por PCIe, lo que penaliza configuraciones con menos RAM o menor ancho de banda.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo para este pack.
- En la prueba de codigo fallo el parser de duraciones y el evaluador de expresiones (aceptaba `1 2`), lo que sugiere debilidades en validacion estricta de entrada.
- Idiomas soportados no documentados; la calidad fuera del ingles no esta verificada.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- El repositorio tiene 130 descargas y 0 likes, sin validacion independiente de las cifras publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bottega-Alu/Gemma-4-26B-A4B-it-Basalt
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Fork con soporte de Gemma 4 de Bottega Alu: https://github.com/Bottega-Alu/basalt-frisco-lab
- Pack oficial de Basalt para Gemma 4: https://huggingface.co/jesdga/Gemma-4-Basalt
- Perfil del autor: https://github.com/Bottega-Alu
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
