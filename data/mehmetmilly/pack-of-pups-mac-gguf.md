# mehmetmilly/Pack-of-Pups-Mac-GGUF

## Resumen

Pack-of-Pups-Mac-GGUF es una cuantización en formato GGUF del modelo Pack of Pups de LoyalAI, un modelo de mezcla de expertos (MoE) de 35B parámetros con pesos ternarios, construido sobre Qwen 4 35B-A3B. El repositorio, publicado por el usuario mehmetmilly, añade lo necesario para ejecutar el modelo localmente en Apple Silicon con aceleración por GPU (Metal), algo que hasta ahora no era posible: la release original de LoyalAI ocupa 112 GB en disco para vLLM y el parche GGUF de la comunidad solo incluía kernels para CUDA y x86.

La aportación técnica principal son los kernels Metal para el formato de expertos `PTQ1_S` (mat-vec, MoE mat-vec, mat-mat, MoE mat-mat y get_rows), un kernel NEON para el lado CPU (de modo que los expertos puedan residir en RAM o transmitirse desde el SSD) y el propio GGUF de 17,1 GB, que es un repack bit-exacto de los pesos originales. Incluye además un lanzador (`pups`) que selecciona el modo de memoria, sirve una API compatible con OpenAI y mantiene calientes las sesiones de agente, así como un modo opcional sin censura mediante ablación direccional en tiempo de ejecución.

