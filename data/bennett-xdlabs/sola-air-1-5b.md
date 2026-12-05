# bennett-xdlabs/sola-air-1.5b

## Resumen

`sola-air-1.5b` es un modelo de generación de texto especializado en escribir componentes para Sola AIR, un framework de interfaz reactiva de código abierto con un runtime de unos 7,8 kB. Lo desarrolla el usuario `bennett-xdlabs` y parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, afinado mediante QLoRA para producir exclusivamente ficheros `.sola` (script, markup y estilos con ámbito en un solo fichero). El problema que ataca es concreto: los modelos de código generalistas tienden a desviarse hacia React, Vue u otros frameworks, añaden relleno conversacional y generan bloques de plantilla mal cerrados.

La relevancia del modelo está en su tamaño y en su despliegue local: 1.543.714.304 parámetros, cuantización Q4_K_M de 986 MB y un consumo de VRAM de unos 1,2 GB. Esto permite ejecutarlo en GPUs de gama de entrada (Quadro P620, GTX 1650), en memoria unificada de Apple Silicon o en CPU, sin llamadas a la nube. La versión actual de los pesos corresponde a un reentrenamiento con 677 ejemplos verificados con el compilador `sola-check` antes de entrenar.

La licencia es Apache 2.0 y la distribución se hace en formato GGUF, con integración directa en Ollama. El modelo está pensado como asistente de generación de componentes dentro del ecosistema Sola AIR, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `sola-air-1.5b-q4_k_m.gguf` de 986 MB) |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Metodo de ajuste | QLoRA, rango 16, alpha 16 |
| Tamano del repositorio | 2,0 GB |
| Descargas en el Hub | 335 |
| Fecha de creacion | 15 de noviembre de 2026 |
| Ultima actualizacion | 17 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen2.5-Coder-1.5B-Instruct y se ha afinado con QLoRA (rango 16, alpha 16) sobre ese checkpoint. El ajuste no modifica la arquitectura base: el objetivo es redirigir la distribución de salida hacia la sintaxis y las convenciones de Sola AIR, evitando las derivas hacia React (`useState`) o Vue (bindings `@click`) que produce el modelo original.

El conjunto de entrenamiento de la versión actual (16 de noviembre de 2026) consta de 677 ejemplos que cubren componentes nuevos, ediciones, correcciones y respuestas breves sobre el framework. Cada respuesta de código se validó con `sola-check` y se montó en un navegador antes de incorporarse al entrenamiento. Se entrenó durante una época y la pérdida se calculó únicamente sobre las respuestas. Los ejemplos siguen las reglas de redacción ASD-STE100 y la convención de responder primero, sin preámbulos. La versión anterior se entrenó con 1.500 filas pero solo 258 respuestas distintas, y su conjunto de evaluación se solapaba con el de entrenamiento; el reentrenamiento corrige ambos problemas. No se documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de ficheros `.sola` completos: script con `$state` y `$derived`, markup y estilos con ámbito en un único fichero.
- Generación de componentes nuevos, ediciones, correcciones y respuestas breves sobre el framework.
- Respuestas directas al grano, sin relleno conversacional ni preámbulos del tipo "Sure! Here is your code".
- Salida sin bloques de HTML en bruto ni fences de código espurios en la mayoría de los casos.
- Formato de salida validable de forma estática con `checkSource` del paquete `@sola-air-ui/compiler`.
- Capacidad de montaje y renderizado en navegador tras compilar con `compile`.
- Ejecución local en Ollama mediante `ollama run hf.co/bennett-xdlabs/sola-air-1.5b`.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de componentes de interfaz en Sola AIR: el modelo produce ficheros `.sola` que pasan `sola-check` en 17 de 20 casos del benchmark del autor y se montan en navegador en 17 de 20, lo que lo hace adecuado para prototipado rápido de componentes dentro del framework.
- Asistente local en el editor: integrado con `@sola-air-ui/compiler`, permite validar estáticamente la salida con `checkSource` y compilarla con `compile` en Node.js, Vite o Bun, todo sin conexión a servicios externos.
- Edición y corrección de componentes existentes: los 677 ejemplos de entrenamiento incluyen ediciones y correcciones, por lo que el modelo puede reescribir fragmentos de código `.sola` manteniendo las convenciones del framework.
- Despliegue en hardware de gama de entrada: con 986 MB en Q4_K_M y 1,2 GB de VRAM, cabe en una Quadro P620 o una GTX 1650, lo que permite ofrecer asistencia de código en equipos sin GPU de gama alta.
- Ejecución en CPU para entornos sin GPU: medido a 18,8 tok/s en un Intel Core i5-8500T de 6 núcleos con `num_gpu 0`, suficiente para generar un componente en unos 23 segundos.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local y no realizar llamadas a la nube, encaja en flujos de trabajo donde el código no puede salir de la máquina.
- Aprendizaje del framework: las respuestas breves sobre el framework incluidas en el entrenamiento permiten usarlo como asistente de consulta sobre la sintaxis y las convenciones de Sola AIR.

## Benchmarks y rendimiento

