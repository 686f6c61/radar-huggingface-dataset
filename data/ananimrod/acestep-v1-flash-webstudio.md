# AnaNimrod/acestep-v1-flash-webstudio

## Resumen

AceStep v1 flash WebStudio es una interfaz web autoalojada para el generador de canciones local ACE Music V1 Flash, publicado por AnaNimrod. No es un modelo de pesos en sentido estricto: el repositorio contiene el código de servidor (Python), el catálogo de etiquetas y la interfaz que orquesta la generación de música mediante una API REST local (por defecto en `http://127.0.0.1:23765`) que ejecuta el pipeline real (un modelo de lenguaje en llama.cpp con cuantización Q4_K_M y un DiT de PyTorch).

El proyecto resuelve la falta de una interfaz usable para el generador ACE Music V1 Flash: añade generación en tiempo real con progreso por etapas (plan, abc, música), biblioteca de pistas, constructor de descripciones con 6346 etiquetas en 9 categorías y generación de letras asistida por un LLM externo compatible con OpenAI. Es relevante para quien quiera ejecutar generación musical local en una GPU de consumo o de datacenter antigua (el autor reporta cifras sobre una V100 de 16 GB) sin depender de servicios en la nube.

El repositorio tiene un tamaño de 0,0 GB, no declara licencia ni idiomas, y no incluye los pesos del modelo ACE Music V1 Flash, que deben obtenerse y desplegarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: interfaz web (Python) sobre ACE Music V1 Flash (LM en llama.cpp + DiT en PyTorch) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el LM (según benchmarks del autor) |
| Idiomas soportados | Interfaz en inglés y ruso; idiomas del modelo subyacente no disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo no contiene pesos; 0,0 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo de pesos. Describe un servidor web (`server.py`, con variante `server.ru.py` para ruso) que expone una API REST y se comunica con una instancia local de ACE Music V1 Flash. El pipeline de generación se divide en tres etapas visibles en la interfaz: `plan`, `abc` y `music`. La etapa de lenguaje se ejecuta con llama.cpp en cuantización Q4_K_M y la etapa de síntesis musical con un DiT (Diffusion Transformer) en PyTorch.

El control de calidad incluye selección de sampler (`ab3`, `euler`, `euler16`, `euler50`), número de pasos del DiT (1 a 100, por defecto 50), muestreo independiente por etapa (`plan`/`abc`/`music` con temperatura y `top_k`), `redo` y `score_batch`. La generación de letras se delega en un endpoint compatible con OpenAI `/chat/completions`, por defecto el proveedor rhiz.ru, con opción de configurar un endpoint propio; las credenciales se guardan en `~/.config/ace-web/lyrics-settings.json` con permisos 600. No se proporcionan datos de entrenamiento, composición del dataset ni detalles de RLHF o DPO.

## Capacidades

- Generación de canciones a partir de descripción (caption) y letras, con control de duración y semilla.
- Generación en streaming: permite escuchar la pista mientras se genera, además de pausar, reanudar y detener.
- Generación en paralelo de varias pistas (concurrencia configurable).
- Progreso en vivo por etapas (`plan` → `abc` → `music`), con recuento de tokens y RTF.
- Constructor de descripciones con 6346 etiquetas en 9 categorías (géneros ACE, 5925 géneros de Every Noise at Once, instrumentos, voces, estado de ánimo, producción, ritmo, idioma), búsqueda, etiquetas personalizadas y parser inverso de texto libre a etiquetas.
- Generación de letras etiquetadas por secciones (`[Verse]`, `[Chorus]`) a partir de una idea, con caption en inglés opcional, mediante un LLM compatible con OpenAI.
- Biblioteca de pistas con caché propia y precalentamiento para reproducción instantánea.
- Persistencia de ajustes del formulario en `localStorage` y de credenciales en disco con permisos restringidos.
- API REST documentada: `/api/generate`, `/api/progress`, `/api/control`, `/api/library`, `/audio/{id}`, `/api/tags`, `/api/models`, `/api/lyrics`, `/api/lyrics-settings`, `/api/health`.

