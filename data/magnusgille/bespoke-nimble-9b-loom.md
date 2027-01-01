# magnusgille/bespoke-nimble-9b-loom

## Resumen

Bespoke-Nimble-9B Loom es un paquete experimental publicado por el usuario magnusgille que permite ejecutar el modelo de decisión Bespoke-Nimble-9B (de Bespoke Labs) sobre AMD Loom, el stack de inferencia de ROCm/hrx-system, en hardware Strix Halo (gfx1151). Nimble no genera texto: recibe un texto y hasta 16 preguntas con opciones de respuesta fijas y devuelve una distribución de probabilidad sobre cada opción.

El repositorio no contiene pesos del modelo, sino un script (`convert.py`) que, a partir del adaptador Bespoke-Nimble-9B y del modelo base Qwen3.5-9B, produce un fichero GGUF cuantizado en Q8_0 y un pequeño servidor compatible con el formato `/v1/systemone`. La propuesta técnica clave es el reúso del prefijo compartido: el texto se lee una sola vez y cada pregunta continúa desde el estado recurrente guardado, de modo que añadir preguntas tiene un coste marginal bajo.

Es relevante porque abre la ejecución de un modelo de 9B con arquitectura híbrida recurrente sobre una APU de AMD sin depender de CUDA, con una ganancia medida de hasta 40 veces en latencia en el caso de 16 preguntas frente a la implementación de referencia en PyTorch. El alcance está estrictamente acotado: Loom 0.3.0, Linux con glibc 2.39 o superior, una petición cada vez y pruebas realizadas únicamente en un Ryzen AI Max+ 395.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base derivado de Qwen3.5-9B; la model card menciona estado recurrente, convolución y claves/valores) |
| Parametros totales | 9B (según el nombre del modelo base Bespoke-Nimble-9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Máximo 8.192 tokens por pregunta, texto incluido; procesamiento del texto compartido en pasos de hasta 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (formato usado en las pruebas); el paquete genera un único GGUF Q8_0 |
| Idiomas soportados | No disponible en la información proporcionada (las pruebas de equivalencia usaron textos en sueco) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q8_0 generado por `convert.py`; el repositorio no incluye pesos |

## Arquitectura y entrenamiento

No se dispone de detalles de entrenamiento en la información proporcionada: no se indican tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí describe la model card es la arquitectura de ejecución: el modelo mantiene un estado recurrente, los últimos inputs de la convolución y las claves y valores de atención, que el paquete guarda tras procesar el texto compartido. Cada pregunta parte de ese estado, y varias preguntas se empaquetan en un mismo paso sin que ninguna vea a las demás.

Un detalle relevante es que Nimble no tiene una cabeza de respuesta dedicada: la decisión se obtiene comparando los logits ordinarios de las letras de las opciones tras cada pregunta. El servidor construye los prompts con el código y el tokenizador originales de Nimble y envía identificadores de token a Loom, evitando plantillas paralelas. Los límites son de 16 preguntas y 255 opciones por pregunta, con un máximo de 8.192 tokens por pregunta contando el texto.

## Capacidades

- Clasificación de texto con probabilidades por opción: devuelve una probabilidad para cada una de las opciones fijas de la pregunta.
- Tres tipos de pregunta: `choice` (elección entre opciones), `noul` (sí/no con probabilidad) y `score` (nivel en una escala de niveles ordenados, con media ponderada).
- Campos adicionales de confianza (`confidence`, de 0 a 1) en `choice` y `score`.
- Multipregunta sobre un mismo texto: hasta 16 preguntas por petición, con reúso del prefijo compartido.
- Formato `state` flexible: texto plano o un objeto JSON como entrada.
- Límite configurable de tokens de entrada (`input_token_limit`) para rechazar prompts por encima de un umbral propio.
- Contabilidad de tokens en la respuesta: `usage.input_tokens` y `usage.shared_prefix_tokens`.
- No genera texto libre; no se documentan tool calling, agentes, visión ni audio.

## Casos de uso

- Enrutamiento de mensajes de atención al cliente: a partir de un mensaje se preguntan a la vez el tipo de incidencia (`choice`), si requiere reembolso (`noul`) y la urgencia en una escala (`score`), como en el `example.json` del repositorio, que devolvió `billing` con 0,978, 0,998 para el reembolso y 1,98 de 2 en urgencia.
- Moderación y etiquetado de contenido: clasificación por categorías predefinidas con umbral de confianza, aprovechando que el texto se lee una vez aunque se evalúen hasta 16 etiquetas.
- Clasificación documental por lotes en local: ejecución en una APU Strix Halo con 128 GB de memoria, sin GPU dedicada, para flujos en los que no se quiere sacar el texto de la máquina.
- Encuestas y análisis de respuestas abiertas: conversión de respuestas libres en escalas ordinales mediante el tipo `score`, con media ponderada y probabilidades por nivel.
- Evaluación de reglas de negocio sobre texto: batería de preguntas sí/no (`noul`) con descripciones opcionales de los valores verdadero y falso para homogeneizar el criterio entre desarrolladores.
- Servicio de decisión en pipelines internos: el servidor expone `/v1/systemone` en localhost, de forma que un proceso interno puede enviar peticiones de hasta 7.500 tokens de texto con 16 preguntas en unos 4,7 segundos medidos.
- Prototipado de modelos de decisión sobre silicio AMD: banco de pruebas reproducible con `convert.py`, que verifica entradas y resultado contra valores SHA256 fijos.

## Benchmarks y rendimiento

Mediciones publicadas del autor, realizadas el 28 de diciembre de 2026 en un equipo Ryzen AI Max+ 395 (Strix Halo) con 128 GB y Linux, **una petición cada vez**. Segundos medianos por petición:

| Tokens por pregunta | Preguntas | PyTorch, bf16 | llama.cpp, Q8_0 | Loom, Q8_0 |
|---:|---:|---:|---:|---:|
| 460 | 1 | 0,51 | 0,41 | **0,29** |
| 490 | 4 | 2,03 | 0,52 | **0,43** |
| 1.900 | 4 | 8,19 | 1,63 | **1,16** |
| 1.930 | 16 | 34,2 | 6,79 | **1,30** |
| 7.580 | 1 | 9,34 | 6,04 | **4,39** |
| 7.490 | 16 | 188 | 24,6 | **4,69** |

Comparativa de fidelidad y memoria (210 preguntas sobre textos cortos inventados en sueco):

| Métrica | PyTorch | llama.cpp | Loom |
|---|---:|---:|---:|
| Misma respuesta principal que PyTorch | – | 210 de 210 | 210 de 210 |
| Diferencia de probabilidad, mediana / máximo | – | 0,0016 / 0,095 | 0,0012 / 0,152 |
| Memoria máxima de GPU, GiB | 22,0 | 10,8 | 10,5 |

Lecturas relevantes: la mayor parte de la diferencia proviene de cómo se lee el texto compartido (el montaje de llama.cpp lo leía una vez para un máximo de cuatro preguntas y el de PyTorch lo releía en cada pregunta); con una sola pregunta, Loom fue 1,4 veces más rápido que llama.cpp. PyTorch corrió sin los kernels opcionales `causal_conv1d` y `flash-linear-attention`, y en bf16, mientras que llama.cpp (v1.2.0, Vulkan) y Loom usaron el mismo fichero Q8_0. El autor remite a `BENCHMARKS.md` para los 15 casos completos, el número de ejecuciones y los ajustes. Las 210 preguntas demuestran que los motores coinciden, no que las respuestas sean correctas. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no se dispone de ellos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: memoria máxima de GPU de 10,5 GiB con Q8_0 en Loom y 10,8 GiB en llama.cpp; 22,0 GiB en PyTorch bf16. El equipo medido tenía 128 GB de memoria unificada.
- GPU: diseñado y medido solo en AMD Strix Halo (gfx1151). No hay pruebas en otras GPU.
- GPU de consumo: encaja en memoria en una iGPU Strix Halo con 128 GB; no se ha probado en GPU discreta de consumo como la RTX 4090.
- Espacio en disco: alrededor de 30 GB durante la conversión, de los cuales unos 10 GB son el resultado; unos 7 GB de memoria libre para convertir.
- Entorno: Linux con glibc 2.39 o superior (por ejemplo, Ubuntu 24.04), Python 3.11 o superior, git, y `hrx-loom[hf]==0.3.0` más `transformers`.
- Opciones de despliegue: `nimble_server.py` sobre Loom; llama.cpp v1.2.0 con Vulkan como alternativa; PyTorch con el código de referencia de Nimble. vLLM, Ollama y TGI no se mencionan.
- Arranque: Loom compila el código de GPU en cada inicio; en las pruebas el servidor estuvo listo en unos 4 segundos con los pesos ya en la caché de disco.
- Concurrencia: una petición cada vez, las demás esperan en cola; el servidor abandona y termina tras 120 segundos si algo se atasca.
- Compilación: el servidor escucha solo en localhost y no tiene autenticación.

## Comparativa con modelos similares

| Aspecto | Bespoke-Nimble-9B (Loom, Q8_0) | Bespoke-Nimble-9B (llama.cpp, Q8_0) | Bespoke-Nimble-9B (PyTorch, bf16) |
|---|---|---|---|
| Parámetros | 9B | 9B | 9B |
| Formato | GGUF Q8_0 | GGUF Q8_0 | Pesos originales en bf16 |
| Segmento de texto compartido | Hasta 16 preguntas | Hasta 4 preguntas | Una lectura por pregunta |
| Latencia, 1.930 tokens y 16 preguntas | 1,30 s | 6,79 s | 34,2 s |
| Latencia, 460 tokens y 1 pregunta | 0,29 s | 0,41 s | 0,51 s |
| Memoria máxima de GPU | 10,5 GiB | 10,8 GiB | 22,0 GiB |
| Licencia de este paquete | Apache 2.0 | Apache 2.0 | Apache 2.0 |

No se dispone de comparación con otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Carácter experimental: exclusivo para Loom 0.3.0 en Strix Halo (gfx1151); no se ha probado en otras GPU.
- El repositorio no contiene pesos: hay que descargar Bespoke-Nimble-9B y Qwen3.5-9B en revisiones exactas y ejecutar `convert.py`, que depende de un commit concreto de llama.cpp.
- Límites duros: 8.192 tokens por pregunta, 16 preguntas y 255 opciones por pregunta.
- Rendimiento medido con una sola petición a la vez; el comportamiento en paralelo no se ha medido.
- No se ha probado el uso continuado prolongado ni el comportamiento ante un cuelgue de la GPU; el servidor abandona a los 120 segundos y termina, por lo que conviene ejecutarlo bajo un supervisor que lo reinicie.
- El servidor no tiene autenticación y solo escucha en localhost; exponerlo a la red requiere intermediarios propios.
- La equivalencia con PyTorch se verificó con una diferencia máxima de probabilidad de 0,152, con 210 preguntas sobre textos cortos inventados en sueco; no se ha evaluado la corrección de las decisiones ni el comportamiento en otros idiomas.
- Riesgo de alucinación: no se ha medido en la información proporcionada; el modelo devuelve probabilidades sobre opciones fijas, no texto generado.
- Licencia del paquete Apache 2.0; no se especifican condiciones adicionales para las revisiones de los modelos base más allá de su licencia propia, que no se detalla en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/magnusgille/bespoke-nimble-9b-loom
- Modelo base: https://huggingface.co/bespokelabs/Bespoke-Nimble-9B
- Modelo base de Qwen3.5-9B (citado en el procedimiento de conversión): https://huggingface.co/Qwen/Qwen3.5-9B
- ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- llama.cpp (dependencia de la conversión): https://github.com/ggml-org/llama.cpp
