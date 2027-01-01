# litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversion a LiteRT-LM del modelo multimodal Nemotron 3.5 Super VL de NVIDIA, publicada por la comunidad litert-community. El modelo original tiene 120 000 millones de parametros totales y 12 000 millones activos (arquitectura MoE), y procesa tanto texto como imagenes (pipeline image-text-to-text). Esta version empaqueta los pesos en formato `.litertlm` para ejecutarse en la GPU de un Mac con Apple Silicon y 128 GB de memoria unificada, sin compilacion manual.

La relevancia de esta ficha es practica: demuestra que un modelo MoE multimodal de 120B puede ejecutarse de forma local en hardware de consumo (Apple M4 Max) a 34-40 tokens por segundo, algo impensable hace unos anos con un modelo de ese tamano. La conversion incluye dos variantes de cuantizacion: una optimizada para GPU de Mac (int4, 65,2 GB) y otra para CPU en Linux (q4, 71,45 GB).

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`. La conversion es de terceros y no proviene de NVIDIA. La licencia declarada es openmdw-1.1 (license: other).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es MoE segun el nombre A12B; estructura interna no detallada) |
| Parametros totales | 120B |
| Parametros activos | 12B (segun nomenclatura A12B) |
| Longitud de contexto | 4096 tokens compartidos entre prompt, respuesta y pensamiento (la card indica 2048 tokens de contexto en las pruebas de Mac) |
| Tipos de cuantizacion | int4 (GPU Mac), q4 (CPU Linux) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | .litertlm (LiteRT-LM) |
| Tamano del repo | 350,6 GB |
| Tamano del archivo GPU Mac | 65,2 GB |
| Tamano del archivo CPU Linux | 71,45 GB |
| Libreria | litert-lm (0.21.0 para GPU Mac; 0.19.2 usado en pruebas de Linux) |
| Entrada multimodal | texto e imagen (resolucion de imagen fija a 512x512) |

## Arquitectura y entrenamiento

El modelo base `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` es un modelo Mixture-of-Experts multimodal (texto e imagen) de NVIDIA con 120B parametros totales y 12B activos. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La conversion a LiteRT-LM introduce tres componentes tecnicos especificos de despliegue: un encoder de vision que se ejecuta en la CPU (el resto del modelo en la GPU), un formato de pesos `.litertlm` optimizado para el runtime de Google LiteRT-LM, y dos grafos de cuantizacion (int4 para GPU de Mac y q4 para CPU). La model card indica que el archivo `int4_gpu_v0210_r2.litertlm` mejora la velocidad de generacion (38,57 frente a 34,82 tokens/s) respecto a una version anterior, a costa de una lectura de prompt mas lenta (275,5 frente a 356,8 tokens/s). El modelo soporta un modo de razonamiento ("thinking") activado por defecto, que puede desactivarse con `--thinking=false`.

## Capacidades

- Generacion de texto y respuesta a preguntas, incluyendo calculo aritmetico simple (el ejemplo de la card resuelve 17 + 25 = 42).
- Comprension de imagenes (image-text-to-text), con el encoder de vision ejecutandose en CPU.
- Modo de razonamiento ("thinking") que imprime el pensamiento antes que la respuesta, desactivable por parametro.
- Conversacion multi-turno en terminal y via API de Python (parametro `messages=`).
- Soporte de adjuntos de imagen mediante `--attachment`.
- Capacidades de tool calls y video no verificadas (la card indica explicitamente "not checked").
- Idiomas no disponibles en la informacion.

## Casos de uso

- Asistente local en Mac de sobremesa: ejecutar un modelo multimodal de 120B (12B activos) completamente offline en un Apple M4 Max con 128 GB, sin enviar datos a la nube, a 34-40 tokens/s.
- Analisis de imagenes con etiquetado privado: procesar capturas o fotos locales (el encoder de vision corre en CPU y acepta imagenes de hasta 512x512) en flujos donde los datos no pueden salir del equipo.
- Prototipado de agentes multimodales en entorno de desarrollo: integrar el modelo via LiteRT-LM Python (`pip install litert-lm==0.21.0`) y el parametro `messages=` para experimentar con conversaciones con memoria antes de comprometerse con hardware de servidor.
- Tareas de razonamiento aritmetico y Q&A escolar: la card muestra pruebas con 40 preguntas de matematicas escolares, lo que lo hace util como banco de pruebas para evaluar el modo "thinking" frente al modo directo.
- Inferencia en servidores Linux sin GPU: la variante q4 para CPU permite desplegar el modelo en dos Intel Xeon E5-2620 v3 (rendimiento medido de 0,52-0,85 tokens/s, uso de memoria pico de 73,6 GB), adecuado para procesos batch de baja frecuencia y alta privacidad.
- Evaluacion comparativa de cuantizaciones: la card proporciona metricas de throughput y latencia de prompt para los archivos int4 e q4, lo que permite usar esta conversion como referencia para estudiar el trade-off velocidad/calidad en modelos MoE de gran tamano.
- Investigacion sobre despliegue multmodal en Apple Silicon: medir el rendimiento real de un Mixture-of-Experts de 120B en memoria unificada de consumo, incluyendo el coste del encoder de vision en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de rendimiento de inferencia.

| Metrica | Mac M4 Max (GPU) | Linux Xeon E5-2620 v3 (CPU) |
|---|---|---|
| Tokens/s generacion | 34,82 (archivo 2026-12-22) / 38,57 (archivo 2027-01-01) | 0,52 a 0,85 |
| Lectura de prompt (tokens/s) | 356,8 (archivo viejo) / 275,5 (archivo nuevo) | no disponible |
| Primera respuesta tras prompt corto (22-49 tokens) | 0,86 s (nuevo) vs 0,71 s (viejo) | no disponible |
| Memoria pico | ~70 GB de RAM | 73,6 GB (con imagen partida en 11 tiles) |
| Contexto de la medicion | prompt 1024 tokens, respuesta 256, contexto 2048 | prompt 796 tokens, respuesta 128 |
| Version de LiteRT-LM | 0.21.0 | 0.19.2 |

## Requisitos de hardware

- VRAM/RAM estimada: ~70 GB para el archivo int4 en Mac; 73,6 GB de pico en CPU con la variante q4 y una imagen partida en 11 tiles.
- GPU recomendada: Apple M4 Max de 40 nucleos GPU con 128 GB de memoria unificada (la unica configuracion verificada). El modelo base BF16 no se ha probado en este informe.
- Cabida en consumer GPU: no cabe en GPUs de sobremesa convencionales (RTX 4090 24 GB, A100 40/80 GB) por tamano del archivo (65-71 GB); solo en Mac con memoria unificada de 128 GB o superiores. La card indica que no se ha comprobado en Mac con menos memoria.
- Almacenamiento: 130 GB libres en disco (el archivo mas 64,5 GB de cache en el primer arranque).
- Opciones de despliegue: LiteRT-LM 0.21.0 via `uvx --from litert-lm==0.21.0 litert-lm run`, o `pip install litert-lm==0.21.0` con Python 3.11+. Backend de GPU en Mac; el encoder de vision corre siempre en CPU. En Linux se usa la variante q4 en CPU.
- Despliegue alternativo (vLLM, llama.cpp, Ollama, TGI): no disponible para formato `.litertlm`; el modelo base BF16 de NVIDIA podria usarse con otros runtimes pero no se documenta en la informacion.
- Latencia: primera respuesta en 0,86 s con prompts cortos en Mac; 91 s en el primer arranque con archivo ya en SSD externo, 5 s en los siguientes.
- Throughput: 34-40 tokens/s en Mac M4 Max; 0,52-0,85 tokens/s en CPU Linux.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. La tabla siguiente recoge los datos disponibles del modelo frente al base sin cuantizar, cuando se conocen.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware verificado |
|---|---|---|---|---|---|
| Nemotron 3.5 Super VL 120B-A12B LiteRT-LM (esta ficha) | 120B (12B activos) | 4096 tokens compartidos | .litertlm int4/q4 | openmdw-1.1 | Mac M4 Max 128 GB; CPU Xeon Linux |
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B (12B activos) | no disponible | BF16 | no disponible en la card | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El contexto efectivo es de 4096 tokens compartidos entre prompt, respuesta y pensamiento; una imagen consume aproximadamente 265 tokens. Al agotarse, la respuesta se corta sin error, por lo que hay que reiniciar la conversacion.
- Las imagenes se introducen siempre a 512x512, lo que puede perder texto pequeno; se recomienda trocear imagenes grandes en tiles (probado solo en Linux).
- El modo "thinking" puede consumir casi todo el presupuesto de contexto (2 de 40 preguntas de matematicas de la card agotaron 3000 tokens); desactivable con `--thinking=false`.
- Bug conocido: al reanudar una conversacion desde `messages=` con el pensamiento desactivado, el bloque de pensamiento puede aparecer en la respuesta (3 de 240 chats cortos); conviene mantener la conversacion abierta o eliminar el texto hasta la etiqueta think de cierre.
- El archivo `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4.litertlm` de 2026-12-22 tenia una etiqueta de fin de pensamiento incorrecta y dejaba la respuesta vacia en Python; usar los archivos actuales o `--thinking=false`.
- Riesgo de alucinacion: no medido ni documentado en la informacion; al ser un modelo generativo de 120B, debe asumirse el riesgo habitual en tareas factuales.
- Sesgos conocidos: no disponibles en la informacion.
- Soporte de tool calls, video y otros idiomas no verificado (la card indica explicitamente "not checked").
- Restricciones de licencia: openmdw-1.1 (license: other), debe revisarse el archivo `LICENSE` del repositorio antes de uso comercial; la conversion es de terceros y no cuenta con soporte de NVIDIA.
- La card advierte que no se ha probado en Windows, telefonos, otras GPUs ni Mac con menos de 128 GB de memoria.
- El primer arranque descarga 65,2 GB y genera 64,5 GB de cache; una descarga interrumpida se reinicia desde cero y deja restos en `~/.litert-lm/downloading/`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- uv (gestor de comandos para LiteRT-LM): https://github.com/astral-sh/uv
- Documentacion tecnica de la conversion (DETAILS.md): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/blob/main/DETAILS.md
- Licencia openmdw-1.1 (archivo LICENSE en el repo): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/blob/main/LICENSE
