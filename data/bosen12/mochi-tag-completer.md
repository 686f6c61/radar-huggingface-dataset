# bosen12/mochi-tag-completer

## Resumen

Mochi Tag Completer es un modelo neuronal pequeno desarrollado por bosen12 que predice etiquetas de Danbooru (tags) relevantes a partir de unas pocas etiquetas introducidas por el usuario. Su proposito es completar prompts de estilo Danbooru para herramientas de generacion de imagenes como ComfyUI o WebUI, ordenando el resultado en una estructura fija: personas, personajes, aspecto, ropa, pose y escena, y anadiendo al final etiquetas de rating y calidad compatibles con modelos Illustrious.

El modelo emplea una arquitectura Transformer de 4 capas, 512 dimensiones y 8 cabezas, con 21,9 millones de parametros en int8. Puede leer 15.721 etiquetas (11.721 que puede anadir y 4.000 adicionales solo de lectura, como nombres de series) y asigna una puntuacion a cada una de las 11.721 etiquetas que puede generar. Se entreno con listas de etiquetas de aproximadamente 2,95 millones de publicaciones de Danbooru, sin imagenes.

Su relevancia actual radica en su ligereza: 20 MB, ejecucion sin GPU, sin clave de API y sin LLM, con inferencia local (por ejemplo, 15 etiquetas en 0,3-0,5 segundos en el equipo del autor). Ademas, ofrece soporte bilingue ingles-chino, tres niveles de rating (General, Sensitive y Explicit) y un mecanismo de bloqueo de etiquetas relacionadas con menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre un conjunto de etiquetas; el orden de las etiquetas no importa |
| Parametros totales | 21,9 millones (int8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera sobre conjuntos de etiquetas, no sobre texto secuencial) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | GPL-3.0-only |
| Formato de pesos | NumPy `.npz` (`engine/web/tag_completer.npz`), cargable con `allow_pickle=False` |

## Arquitectura y entrenamiento

El modelo es un Transformer de 4 capas con anchura de 512 y 8 cabezas de atencion (21,9 millones de parametros en int8). A diferencia de un modelo autoregresivo de texto, opera sobre un conjunto de etiquetas sin que su orden importe, y produce una puntuacion para cada una de las 11.721 etiquetas que puede anadir. El vocabulario de lectura es de 15.721 etiquetas, incluidas 4.000 que solo se leen (por ejemplo, nombres de series).

Se entreno con listas de etiquetas de aproximadamente 2,95 millones de publicaciones de Danbooru, sin imagenes. Las publicaciones con etiquetas de la lista de bloqueo (terminos que describen personajes infantiles, y mas de 5.000 personajes menores de edad, estudiantes, aspecto infantil, edad no clara o personas reales) fueron excluidas del entrenamiento. Las puntuaciones por si solas no bastan: los modulos `engine/tag_completer.py` y `engine/scene_plan.py` seleccionan las etiquetas una a una, evitan combinaciones contradictorias (dos colores de pelo, dia y noche) y reparten las elecciones entre aspecto, ropa, pose y escena. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Completado de etiquetas Danbooru a partir de unas pocas etiquetas de entrada.
- Busqueda de etiquetas en ingles o chino con aceptacion mediante la tecla Tab.
- Ordenacion fija del prompt: personas, personajes, aspecto, ropa, pose, escena.
- Anadido de etiquetas de rating y calidad al final para modelos Illustrious (por ejemplo, `sfw, general, masterpiece, best quality, amazing quality`), desactivable mediante la opcion `quality=False`.
- Tres niveles de rating: General, Sensitive y Explicit (el rating por defecto es General).
- Soporte de evitacion de repeticiones en ejecuciones largas mediante el parametro `avoid_repeats=True` y el historial (`history`).
- Ejecucion local sin GPU, sin clave de API y sin LLM; inferencia en el dispositivo del usuario, sin envio de datos.
- Bloqueo de etiquetas de la lista de bloqueo cuando se introducen o pegan.
- No es un LLM: no comprende frases, solo etiquetas de Danbooru.

## Casos de uso

- Creacion de prompts en ComfyUI o WebUI: el usuario escribe unas pocas etiquetas y el modelo anade las que suelen acompanarlas, listas para copiar y pegar en el flujo de generacion de imagenes.
- Generacion masiva de variaciones: con `count=15`, `seed` y `history`/`avoid_repeats=True` se pueden producir multiples variantes de prompt a partir de una misma base, reduciendo repeticiones en ejecuciones largas.
- Herramientas para artistas y aficionados: la busqueda bilingue ingles-chino con Tab facilita descubrir y completar etiquetas a usuarios que no dominan el vocabulario de Danbooru.
- Integracion en aplicaciones web: al ser un archivo NumPy de 20 MB, puede ejecutarse en el navegador (requiere descargar unos 33 MB la primera vez) o mediante `serve.py` en local con Python 3.10+ y NumPy.
- Uso offline: con `pip install numpy` la inferencia se realiza en Python sin conexion, apta para entornos sin red o con requisitos de privacidad.
- Aplicaciones con restricciones tematicas: los tres niveles de rating (General, Sensitive, Explicit) y el bloqueo de etiquetas de menores permiten filtrar la generacion segun la politica del proyecto.
- Prototipado rapido en Python o linea de comandos: `fill()` y `mochi_fill.py` permiten integrar la completion en scripts de generacion de prompts sin infraestructura adicional.

