# artokun/Qwen4-35B-A3B-Unbound-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Basalt es un empaquetado en un unico fichero `.basalt` del modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep labs, derivado a su vez del Qwen4-35B-A3B original de Qwen. El autor del repositorio, artokun, no modifica el comportamiento del modelo: el modelo de lenguaje es el GGUF Q8_0 de nokeep, byte a byte, dentro del contenedor de Basalt, y anade la torre de vision y el drafter DFlash 2 de RadixArk para decodificacion especulativa. Es un MoE multimodal (image-text-to-text) de 35B parametros totales y 3B activos, orientado a baja tasa de rechazos, con codigo, uso de herramientas, vision y MTP intactos respecto al modelo original.

El fichero es un artefacto de despliegue, no un modelo nuevo: integra pesos, tokenizador, plantilla de chat, torre de vision y drafter en un solo contenedor de 61,6 GB (57,4 GiB) pensado para Basalt 0.12.0 o posterior, un motor de inferencia local para GPU NVIDIA Blackwell con API compatible con OpenAI y Anthropic. Su relevancia es practica: elimina el ensamblaje manual de componentes para ejecutar el modelo con contexto de hasta 1.048.576 tokens y vision dinamica en una sola GPU o en DGX Spark.

Conviene senalar que este repositorio no es una release oficial de nokeep, Qwen ni Basalt, y que el propio autor advierte de que el modelo sigue instrucciones daninas sin rechazos de seguridad por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE densamente disperso (transformer con GDN, expertos enrutados top-8 y tabla n-gram por capa), multimodal con torre de vision |
| Parametros totales | 35B (nombre del modelo); de ellos 20,5B corresponden a la tabla n-gram por capa |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens con `--max-context` (por defecto 8.192) |
| Tipos de cuantizacion | Solo Q8_0 en este repositorio (GGUF de nokeep); hyper-connections en int8 (`hc8`); el GGUF GGUF original conserva tensores BF16 y F32 |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | Contenedor `.basalt` con pesos Q8_0; torre de vision en BF16 (`mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa y seleccion top-8, que combina matrices de atencion, GDN y de expertos compartidos. Qwen4 anade una tabla n-gram a nivel de una capa: un embedding consultado por los ultimos tres tokens, hasheado en 16 cabezas de unos 10 millones de filas cada una. No es una multiplicacion de matrices, sino una tabla de busqueda (lookup), con 20,5B parametros pero que solo lee unas pocas filas por token, por lo que no requiere VRAM.

nokeep labs reconstruyo el modelo a partir de Qwen/Qwen4-35B-A3B con su pipeline de edicion de pesos y post-entrenamiento de alineacion, buscando baja tasa de rechazos y manteniendo intactas las capacidades de codigo, tool use, vision y MTP. El autor declara que la torre de vision, la capa MTP, los embeddings y los embeddings n-gram por capa son bit-exactos respecto al Qwen4-35B-A3B de stock. En este repositorio, el drafter DFlash 2 (RadixArk, Apache 2.0) se adjunta mediante el conversor de Basalt, ya que el GGUF de nokeep no incluye capa MTP propia; los tokens redactados se verifican contra el modelo, asi que solo afecta a la velocidad, no a las respuestas.

## Capacidades

- Generacion de texto en ingles, chino y multilingue.
- Vision: entrada de imagenes junto con texto (pipeline image-text-to-text), con torre de vision BF16 y vision dinamica (`--vision dynamic`).
- Codigo y matematicas: capacidades preservadas respecto al Qwen4 base, segun nokeep.
- Tool calling y function calling, con API compatible con OpenAI y Anthropic servida por Basalt.
- Razonamiento multi-paso y flujos de agente, con ventana de contexto configurable hasta 1.048.576 tokens.
- Decodificacion especulativa con DFlash 2 (tasa de aceptacion de 48-51 %, 1,8-2,0 tokens por pasada), desactivable con `--spec 0`.
- Baja tasa de rechazos: sigue instrucciones sensibles o daninas sin negativas por capas, segun la propia advertencia del autor.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial muy extenso, aprovechando la ventana de hasta 1.048.576 tokens para arrastrar contexto de sesiones largas sin truncar.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante la API compatible con OpenAI, con tool calling para invocar linters, pruebas o consultas al repositorio.
- Agentes locales con acceso a herramientas: Basalt expone inferencia local en GPU Blackwell, lo que permite orquestar agentes que llamen a funciones sin salir de la maquina.
- Analisis de imagenes y documentos: preguntas sobre imagenes con vision dinamica (120 tokens de imagen y 1,0 s de latencia en el ejemplo medido en DGX Spark).
- Procesamiento de documentos legales o tecnicos extensos: resumen y extraccion sobre entradas de cientos de miles de tokens con `--kv int8` y `--max-context` alto.
- Investigacion en alineacion y seguridad: estudio empirico de modelos sin rechazos, midiendo la tasa de cumplimiento de instrucciones daninas con moderacion externa.
- Entornos sin censura corporativa: generacion artistica o creativa de contenido que otros modelos rechazan, con aprobacion humana previa en produccion.
- Prototipado multilingue en ingles y chino: tareas mixtas de traduccion y generacion con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor remite a la model card del Unbound BF16 para los resultados completos. Si estan disponibles los siguientes datos de rendimiento medidos en una DGX Spark (GB10, 128 GB de memoria unificada), Basalt 0.12.0, `--kv int8 --max-context 262144 --vision dynamic`, una peticion a la vez:

| Prueba | Resultado |
|---|---:|
| Prosa, respuesta de 670 tokens | ~69 tok/s |
| Aceptacion de borradores DFlash 2 | 48-51 % (1,8-2,0 tokens por pasada) |
| Una imagen y una pregunta corta | 1,0 s, 120 tokens de imagen |
| Qwen4-35B-A3B stock en NVFP4 (4 bits), misma maquina | ~110 tok/s |
| El mismo GGUF Q8_0 ejecutado en Ollama, misma maquina | ~52-56 tok/s |

No se han medido resultados en otras tarjetas.

## Requisitos de hardware

- VRAM estimada: los expertos enrutados ocupan 31,9 GiB en Q8_0; el fichero completo son 57,4 GiB. La tabla n-gram (unos 20 GiB) puede leerse desde SSD (por defecto) o cargarse en RAM con `--ple-io ram` si hay 20 GiB libres.
- GPU recomendadas: NVIDIA Blackwell (RTX 50, RTX PRO, DGX Spark) para Basalt; los forks Basalt-Ada y Basalt-Ampere cubren RTX 40 y RTX 30. En tarjetas con menos VRAM, Basalt conserva en RAM del sistema los expertos que no caben.
- No cabe completo en GPU de consumo de 24 GB; el ejemplo medido usa una DGX Spark con 128 GB de memoria unificada. El uso en RTX 4090 o similares no esta documentado.
- Opciones de despliegue: Basalt 0.12.0+ (servidor con API OpenAI/Anthropic en `http://localhost:8080/v1`); Ollama con el GGUF Q8_0; llama.cpp con cuantizaciones menores del repositorio `nokeepai/Qwen4-35B-A3B-Unbound-GGUF`.
- Latencia y throughput: ~69 tok/s en prosa en DGX Spark con Q8_0; 1,0 s para una imagen con vision dinamica; Ollama a ~52-56 tok/s con el mismo GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (DGX Spark) | Licencia | Disp. |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Basalt (este) | 35B totales, 3B activos | Hasta 1.048.576 | ~69 tok/s Q8_0, ~69 tok/s con Basalt | Apache 2.0 + NOTICE | Fichero `.basalt` unico |
| Qwen4-35B-A3B stock en NVFP4 | 35B totales, 3B activos | No disponible | ~110 tok/s | Segun Qwen | Pack oficial 4 bits |
| Qwen4-35B-A3B-Unbound v2.0 (nokeep BF16) | 35B totales, 3B activos | No disponible | No disponible | Apache 2.0 | BF16 y GGUF en `nokeepai/Qwen4-35B-A3B-Unbound` |
| mismo modelo en GGUF Q8_0 con Ollama | 35B totales, 3B activos | Depende del servidor | ~52-56 tok/s | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas sin rechazos por capas; el autor exige moderacion independiente y aprobaciones antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinacion propio de los modelos de lenguaje generativos; no hay benchmarks de calidad publicados en la informacion disponible.
- Uso comercial permitido por Apache 2.0, pero con obligaciones de NOTICE y sin ser una release oficial de nokeep, Qwen ni Basalt.
- Requiere Basalt 0.12.0 o superior y una GPU NVIDIA Blackwell (o los forks para RTX 40/30); el formato `.basalt` no se carga en otros motores.
- Los expertos ocupan 31,9 GiB; por debajo de esa VRAM se parte del modelo reside en RAM del sistema, con la penalizacion de rendimiento correspondiente.
- La tabla n-gram de 20 GiB leida desde SSD o RAM introduce latencia de E/S; `--ple-io ram` consume 20 GiB adicionales.
- La decodificacion especulativa no esta medida en otras tarjetas; los datos son de una unica DGX Spark.
- La cuantizacion disponible en este repositorio es solo Q8_0; para cuantizaciones menores hay que recurrir al repositorio GGUF de nokeep.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artokun/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base BF16 (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUFs y cuantizaciones menores: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Web de nokeep labs: https://nokeep.ai