## Casos de uso

- Producción musical asistida en local: un compositor introduce una descripción y letras, ajusta BPM, tonalidad y compás desde el constructor de etiquetas, y obtiene pistas de 30 segundos en aproximadamente 8,7 s con 15 pasos del DiT o 25,6 s con 50 pasos sobre una V100 de 16 GB, según las cifras del autor.
- Exploración de géneros: el catálogo de 5925 géneros de Every Noise at Once permite generar variantes de un mismo tema cambiando solo etiquetas de género, útil para maquetas o pruebas de estilo.
- Generación de letras integrada: a partir de una idea, el LLM configurado devuelve letras con secciones y un caption en inglés que se transfiere automáticamente al formulario, reduciendo el trabajo manual de redacción.
- Integración en pipelines creativos: la API REST (`/api/generate`, `/api/progress`, `/audio/{id}`) permite lanzar generaciones desde scripts o herramientas externas y recuperar el MP3 resultante con soporte de `Range`.
- Evaluación de parámetros de muestreo: los ajustes por etapa (`plan`/`abc`/`music` con temperatura y `top_k`), el sampler y `score_batch` permiten comparar configuraciones de calidad frente a velocidad en un mismo conjunto de prompts.
- Servicio interno multiusuario: al ejecutarse como servidor HTTP en el puerto 8791 con biblioteca y caché compartidas, puede desplegarse en una máquina con GPU para un equipo pequeño que consuma la interfaz desde el navegador.
- Generación en streaming para revisión rápida: escuchar mientras se genera permite descartar ideas sin esperar a que termine la pista completa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (V100 16 GB, Q4_K_M):

| Metrica | Valor |
|---|---|
| RTF | 0,65–0,88 |
| Decodificacion del LM | 48–59 tok/s |
| Pista de 30 s, 15 pasos DiT | ~8,7 s |
| Pista de 30 s, 50 pasos DiT | ~25,6 s |
| Transcripcion a mp3 | ~25 s por cancion de 173 s |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor reporta ejecución en una V100 de 16 GB con LM en Q4_K_M.
- GPU recomendadas: V100 16 GB (configuración reportada). No se especifican otras.
- GPU de consumo: no se confirma compatibilidad con tarjetas consumer; no disponible.
- Sistema operativo: Linux, Python 3.10 o superior.
- Despliegue: servidor Python propio (`server.py`) en el puerto 8791, con la API de ACE Music V1 Flash en `http://127.0.0.1:23765` (configurable mediante la variable `ACE`). No se mencionan vLLM, llama.cpp como servidor directo, Ollama ni TGI para este componente.
- Latencia y throughput: RTF 0,65–0,88 y 48–59 tok/s de decodificación del LM; 8,7 s (15 pasos) y 25,6 s (50 pasos) para pistas de 30 s; ~25 s de transcodificación mp3 por canción de 173 s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo: requiere desplegar por separado ACE Music V1 Flash y su API REST local; sin ella la interfaz no funciona.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Dependencia de un proveedor externo para letras: por defecto rhiz.ru, con credenciales almacenadas en disco; sin configuración, la generación de letras solo funciona con un endpoint propio.
- La transcodificación a mp3 es lenta (~25 s por canción de 173 s), lo que afecta a la latencia percibida pese al streaming.
- Los benchmarks reportados provienen únicamente del autor y de una sola GPU (V100 16 GB); no hay validación independiente.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma del modelo subyacente.
- El repositorio aparece con 0 descargas y 0 likes y sin pipeline declarado, lo que sugiere un proyecto reciente o poco validado por la comunidad.
- La interfaz está en inglés y ruso; no hay traducción al castellano.

## Enlaces

- Hugging Face: https://huggingface.co/AnaNimrod/acestep-v1-flash-webstudio
- Proveedor de letras por defecto: https://rhiz.ru
- Catálogo de géneros citado: Every Noise at Once (referenciado en la model card, sin URL explícita)
