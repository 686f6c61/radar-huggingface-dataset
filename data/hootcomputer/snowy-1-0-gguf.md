# hootcomputer/Snowy-1.0-GGUF

## Resumen

Snowy 1.0 es un modelo de vision-lenguaje multimodal disenado como agente de uso de ordenador (computer-use) y navegador (browser-use). Lo desarrolla hootcomputer y es el motor detras de Hoot, un asistente personal que ejecuta tareas directamente en el equipo del usuario. El modelo trabaja exclusivamente a partir de capturas de pantalla: no necesita acceso al codigo fuente de la pagina ni al arbol de accesibilidad, y no requiere un segundo modelo planificador.

Arquitectonicamente es un modelo de mezcla de expertos (MoE) con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. La distribucion publicada en Hugging Face es una cuantizacion GGUF Q4 (unos 21 GB) mas un archivo de vision de 0,9 GB, pensada para ejecutarse en local con llama.cpp en un Mac con Apple Silicon y 24 GB de memoria unificada.

Su relevancia actual radica en que demuestra que un agente GUI completo puede correr de forma privada en un ordenador de consumo, con velocidad de 3 a 7 segundos por paso en un M4 Max y con salvaguardas integradas para acciones destructivas. Es un lanzamiento temprano: los benchmarks estan en curso y la model card lo indica explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de mezcla de expertos (MoE) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | Aproximadamente 3 B por token |
| Longitud de contexto | 65.536 tokens (flag `-c 65536` en llama-server) |
| Tipos de cuantizacion | GGUF Q4 (unica cuantizacion publicada); archivo de vision adicional de 0,9 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

Snowy 1.0 es un modelo de mezcla de expertos multimodal de tipo vision-lenguaje. Recibe una tarea en texto, el historial de pasos anteriores en texto y una unica captura de pantalla del estado actual; genera un breve razonamiento (etiquetas think) seguido de una accion en JSON. El esquema de coordenadas es una rejilla de 0 a 1000 independiente de la resolucion de la captura, lo que permite reescalar sin recalibrar el modelo.

El bucle de inferencia es deliberadamente simple: un paso por peticion a traves de una API compatible con OpenAI servida por `llama-server`. Las capturas antiguas no se reenvian (solo la mas reciente); el historial se mantiene como texto, incluyendo los razonamientos previos. La model card no detalla el corpus de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO: esos datos no estan disponibles. El modelo fue entrenado para operar sin arbol de accesibilidad ni planificador auxiliar, lo que reduce la dependencia de infraestructura externa.

## Capacidades

- Percepcion visual de la pantalla completa: identifica botones, campos, menus y elementos de interfaz a partir de una captura JPEG (por ejemplo, 1280 pixeles de ancho), sin fuente HTML ni arbol de accesibilidad.
- Razonamiento encadenado por pasos: produce un razonamiento breve antes de cada accion y mantiene notas persistentes durante la tarea (`memory_add`, `memory_list`).
- Acciones emitidas en JSON: `click`, `hover`, `drag`, `scroll`, `type`, `key`, `gesture` (Mission Control, mostrar escritorio, cambio de espacio), `zoom`, `wait` y acciones de control como `answer`, `ask` y `blocked`.
- Coordenadas normalizadas en rejilla 0-1000, independientes del tamano de la captura.
- Gestion multi-paso de tareas largas (la plantilla de ejemplo contempla hasta 40 pasos) con historial textual de acciones y resultados.
- Salvaguardas integradas: pide confirmacion antes de clics que envian, borran, compran o cierran algo, y antes de escribir en una terminal; no escribe en campos de contrasena.
- Compatibilidad con el servidor de llama.cpp (`--jinja`), API de chat estilo OpenAI y parametros `enable_thinking` y `preserve_thinking` en `chat_template_kwargs`.
- Capacidades multilingues: no disponibles; solo se declara ingles.

## Casos de uso

