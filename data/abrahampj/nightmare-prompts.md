# AbrahamPJ/nightmare-prompts

## Resumen

`AbrahamPJ/nightmare-prompts` no es un modelo de inteligencia artificial, sino un conjunto de datos de prompts de texto a imagen publicado en Hugging Face por el usuario AbrahamPJ. Contiene listas de indicaciones en ingles pensadas para alimentar la funcion de "dado" del cuadro de prompt de Nightmare Mobile, una aplicacion Android gratuita que genera imagenes en el propio telefono. El repositorio incluye dos ficheros JSON versionados: `anima-2.json`, con 360 prompts para el modelo Anima, y `moss-2.json`, con 300 prompts para MOSS-Image.

El conjunto es relevante por su caracter operativo y reproducible: la aplicacion descarga la lista en el primer toque y verifica su tamano y su hash sha256 contra un `index.json`, lo que permite actualizar prompts sin recompilar la app. Cada entrada tiene un campo `id` y un campo `text`, y el numero en el nombre del fichero indica la version, de modo que una version nueva se publica como fichero nuevo y la anterior se conserva.

Los prompts estan redactados en ingles, con una longitud aproximada de 90 a 120 palabras en el caso de Anima (etiquetas seguidas de frases) y de 100 a 120 palabras en el de MOSS-Image (solo frases). El repositorio se distribuye bajo licencia Apache 2.0 y no incluye pesos, arquitectura de red ni codigo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de datos de prompts, no un modelo neuronal |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; los prompts individuales ocupan entre 90 y 120 palabras |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; los datos se distribuyen en ficheros JSON (`anima-2.json`, `moss-2.json`) con un `index.json` de verificacion |

## Arquitectura y entrenamiento

No existe arquitectura ni proceso de entrenamiento en el sentido habitual: el artefacto es una coleccion curada de textos. La documentacion indica dos ficheros y su proposito: `anima-2.json` aporta 360 prompts para Anima, escritos como etiquetas seguidas de frases; `moss-2.json` aporta 300 prompts para MOSS-Image, escritos unicamente como frases. Cada registro contiene un identificador (`id`) y el texto del prompt (`text`), y el numero en el nombre del fichero actua como numero de version.

Las fuentes declaradas son dos conjuntos de datos publicos. Los prompts de MOSS-Image se redactaron a partir de escenas de `open-image-preferences-v1-results`, de Data Is Better Together, con licencia Apache 2.0. Los prompts de Anima se redactaron a partir de conjuntos de etiquetas de `danbooru-tags-2024`, de isek-ai, publicado como CC0 1.0 segun lo declarado por el propio autor de la subida; el autor advierte de que los nombres de personajes conocidos pertenecen a sus propietarios. No se documenta ningun otro proceso de curacion, filtrado, anotacion humana ni evaluacion de calidad.

## Capacidades

- Suministro de prompts de texto a imagen para los modelos Anima y MOSS-Image, con dos estilos diferenciados: etiquetas seguidas de frases (Anima) y frases continuas (MOSS-Image).
- Integracion con Nightmare Mobile: la aplicacion descarga la lista en el primer toque y comprueba tamano y sha256 frente a `index.json`.
- Versionado por fichero: una version nueva se publica con un fichero nuevo y la anterior se mantiene disponible.
- Uso como fuente de aleatoriedad determinista y reproducible en una interfaz tipo dado.
- Idioma unico: ingles.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, function calling, capacidades de agente ni modo de pensamiento, porque no es un modelo generativo.

## Casos de uso

