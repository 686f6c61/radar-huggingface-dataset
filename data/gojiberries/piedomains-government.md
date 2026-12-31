# gojiberries/piedomains-government

## Resumen

`gojiberries/piedomains-government` es un clasificador binario de texto que puntúa una página capturada según su parecido con una portada de sitio gubernamental, entendida como aquella que presenta información o servicios de una autoridad pública (una noticia sobre el Gobierno, por sí sola, no cumple esa definición). Lo desarrolla el usuario `gojiberries` dentro del proyecto "piedomains" y se publica en Hugging Face con pipeline `text-classification`.

No es un modelo neuronal: la implementación combina características TF-IDF con regresión logística, y los pesos se distribuyen como JSON comprimido con vocabulario, pesos de características y umbrales. Se ofrecen dos perfiles: `us` (EE. UU., palabras y bigramas de palabras en inglés) e `international` (secuencias de tres y cuatro caracteres), entrenados sobre páginas con etiquetas derivadas de la pertenencia a directorios, un proxy imperfecto.

Su relevancia es acotada pero práctica: permite clasificar a bajo coste grandes inventarios de dominios o capturas de rastreo (Common Crawl, archivos web) para priorizar revisiones manuales, con una tasa de falsos positivos controlada en validación (≤5 % de páginas de comparación marcadas). El repositorio ocupa 0,0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: TF-IDF (palabras y bigramas en el perfil `us`; secuencias de 3 y 4 caracteres en el perfil `international`) + regresión logística |
| Parametros totales | No disponible (no aplica; los ficheros son JSON comprimido con vocabulario, pesos y umbrales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo puntúa el texto extraído de una página completa (encabezados y navegación incluidos), sin ventana de contexto declarada |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles en los metadatos; el perfil `us` puntúa palabras en inglés y el perfil `international` secuencias de caracteres, entrenado con 18 países (Austria, Bélgica, Bulgaria, Chequia, Dinamarca, Finlandia, Alemania, Indonesia, Japón, Países Bajos, Nueva Zelanda, Noruega, Filipinas, Polonia, Portugal, Sudáfrica, Suecia y Suiza) |
| Licencia | `other`, con nombre `see-model-card` |
| Formato de pesos | JSON comprimido (incluido en el repositorio junto con código Python) |

## Arquitectura y entrenamiento

El clasificador es un pipeline clásico de dos etapas. El perfil estadounidense se entrenó con 388 páginas gubernamentales y 262 de comparación y puntúa palabras en inglés y pares adyacentes de palabras. El perfil internacional se entrenó con 405 páginas gubernamentales y 329 de comparación y puntúa secuencias de tres y cuatro caracteres. En ambos casos las características son TF-IDF y el clasificador es una regresión logística; los pesos de entrenamiento equilibran las etiquetas dentro de cada país. El sufijo de país es un dispositivo de muestreo y no establece la ubicación real del sitio.

Las etiquetas proceden de la pertenencia a directorios: CISA (dotgov-data), GSA (govt-urls), Govdirectory, investigación municipal estadounidense y categorías de Curlie (Figshare 19406693 v5), además de UScityURL. El manifiesto de etiquetas v1 conserva 1.384 registros de entrenamiento, 353 de validación y 892 de test; una revisión posterior marcó 25 páginas de entrenamiento para exclusión, retuvo 31 y dejó 502 pendientes, decisiones todas posteriores al ajuste. Los pesos v1 se corresponden con `rc1` en `evaluation.json`. No se emplearon RLHF ni DPO, y no se documenta datos de contexto ni número de tokens al ser un modelo de bolsa de características.

## Capacidades

- Clasificación binaria de páginas: devuelve `flag`, `margin` y `threshold` para una página capturada, frente a umbrales específicos por perfil.
- Dos perfiles invocables por nombre: `us` (por defecto) e `international`.
- Entrada desde HTML bruto (`score_government_html`) o texto ya extraído (`score_government`), incluyendo encabezados y navegación.
- Abstención explícita: devuelve `None` cuando hay texto insuficiente o la página es corta, repetitiva, bloqueada o desconocida.
- Procesamiento local en Python 3.13 o 3.14, con instalación mediante `requirements.txt` y batería de pruebas `test_scores`.
- No tiene soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio; no dispone de modo de razonamiento con etiquetas think.
- No verifica propiedad, autenticidad ni seguridad del sitio; no usa fecha ni registro como entradas, aunque recomienda conservar la fecha para comparaciones con registros fechados.

## Casos de uso

- Censo de sitios gubernamentales en Common Crawl: puntuar capturas almacenadas con el perfil adecuado para decidir qué dominios o páginas se envían a revisión manual antes de construir un directorio.
- Enriquecimiento de inventarios de dominios: clasificar listas de URLs registradas y priorizar las que superan el umbral para inspección humana, tratando las abstenciones y puntuaciones negativas como no resueltas.
- Investigación municipal y comparada: localizar portadas de ayuntamientos y organismos con perfiles por país y contrastar el resultado con listados de registro fechados.
- Evaluación retroactiva de archivos web: procesar instantáneas históricas del Internet Archive y comparar la evolución de un dominio a lo largo del tiempo, manteniendo la fecha como metadato de análisis.
- Detección de cambios y redirecciones en una flota de dominios .gov: ejecutar el clasificador tras cada rastreo periódico para identificar dominios que han dejado de parecer una portada de autoridad pública.
- Prefiltrado de páginas legales y normativas en corpus de investigación: separar páginas informativas o de servicios públicos antes de descartar los bloques de noticias políticas, cuyo tratamiento debe ser independiente.
- Cribado en un pipeline de catalogación de nuevas altas: usar la puntuación como señal previa con umbral calibrado al 5 % de comparaciones marcadas en validación, sin sustituir la verificación de propiedad.

## Benchmarks y rendimiento

Los datos publicados miden acuerdo con etiquetas de directorio sobre dominios registrados distintos. Cada perfil tiene su propio corte, elegido para marcar como máximo el 5 % de las páginas de comparación en validación. La tabla informa de páginas marcadas entre las legibles y del número de direcciones intentadas.

| Muestra | Listados gubernamentales marcados | Páginas de comparación marcadas | Intentos, gobierno / comparación |
|---|---:|---:|---:|
| Direcciones de EE. UU. fuera de .gov | 217/238 | 15/206 | 509 / 340 |
| Direcciones internacionales frescas fuera de reglas de nombre de host | 152/166 | 6/143 | 225 / 225 |
| Listados federales y sitios cívicos adicionales de EE. UU. | 23/44 | 4/80 | 155 / 120 |
| Listados y sitios cívicos adicionales de Nueva Zelanda | 21/22 | 2/22 | 35 / 42 |
| Listados y sitios cívicos adicionales de Sudáfrica | 14/15 | 2/21 | 30 / 32 |

El test internacional anterior dentro de los países de entrenamiento marcó 165/172 listados gubernamentales y 16/276 páginas de comparación; combinado con las cinco filas previas da 592/657 y 45/748. Una pareja reentrenada por separado marcó siete listados gubernamentales adicionales y perdió seis. Un modelo único agrupado marcó seis listados gubernamentales más en total y 13 sitios de comparación más; se conservó la pareja original. Una página de comparación de EE. UU. no pasó el cribado de texto y cuenta como no marcada.

En la primera extracción internacional de la tabla, procedente de 15 de los 18 países, solo se marcaron 5 de 14 listados gubernamentales legibles de Nueva Zelanda. El perfil internacional marcó 13 de 112 páginas legibles de noticias, política y asociaciones en una muestra de comparación más difícil, entre ellas el defensor del pueblo búlgaro.

## Requisitos de hardware

- Inferencia en CPU: no necesita GPU; el repositorio pesa 0,0 GB y el coste dominante es la tokenización TF-IDF y el parseo de HTML.
- VRAM estimada: 0 GB; no requiere acelerador, ni siquiera para procesar lotes grandes, donde el límite será la memoria del sistema y el ancho de banda de red.
- GPU recomendadas: no aplica (A100, H100 o RTX 4090 no aportan ventaja).
- Cabe en cualquier equipo doméstico con Python 3.13 o 3.14 instalado.
- Despliegue: ejecución directa con las funciones `score_government_html` y `score_government` del paquete incluido; no hay soporte de vLLM, llama.cpp, Ollama ni TGI al no tratarse de un modelo neuronal.
- Latencia y throughput: no disponibles; dependen del tamaño de la página, del parseo HTML y del número de núcleos.
- Menciones de cuantización, longitud de contexto y tipos de cuantización no tienen sentido en este modelo y se marcan como no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información disponible. Como alternativas de la misma tarea serían clasificadores de URL o de página basados en reglas de nombre de host (por ejemplo, listas de TLD .gov y sufijos similares) o modelos neuronales de clasificación temática, pero no se dispone de sus datos de rendimiento en este contexto para una comparación rigurosa.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `gojiberries/piedomains-government` | TF-IDF + regresión logística | no aplica | `other` (see-model-card) | repositorio Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas proceden de la pertenencia a directorios, un proxy imperfecto: la puntuación mide acuerdo con esas etiquetas, no corrección real en producción.
- Se necesita un test etiquetado de forma independiente para estimar el rendimiento real; las muestras publicadas influyeron en la selección del modelo.
- Una página de inicio o relleno ("starter page") puede recibir una puntuación alta; las páginas mixtas y los placeholders deben tratarse como casos a revisar.
- El modelo no puede verificar propiedad, autenticidad ni seguridad del sitio.
- Las puntuaciones (`margin`) no están calibradas y están en escalas distintas por perfil: solo son comparables dentro del mismo perfil.
- Las páginas cortas, repetitivas, bloqueadas o desconocidas pueden devolver `None`; las abstenciones y puntuaciones negativas deben considerarse no resueltas al compilar un inventario.
- Rendimiento desigual por país e idioma: antes de entrenar con seis países adicionales, el modelo encontró solo 111 de 204 listados gubernamentales de esos países. Valide localmente antes de usar en un país o idioma nuevos.
- Los sitios gubernamentales son a menudo municipales; agencias independientes, empresas públicas y campañas pueden usar un lenguaje distinto. El modelo puede aprender plantillas compartidas entre sitios, lo que sesga las puntuaciones hacia ese formato.
- Una alta tasa de marcado entre sitios de una lista no garantiza precisión entre sitios no listados, donde los gubernamentales genuinos pueden ser raros; una parte de los sitios de la lista federal tenía contenido no relacionado al visitarlos.
- Capturas históricas y páginas interiores no tienen benchmark separado; se recomienda retirar la navegación de archivo al puntuar páginas archivadas.
- La licencia es `other` con nombre `see-model-card`: revise las condiciones en el repositorio antes de un uso comercial.
- Existen 25 páginas de entrenamiento marcadas para exclusión y 502 pendientes de revisión posteriores al ajuste, que afectan a la interpretación de los pesos v1.
- El código debe revisarse y ejecutarse desde un directorio descargado; el autor lo indica explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gojiberries/piedomains-government
- Conjunto de etiquetas v1: https://huggingface.co/datasets/gojiberries/piedomains-government-labels
- CISA dotgov-data: https://github.com/cisagov/dotgov-data
- GSA govt-urls: https://github.com/GSA/govt-urls
- Govdirectory: https://www.govdirectory.org/
- UScityURL: https://github.com/caimeng2/UScityURL
- Curlie en Figshare (19406693 v5): no disponible como enlace directo en la información proporcionada