El modelo está orientado a agentes con uso de herramientas (tool calling), generación de texto en inglés y ejecución local en Macs con chip de la serie M, con requisitos de memoria que van desde unos 3 GB de VRAM en modo de baja memoria hasta unos 12 GB en modo rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con pesos ternarios, basada en Qwen 4 35B-A3B |
| Parametros totales | 55.518.065.792 (~55,5B según metadatos del Hub; la model card indica 35B) |
| Parametros activos | 8 expertos de 256 por capa (el nombre "A3B" sugiere ~3B activos, dato no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propio `PTQ1_S` (expertos ternarios), atención y capas compartidas en 8 bits, tabla n-gram Engram de 4,4 GB en SSD |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,1 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con pesos ternarios: según la model card, cada capa usa 256 expertos de los cuales se activan 8, con una forma de experto de 2048→512. El GGUF ocupa 16 GB en disco, repartidos en 8,7 GB de expertos ternarios, 2,9 GB de atención y capas compartidas en 8 bits, y una tabla de búsqueda n-grama denominada Engram de 4,4 GB que permanece siempre en el SSD y se lee fila a fila. El modelo base es LoyalAI/Pack-of-Pups, construido sobre Qwen 4 35B-A3B.

La innovación técnica de este repositorio no está en el entrenamiento (no se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO), sino en la ejecución: kernels Metal para el formato `PTQ1_S` que permiten decodificación acelerada en Apple Silicon, un kernel NEON para CPU y una gestión de memoria por capas (40 capas en total) que decide cuántas mantienen sus expertos en la GPU. A nivel de kernel, el MoE mat-vec para la forma de experto del modelo (256 expertos, 8 usados, 2048→512) se ejecuta en 73 µs, y el MoE mat-mat alcanza 2,46 TFLOPS, por delante del kernel `PTQ1_0` ajustado del fork (1,87) y cerca de `Q4_0` (2,66).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento con niveles de esfuerzo configurables: el chat template acepta `reasoning_effort` con valores `off`, `low`, `high` y `xhigh` (etiquetas think), que deben acompañarse de `enable_thinking` coherente en `chat_template_kwargs`.
- Uso de herramientas (tool calling) mediante la plantilla Jinja de llama.cpp (`--jinja`); probado de extremo a extremo con el agente de programación Pi, que leyó un fichero con un bug, lo corrigió, lo ejecutó y confirmó la corrección.
- Soporte de agentes y razonamiento multi-paso, con checkpoints de contexto cada 1024 tokens para que una sesión nueva solo relea desde donde difiere (unos 1,1k tokens en lugar de 12k).
- Modo sin censura opcional (`pups start --uncensored`) mediante ablación direccional en tiempo de ejecución: se proyecta fuera la componente de rechazo en la salida de cada capa (`x ← x − u(uᵀx)`) sin tocar los pesos. El fichero `pups-uncensor.gguf` (321 KB) contiene una dirección unitaria por capa, obtenida como diferencia media de activaciones entre 14 prompts rechazados y 24 inocuos.
- Gestión de memoria configurable: modos `fast` (34 capas en GPU, ~12 GB libres), `auto` (según memoria libre al arrancar) y `low` (expertos mapeados en memoria desde el SSD, ~3 GB de GPU).
- Servidor compatible con OpenAI en `http://127.0.0.1:8088/v1` con modelo `pack-of-pups` (o `pack-of-pups-uncensored`), con arranque bajo demanda y suspensión tras 5 minutos de inactividad.

## Casos de uso

- Agente de programación local en Mac: el modelo puede leer ficheros, corregir bugs, ejecutar el código y verificar la corrección, integrándose con el agente Pi mediante tool calling y la plantilla Jinja. Los checkpoints de contexto cada 1024 tokens y el comando `pups warm` reducen el coste de releer prompts de sistema largos (~12k tokens) a unos 1,1k tokens por sesión.
- Asistente conversacional privado en Apple Silicon: con `pups install`, el modelo se sirve en local en `http://127.0.0.1:8088/v1` y cualquier cliente compatible con OpenAI puede usarlo sin enviar datos a la nube; el helper lo despierta al recibir un mensaje y lo duerme tras 5 minutos de inactividad.
- Automatización de tareas de escritura y edición de texto en equipos con poca memoria: en modo `low`, con los expertos en SSD y ~3 GB de GPU, el modelo mantiene velocidades de 4–8 tok/s de escritura y 50–235 tok/s de lectura de prompts, suficiente para tareas por lotes o asíncronas.
- Sesiones de agente de larga duración: los checkpoints de contexto y la caché en disco de `pups warm` permiten reanudar sesiones tras reinicios sin volver a procesar el prompt de sistema completo, útil en flujos de trabajo con instrucciones extensas y repetitivas.
- Evaluación de modelos ternarios MoE en investigación: el repositorio incluye los kernels Metal y NEON, los tests de kernel y el GGUF bit-exacto, lo que permite reproducir y medir el rendimiento de este formato de cuantización en hardware Apple sin necesidad de convertir los 45 GB de pesos originales.
- Despliegue de un modelo sin filtros de rechazo en entornos controlados: la opción `--uncensored` elimina la dirección de rechazo en tiempo de ejecución, útil para pruebas de robustez, red teaming o generación creativa con solicitudes en zona gris que el modelo base rechaza (por ejemplo, escribir un roast o preguntas sobre temas sensibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad y de kernel:

| Métrica | Valor |
|---|---|
| Escritura, modo expertos en GPU (MacBook Air M5, 16 GB) | 13 – 15 tok/s |
| Escritura, modo baja memoria (expertos en SSD) | 4 – 8 tok/s |
| Lectura de prompts, modo GPU | 80 – 140 tok/s |
| Lectura de prompts, modo baja memoria | 50 – 235 tok/s |
| Memoria GPU, modo GPU | ~11 GB |
| Memoria GPU, modo baja memoria | ~3 GB |
| Kernel Metal MoE mat-vec (256 expertos, 8 usados, 2048→512) | 73 µs |
| Kernel Metal MoE mat-mat | 2,46 TFLOPS (frente a 1,87 de `PTQ1_0` y 2,66 de `Q4_0`) |

Las mediciones se tomaron en un MacBook Air M5 con 16 GB y aplicaciones abiertas (con swapping activo); el autor indica que con más RAM libre o en chips Pro/Max los números deberían mejorar.

## Requisitos de hardware

- VRAM estimada: ~11 GB en modo GPU (34 de 40 capas con expertos en GPU) y ~3 GB en modo baja memoria (expertos mapeados desde el SSD).
- GPU recomendadas: Apple Silicon con Metal (series M); el autor ha medido en un MacBook Air M5 de 16 GB y espera mejores resultados en chips Pro/Max. No se mencionan GPU NVIDIA, aunque el modelo base original se ejecutaba en NVIDIA con vLLM.
- Cabe en GPU de consumo: sí, en Macs con chip de la serie M; el modo `low` funciona con ~3 GB de GPU y requiere unos 16 GB de disco para el GGUF.
- Opciones de despliegue: llama.cpp (fork de PrismML con el parche `PTQ1_S` de DogukanUrker y el parche Mac de este repo), lanzador `pups` (chat, code, start/stop, install, warm, uncensored, status) y API compatible con OpenAI en el puerto 8088.
- Latencia y throughput: 13–15 tok/s de decodificación en modo GPU y 4–8 tok/s en modo SSD en el equipo medido; prefill de 80–140 tok/s (GPU) o 50–235 tok/s (SSD).
- Almacenamiento: 17,1 GB de repo; el modelo ocupa 16 GB en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pack-of-Pups-Mac-GGUF (este repo) | ~55,5B totales (MoE ternario, 8/256 expertos) | No disponible | 13–15 tok/s en MacBook Air M5; sin benchmarks de calidad publicados | Apache 2.0 | GGUF para Apple Silicon vía llama.cpp |
| LoyalAI/Pack-of-Pups (base) | ~55,5B totales (MoE ternario) | No disponible | Requiere NVIDIA; 112 GB en disco para vLLM | Apache 2.0 | Pesos originales para vLLM |
| DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF | Mismo modelo base | No disponible | Solo kernels CUDA y x86 | Apache 2.0 | GGUF para CUDA/x86 |
| Modelos densos de ~30–35B en GGUF (referencia genérica) | ~30–35B | Variable | No comparable directamente | Variable | Amplia disponibilidad |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan comparar la calidad con modelos de otros autores.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de capacidades multilingües.
- No se han publicado benchmarks de calidad (razonamiento, código, matemáticas), por lo que el rendimiento real en tareas complejas es desconocido.
- Riesgo de alucinación no evaluado en la información disponible.
- La model card menciona que el modelo base rechaza muchas solicitudes inofensivas en zona gris; el modo `--uncensored` elimina esa dirección de rechazo en tiempo de ejecución, lo que puede aumentar la probabilidad de respuestas problemáticas y debe usarse con cautela en producción.
- El modo de baja memoria depende de leer los expertos desde el SSD, con velocidades de 4–8 tok/s de escritura; no es adecuado para aplicaciones interactivas con requisitos de latencia estrictos.
- El modelo ocupa 16 GB en disco y el modo rápido requiere ~12 GB de RAM libre; en equipos de 16 GB con aplicaciones abiertas macOS puede hacer swapping.
- El despliegue depende de un fork concreto de llama.cpp (PrismML) y de dos parches (el de DogukanUrker y el de este repo) fijados a un commit concreto; cambios en el fork pueden romper la build.
- La diferencia entre los 35B declarados en la model card y los ~55,5B de los metadatos del Hub no está explicada en la información disponible.
- Aunque la licencia es Apache 2.0, el modo sin censura y el uso de un modelo "abliterated" pueden tener implicaciones de responsabilidad en aplicaciones comerciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mehmetmilly/Pack-of-Pups-Mac-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Parche PTQ1_S de DogukanUrker: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Fork de llama.cpp de PrismML: https://github.com/PrismML-Eng/llama.cpp
- Agente Pi: https://github.com/earendil-works/pi
- Paper de ablación direccional: https://arxiv.org/abs/2406.11717
- Script de instalación: https://huggingface.co/mehmetmilly/Pack-of-Pups-Mac-GGUF/resolve/main/setup.sh
