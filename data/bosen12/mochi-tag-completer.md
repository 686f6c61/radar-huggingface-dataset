# bosen12/mochi-tag-completer

## Resumen

Mochi Tag Completer es un modelo neuronal pequeno desarrollado por bosen12 que completa listas de etiquetas (tags) de Danbooru a partir de unas pocas etiquetas introducidas por el usuario. Su proposito es acelerar la redaccion de prompts para herramientas de generacion de imagenes que consumen sintaxis Danbooru, como ComfyUI, WebUI o Illustrious. No es un modelo de lenguaje: es una red que puntua etiquetas y un motor de seleccion que las ordena y evita contradicciones.

El modelo ocupa unos 21 MB en pesos int8 (repo de 0,1 GB) y no requiere GPU, clave de API ni LLM. Tiene 22,8 millones de parametros, 4 capas, ancho 512 y 8 cabezas de atencion, y puede anadir 11.773 etiquetas distintas de un vocabulario de lectura de 17.783. Se entreno con listas de etiquetas de aproximadamente 2,36 millones de publicaciones de alta calidad de Danbooru, sin imagenes.

Es relevante ahora porque propone un enfoque ligero, completamente local y auditable para una tarea que habitualmente se resuelve con modelos generativos grandes o servicios en la nube. Incluye filtros de contenido (no menores), admite cuatro niveles de clasificacion por edad y se distribuye bajo GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre conjuntos de etiquetas (el orden no importa); 4 capas, ancho 512, 8 cabezas |
| Parametros totales | 22,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; opera sobre conjuntos de hasta 17.783 etiquetas de vocabulario |
| Tipos de cuantizacion | int8 (pesos en `engine/web/tag_completer.npz`, NumPy con `allow_pickle=False`) |
| Idiomas soportados | en, zh (busqueda de etiquetas en ingles y chino; las etiquetas son de Danbooru) |
| Licencia | GPL-3.0-only (codigo y pesos) |
| Formato de pesos | NPZ de NumPy (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La red es un transformer que procesa un conjunto de etiquetas sin depender del orden. Recibe hasta 17.783 etiquetas del vocabulario (11.773 que puede anadir y 6.010 adicionales de solo lectura, como nombres de series) y devuelve una puntuacion para cada una de las 11.773 etiquetas anadibles. El modelo tiene 4 capas, dimension 512, 8 cabezas y 22,8 millones de parametros en int8.

El entrenamiento utilizo listas de etiquetas de unos 2,36 millones de publicaciones de alta calidad de Danbooru, sin imagenes, a partir de los datasets `Shio-Koube/danbooru2026-tags-uint32` y `nyanko-devs/danbooru2026`. Se excluyeron publicaciones con etiquetas de una lista de bloqueo (terminos de personajes infantiles y mas de 5.000 personajes menores, estudiantes, de aspecto infantil, de edad poco clara o personas reales). No se informa de RLHF ni DPO.

Las puntuaciones por si solas no producen un buen prompt: `engine/tag_completer.py` y `engine/scene_plan.py` seleccionan las etiquetas una a una, evitan combinaciones contradictorias (dos colores de pelo, dia y noche) y reparten las elecciones entre apariencia, ropa, pose y escena. La salida sigue un orden fijo: personas, personajes, clasificacion, apariencia, ropa, pose y escena.

## Capacidades

- Generacion y autocompletado de listas de etiquetas de Danbooru a partir de unas pocas etiquetas iniciales.
- Insercion automatica de etiquetas de clasificacion de Illustrious (`general`, `sensitive`, `nsfw`, `explicit`) tras personas y personajes.
- Insercion de etiquetas de calidad al final (`masterpiece, best quality, amazing quality`), desactivable con `quality=False`.
- Cuatro niveles de clasificacion: General, Sensitive, NSFW (`questionable`) y Explicit.
- Busqueda de etiquetas en ingles y en chino con aceptacion mediante la tecla Tab.
- Ordenacion determinista del prompt en categorias (personas, personajes, clasificacion, apariencia, ropa, pose, escena).
- Seleccion anti-contradiccion y reparto entre categorias para evitar prompts incoherentes.
- Parametros `history` y `avoid_repeats=True` para reducir repeticiones en ejecuciones largas.
- Ejecucion local sin GPU, sin clave de API y sin LLM; el texto introducido no se envia a ningun servidor.
- Interfaz web (Space de Hugging Face), servidor local (`serve.py`), API de Python (`fill()`) y linea de comandos (`mochi_fill.py`).
- Filtro de bloqueo de etiquetas prohibidas tanto al introducir como al pegar texto.

## Casos de uso

- Redaccion rapida de prompts en ComfyUI: el usuario escribe tres o cinco etiquetas y el modelo anade las quince restantes en 0,3-0,5 segundos; encaja porque no necesita GPU y se ejecuta en el mismo equipo donde corre el pipeline de generacion.
- Generacion de variaciones en lote: la API `fill()` con `seed`, `history` y `avoid_repeats=True` permite producir conjuntos distintos de etiquetas complementarias para una misma idea base, util en pruebas A/B de prompts.
- Integracion en pipelinas de automatizacion de imagenes: la funcion `fill()` y la CLI permiten generar prompts por lotes desde scripts sin dependencias pesadas (solo NumPy), por lo que es adecuada para entornos con recursos limitados.
- Uso en navegador (Space de Hugging Face): el modelo se ejecuta en el dispositivo del usuario tras descargar unos 33 MB la primera vez, lo que facilita el acceso sin instalacion local y con privacidad de los textos introducidos.
- Estandarizacion de prompts con Illustrious: la salida ya incluye clasificacion y etiquetas de calidad en el orden esperado, lo que simplifica la adopcion de convenciones comunes entre equipos.
- Busqueda y autocompletado de etiquetas en chino o ingles: el usuario puede localizar la etiqueta correcta antes de completar el prompt, util para autores que trabajan fuera del ingles.
- Ensamblaje de prompts de referencia con control de coherencia: la seleccion anti-contradiccion reduce errores habituales como combinar dos colores de pelo o condiciones de luz incompatibles.

## Benchmarks y rendimiento

Prueba propia del autor (diciembre de 2026): 29 prompts cortos SFW, 3 conjuntos por prompt, 15 etiquetas por conjunto. Una etiqueta cuenta como adecuada si es al menos 1,5 veces mas frecuente en publicaciones reales de Danbooru con ese prompt que en el conjunto del sitio.

| Modelo | Etiquetas adecuadas | Etiquetas fuera de lugar |
|---|---|---|
| Mochi Tag Completer | 75% | 0,7% |
| ComfyUI-Generator-Pack Tags Generator | 69% | 4% |

El autor senala que el test mide la coherencia entre etiquetas, no la calidad de las imagenes resultantes, y que Tags Generator es mucho mas rapido y conoce mas etiquetas.

## Requisitos de hardware

- VRAM: no necesita GPU; el modelo pesa unos 21 MB en int8 y se ejecuta en CPU con NumPy.
- GPU recomendadas: no aplica; no requiere aceleracion grafica.
- GPU de consumo: funciona en cualquier equipo que ejecute Python 3.10+ o un navegador actual.
- Opciones de despliegue: Space de Hugging Face, `python serve.py` en local, doble clic en `start.bat` (Windows), API de Python `mochi_fill.fill()` y CLI `python mochi_fill.py`.
- Dependencias: Python 3.10 o superior; NumPy para ejecucion en Python sin red. Sin NumPy, la ejecucion pasa al navegador y requiere internet la primera vez.
- Latencia y throughput: 0,3-0,5 segundos para anadir 15 etiquetas en el equipo del autor (ejecucion local con NumPy); no se informa de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mochi Tag Completer | 22,8 M (int8) | no disponible; vocabulario de 17.783 etiquetas | 75% adecuadas / 0,7% fuera de lugar | GPL-3.0-only | Hugging Face (repo + Space) |
| ComfyUI-Generator-Pack Tags Generator | no disponible | no disponible; mayor cobertura de etiquetas | 69% adecuadas / 4% fuera de lugar | no disponible en la informacion proporcionada | GitHub |
| Mochi (herramienta base) | no disponible | no disponible | no disponible | GPL-3.0-only (herencia) | GitHub |

## Limitaciones y advertencias

- Conoce etiquetas de Danbooru, no frases en lenguaje natural; la entrada debe ser una lista de etiquetas.
- Las etiquetas raras y las combinaciones poco frecuentes encajan peor; conviene revisar el resultado antes de usarlo.
- Reproduce los sesgos de Danbooru, incluida una preferencia por personajes femeninos.
- Puede generar prompts explicitos para adultos; la clasificacion por defecto es General.
- No admite menores: se excluyeron del entrenamiento publicaciones con etiquetas de la lista de bloqueo y el programa rechaza esas etiquetas al introducirlas o pegarlas. El autor pide mantener esta comprobacion en derivados.
- Licencia GPL-3.0-only para codigo y pesos: impone obligaciones de copyleft y debe revisarse antes de usarlo en productos de codigo cerrado.
- Las fuentes y la tabla de caracteres chinos conservan sus propias licencias, detalladas en `NOTICE`.
- El rendimiento declarado procede de una prueba propia del autor con 29 prompts SFW; no hay benchmarks de terceros publicados.
- La salida usa convenciones de Illustrious (`masterpiece, best quality, amazing quality`); con otros modelos conviene desactivar la insercion de etiquetas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/bosen12/mochi-tag-completer
- Space de demostracion: https://huggingface.co/spaces/bosen12/mochi-tag-completer
- Herramienta base Mochi en GitHub: https://github.com/bosen12/danbooru_tag_mochi
- ComfyUI-Generator-Pack (comparativa): https://github.com/alchemine/comfyui-generator-pack
- Dataset: https://huggingface.co/datasets/Shio-Koube/danbooru2026-tags-uint32
- Dataset: https://huggingface.co/datasets/nyanko-devs/danbooru2026
