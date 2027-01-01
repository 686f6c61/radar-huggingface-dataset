# AdrianTrill/skyprompt-0.6b

## Resumen

SkyPrompt 0.6B es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Alibaba, desarrollado por AdrianTrill, especializado en una única tarea: generar "recetas" estructuradas en texto que describen figuras para un espectáculo de drones nocturno. A partir de una petición en lenguaje natural (por ejemplo, "un pirata alimentando a su loro"), el modelo produce una descripción en una frase y una secuencia de líneas de receta que después interpreta la aplicación web SkyPrompt para dibujar la escena con 2.000 drones simulados en el navegador.

El modelo se distribuye en formato cuantizado a 4 bits preparado específicamente para WebLLM y WebGPU (con soporte de `shader-f16`), con un tamaño de 335 MB y un `model.wasm` sin modificar procedente de las librerías de MLC para Qwen3-0.6B. El repositorio ocupa 0,4 GB. Solo se entrenaron las 14 capas superiores de las 28 del modelo base.

Es relevante como ejemplo de ajuste fino extremadamente pequeño y especializado, entrenado íntegramente en un MacBook con chip M4, con una evaluación objetiva mediante un modelo de visión independiente que intenta reconocer los dibujos generados a partir de los drones. El modelo está diseñado para ejecutarse localmente en el navegador a través de WebGPU, sin necesidad de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino de las 14 capas superiores de 28; cuantizado a 4 bits para WebLLM/WebGPU |
| Parametros totales | No disponible explícitamente; el modelo base Qwen3-0.6B tiene ~0,6b (596M) parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits por número (formato WebLLM), 335 MB; requiere `shader-f16` |
| Idiomas soportados | en, ro, de, fr, es, it (según metadatos; el modelo solo genera el idioma de recetas propio de SkyPrompt) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato WebLLM (4 bits), con `model.wasm` de MLC; tamaño de repo 0,4 GB |

## Arquitectura y entrenamiento

SkyPrompt 0.6B parte de Qwen3-0.6B, un transformer decoder-only con 28 capas. El ajuste fino solo actualiza las 14 capas superiores, según indica la model card. El modelo se empaqueta en formato de 4 bits por número para WebLLM, que se ejecuta en el navegador vía WebGPU con soporte de `shader-f16`; el archivo `model.wasm` es el binario que publica MLC para Qwen3-0.6B, sin modificar.

El entrenamiento se realizó en dos fases: aproximadamente 40.000 pares pregunta-respuesta en dos horas sobre un MacBook con chip M4, seguidos de 25.000 pares adicionales en 85 minutos, centrados principalmente en comentarios o "remarks" como "hoy parece triste". El conjunto de datos deriva de 6.456 ejemplos escritos por un modelo de lenguaje grande y verificados visualmente revisando los dibujos resultantes. Los ejemplos, el lenguaje de recetas y el código de entrenamiento están disponibles en el repositorio de GitHub del proyecto. No se menciona el uso de RLHF o DPO. El modelo incorpora etiquetas think heredadas de Qwen3, aunque la model card no describe su uso.

## Capacidades

- Generación de recetas estructuradas de texto que describen figuras para espectáculos de drones, con una frase resumen seguida de líneas de composición (tipo de objeto, tamaño, posición, orientación, color y accesorios).
- Modificación de escenas existentes: el modelo entiende instrucciones del tipo "alguien lo convirtió en una rana" y produce una nueva receta a partir de un estado previo ("before") y uno nuevo ("now").
- Interpretación de comentarios sobre lo que hay en el cielo ("remarks"), como "hoy parece triste", con 18 de 24 comprendidos según la evaluación del autor.
- Capacidades multilingües declaradas en los metadatos (en, ro, de, fr, es, it), aunque orientadas a las peticiones de usuario dentro del dominio de recetas.
- No soporta, según la model card, ningún otro dominio ("solo conoce este único lenguaje de recetas, por lo que no sirve para nada más").
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso general.

## Casos de uso

