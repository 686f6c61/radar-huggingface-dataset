# ahpah/Qwen3.5-4B-Designer-v2

## Resumen

Qwen3.5-4B-Designer-v2 es un modelo derivado de Qwen3.5-4B, publicado por el usuario ahpah en Hugging Face. No se trata de un modelo entrenado desde cero ni de un fine-tuning: es una cuantizacion Q5_K_M (3,08 GB) del modelo saidutta69/Qwen3.5-4B-heretic a la que se le ha anadido una capa de logica en tiempo de inferencia embebida en el `tokenizer.chat_template`. Los pesos son byte-identicos a los del modelo base; toda la "inteligencia" adicional reside en la plantilla Jinja y en una coleccion de 28 guias de conocimiento empaquetadas en el repositorio.

La especialidad declarada es la generacion de codigo frontend: diseno web, escenas 3D con Three.js y juegos HTML5 en Canvas 2D. La version v2 separa las invariantes de motor (fisica de paso fijo, gestion de `localStorage` con `try/catch`, `importmap` moderno de Three.js, DOM accesible y responsive) de los ejes creativos, de modo que el modelo genere variaciones propias en lugar de clonar plantillas de referencia. Incluye logica especifica para derivar gravedad, impulsos, obstaculos moviles, shaders GLSL y paletas coherentes con el dominio solicitado.

