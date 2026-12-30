# chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2

## Resumen

`Qwen4-35B-A3B-LoRA-extracted-from-Clef-2` es un adaptador LoRA publicado por el usuario de la comunidad `chris-lee-mc` sobre el modelo base `Qwen/Qwen4-35B-A3B` (un modelo de mezcla de expertos de Qwen, el equipo de Alibaba Cloud). El adaptador no ha sido entrenado por el autor del repositorio: extrae y separa los pesos de decisión de Clef 2, el modelo de Cloudflare publicado el 11 de diciembre de 2026, para poder aplicarlos como adaptador sobre el Qwen 4 base.

El objetivo es dotar al modelo base de un "modo de decisión" rápido: responde a preguntas binarias o de opción múltiple en una sola pasada, devolviendo una probabilidad por cada opción. De este modo un sistema puede resolver con una pasada rápida los casos claros y reservar el razonamiento paso a paso (etiquetas think) para la minoría de casos en los que el adaptador muestra incertidumbre, sin cargar dos modelos en memoria.

El repositorio ocupa 16,4 GB e incluye dos variantes del adaptador (una pequeña de 0,58 GB y una completa de 4,3 GB), la cabeza de decisión de Cloudflare (0,22 GB), archivos PEFT y archivos para llama.cpp/GGUF. Es una extracción no oficial, no respaldada ni revisada por Cloudflare ni por Alibaba Cloud, publicada bajo licencia Apache 2.0 y con 780 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer de mezcla de expertos (MoE) Qwen4-35B-A3B; pipeline image-text-to-text |
| Parametros totales | Modelo base Qwen4-35B-A3B (no se detalla el recuento verificado); adaptador pequeño 0,58 GB, adaptador completo 4,3 GB, cabeza de decisión 0,22 GB |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base; no disponible el detalle oficial en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Archivos GGUF con soporte cuantizado Q8_0 (desde 0,4 GB en la página GGUF); base recomendada de 4 bits (Qwen4-35B-A3B-oQ4e-mtp de mlx-community) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX y PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino un adaptador LoRA extraído de Clef 2 (Cloudflare) y acoplado al modelo base Qwen4-35B-A3B. La relación declarada es `base_model_relation: adapter`, con la librería `mlx` como objetivo principal y soporte adicional para PEFT y llama.cpp. El adaptador se activa por petición: con el adaptador desactivado el modelo se comporta como el Qwen 4 base (chat, escritura y razonamiento con etiquetas think), y con el adaptador activado realiza una única pasada de decisión que devuelve una probabilidad por opción.

El autor no ha entrenado nada: el trabajo consiste en separar los pesos de decisión de Clef 2 del resto del modelo para poder reutilizarlos sobre una única instancia de Qwen 4 en memoria. La metodología de entrenamiento de Clef 2 (datos, número de tokens, uso de RLHF o DPO) no se detalla en la información proporcionada. El repositorio incluye un script `escalate.py` que implementa la estrategia de escalado: usar la decisión rápida del adaptador y, cuando la probabilidad cae por debajo de un umbral configurable (`--cutoff`), recurrir al razonamiento con etiquetas think.

## Capacidades

