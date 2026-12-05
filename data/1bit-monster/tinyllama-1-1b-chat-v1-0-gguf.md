# 1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF

## Resumen

TinyLlama-1.1B-Chat-v1.0-GGUF es un espejo (re-host) del archivo cuantizado Q4_K_M que TheBloke publicó para el modelo TinyLlama-1.1B-Chat-v1.0. El autor del repositorio, 1bit-MONSTER, no ha cuantizado ni convertido los pesos: reproduce los bytes originales de TheBloke en la revisión 52e7645ba7c309695bec7ac98f4f005b139cf465 y añade mediciones de rendimiento propias sobre su motor de inferencia (1bit engine) en hardware Strix Halo.

El modelo subyacente es TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de tipo Llama con 1.100.048.384 parámetros, ajustado para conversación y publicado bajo licencia Apache 2.0. Su interés práctico es el de un modelo de 1,1B parámetros que cabe en cualquier GPU de consumo y en CPU, útil para prototipado rápido, pruebas de pipelines y despliegues con recursos muy limitados.

La relevancia de este repositorio concreto es doble: por un lado, ofrece un GGUF Q4_K_M listo para usar con llama.cpp y con el motor propietario de 1bit-MONSTER; por otro, el propio autor advierte de que la calidad de esta cuantización queda por debajo de su umbral interno (90,4 % de coincidencia top-1 y KLD media de 0,0402 frente al BF16), por lo que recomienda usar Q8_0 o superior si se busca calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (modelo base TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1.100.048.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base; solo indica que se trata de TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer decoder-only de la familia Llama con 1,1B parametros y ajuste conversacional. Los detalles sobre composicion del dataset, numero de tokens de entrenamiento, tecnicas de alineacion (RLHF, DPO) o innovaciones de atencion no estan disponibles en la informacion proporcionada y deben consultarse en la model card del modelo base.

La aportacion tecnica de este repositorio es la cuantizacion Q4_K_M heredada de TheBloke y las mediciones de rendimiento realizadas por 1bit-MONSTER con llama.cpp (build 5776842df, `--device HRX0 -ngl 99`) sobre un AMD Ryzen AI Max+ 395 con grafica integrada Radeon 8060S. El autor documenta tambien una medicion anterior con backend Vulkan (ya retirado): 8.252 tok/s en pp512 y 250 tok/s en tg128.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos de asistente.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano del modelo.
- Generacion de codigo y matematicas sencillas, sin garantias de fiabilidad en tareas complejas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de pipelines de inferencia: sirve para validar integraciones con llama.cpp, con el motor de 1bit-MONSTER o con servidores compatibles con la API de endpoints antes de pasar a modelos mayores, gracias a su tamano reducido y a su licencia permisiva.
- Pruebas de humo en CI/CD: un GGUF de 0,7 GB se descarga y carga rapidamente en runners modestos, lo que permite verificar que el codigo de generacion, el formateo de prompts y el parseo de respuestas funcionan sin depender de GPUs caras.
- Asistentes conversacionales de bajo coste en entornos con recursos limitados: el modelo puede gestionar dialogos sencillos en CPU o en GPUs de gama baja, aceptable para demos y entornos internos donde la calidad no es critica.
- Educacion y experimentacion: util para estudiar el efecto de la cuantizacion Q4_K_M frente a BF16 con las metricas de KLD y coincidencia top-1 que publica el autor, o para comparar motores de inferencia (llama.cpp frente al motor HRX).
- Generacion de texto auxiliar en herramientas de desarrollo: borradores de documentacion, mensajes de commit o respuestas de ejemplo donde se prioriza la latencia y el coste frente a la precision.
- Despliegue en hardware integrado: las mediciones del autor sobre un Ryzen AI Max+ 395 con Radeon 8060S (10.029 tok/s en pp512 y 275 tok/s en tg128) muestran que el modelo es viable en equipos sin GPU dedicada, por ejemplo para asistentes locales en portatiles o mini-PCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion y de throughput:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 90,4 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0402 | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| Umbral de calidad del autor | 95 % de coincidencia top-1 | Criterio interno de 1bit-MONSTER |
| pp512 (prefill) | 10.029 ± 193 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, 2026-11-27 |
| tg128 (generacion) | 275 ± 0,2 tok/s | Strix Halo, HRX, llama.cpp build 5776842df, 2026-11-27 |
| pp512 (Vulkan, retirado) | 8.252 tok/s | Medicion de 2026-09 |
| tg128 (Vulkan, retirado) | 250 tok/s | Medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa aproximadamente 0,7 GB, por lo que la inferencia cabe holgadamente en menos de 2 GB de memoria, incluyendo overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor ha validado el rendimiento en una Radeon 8060S (grafica integrada del Ryzen AI Max+ 395). Tambien es viable en GTX 1650, RTX 3050, RTX 4060 y superiores, aunque no se han publicado mediciones para esas tarjetas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en muchas integradas.
- Opciones de despliegue: llama.cpp (ruta validada por el autor), motor 1bit engine con `1bit serve -m tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf --device hrx`, y por compatibilidad de formato GGUF, otras herramientas como Ollama o servidores basados en llama.cpp; no se han publicado pruebas con vLLM ni TGI para este archivo.
- Latencia y throughput: 10.029 tok/s de prefill y 275 tok/s de generacion en Strix Halo segun el autor; en CPU o GPUs menores el throughput sera inferior y no se dispone de cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-GGUF (este repo) | 1,1B | no disponible | Q4_K_M | Apache 2.0 | GGUF en Hugging Face |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 (base) | 1,1B | no disponible | BF16 (pesos originales) | Apache 2.0 | Hugging Face |
| TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF | 1,1B | no disponible | Multiples (incluye Q4_K_M) | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita al mismo modelo en distintas formas de publicacion, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de tamano similar (por ejemplo, Qwen2.5-1.5B o SmolLM2-1.7B) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 90,4 % de coincidencia top-1 frente al BF16, cuando su criterio interno exige un 95 %. Para uso en calidad se recomienda un GGUF Q8_0 o superior del mismo modelo.
- El repositorio es un espejo: no anade mejoras, correcciones ni ajustes sobre los bytes de TheBloke; cualquier problema del archivo original se hereda.
- Modelo de 1,1B parametros: capacidad limitada de razonamiento, matematicas y codigo; alta probabilidad de respuestas incorrectas o superficiales en tareas complejas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en preguntas factuales y contextos largos.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, y el castellano no esta verificado en la informacion disponible.
- Longitud de contexto no documentada en este repositorio: debe consultarse la model card del modelo base antes de disenar flujos con contexto largo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; se debe conservar el aviso de licencia y la atribucion a TinyLlama y a TheBloke.
- Las metricas de rendimiento proceden de una unica ventana en un equipo compartido (Strix Halo) y no son extrapolables a otro hardware.
- El motor 1bit engine y la ruta `--device hrx` son especificos del autor; fuera de ese entorno hay que usar llama.cpp u otra herramienta compatible con GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/TinyLlama-1.1B-Chat-v1.0-GGUF
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Cuantizacion original de TheBloke: https://huggingface.co/TheBloke/TinyLlama-1.1B-Chat-v1.0-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