## Benchmarks y rendimiento

Prueba propia del autor (diciembre de 2026): 29 prompts cortos SFW, 3 conjuntos por prompt y 15 etiquetas por conjunto. Una etiqueta cuenta como adecuada cuando es al menos 1,5 veces mas comun en publicaciones reales de Danbooru con ese prompt que en el conjunto de la plataforma.

| Herramienta | Etiquetas adecuadas | Etiquetas fuera de lugar |
|---|---|---|
| Mochi Tag Completer | 75% | 0,7% |
| ComfyUI-Generator-Pack Tags Generator | 69% | 4% |

El autor indica que Tags Generator es mucho mas rapido y conoce mas etiquetas, y que la prueba mide la coherencia de las etiquetas, no la calidad de las imagenes generadas. No se han publicado otros resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 20 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica (funciona en cualquier CPU; la GPU no es necesaria).
- Cabe en cualquier equipo consumer, incluidos ordenadores sin GPU dedicada.
- Opciones de despliegue: navegador (Space de Hugging Face o la version local), `start.bat` en Windows, `python serve.py` en cualquier sistema, API Python (`fill()`) y linea de comandos (`mochi_fill.py`).
- Latencia: 15 etiquetas en 0,3-0,5 segundos en el equipo del autor en la version en navegador tras la descarga inicial de unos 33 MB.
- Dependencias: Python 3.10 o superior y NumPy para ejecucion local con Python.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Estado | Etiquetas adecuadas | Etiquetas fuera de lugar |
|---|---|---|---|---|---|---|
| Mochi Tag Completer | Transformer sobre conjuntos de etiquetas | 21,9 M (int8) | GPL-3.0-only | Publico en Hugging Face y Space | 75% | 0,7% |
| ComfyUI-Generator-Pack Tags Generator | no disponible | no disponible | no disponible | Publico en GitHub | 69% | 4% |

El autor senala que Tags Generator es mas rapido y conoce mas etiquetas; no se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce etiquetas de Danbooru; no comprende frases ni lenguaje natural.
- Las etiquetas raras y las combinaciones poco usuales se completan con menor precision; el autor recomienda revisar el resultado antes de usarlo.
- Reproduce los sesgos de Danbooru, incluida una tendencia hacia personajes femeninos.
- Puede generar prompts explicitos para adultos; el rating parte de General, pero puede cambiarse a Sensitive o Explicit.
- Bloqueo de menores: las publicaciones con etiquetas de la lista de bloqueo fueron excluidas del entrenamiento y el programa rechaza esas etiquetas si se introducen o pegan; el autor pide mantener esta comprobacion en cualquier trabajo derivado.
- Licencia GPL-3.0-only para codigo y pesos: restringe el uso comercial propietario y exige cumplir los terminos de la GPL; las fuentes y la tabla de caracteres chinos mantienen sus propias licencias (ver NOTICE).
- La puntuacion del modelo no genera por si sola un prompt valido; la seleccion de etiquetas y la evitacion de contradicciones dependen de los modulos `engine/tag_completer.py` y `engine/scene_plan.py`.
- El Space descarga unos 33 MB en la primera visita; sin NumPy en local, la inferencia en navegador requiere conexion la primera vez.
- Contenido etiquetado como `not-for-all-audiences`; debe revisarse el contexto de despliegue antes de exponerlo a usuarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bosen12/mochi-tag-completer
- Space en Hugging Face: https://huggingface.co/spaces/bosen12/mochi-tag-completer
- Repositorio Mochi (herramienta base): https://github.com/bosen12/danbooru_tag_mochi
- ComfyUI-Generator-Pack (comparativa): https://github.com/alchemine/comfyui-generator-pack
- Dataset Shio-Koube/danbooru2026-tags-uint32: https://huggingface.co/datasets/Shio-Koube/danbooru2026-tags-uint32
- Dataset nyanko-devs/danbooru2026: https://huggingface.co/datasets/nyanko-devs/danbooru2026
- Licencia GPL-3.0-only: https://huggingface.co/bosen12/mochi-tag-completer/blob/main/LICENSE
- Aviso de licencias de terceros: https://huggingface.co/bosen12/mochi-tag-completer/blob/main/NOTICE
- Python (requisito): https://www.python.org/downloads/
