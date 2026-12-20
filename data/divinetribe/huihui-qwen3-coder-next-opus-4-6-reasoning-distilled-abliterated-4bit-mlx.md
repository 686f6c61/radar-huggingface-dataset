# divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx

## Resumen

`divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx` es una conversion a 4 bits en formato MLX del modelo `huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated`, un Qwen3-Coder-Next de 80B con arquitectura MoE (3B parametros activos) al que se le destilo razonamiento de Claude Opus 4.6 y que posteriormente fue sometido a un proceso de abliteration (eliminacion de direcciones de rechazo). El autor, divinetribe (Matt Macosko), lo publico para ejecucion local en Apple Silicon a traves de su proyecto Claude Code Local.

El propio autor ha marcado el modelo como **deprecated** y **do-not-use**: lo etiqueta explicitamente como "cautionary tale". Segun su model card, tras benchmarkearlo en junio de 2026 frente a un Qwen3-Coder-30B-A3B-Instruct estandar, el modelo fallo practicamente todas las pruebas, tanto en tareas one-shot como agenticas. El problema fundamental descrito es que un modelo de razonamiento destilado sobre un coder "no puede dejar de razonar lo suficiente para converger": sobre-genera, agota el presupuesto de tokens antes de terminar y, en modo agentico, no llega a invocar herramientas.