El autor publica un benchmark ejecutado el 16 de noviembre de 2026 con 20 prompts, sobre una NVIDIA Quadro P620 a través de Ollama y evaluado con el compilador 1.7.3.

| Metrica | Pesos actuales | Pesos anteriores | Modelo base |
|---|---|---|---|
| Salidas que pasan `sola-check` | 17/20 | 16/20 | no disponible |
| Salidas que montan y renderizan en navegador | 17/20 (segunda ejecucion: 18/20) | 15/20 | 2/20 |
| Fences de HTML en bruto o relleno conversacional | 0 | no disponible | no disponible |
| Uso de sintaxis Vue | 1 caso (binding `:class` en Badge, en ambas ejecuciones) | 0 | no disponible |
| Velocidad de generacion | 28,8 tok/s (Quadro P620) | no disponible | no disponible |
| Tiempo por componente | ~13 s (mediana 13 s, rango 10-20 s) | ~30 s | no disponible |

| Configuracion | Memoria del sistema | VRAM | Velocidad | Estado |
|---|---|---|---|---|
| NVIDIA Quadro P620 / GTX 1650 | 8 GB | 1,2 GB | 28,8 tok/s | Medido (28,9 tok/s en segunda ejecucion) |
| Apple Silicon (M1 a M4, memoria unificada) | 8 GB unificados | 1,2 GB compartidos | no disponible | No medido |
| Solo CPU (x86_64 AVX2 / ARM64) | 4 GB | 0 MB | 18,8 tok/s | Medido en Intel Core i5-8500T, 6 nucleos, `num_gpu 0` (pesos anteriores) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1,2 GB con la cuantización Q4_K_M (fichero de 986 MB).
- GPU de gama de entrada: Quadro P620 o GTX 1650 con 8 GB de memoria del sistema; medido a 28,8 tok/s.
- Apple Silicon: M1 a M4 con 8 GB de memoria unificada; cabe en 1,2 GB compartidos, aunque el rendimiento no se ha medido.
- CPU: 4 GB de memoria del sistema, sin VRAM; medido a 18,8 tok/s en un Intel Core i5-8500T de 6 núcleos con `num_gpu 0`.
- Cabe en GPUs de consumo con 2 GB o más de VRAM, como la propia Quadro P620 o GPUs de portátil de la serie MX.
- Opciones de despliegue: Ollama es la vía documentada, tanto con `ollama run hf.co/bennett-xdlabs/sola-air-1.5b` como creando el modelo desde el `Modelfile` incluido en el repositorio. Otros runners GGUF (llama.cpp, vLLM, TGI) no se documentan en la información disponible.
- Latencia: unos 13 segundos por componente en Quadro P620 (mediana 13 s, rango 10-20 s) y unos 23 segundos en CPU con los pesos anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sola-air-1.5b | 1.543.714.304 | no disponible | Generacion de componentes Sola AIR (QLoRA sobre Qwen2.5-Coder-1.5B-Instruct) | Apache 2.0 | GGUF en Hugging Face y Ollama |
| Qwen2.5-Coder-1.5B-Instruct | 1.500 millones (aprox.) | no disponible | Generacion de codigo generalista | Apache 2.0 | Hugging Face |
| Modelos de codigo de ~1,5B de otros fabricantes | no disponible | no disponible | Generacion de codigo generalista | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: en el benchmark del autor, el modelo base solo monta y renderiza 2 de 20 salidas frente a las 17 de `sola-air-1.5b`, lo que cuantifica la ganancia del ajuste para esta tarea concreta. No se dispone de datos de benchmarks estándar para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para escribir ficheros `.sola` y nada más; su utilidad fuera de ese framework es limitada.
- Idioma: solo se declara inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Deriva ocasional hacia otros frameworks: en el benchmark del autor, una de las 20 salidas usó sintaxis Vue (un binding `:class` en Badge), en ambas ejecuciones.
- Tasa de fallo no nula: 3 de 20 salidas no pasan `sola-check` y 3 de 20 no montan en navegador, según el benchmark del autor; se recomienda validar siempre la salida con el compilador antes de usarla.
- Conjunto de evaluación pequeño: el benchmark se basa en 20 prompts, por lo que las cifras tienen un margen de error amplio.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; al ser un modelo de 1,5B, la generación de APIs o convenciones inexistentes del framework es plausible.
- Sesgos: no documentados en la información disponible.
- Longitud de contexto: no documentada; no se debe asumir la del modelo base sin confirmación.
- Rendimiento en Apple Silicon: no medido por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de las convenciones y el compilador de Sola AIR, por lo que la viabilidad en producción pasa por integrar `@sola-air-ui/compiler` en el pipeline.
- Fecha de creación en el Hub (noviembre de 2026) posterior a la fecha de la información de referencia; conviene verificar la vigencia de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bennett-xdlabs/sola-air-1.5b
- Sitio web de Sola AIR: https://sola-air.dev
- Demo interactiva: https://sola-air.dev/demo
- Documentación: https://sola-air.dev/docs
- Ollama: https://ollama.ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Paquete del compilador: `@sola-air-ui/compiler` (Node.js, Vite o Bun)