El modelo base hereda las caracteristicas de la familia Qwen3.5 (arquitectura transformer densa de aproximadamente 4.200 millones de parametros) y la variante "heretic", que segun la nomenclatura habitual de ese tipo de modelos implica un proceso de ablacion de rechazos o "abliterated". La licencia es Apache 2.0 y el unico formato publicado es GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 262.144 tokens segun notas del autor; validado a 12.288 y recomendado 16.384-32.768 en GPUs de 12 GB |
| Tipos de cuantizacion | Q5_K_M (unico publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (426 tensores, payload SHA-256 `b9ce3170e5b43efa5ebc93055e91d5a9a7f85ed32b6d17196564b885bfa3a820`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros. El autor no ha entrenado ni modificado pesos: los 426 tensores y los bytes empaquetados son identicos al modelo saidutta69/Qwen3.5-4B-heretic en la revision `fa5f2b7770ad98297f1cd15ff194150ba90182f7`. Por tanto, no hay datos de entrenamiento nuevos, ni RLHF, ni DPO asociados a esta publicacion; cualquier informacion sobre el corpus original corresponde al modelo Qwen3.5-4B de partida y no se detalla en la model card.

La innovacion tecnica es una capa de "variacion y composicion" en tiempo de inferencia implementada dentro de la plantilla de chat Jinja. Esta capa enruta la peticion del usuario hacia una de varias guias de conocimiento (`design-logic.md`, `threejs-logic.md`, `game-logic.md`, entre otras hasta 28) y combina invariantes de motor fijos con ejes creativos variables. Las invariantes incluyen actualizaciones de fisica a paso fijo de `1/120` s, estados `ready`/`playing`/`paused`/`ended`, funcion `window.gameSnapshot()`, uso de `importmap` con `three@0.170.0` y `ResizeObserver`. La capa se puede desactivar pasando `"chat_template_kwargs": {"designer_knowledge": false}` para obtener el comportamiento del modelo base.

## Capacidades

- Generacion de codigo frontend completo: paginas HTML/CSS/JS con tipografia, tokens de color y widgets interactivos derivados del dominio solicitado.
- Creacion de escenas 3D con Three.js: shaders GLSL personalizados, terrenos con desplazamiento de vertices, jerarquias `THREE.Group`, `InstancedMesh` para particulas y controles HUD.
- Generacion de juegos HTML5 en Canvas 2D con fisica de paso fijo, obstaculos moviles, coleccionables, sintesis de audio con Web Audio API y estados de juego bien definidos.
- Variacion creativa sobre plantillas: produce resultados distintos (por ejemplo "Cyber Flap" o "Volcanic Island") en lugar de clonar un unico ejemplo de referencia.
- Diseno web responsive y accesible, con verificacion de ausencia de imagenes externas rotas y de desbordamiento horizontal en movil (`390x844`).
- Soporte de tool calling y de prompt de sistema, segun las pruebas de enrutamiento declaradas por el autor.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp mediante `llama-server --jinja`.
- Capacidades generales de generacion de texto y conversacion heredadas del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas) no documentadas de forma especifica en la model card.

## Casos de uso

- Prototipado rapido de landing pages: el modelo genera una pagina completa con tipografia, paleta y widgets coherentes con el dominio (por ejemplo una tienda de vinilos neobrutalista) sin necesidad de plantillas externas, gracias a la guia `design-logic.md`.
- Generacion de minijuegos jugables para demos o formacion: produce un Flappy Bird o variantes con fisica de paso fijo y estados de juego, validado con 9/9 comprobaciones automaticas en Playwright, lo que permite usarlo en pipelines de generacion de contenido interactivo.
- Creacion de escenas 3D educativas o de marketing: la guia `threejs-logic.md` permite sintetizar islas procedurales, shaders de lava o particulas con controles HUD, adecuado para demostraciones WebGL sin escribir el codigo desde cero.
- Asistente de diseno en local para desarrolladores: al ser un GGUF Q5_K_M de 3,08 GB, cabe en GPUs de consumo y permite iterar sobre variaciones de diseno sin enviar prompts a la nube.
- Generacion de componentes frontend con restricciones de accesibilidad: las invariantes incluyen DOM accesible y responsive, util para equipos que necesitan cumplir requisitos basicos sin revision manual exhaustiva.
- Pruebas A/B de variaciones creativas: al separar invariantes de ejes creativos, se pueden generar multiples variantes de un mismo juego o pagina manteniendo el motor estable, lo que facilita comparar estilos.
- Integracion en herramientas de desarrollo con tool calling: el soporte de prompt de sistema y herramientas permite conectarlo a un editor o a un agente que solicite la generacion de artefactos HTML/JS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta validaciones funcionales: 9/9 comprobaciones de gameplay para el Flappy Bird clasico, 9/9 para la variante "Cyber Flap", 4/4 comprobaciones WebGL y responsive para "Volcanic Island", y ausencia de errores, imagenes rotas y desbordamiento en "Groove Vault" (16 controles interactivos, escritorio y movil `390x844`). En hardware, se reporta una RTX 5070 con 33/33 capas offloaded a GPU, contexto de 12.288 y pico de VRAM de 4.342 MiB.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4.342 MiB de pico con contexto de 12.288 en una RTX 5070 segun el autor; el archivo GGUF ocupa 3,08 GB.
- GPU recomendadas: RTX 5070 como referencia validada; cualquier GPU con al menos 6-8 GB de VRAM deberia poder ejecutar el modelo con contexto moderado. Para contexto completo de 262.144 tokens se requiere mucha mas memoria por el KV cache.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con contexto de 16.384-32.768. El autor advierte que en GPUs de 12 GB se fije el contexto manualmente en `16384` o `32768` en lugar de Auto/262K para evitar que el KV cache desborde a PCIe.
- Opciones de despliegue: `llama-server` con `--jinja` y `-ngl all`, llama.cpp, y cualquier runtime compatible con GGUF (Ollama, Unsloth Desktop). Tambien se declara compatible con endpoints.
- Latencia y throughput: no disponibles de forma numerica; el autor solo reporta que la validacion se ejecuto en headless Microsoft Edge con Playwright.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ahpah/Qwen3.5-4B-Designer-v2 | 4,2 B | hasta 262.144 (validado 12.288) | GGUF Q5_K_M | Apache 2.0 | Frontend, Three.js, juegos HTML5 con capa de conocimiento |
| saidutta69/Qwen3.5-4B-heretic | 4,2 B | no disponible | no disponible | no disponible | Modelo base sin capa de diseno |
| Qwen3.5-4B (original) | 4,2 B | no disponible | safetensors, GGUF | no disponible | Modelo generalista de la familia Qwen |

La comparativa con alternativas fuera de la familia Qwen no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la capa de plantilla de chat y las guias de conocimiento, no los pesos.

## Limitaciones y advertencias

- Los pesos son identicos al modelo base "heretic/abliterated": las capacidades reales de razonamiento y conocimientos generales son las de Qwen3.5-4B, no las de un modelo especializado entrenado.
- La mejora en diseno web y juegos depende exclusivamente de la plantilla Jinja; si se desactiva `designer_knowledge` o se usa un runtime que no procese la plantilla, el comportamiento vuelve al del modelo base.
- Riesgo de alucinacion en APIs y sintaxis: aunque las invariantes fijan versiones como `three@0.170.0`, el modelo puede generar llamadas inexistentes o incompatibles fuera de las guias cubiertas.
- La variante "heretic" implica un proceso de ablacion de rechazos que puede reducir las salvaguardas del modelo base; no se detallan los sesgos resultantes.
- Idiomas soportados no documentados; la validacion se realizo en ingles y no hay evidencia de calidad en castellano.
- El contexto maximo declarado (262.144) no es practico en GPUs de consumo; el autor recomienda limitarlo a 16.384-32.768 en tarjetas de 12 GB.
- Solo se publica una cuantizacion Q5_K_M; no hay versiones Q4, Q8 ni safetensors en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara "no disponible" su licencia en la informacion proporcionada, lo que conviene verificar antes de un despliegue en produccion.
- Las validaciones son funcionales (Playwright, SwiftShader) y no incluyen benchmarks estandar de razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2
- Descarga directa del GGUF: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/resolve/main/Qwen3.5-4B-Designer-v2-Q5_K_M.gguf
- Guias de conocimiento (28 archivos): https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/tree/main/knowledge
- Modelo base: https://huggingface.co/saidutta69/Qwen3.5-4B-heretic
- Resultados de validacion: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/validation/results.json
- Informe de embeddings: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/validation/embedding-report.json
- Script de reproduccion: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/embed_knowledge.py
- Script de evaluacion: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/evaluate.py
- Aviso legal: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/NOTICE
- Licencia: https://huggingface.co/ahpah/Qwen3.5-4B-Designer-v2/blob/main/LICENSE