- Diseño de figuras para espectáculos de drones en navegador: un usuario escribe una petición y el modelo genera la receta que SkyPrompt traduce a posiciones para 2.000 drones simulados, ejecutándose localmente vía WebGPU.
- Aplicaciones educativas de coreografía aérea: estudiantes o aficionados pueden iterar visualmente sobre formas (personajes, animales, objetos) sin infraestructura de servidor, solo con un navegador compatible con WebGPU y `shader-f16`.
- Prototipado rápido de escenas para espectáculos reales de drones: la receta generada sirve como borrador editable de la composición antes de llevarla a software de planificación profesional.
- Modificación interactiva de escenas: el modelo permite instrucciones del tipo "conviértelo en rana" o "hazlo más grande", útiles para demostraciones en vivo o talleres donde el público propone cambios.
- Demostración de inferencia LLM en el cliente: por su tamaño (335 MB en 4 bits) y formato WebLLM, sirve como caso de estudio de despliegue de LLM en navegador sin llamadas a API.
- Generación de variaciones con selección visual: en el flujo de SkyPrompt, un modelo de visión pequeño elige la mejor entre varias recetas generadas (función "second look"), aplicable a pipelines de generación con verificación visual.
- Aplicaciones creativas de arte generativo con drones: escenas temáticas (piratas, magos, animales) producidas a partir de descripciones cortas en cualquiera de los idiomas declarados.

## Benchmarks y rendimiento

La model card del autor reporta una evaluación ad hoc, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Evaluación | Resultado |
|---|---|
| Reconocimiento por modelo de visión independiente de 100 deseos nuevos (elección entre 10), con "second look" de SkyPrompt | 78 de 100 |
| Igual, solo con el primer intento (sin "second look") | 65 de 100 |
| Modelo base sin este entrenamiento | 2 de 100 |
| Comprensión de comentarios ("remarks") sobre lo que hay en el cielo | 18 de 24 |

No se han publicado resultados de benchmarks estándar en la información disponible. Los datos anteriores proceden de la evaluación descrita por el autor en su repositorio.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 335 MB en 4 bits; cabe en cualquier GPU con soporte de WebGPU y `shader-f16`, así como en GPUs de consumo y en gráficas integradas compatibles.
- GPU recomendadas: cualquier GPU compatible con WebGPU y `shader-f16` (incluidas GPUs integradas modernas y GPUs de consumo); no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de 335 MB en 4 bits.
- Opciones de despliegue: WebLLM (vía WebGPU en navegador), según el formato entregado; también puede convertirse a GGUF, aunque no está documentado en la información disponible.
- Latencia y throughput estimados: no disponible.
- El entrenamiento del modelo se realizó en un MacBook con chip M4, pero no se indican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyPrompt 0.6B | ~0,6b (14 de 28 capas entrenadas) | No disponible | Fine-tune de Qwen3-0.6B para recetas de dibujos con drones | Apache 2.0 | Hugging Face (formato WebLLM, 4 bits, 335 MB) |
| Qwen3-0.6B | ~0,6b | No disponible | LLM general pequeño | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-0.6B | ~0,6b | No disponible | Dominios variados | Apache 2.0 en su mayoría | Hugging Face |
| No disponible | - | - | - | - | - |

No se dispone de otras alternativas directamente comparables en la información proporcionada; el modelo es altamente especializado y no pretende competir en tareas generales.

## Limitaciones y advertencias

- El modelo solo conoce el lenguaje de recetas de SkyPrompt; fuera de ese dominio no es útil ("de no sirve para nada más", según la model card).
- Es bueno describiendo quién hace qué, con qué y dónde, pero "a menudo se equivoca en el aspecto de objetos raros".
- Riesgo de alucinación inherente a un modelo de 0,6b ajustado; la selección con el "second look" de un modelo de visión reduce errores (65 → 78 de 100), pero no los elimina.
- El filtro de contenido sexual y de odio se aplica en la página web antes de llegar al modelo; el modelo en sí mismo no tiene ese filtro, por lo que no debe exponerse sin moderación.
- Los idiomas declarados (en, ro, de, fr, es, it) se refieren a las peticiones dentro del dominio de recetas; no hay garantías de calidad multilingüe general.
- Longitud de contexto: no documentada; no debe asumirse capacidad para conversaciones largas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar avisos de atribución del modelo base (Qwen3-0.6B) y del fine-tune.
- Es un modelo recién publicado (0 descargas, 0 "likes" en el momento de la ficha), sin comunidad ni soporte contrastado; la evaluación es autocontenida y reportada por el autor.
- Reproducción y mantenimiento: el `model.wasm` proviene de las librerías de MLC para Qwen3-0.6B sin modificar; cambios en WebLLM o en el hardware compatible con `shader-f16` pueden afectar la ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/AdrianTrill/skyprompt-0.6b
- Aplicación web SkyPrompt: https://adriantrill.github.io/SkyPrompt/
- Repositorio de código y entrenamiento: https://github.com/AdrianTrill/SkyPrompt/tree/main/training
- Sección "How good is the AI": https://github.com/AdrianTrill/SkyPrompt#how-good-is-the-ai
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- WebLLM: https://github.com/mlc-ai/web-llm
- Librerías binarias MLC: https://github.com/mlc-ai/binary-mlc-llm-libs