- Automatizacion de tareas de escritorio en local: ejecutar instrucciones en lenguaje natural del tipo "abre TextEdit y escribe un haiku" controlando raton y teclado. Es adecuado porque toda la inferencia y las capturas permanecen en el equipo, sin enviar pantalla ni datos a terceros.
- Navegacion web asistida: rellenar formularios, buscar informacion y navegar menus a partir de capturas, sin depender del DOM ni del arbol de accesibilidad, lo que le permite operar sobre aplicaciones opacas o canvas.
- Asistente personal en Mac con Apple Silicon: con 24 GB de memoria y unos 23 GB de disco, un usuario puede desplegar el agente completo con dos comandos (`brew install llama.cpp uv` y `uv run snowy.py`).
- Integracion en pipelines de agentes propios: el modelo se expone como endpoint compatible con la API de chat de OpenAI en `http://127.0.0.1:8089/v1`, de modo que un desarrollador puede escribir su propio bucle de captura-accion en Python reutilizando el esquema de mensajes de `snowy.py`.
- Anotacion y clasificacion de interfaces: al devolver acciones con `target` descriptivo y coordenadas, puede usarse para generar etiquetas de elementos de interfaz a partir de capturas.
- Prototipado de agentes con paso a paso auditable: cada turno incluye razonamiento y una accion JSON, lo que facilita trazar por que el agente hizo un clic concreto en tareas de depuracion o evaluacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Status: early release. Benchmarks are in progress".

## Requisitos de hardware

- VRAM/memoria unificada: alrededor de 21 GB para el GGUF Q4 mas 0,9 GB del archivo de vision; la configuracion recomendada es de 24 GB de memoria en un Mac con Apple Silicon y unos 23 GB de disco libre.
- GPU recomendadas: no se listan GPU discretas en la documentacion. El autor indica Apple Silicon (Mac) y menciona un M4 Max como referencia.
- Cabida en GPU de consumo: no confirmado por el autor; por volumen de pesos (Q4 de 34,66 B mas vision), necesita del orden de 22 GB, por encima de tarjetas de 12-16 GB y en el limite de tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf hootcomputer/Snowy-1.0-GGUF -c 65536 -np 1 --jinja -ngl 999 --port 8089`), con API compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia: aproximadamente 3 a 7 segundos por paso en un M4 Max, con una captura por paso. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad en la informacion |
|---|---|---|---|---|---|
| Snowy 1.0 | 34,66 B totales, 3 B activos (MoE) | 65.536 tokens | Agente GUI por capturas, local | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables (parametros, contexto, rendimiento o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion.
- Riesgo de alucinacion: el modelo infiere la interfaz solo desde capturas; puede confundir elementos, coordenadas o el estado de la aplicacion, y no verifica contra el DOM ni el arbol de accesibilidad.
- Idiomas: solo ingles declarado; no se garantiza el funcionamiento con tareas en castellano u otros idiomas.
- Contexto: 65.536 tokens, con una captura por paso; el historial de capturas antiguas no se reenvia, lo que reduce el coste pero puede limitar tareas muy largas o con cambios visuales sutiles.
- Licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion, sin restricciones adicionales conocidas.
- Advertencias de produccion: el propio autor lo etiqueta como lanzamiento temprano y sin benchmarks. Requiere permisos del sistema operativo para grabar pantalla y controlar el equipo, ejecuta acciones reales con raton y teclado, y depende de un bucle externo (`snowy.py` o codigo propio) para la gestion de pasos, confirmaciones y parada. Solo se ha validado en Mac con Apple Silicon; el rendimiento en otras plataformas no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hootcomputer/Snowy-1.0-GGUF
- Codigo del runner en GitHub: https://github.com/hootcomputer/snowy
- Producto Hoot: https://hoot.computer
- Archivo de ejemplo del bucle completo: `snowy.py` (incluido en el repositorio de Hugging Face)