Su relevancia actual es, por tanto, negativa: sirve como caso documentado de por que conviene benchmarkear antes de adoptar un modelo por su reputacion o por el nombre. El autor recomienda usar en su lugar un coder estandar como `Qwen3-Coder-30B-A3B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Coder-Next), segun la model card |
| Parametros totales | 80B (segun la model card; no verificado de forma independiente) |
| Parametros activos | 3B (A3B MoE, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (4-bit); tamano del repo 44,9 GB |

## Arquitectura y entrenamiento

El modelo base es un Qwen3-Coder-Next de 80B con arquitectura Mixture-of-Experts y 3B parametros activos por token, segun la model card. Sobre esa base, el autor original (huihui-ai) aplico un proceso de destilacion de razonamiento procedente de Claude Opus 4.6, seguido de abliteration para eliminar direcciones de rechazo. La version publicada por divinetribe es una conversion a 4 bits en formato MLX, pensada para inferencia local en Apple Silicon mediante su servidor MLX nativo compatible con la API de Anthropic.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable es, en realidad, un anti-patron documentado: la combinacion de destilacion de razonamiento sobre un modelo coder produce un comportamiento degenerado en el que el modelo entra en bucles de planificacion y no converge a una respuesta final, agotando el presupuesto de tokens. El autor lo describe como "lo peor de ambos mundos".

## Capacidades

- Generacion de texto y codigo: teoricamente si, pero en las pruebas del autor no completo tareas basicas de programacion.
- Razonamiento: el modelo genera bloques de razonamiento extensos (etiquetas think), pero no los cierra a tiempo para producir la respuesta.
- Tool calling / function calling: en modo agentico el modelo no invoco ninguna herramienta en las pruebas realizadas.
- Agentes y razonamiento multi-paso: fallo documentado; el modelo narra lo que haria y declara "DONE" sin ejecutar acciones.
- Capacidades multilingues: no disponible.
- Capacidades especiales: etiquetas think de razonamiento; abliteration aplicada (sin direcciones de rechazo).

## Casos de uso

- **Ninguno recomendado en produccion**: el autor marca el modelo como deprecated y do-not-use tras fallar todas las pruebas realizadas.
- **Estudio de casos de fallo en destilacion de razonamiento**: util como ejemplo documentado de como la destilacion de razonamiento sobre un coder puede degradar la convergencia y el cumplimiento de tareas.
- **Investigacion sobre abliteration**: puede servir para analizar el efecto de eliminar direcciones de rechazo en modelos MoE de codigo, aunque no hay evaluaciones publicadas al respecto.
- **Referencia para pipelines de benchmark**: el conjunto de pruebas del autor (Asteroids, Snake, calculadora, reloj analogico, parser de expresiones, tarea agentica) puede reutilizarse como bateria de evaluacion para otros modelos locales.
- **Pruebas de infraestructura MLX**: la conversion 4-bit en MLX puede emplearse para validar servidores compatibles con la API de Anthropic en Apple Silicon, independientemente de la calidad del modelo.
- **Analisis de coste de tokens**: util para medir el impacto de modelos de razonamiento en el consumo de tokens y la latencia en tareas de codigo.

## Benchmarks y rendimiento

El autor publica una comparativa head-to-head frente a Qwen3-Coder-30B en Apple Silicon con MLX y los mismos prompts:

| Tarea | Qwen3-Coder-30B | Este modelo (80B reasoning) |
|---|---|---|
| Juego Asteroids (HTML one-shot) | Juego funcional | Monologo de planificacion, sin juego |
| Juego Snake | Correcto en 14 s | Correcto pero 8x mas lento y ~7x mas tokens |
| Calculadora | Limpio y completo | 56 KB, sin terminar por limite de tokens |
| Reloj analogico | Funcional | 56 KB, sin terminar por limite de tokens |
| Parser de expresiones (18 tests ocultos, sin `eval()`) | 16/18 | 0/18, sin codigo, solo bloque think sin cerrar |
| Tarea agentica (escribir codigo, ejecutar, corregir con herramientas) | Completada | 0 herramientas, 0 ficheros, solo "DONE" |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repo ocupa 44,9 GB en formato MLX 4-bit; en Apple Silicon unificada se necesitarian al menos ~45-50 GB de memoria unificada para cargarlo.
- **GPU recomendadas**: Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta); no esta pensado para CUDA.
- **Consumer GPU**: no cabe en GPUs consumer tipicas de 24 GB (RTX 4090) en esta cuantizacion de 4 bits, dado el tamano del repo.
- **Opciones de despliegue**: MLX en Apple Silicon; el autor lo integra en su servidor MLX compatible con la API de Anthropic (Claude Code Local). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta version.
- **Latencia y throughput**: el autor reporta que en Snake fue 8x mas lento y consumio ~7x mas tokens que el Qwen3-Coder-30B para el mismo resultado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (80B MoE A3B, 4-bit MLX) | 80B totales / 3B activos | no disponible | Fallo generalizado | Apache 2.0 | Hugging Face (deprecated) |
| Qwen3-Coder-30B-A3B-Instruct | 30B totales / 3B activos | no disponible | Gano todas las pruebas del autor | Apache 2.0 | Hugging Face |
| Qwen3-Coder-Next (base) | 80B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- **Modelo marcado como deprecated y do-not-use** por su propio autor; no debe emplearse en produccion.
- **Fallo de convergencia**: el modelo sobre-genera razonamiento y agota el presupuesto de tokens antes de completar la respuesta.
- **Fallo en modo agentico**: no invoca herramientas ni escribe ficheros; declara tareas completadas sin ejecutarlas.
- **Riesgo de alucinacion elevado**: en las pruebas produjo planes sin codigo y resultados vacios.
- **Abliteration**: se han eliminado direcciones de rechazo, lo que puede incrementar el riesgo de generar contenido inapropiado o no seguro.
- **Licencia Apache 2.0**: permite uso comercial segun la licencia, pero el autor desaconseja explicitamente su uso.
- **Solo MLX**: la cuantizacion 4-bit MLX limita el despliegue a Apple Silicon; no hay versiones GGUF o safetensors publicadas por este autor.
- **Idiomas y contexto**: no disponibles; no se puede garantizar soporte multilingue ni ventana de contexto concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated-4bit-mlx
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-Coder-Next-Opus-4.6-Reasoning-Distilled-abliterated
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- GitHub Sponsors del autor: https://github.com/sponsors/nicedreamzapp
- Software del autor: https://nicedreamzwholesale.com/software/
