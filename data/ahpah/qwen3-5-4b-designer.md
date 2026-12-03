# ahpah/Qwen3.5-4B-Designer

## Resumen

Qwen3.5-4B-Designer es una distribucion GGUF del modelo base saidutta69/Qwen3.5-4B-heretic, publicado por el usuario ahpah. No se trata de un modelo reentrenado: los pesos son byte a byte identicos al modelo base (426 tensores, cuantizacion Q5_K_M, SHA-256 del payload b9ce3170e5b43efa5ebc93055e91d5a9a7f85ed32b6d17196564b885bfa3a820). La aportacion real es una capa de "inteligencia en tiempo de inferencia" implementada como logica Jinja dentro de tokenizer.chat_template, que detecta peticiones de diseno web, escenas Three.js o juegos HTML5 y inyecta guias de conocimiento curadas en el prompt del sistema.

El modelo hereda del base las caracteristicas de la familia Qwen3.5 en tamano 4B, con 4.205.751.296 parametros totales, y anade 25 guias de conocimiento sobre sistemas de diseno, configuracion de Three.js (version 0.170.0 con importmap), fisica de juegos 2D/3D y patrones de juego arcade. Las peticiones no relacionadas con estos dominios no reciben ningun overhead, segun el autor.

Es relevante para desarrolladores que quieran generar prototipos frontend autocontenidos (landing pages, dashboards, escenas 3D, clones de Flappy Bird) en local sin depender de APIs externas, con un consumo de VRAM moderado (4.557 MiB en pico sobre una RTX 5070) y una licencia Apache 2.0. La capa heretic/abliterated del modelo base implica que se han removido los mecanismos de rechazo del modelo original, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), no disponible el detalle exacto |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | validado a 12.288 tokens en la configuracion de referencia; no se especifica el maximo nativo |
| Tipos de cuantizacion | Q5_K_M (unico publicado en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 4.205.751.296 parametros, cuantizado a Q5_K_M. No se ha realizado ningun entrenamiento ni ajuste fino sobre los pesos: el autor afirma explicitamente que los 426 tensores y sus bytes empaquetados son identicos al modelo base saidutta69/Qwen3.5-4B-heretic (revision fa5f2b7770ad98297f1cd15ff194150ba90182f7). El modelo base, a su vez, es una variante heretic/abliterated, es decir, con los comportamientos de rechazo suprimidos respecto al Qwen3.5 original.

La innovacion tecnica reside en la plantilla de chat Jinja: inspecciona la peticion del usuario y, si detecta intencion de diseno web, escena Three.js o juego HTML5, inyecta dinamicamente fragmentos de las 25 guias de conocimiento alojadas en el directorio knowledge/ del repo. Entre ellas se incluyen seis sistemas de estilo cohesivos (editorial/luxury, dark glass/cinematic, SaaS dashboard, playful/neobrutalist, bento showcase y minimal/swiss), configuracion moderna de Three.js con importmap (three@0.170.0), ACESFilmicToneMapping, SRGBColorSpace, PCFSoftShadowMap, iluminacion de tres puntos mas hemisferica, patrones de CanvasTexture e InstancedMesh, OrbitControls con damping y ResizeObserver, y patrones de juego arcade con bucle de paso fijo a 1/120 s, colision circulo-rectangulo y Web Audio. La capa se puede desactivar pasando chat_template_kwargs con designer_knowledge a false. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y finalizacion de instrucciones en el formato de chat de Qwen3.5.
- Generacion de paginas web autocontenidas (HTML/CSS/JS en un solo archivo) con seis sistemas de diseno inyectables.
- Generacion de escenas 3D con Three.js en modulos ES, incluyendo shaders, iluminacion y controles de orbita.
- Generacion de juegos HTML5 jugables tipo arcade (validado con un clon de Flappy Bird con 9 comprobaciones automaticas superadas).
- Generacion de juegos 3D con fisica y raycasting sobre Three.js.
- Capacidad de seguir un system prompt del llamador y de combinar herramientas (tools) con la capa de conocimiento, segun las comprobaciones de routing del autor.
- Soporte de contexto multi-turno con arrastre de contexto en peticiones de seguimiento.
- Capacidad de desactivar la capa de conocimiento por peticion para comparar con el modelo base.
- No se documentan capacidades de vision, audio ni tool calling nativo mas alla de lo que soporte el modelo base.

## Casos de uso

- Prototipado rapido de landing pages: el modelo genera un unico archivo HTML con paleta editorial calida, tipografia expresiva y controles interactivos (16 controles en la validacion "Kissa Roasters"), util para validar direcciones visuales antes de invertir en diseno.
- Generacion de dashboards SaaS: con el sistema de estilo SaaS Product Dashboard inyectado, produce layouts con grids responsive y componentes de producto sin depender de imagenes externas.
- Creacion de escenas 3D interactivas: genera codigo Three.js con importmap, tone mapping y OrbitControls, adecuado para demos de producto, dioramas o visualizaciones tecnicas en un solo archivo.
- Desarrollo de minijuegos web: el patron de bucle fijo a 1/120 s y la colision circulo-rectangulo permiten generar clones de arcade jugables (Flappy Bird validado) para prototipos de marketing o educacion.
- Generacion de juegos 3D con fisica: util para demos jugables con raycasting y controles de camara en navegador.
- Educacion y formacion frontend: las guias inyectadas sirven como material didactico implicito, mostrando patrones correctos de Three.js, accesibilidad y responsive sin imagenes rotas.
- Evaluacion comparativa de modelos: la posibilidad de activar o desactivar la capa permite medir el impacto de la ingenieria de prompt sobre la calidad del codigo generado.
- Despliegue local en estaciones de trabajo: con 4.557 MiB de VRAM en pico, es viable en portatiles con GPU consumer para iterar sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta validaciones funcionales cualitativas y automatizadas:

| Prueba | Resultado |
|---|---|
| Routing de plantilla Jinja (Flappy Bird, Three.js escena, Three.js juego 3D, diseno web, 6 estilos, overview multi-estilo, falso positivo con "three" en prosa, arrastre de contexto, system prompt + tools + toggle) | Todas superadas |
| Flappy Bird (Playwright headless Edge) | 9/9 comprobaciones superadas, cero errores en tiempo de ejecucion, cero peticiones externas |
| Diorama Three.js "Crystal Island" (Playwright SwiftShader WebGL) | 4/4 comprobaciones WebGL y responsive superadas |
| Landing "Kissa Roasters" con capa ON | Paleta #F6F2E9 / #1C1614, 16 controles interactivos, 23.856 caracteres de SVG/Canvas, cero imagenes rotas, cero overflow en 390x844 |
| Landing "Kissa Roasters" con capa OFF (base crudo) | Plantilla oscura basica, 7 controles, sin SVG/Canvas, 14.041 caracteres |

## Requisitos de hardware

- VRAM estimada: 4.557 MiB en pico medidos por el autor sobre RTX 5070 con 33/33 capas offloaded y contexto de 12.288 tokens; el archivo GGUF pesa 3,08 GB y el repo 3,1 GB.
- GPU recomendadas: RTX 5070 (validada), RTX 4090, A100 y H100 sin problema por tamano; cualquier GPU con 6 GB o mas de VRAM deberia bastar para Q5_K_M a contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 5070.
- Opciones de despliegue: llama.cpp (llama-server con --jinja obligatorio), llama-cpp-python; no se documenta soporte especifico de vLLM, TGI u Ollama en la informacion disponible.
- Comando de referencia: llama-server -m Qwen3.5-4B-Designer-Q5_K_M.gguf -c 12288 -ngl all --jinja --host 127.0.0.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-Designer (este) | 4.205.751.296 | validado a 12.288 | GGUF Q5_K_M | Apache 2.0 | Base Qwen3.5 4B + capa Jinja de diseno web/Three.js/juegos |
| saidutta69/Qwen3.5-4B-heretic | 4.205.751.296 | no disponible | safetensors (base) | Apache 2.0 (heredada) | Mismo base sin capa de conocimiento; sin rechazos |
| Qwen3.5 4B original (familia) | ~4B | no disponible | safetensors, GGUF | Apache 2.0 | Modelo generalista con alineamiento estandar |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante heretic/abliterated, el modelo base tiene suprimidos los mecanismos de rechazo; puede generar contenido que el Qwen3.5 original rechazaria y no es adecuado como asistente general sin moderacion externa.
- La capa de conocimiento es deteccion por plantilla Jinja, no aprendizaje: si la peticion no coincide con los patrones previstos, no se inyecta nada y la calidad cae al nivel del base.
- Riesgo de alucinacion en APIs de Three.js y en detalles de CSS/JS, especialmente fuera de los patrones cubiertos por las guias.
- El contexto maximo nativo no esta documentado; la validacion se limita a 12.288 tokens.
- Idiomas soportados no disponibles; las guias y validaciones estan en ingles.
- La licencia Apache 2.0 se hereda del base, pero el uso comercial de una variante abliterated puede tener implicaciones legales y reputacionales que conviene revisar con asesoria legal.
- El autor no publica benchmarks estandar, por lo que la evaluacion de calidad general del modelo base queda fuera del alcance de esta ficha.
- El tag endpoints_compatible sugiere compatibilidad con la API de endpoints, pero no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahpah/Qwen3.5-4B-Designer
- Descarga directa del GGUF: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/resolve/main/Qwen3.5-4B-Designer-Q5_K_M.gguf
- Directorio de guias de conocimiento: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/tree/main/knowledge
- Modelo base: https://huggingface.co/saidutta69/Qwen3.5-4B-heretic
- Script de reproduccion embed_knowledge.py: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/embed_knowledge.py
- Script de evaluacion evaluate.py: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/evaluate.py
- Resultados de validacion: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/validation/results.json
- Informe de embeddings: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/validation/embedding-report.json
- Aviso legal: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/NOTICE
- Licencia: https://huggingface.co/ahpah/Qwen3.5-4B-Designer/blob/main/LICENSE
