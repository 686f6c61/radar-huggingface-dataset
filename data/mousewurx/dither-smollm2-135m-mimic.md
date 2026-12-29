# MouseWurX/Dither-SmolLM2-135M-Mimic

## Resumen

Dither-SmolLM2-135M-Mimic es un experimento de investigacion del autor MouseWurX que demuestra la ocultacion de un modelo de lenguaje completo dentro de una carpeta de fotografias JPEG corrientes. En concreto, los pesos de un SmolLM2-135M-Instruct cuantizado en GGUF Q4_K_M (105 MB) se distribuyen entre los coeficientes DCT de 107 fotos de paisaje, de modo que cada imagen sigue siendo valida y visualmente normal y no existe ningun archivo `.gguf` visible en el directorio.

El objetivo es reivindicar la privacidad del propietario de un modelo: en lugar de almacenarlo como un fichero identificable, se integra en material inocuo mediante esteganografia en el dominio de la frecuencia. Un indice autocontenido en una de las fotos permite al loader reconstruir el GGUF original byte a byte (verificado por SHA-256) y ejecutarlo con `llama-cpp-python`, escribiendolo en RAM (`/dev/shm`) en Linux o en un temporal que se elimina tras la carga en macOS y Windows.

Es relevante como prueba de concepto, no como modelo de produccion: mide el coste real de este tipo de ocultacion (979 MB de imagenes para 105 MB de modelo, una expansion de 9,3x) y expone con honestidad las limitaciones del enfoque frente a estegoanalisis avanzado. El modelo subyacente es un transformer decoder-only de 135 millones de parametros con contexto de 2.048 tokens en su version original, aunque el loader de ejemplo usa `n_ctx=1024`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-135M-Instruct); los pesos se almacenan embebidos en coeficientes DCT de JPEG |
| Parametros totales | 135 millones (modelo base SmolLM2-135M-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card del mimic; el ejemplo de ejecucion usa n_ctx=1024. El modelo base SmolLM2-135M-Instruct soporta 2.048 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, 105 MB) |
| Idiomas soportados | Ingles (segun tag de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF embebido en imagenes JPEG; reconstruccion en runtime a GGUF |
| Tamano del repositorio | 1,0 GB (979 MB en 107 fotos portadoras + codigo y documentacion) |

## Arquitectura y entrenamiento

El modelo visible en el repositorio no es un entrenamiento propio, sino un contenedor: el autor toma un GGUF Q4_K_M de SmolLM2-135M-Instruct (el modelo base de HuggingFaceTB, en variante de bartowski) y reparte sus bytes entre los coeficientes DCT de 107 fotos de paisaje mediante esteganografia en el dominio de la frecuencia, el nivel mas robusto frente a recompresion JPEG que levele normal. Una de las imagenes contiene ademas un indice autocontenido que mapea cada tensor del GGUF a los ficheros que lo contienen, de modo que el loader puede recuperar el modelo sin ambiguedad.

El proceso de reconstruccion es byte exacto: el loader lee el indice, extrae los bytes de cada tensor de las fotos en orden, reensambla el GGUF original y verifica su hash SHA-256 contra el del modelo fuente antes de ejecutarlo. En Linux el fichero intermedio reside en `/dev/shm` (tmpfs) y se elimina en cuanto el motor lo mapea, por lo que nunca toca disco persistente; en macOS y Windows se escribe en el directorio temporal del sistema y se borra tras la carga (o al terminar el proceso si el sistema operativo mantiene el fichero mapeado). El autor proporciona una aplicacion con ventana (`Grayman.pyw`, con Tkinter) y un script `run_hidden.py` para ejecutar el mimic sin terminal.

El nombre "Dither" alude al ruido que un ingeniero de senal anade deliberadamente para ocultar los escalones de cuantizacion, analogia del mecanismo de embedding utilizado. De la model card no se desprende detalle sobre el entrenamiento del modelo base (composicion del dataset, tokens, RLHF/DPO), mas alla de la identificacion del checkpoint original de SmolLM2-135M-Instruct.

## Capacidades

- Generacion de texto conversacional: el modelo base es un instruct de 135 M parametros orientado a dialogos cortos en ingles.
- Reconstruccion y ejecucion integra del GGUF sin dejar ficheros persistentes en disco.
- Carga silenciosa desde carpetas de fotos: soporte de multiples mimics en una misma carpeta, con namespacing de nombres de portador por coleccion y seleccion explicita en `reconstruct(folder, which="...")`.
- Tolerancia a ficheros ajenos: cualquier foto sin indice Grayman se ignora sin alterar ni corromper el reensamblado.
- Opcion de frase de paso para confidencialidad adicional (documentada como funcionalidad opcional; no se especifica su criptografia en la model card).
- Ejecucion en `llama-cpp-python` con la API estandar de `create_chat_completion` (tool calling o agentes dependen del soporte del modelo base, no se documenta nada especifico en esta card).
- Byte-exactitud verificada por SHA-256 frente al modelo original, en las tres plataformas soportadas.

## Casos de uso

- Demostracion de investigacion en esteganografia: prueba reproducibl de ocultacion de pesos de LLM en JPEG para articulos sobre deteccion y contramedidas de esteganografia; el paper "The Grayman" miden el enfoque con chi-cuadrado, HCF-COM y detectores entrenados.
- Privacidad de modelos propios en equipos personales: un desarrollador que quiera almacenar su modelo en un albun de fotos en lugar de un `.gguf` identificable, con carga en RAM (`/dev/shm`) y sin rastro persistente.
- Distribucion experimental por colecciones multimedia: publicar un modelo como albun de fotos descargable, donde el indexado y la verificacion SHA-256 garantizan la integridad frente a descargas corruptas.
- Docencia sobre esteganografia en dominio de frecuencia: el codigo (`mimic_pack.py`, `run_hidden.py`, `Grayman.pyw`) sirve como ejemplo practico de embedding en coeficientes DCT y reensamblado con indice autocontenido.
- Pruebas de deteccion: escenarios donde el detector (chi-cuadrado, HCF-COM, analisis forense) se evalua frente a un portador a tasa completa, util para validar la robustez de sistemas de deteccion.
- Evaluacion de coste de portador: calculo del ratio modelo-portador (9,3x en este caso) para dimensionar albumes antes de crear un mimic, con la tabla de planificacion del paper.
- Integracion en flujos de investigacion con `llama-cpp-python`: ejecutar un chat de pruebas sobre un SmolLM2-135M sin fichero en disco, por ejemplo en entornos con politicas estrictas sobre binarios o pesos descargados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y el enunciado no incluyen datos de MMLU, HumanEval, GSM8K ni comparaciones numericas de rendimiento del modelo o del loader.

## Requisitos de hardware

- VRAM/RAM: el GGUF Q4_K_M ocupa 105 MB; con `n_ctx=1024` y razonamiento por CPU es viable en cualquier equipo moderno. En `llama-cpp-python` la carga completa ronda el rango de 150-250 MB de RAM, no medido por el autor en la card.
- GPU recomendadas: no hay recomendaciones explicitas; el autor menciona solo `llama-cpp-python`. Cualquier GPU consumidora (GTX, RTX) o CPU con AVX2 es suficiente por las dimensiones del modelo.
- Cabe en GPU consumidora: si, con amplio margen, sin requerimientos especificos.
- Despliegue: `llama-cpp-python` (via `Grayman.pyw` o `run_hidden.py`) es la via documentada; tambien es tecnicamente posible cualquier runtime GGUF una vez reconstruido el fichero, aunque no se documenta en la card.
- Dependencias de reensamblado: `numpy`, `pillow`, `jpeglib`, `numba`; ademas Python 3 con Tkinter si se usa la aplicacion con ventana.
- Latencia y throughput: no disponibles. La model card advierte de que algunas wheels precompiladas de `llama-cpp-python` fallan en ciertas CPU, recomendando compilacion local con `--no-binary llama-cpp-python`.
- Almacenamiento: 979 MB de fotos portadoras (107 JPEG) mas el codigo y documentacion del repo (1,0 GB total).

## Comparativa con modelos similares

| Modelo | Parametros | Formato de distribucion | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Dither-SmolLM2-135M-Mimic | 135 M | JPEG esteganografico (GGUF Q4_K_M) | No disponible (ejemplo 1.024; base 2.048) | Apache-2.0 | No disponible |
| SmolLM2-135M-Instruct (base) | 135 M | GGUF, safetensors | 2.048 | Apache-2.0 | Benchmark publico de HuggingFaceTB |
| Mockingbird-Qwen2.5-0.5B-Mimic (hermano) | 500 M | Audio esteganografico | No disponible | No disponible | No disponible |
| bartowski/SmolLM2-135M-Instruct-GGUF | 135 M | GGUF convencional | 2.048 | Apache-2.0 | Mismo modelo base, sin ocultacion |

El Dither no compite con otros modelos por calidad de inferencia: el modelo real es identico al SmolLM2-135M-Instruct base, por lo que el diferencial se mide en coste de portador, robustez esteganografica y portabilidad (byte exactitud SHA-256).

## Limitaciones y advertencias

- La ocultacion no es cifrado: por defecto, cualquiera con la carpeta y la herramienta de codigo abierto puede recuperar el modelo. La frase de paso opcional aporta confidencialidad, pero la criptografia utilizada no se detalla en la card.
- No es invisible, solo cuantificable: segun el autor, las fotos pasan chi-cuadrado y HCF-COM a todas las tasas probadas, pero un detector entrenado probablemente separe portadores a tasa completa de fotos limpias; el paper mide esta tarea.
- Alto coste de portador: 979 MB de JPEG para 105 MB de modelo (9,3x); el paper reporta 7-8x a tasa completa en pruebas previas.
- Modelo de investigacion, no de produccion: el modelo base de 135 M parametros tiene calidad limitada de razonamiento, codigo y matematicas, y la card lo etiqueta explicitamente como "research demonstration (proof of concept)".
- Idioma: solo ingles segun el tag `language`; no hay evaluacion multilingue publicada.
- Descargas: 0 descargas y 1 like en el momento de la ficha; no existe verificacion de la comunidad sobre el codigo de carga.
- Riesgo de ejecucion: `llama-cpp-python` con wheels precompiladas puede fallar en ciertas CPU; la card exige compilacion local en esos casos.
- Restricciones de licencia: Apache-2.0 (uso comercial permitido con atribucion y aviso), pero el uso previsto declarado por el autor es privacidad de un modelo propio en hardware propio, y excluye explicitamente evadir controles de seguridad ajenos o transportar ejecutables (no los hay en el repo).
- No se documenta el soporte de tool calling o agentes para esta variante; cualquier afirmacion al respecto debe verificarse sobre el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Dither-SmolLM2-135M-Mimic
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- GGUF base (bartowski): https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF
- Paper "The Grayman — Concealing a Language Model Inside an Ordinary Media Folder": https://huggingface.co/spaces/MouseWurX/Grayman-paper
- Modelo hermano Mockingbird (Qwen2.5-0.5B en audio): https://huggingface.co/MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic
