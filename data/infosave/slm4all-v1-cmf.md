# infosave/SLM4ALL-v1-cmf

## Resumen

SLM4ALL-v1-cmf es la distribucion cuantizada del modelo SLM4ALL-v1, un modelo de lenguaje conversacional en ingles de 135 millones de parametros desarrollado por SLM4ALL y empaquetado por el usuario infosave para el motor de inferencia cortiq. El repositorio contiene dos ficheros autónomos en formato CMF (un contenedor propio del proyecto cmf) que permiten ejecutar el modelo sin Python ni frameworks de machine learning, exclusivamente con un binario escrito en Rust. El problema que resuelve es el despliegue de un modelo pequeno en entornos de borde y hardware de consumo con dependencias minimas.

La relevancia de esta ficha reside en su caracter de ejemplo practico de cuantizacion agresiva: ofrece una variante de 8 bits (145 MB) y otra de 4 bits con GPTQ (87 MB), con una perdida de perplejidad medida y acotada en WikiText-2 (15,96 y 17,29 frente a 15,85 de los pesos originales). El motor cortiq permite ejecutar el modelo integramente en GPU mediante Metal, CUDA o Vulkan, o integramente en CPU, con velocidades de decodificacion que superan los 400 tokens por segundo en un Apple M4.

Se trata, por tanto, de una pieza orientada a inferencia local de baja latencia y no de un modelo de proposito general de gran escala. Su ventana de contexto practica, segun los bancos de pruebas publicados, llega hasta los 7.000 tokens, y su licencia Apache 2.0 facilita la integracion comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SLM4ALL-v1); empaquetado CMF para el motor cortiq |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 7.000 tokens en los bancos publicados; limite maximo no especificado |
| Tipos de cuantizacion | 8 bits (q8_2f, por defecto) y 4 bits con GPTQ (q4tp, embeddings en 8 bits) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (contenedor propio de cortiq), ficheros `SLM4ALL-v1-q8_2f.cmf` (145 MB) y `SLM4ALL-v1-q4tp.cmf` (87 MB) |

## Arquitectura y entrenamiento

El modelo base SLM4ALL-v1 es un transformer decoder-only de 135 millones de parametros orientado a conversacion en ingles. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion corresponde al repositorio del modelo original y no se incluye aqui.

La innovacion tecnica destacable esta en el empaquetado y el motor de ejecucion. El formato CMF concentra pesos, plantilla de chat y metadatos en un unico fichero verificado mediante SHA-256. La variante q4tp aplica cuantizacion GPTQ a 4 bits manteniendo los embeddings en 8 bits, lo que reduce el tamano a 87 MB con un coste de 1,44 puntos de perplejidad en WikiText-2 (4.096 tokens). El motor cortiq, escrito en Rust, selecciona el backend en tiempo de ejecucion mediante la variable `CMF_GPU` (valores `cuda`, `0` para CPU; Metal en macOS y Vulkan o DX12 en el resto por defecto) y expone una API HTTP compatible con OpenAI.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia.
- Respuesta a preguntas factuales de conocimiento general (capitales, simbolos quimicos, datos basicos).
- Razonamiento elemental y explicacion de conceptos sencillos (por ejemplo, la gravedad).
- Resumen extractivo de parrafos cortos en una sola frase.
- Generacion de codigo simple, como funciones Python de una linea con anotaciones de tipo.
- Servidor HTTP con endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) y dashboard web.
- Decodificacion en streaming token a token.
- Ejecucion integra en GPU (Metal, CUDA, Vulkan, DX12) o integra en CPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en aplicaciones de escritorio: el modelo cabe en 87 MB y puede empaquetarse dentro de un binario Rust, respondiendo en menos de 30 ms al primer token en un Apple M4 con Metal, sin dependencias de Python ni servicios externos.
- Clasificacion y respuesta a preguntas frecuentes en dispositivos de borde: con prompts de 64 a 512 tokens y una decodificacion superior a 400 tok/s en M4, es adecuado para responder consultas cerradas en tiempo real dentro de una aplicacion movil o de escritorio.
- Resumen de textos breves en pipelines locales: la ventana de hasta 7.000 tokens permite resumir articulos o correos sin salir del dispositivo, con un consumo de memoria inferior a 1 GB incluso en GPU.
- Generacion de fragmentos de codigo de apoyo en editores: produce funciones sencillas en Python y otros lenguajes, integrable mediante la API compatible con OpenAI que expone `cortiq serve`.
- Prototipado y pruebas de integracion de motores de inferencia: sirve como modelo de referencia ligero para validar pipelines que luego se escalan a modelos mayores, gracias a su API estandar y a su bajo coste de ejecucion.
- Educacion y demostraciones offline: al ejecutarse integramente en CPU (362 tok/s en M4 con prompts cortos) y ocupar 0,06 GB de memoria en ese modo, permite desplegar demostraciones en equipos sin GPU.
- Servicio interno de bajo trafico: `cortiq serve` con `--host 127.0.0.1` levanta una API local sin autenticacion, apropiada para entornos controlados de desarrollo y pruebas.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (4.096 tokens):