- Decisión binaria y de opción múltiple en una sola pasada, con probabilidad asociada a cada opción.
- Clasificación rápida de mensajes y preguntas (por ejemplo, enrutado a equipos de soporte o comprobación de estados).
- Evaluación de capturas de pantalla como texto e imagen (pipeline image-text-to-text): juzgar si un paso funcionó o si un plan está desactualizado.
- Conmutación por petición entre modo decisión y modo chat/razonamiento sin recargar el modelo.
- Escalado automático a razonamiento paso a paso (etiquetas think) cuando el adaptador está poco seguro.
- Conservación íntegra de las capacidades del Qwen 4 base cuando el adaptador está desactivado (chat, escritura, pensamiento).
- Soporte de tool calling y de agentes: no disponible de forma explícita en la información proporcionada para el adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutado de tickets de soporte: el adaptador elige en una pasada a qué equipo corresponde cada mensaje y devuelve la probabilidad de cada opción; los tickets con baja confianza se escalan al razonamiento completo del mismo modelo sin cargar una segunda instancia.
- Detección de incidentes: responder "¿hay un servicio caído?" con una probabilidad por opción y umbral configurable, reservando el análisis detallado para los casos dudosos.
- Validación de facturas y documentos: comprobaciones binarias como "¿está vencida?" o "¿el total supera 1.000 USD?" en una sola pasada (en el ejemplo del autor, 0,98 y 0,96 de probabilidad).
- Agentes con verificación de pasos: evaluar sobre capturas de pantalla si una acción funcionó o si el plan ha quedado obsoleto antes de continuar la ejecución, con un coste de 0,47 s frente a unos 2 s de razonamiento.
- Automatización de flujos de trabajo con escalado condicional: el script `escalate.py` decide con el umbral `--cutoff` cuándo delegar al modo think, útil en pipelines donde el coste de latencia importa.
- Asistentes de chat que alternan conversación y decisión: con 12 chats y 12 decisiones alternadas en un mismo modelo, las respuestas de chat fueron idénticas a las de un modelo sin adaptador.
- Despliegue en Apple silicon: el modo MLX permite mantener un único Qwen 4 de 4 bits en memoria (unos 40 GiB libres) para ambos trabajos.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Texto, 900 preguntas públicas | 91,0 % correctas (adaptador pequeño) | Frente a 91,6 % del adaptador completo (4,3 GB) |
| Texto, 600 preguntas públicas | 85,8 % correctas (solo adaptador completo) | Qwen con razonamiento en todas las preguntas: 85,3 % |
| Texto, 600 preguntas públicas, escalado | 86,3 % correctas | Razonamiento solo en el 22,5 % de menor confianza; el autor indica que no se demuestra ganancia de precisión |
| Capturas de pantalla, 80 pantallas dibujadas | Acierto completo en "¿funcionó el paso?" y "¿está obsoleto el plan?" | 0,47 s frente a unos 2 s de razonamiento |
| Capturas de pantalla, juzgar un clic por coordenadas | 29 de 40 correctas | Limitación señalada por el autor |
| Conmutación de modo | 12 de 12 chats idénticos; mismas elecciones y probabilidades en decisiones | MLX: menos de 1 ms de conmutación y 0,5 / 3,9 GiB extra; llama.cpp con parche: unos 10 ms y 0,6 / 2,5 GiB extra |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria: alrededor de 40 GiB de memoria libre en Apple silicon para el modelo base de 4 bits (unos 35 GB) junto con el adaptador; unos 36 GB de disco para la descarga completa.
- Adaptador pequeño: 0,58 GB de pesos y 0,5 GiB extra en MLX (0,6 GiB en llama.cpp) al activarlo.
- Adaptador completo: 4,3 GB de pesos y 3,9 GiB extra en MLX (2,5 GiB en llama.cpp).
- Cabeza de decisión obligatoria: 0,22 GB, incluida en el repositorio.
- GPU recomendadas: el autor solo reporta pruebas en un Mac de Apple silicon de gama alta; no hay datos de A100, H100 ni RTX 4090 en la información proporcionada.
- Opciones de despliegue: MLX (probado con mlx 0.32.5, torch 2.15.0 y transformers 5.27.1) y llama.cpp con el parche del autor (archivos GGUF en la página enlazada); los archivos PEFT están incluidos pero solo parcialmente probados.
- Latencia: decisión sobre capturas en 0,47 s; razonamiento de 993 tokens en 21,74 s en el ejemplo del autor.
- vLLM, Ollama y TGI: no disponibles o no probados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano del adaptador | Decision en una pasada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LoRA-extracted-from-Clef-2 (este) | 0,58 GB / 4,3 GB | Si, con probabilidades | Apache 2.0 | Hugging Face (extracción no oficial) |
| Clef 2 (Cloudflare) | No disponible | Si | No disponible | Hugging Face / Cloudflare Workers AI |
| Qwen4-35B-A3B (base) | No aplica | No; razonamiento con etiquetas think | No disponible en la información | Hugging Face |
| Adaptador GGUF Qwen4-35B-A3B-Clef-2-LoRA-GGUF | Desde 0,4 GB (Q8_0) | Si, con probabilidades | Apache 2.0 | Hugging Face (del mismo autor) |

## Limitaciones y advertencias

- Extracción no oficial: no está hecha, respaldada, patrocinada ni revisada por Cloudflare ni por Alibaba Cloud; el autor no ha entrenado nada.
- El autor declara que no se demuestra ganancia de precisión con el escalado: 85,8 % frente a 86,3 % y 85,3 % en las pruebas de texto.
- Limitación visual: solo 29 de 40 clics juzgados correctamente por sus coordenadas en las 80 pantallas dibujadas.
- Las comprobaciones de conmutación son pequeñas: seis prompts de chat y diez preguntas en una sola Mac, con un base de 4 bits por motor; los chats se generaron a temperatura 0 y truncados a 128 tokens, por lo que las respuestas largas y el razonamiento extenso no se cubrieron.
- PEFT incluido pero solo parcialmente probado; en llama.cpp se requiere un parche del autor y una decisión espera a que termine un chat en ejecución.
- Idiomas soportados y contexto: no disponibles, por lo que no se puede garantizar su comportamiento en castellano ni con ventanas largas sin validación.
- Riesgo de alucinación: inherente al modelo base y a la cabeza de decisión; las probabilidades del adaptador no constituyen una calibración verificada públicamente.
- En el ejemplo de rota de soporte, el adaptador eligió a la persona equivocada (probabilidad 0,31) y solo el razonamiento corrigió la respuesta con 21,74 s de latencia, lo que ilustra el coste del fallback.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2
- Archivos GGUF: https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF
- Modelo de Cloudflare Clef 2: https://huggingface.co/Cloudflare/clef-2
- Anuncio de Clef 2 en Cloudflare: https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base MLX de 4 bits usada en las pruebas: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