- Generacion aleatoria de imagenes en movil: Nightmare Mobile consume los ficheros para mostrar un prompt distinto al pulsar el "dado", de modo que el usuario obtiene combinaciones nuevas sin escribir indicaciones largas.
- Evaluacion comparativa de Anima frente a MOSS-Image: al existir listas separadas por modelo (360 y 300 prompts), se pueden lanzar los mismos prompts sobre ambas tuberias y comparar fidelidad y estetica con una muestra amplia.
- Pruebas de regresion de un pipeline de difusion: los prompts tienen una longitud acotada (90-120 palabras) y una estructura fija, lo que permite construir bancos de prueba estables y versionados para medir cambios de modelo o de cuantizacion.
- Seleccion de prompts para aplicaciones sin conexion: la app descarga la lista una vez y la reutiliza, por lo que la lista funciona como recurso empaquetado en una app Android.
- Investigacion sobre preferencias esteticas: los prompts derivados de `open-image-preferences-v1-results` pueden servir para construir estudios de preferencia humana al estilo de los datasets de imagenes comparadas.
- Estudio de estilos descriptivos en ingles: la diferencia entre el formato de etiquetas (procedente de danbooru) y el formato de frases permite analizar como afecta la estructura del prompt al resultado de la difusion.
- Creacion de material didactico: los prompts pueden reutilizarse como plantillas de ejemplo en talleres sobre ingenieria de prompts para modelos de texto a imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existe, ademas, evaluacion de calidad de los prompts, tasa de exito perceptiva ni comparativa de autores en la documentacion proporcionada.

## Requisitos de hardware

- VRAM para el propio conjunto de datos: practicamente nula; son ficheros JSON de, como maximo, unos pocos cientos de entradas de 90 a 120 palabras cada una, del orden de decenas de kilobytes.
- Almacenamiento: minimo; solo dos ficheros de prompts y un `index.json` de verificacion.
- GPU recomendadas para el conjunto: no aplica; no requiere GPU.
- GPU recomendadas para los modelos de destino (Anima y MOSS-Image): no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, como recurso de texto que es; la inferencia de los modelos de imagen que consume queda fuera del alcance de esta ficha.
- Opciones de despliegue: cualquier cliente HTTP o descarga de ficheros; la aplicacion Android lo descarga en el primer uso. No son necesarios vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste esta dominado por la generacion de imagen, que no se documenta.

## Comparativa con modelos similares

| Conjunto de datos | Contenido | Tamano | Idioma | Licencia | Uso previsto |
|---|---|---|---|---|---|
| `AbrahamPJ/nightmare-prompts` | Prompts para Anima y MOSS-Image | 660 prompts (360 + 300) en dos ficheros | Ingles | Apache 2.0 | App movil Nightmare Mobile, pruebas reproducibles |
| `data-is-better-together/open-image-preferences-v1-results` | Resultados de preferencias de imagenes | No disponible | No disponible en esta ficha | Apache 2.0 | Generacion de imagenes orientada a preferencias |
| `isek-ai/danbooru-tags-2024` | Conjuntos de etiquetas Danbooru | No disponible | No disponible en esta ficha | CC0 1.0 (segun el autor de la subida) | Etiquetas de estilos y personajes |

La tabla anterior compara fuentes declaradas del autor, no modelos homologos de generacion; no se han identificado en la informacion proporcionada otros conjuntos de prompts equivalentes para estos mismos modelos de imagen.

## Limitaciones y advertencias

- No es un modelo: no se puede invocar para generar texto, imagenes ni embeddings. Cualquier evaluacion que espere pesos, configuracion o tokenizador resultara vacia.
- Solo cubre ingles; no hay versiones en castellano ni en otros idiomas.
- Los prompts derivados de `danbooru-tags-2024` pueden incluir nombres de personajes conocidos, cuyos derechos pertenecen a sus propietarios, tal como advierte el propio autor; la licencia Apache 2.0 del conjunto no subsana esos derechos de terceros.
- El origen declarado de las etiquetas es CC0 1.0 segun la declaracion del autor de la subida, no una verificacion independiente.
- No hay informacion sobre sesgos, toxicidad, contenido sensible ni filtrado de los prompts; en entornos de produccion conviene revisar las listas antes de exponerlas al usuario final.
- No se documenta un esquema JSON formal mas alla de los campos `id` y `text`; los consumidores deberian validar la estructura y el sha256 frente a `index.json`.
- El repositorio registra 0 descargas y 0 me gusta, por lo que no hay evidencia publica de uso ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-prompts
- Aplicacion Nightmare Mobile (GitHub): https://github.com/AbrahamPaulJ/nightmare-mobile
- Dataset de origen de los prompts MOSS-Image: https://huggingface.co/datasets/data-is-better-together/open-image-preferences-v1-results
- Dataset de origen de los prompts Anima: https://huggingface.co/datasets/isek-ai/danbooru-tags-2024
