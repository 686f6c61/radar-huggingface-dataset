# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

Este repositorio contiene una conversión a MLX de 4 bits del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80.000 millones de parámetros en arquitectura MoE con 3.000 millones de parámetros activos, al que se le ha destilado el razonamiento de Claude Opus 4.6 y posteriormente se ha sometido a un proceso de abliteration. El autor del repo, divinetribe, lo publica explícitamente marcado como obsoleto y desaconseja su uso tras someterlo a una batería de pruebas en junio de 2026.

El modelo es relevante no por su calidad, sino como caso documentado de fallo: la combinación de un modelo de razonamiento destilado sobre un modelo de código produce un comportamiento degenerado. En tareas de un solo tiro sobre-genera hasta agotar el presupuesto de tokens sin producir la respuesta, y en modo agéntico no invoca herramientas ni escribe ficheros, limitándose a narrar lo que haría y declarar el trabajo terminado.

La model card incluye un benchmark comparativo frente a Qwen3-Coder-30B en el que el modelo de 80B pierde en todas las pruebas, incluyendo velocidad, finalización y tareas de razonamiento. El autor recomienda usar cualquier coder estándar en su lugar, como `Qwen3-Coder-30B-A3B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Next), con razonamiento destilado y abliteration |
| Parametros totales | 79.674.388.992 (~80B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |
| Tamano del repo | 44,9 GB |
| Estado | Deprecated / do-not-use (segun el autor) |
| Descargas | 524 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3-Next en configuracion MoE con aproximadamente 80.000 millones de parametros totales y 3.000 millones activos por token. Sobre esa base, el autor original (huihui-ai) aplico un proceso de destilacion del razonamiento de Claude Opus 4.6, seguido de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones). Posteriormente, divinetribe realizo la conversion a MLX en cuantizacion de 4 bits para ejecucion en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de destilacion ni los detalles del proceso de alineacion (RLHF/DPO). La model card no documenta ninguna innovacion tecnica adicional mas alla de la propia destilacion y la cuantizacion MLX.

## Capacidades

- Generacion de texto y razonamiento: teoricamente soporta modo de razonamiento con etiquetas think, aunque en la practica el autor documenta que no converge.
- Generacion de codigo: falla en tareas de un solo tiro por sobre-generacion y agotamiento del presupuesto de tokens.
- Tool calling / function calling: teoricamente soportado, pero en pruebas agenticas el modelo invoco cero herramientas.
- Razonamiento multi-paso y agentes: no funcional segun el benchmark del autor; el modelo narra acciones sin ejecutarlas.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: modo de razonamiento destilado de Opus 4.6 (segun el autor original), sin verificacion independiente disponible.

## Casos de uso

- Ejemplo documentado de fallo en produccion: util como referencia de por que conviene hacer benchmark antes de adoptar un modelo por su reputacion o nombre. El autor lo publica precisamente con ese proposito.
- Estudio de degeneracion por destilacion de razonamiento sobre modelos de codigo: investigacion sobre como la destilacion de cadenas de pensamiento largas puede degradar la capacidad de convergencia en tareas de generacion de codigo.
- Analisis de abliteration: caso de estudio sobre el impacto de la abliteration en el comportamiento de modelos de codigo.
- Pruebas de infraestructura MLX: validacion de pipelines de conversion y cuantizacion a 4 bits en Apple Silicon con modelos de ~80B.
- Comparativa de eficiencia MoE: medicion de throughput y latencia de un MoE A3B en hardware consumer frente a alternativas densas.
- Docencia y formacion: ejemplo practico de evaluacion de modelos y de la importancia de medir finalizacion de tareas, no solo calidad del texto generado.

No se recomienda su uso en produccion para ninguna tarea de codigo, atencion al cliente, agentes o generacion de contenido.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparando contra Qwen3-Coder-30B en Apple Silicon con MLX y los mismos prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | Juego funcional | Monologo de planificacion, sin juego |
| Juego Snake | Funcional en 14 s | Funcional pero 8x mas lento y ~7x mas tokens |
| Calculadora | Limpio y completo | 56 KB y agota el limite de tokens sin terminar |
| Reloj analogico | Funcional | 56 KB y agota el limite de tokens sin terminar |
| Parser de expresiones (18 tests ocultos, sin eval) | 16/18 | 0/18, sin codigo generado (bloque think sin cerrar) |
| Tarea agentica (escribir, ejecutar, corregir con herramientas) | Completada | Cero herramientas, cero ficheros, solo "DONE" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 44,9 GB en cuantizacion de 4 bits. En Apple Silicon se ejecuta mediante memoria unificada, por lo que se necesita un equipo con al menos ~48 GB de memoria unificada para cargarlo con holgura.
- GPU recomendadas: el formato es MLX, por lo que esta pensado para Apple Silicon (M-series). No es directamente compatible con CUDA sin reconversion.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada. En GPUs NVIDIA consumer (24 GB) no cabe en 4 bits sin offloading.
- Opciones de despliegue: MLX (formato nativo), servidor MLX-native compatible con la API de Anthropic del proyecto Claude Code Local. Para vLLM, llama.cpp, Ollama o TGI seria necesaria una conversion previa a otro formato.
- Latencia y throughput: el autor reporta que es aproximadamente 8 veces mas lento que Qwen3-Coder-30B en la tarea Snake y consume ~7 veces mas tokens para el mismo resultado. No se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (80B reasoning distilled) | ~80B | 3B | no disponible | 0/18 en parser, fallo en tareas agenticas | Apache 2.0 | Hugging Face (deprecated) |
| Qwen3-Coder-30B-A3B-Instruct | ~30B | 3B | no disponible | 16/18 en parser, tareas agenticas completadas | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen3-Coder-Next (base sin destilar) | ~80B | 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

El autor recomienda explicitamente Qwen3-Coder-30B-A3B-Instruct como alternativa. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto y "do-not-use" por su propio autor. No debe emplearse en produccion.
- Falla en tareas de codigo de un solo tiro por sobre-generacion y agotamiento del presupuesto de tokens antes de finalizar la respuesta.
- Falla en modo agentico: no invoca herramientas, no escribe ficheros y declara el trabajo terminado sin ejecutarlo.
- La combinacion de destilacion de razonamiento sobre un coder produce un modelo que no converge, segun el analisis del autor.
- La abliteration puede afectar a la seguridad y al comportamiento del modelo; no hay evaluacion independiente disponible.
- Riesgo elevado de alucinacion en la narracion de acciones (dice "DONE" sin haber hecho nada).
- Licencia Apache 2.0 permite uso comercial, pero el estado deprecated y el fallo funcional lo desaconsejan en cualquier escenario.
- Idiomas y contexto no documentados.
- Requiere hardware Apple Silicon con ~48 GB de memoria unificada; el formato MLX limita su portabilidad.
- El propio autor advierte que lo publico por reputacion sin benchmark previo, y lo mantiene solo como ejemplo de lo que no hay que hacer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo original (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