| Variante | Perplejidad |
|---|---:|
| Pesos originales | 15,85 |
| q8_2f (8 bits) | 15,96 |
| q4tp (4 bits GPTQ) | 17,29 |

Rendimiento en Apple M4 (24 GB, sin ventilador), Metal, mediana de tres rondas, 192 tokens generados:

| Prompt (tokens) | Primer token q8_2f (ms) | Decodificacion q8_2f (tok/s) | Primer token q4tp (ms) | Decodificacion q4tp (tok/s) | Memoria pico (GB) |
|---:|---:|---:|---:|---:|---:|
| 64 | 27 | 405 | 27 | 348 | 0,21 |
| 512 | 62 | 436 | 58 | 442 | 0,28 |
| 1.024 | 131 | 410 | 128 | 408 | 0,34 |
| 2.048 | 303 | 374 | 282 | 379 | 0,44 |
| 4.096 | 726 | 315 | 692 | 322 | 0,66 |
| 7.000 | 1.556 | 261 | 1.505 | 262 | 0,81 |

Rendimiento en Apple M4 con CPU (`CMF_GPU=0`):

| Prompt (tokens) | Primer token q8_2f (ms) | Decodificacion q8_2f (tok/s) | Primer token q4tp (ms) | Decodificacion q4tp (tok/s) | Memoria pico (GB) |
|---:|---:|---:|---:|---:|---:|
| 64 | 40 | 362 | 50 | 361 | 0,06 |
| 512 | 187 | 315 | 174 | 313 | 0,11 |
| 1.024 | 432 | 268 | 400 | 264 | 0,15 |
| 2.048 | 1.028 | 203 | 973 | 201 | 0,23 |
| 4.096 | 2.869 | 134 | 2.714 | 134 | 0,39 |
| 7.000 | 6.485 | 92 | 6.312 | 90 | 0,47 |

En NVIDIA A100-SXM4-40GB mediante CUDA, la model card solo incluye la tabla de primer token y decodificacion de forma truncada en la informacion disponible; no se reproducen cifras parciales. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0,21 GB con prompts de 64 tokens y 0,81 GB con prompts de 7.000 tokens en Metal; en CPU el consumo baja a 0,06-0,47 GB de memoria del proceso.
- GPU compatibles: Apple Silicon mediante Metal (probado en M4), NVIDIA mediante CUDA (probado en A100-SXM4-40GB), y Vulkan o DX12 en el resto de plataformas.
- Cabe holgadamente en cualquier GPU de consumo actual, incluidas las integradas de Apple Silicon; no se requieren modelos discretos de gama alta.
- Despliegue: `cortiq-cli` (instalable con `cargo install`, con `--features cuda` para NVIDIA), modo CLI (`cortiq run`), modo servidor (`cortiq serve`) y API compatible con OpenAI accesible desde cualquier cliente OpenAI.
- Latencia y throughput: primer token entre 27 ms (prompt de 64 tokens, Metal) y 1.556 ms (prompt de 7.000 tokens, Metal); decodificacion entre 261 y 436 tok/s en Metal y entre 90 y 362 tok/s en CPU, segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y despliegue | Notas |
|---|---|---:|---|---|---|
| SLM4ALL-v1-cmf (q8_2f) | 135 M | hasta 7.000 tokens probados | Apache 2.0 | CMF, motor cortiq en Rust | 145 MB, perplejidad 15,96 |
| SLM4ALL-v1-cmf (q4tp) | 135 M | hasta 7.000 tokens probados | Apache 2.0 | CMF, motor cortiq en Rust | 87 MB, perplejidad 17,29 |
| SLM4ALL-v1 (original) | 135 M | no disponible | Apache 2.0 | pesos originales | Perplejidad 15,85; referencia de calidad |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria (por ejemplo, otras familias de modelos de menos de 200 millones de parametros) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo unicamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Con 135 millones de parametros, el conocimiento factual es muy limitado y el riesgo de alucinacion en preguntas abiertas es alto.
- La ventana de contexto practica documentada llega a 7.000 tokens; no se especifica el limite maximo del modelo base.
- La cuantizacion a 4 bits incrementa la perplejidad en 1,44 puntos respecto a los pesos originales, con posible degradacion adicional en tareas de razonamiento.
- El servidor `cortiq serve` no verifica clave de API y escucha en todas las interfaces por defecto; debe restringirse con `--host 127.0.0.1` en produccion.
- Las velocidades publicadas corresponden a una pull request (infosave2007/cmf#249) aun no incluida en una release; el rendimiento en versiones publicadas puede diferir.
- El formato CMF es propio del proyecto cortiq y no es compatible con llama.cpp, vLLM, TGI ni Ollama; la portabilidad a otros motores requiere conversion.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion del modelo base SLM4ALL-v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/SLM4ALL-v1-cmf
- Modelo base: https://huggingface.co/slm4all/SLM4ALL-v1
- Proyecto CMF (motor y formato): https://github.com/infosave2007/cmf
- Pull request con las mediciones de rendimiento: https://github.com/infosave2007/cmf/pull/249
