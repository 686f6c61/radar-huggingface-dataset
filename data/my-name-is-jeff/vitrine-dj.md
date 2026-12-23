# My-Name-Is-Jeff/vitrine-dj

## Resumen

Vitrine DJ es un paquete de datos precomputados, no un modelo de lenguaje, publicado por el usuario My-Name-Is-Jeff bajo el identificador `My-Name-Is-Jeff/vitrine-dj`. Contiene ficheros binarios (`.vsm`) con los embeddings de 64 dimensiones generados por Track2Vec, un modelo de recomendacion musical de GD Studio dentro del proyecto Embeat, que asigna a cada cancion un vector de 64 numeros de forma que las canciones que aparecen juntas en playlists quedan proximas en el espacio vectorial.

El proposito es alimentar el DJ de Vitrine, un tweak de Spotify para iOS que elige canciones compatibles entre si. La consulta se ejecuta en el propio telefono, de modo que no se envia informacion de las canciones a ningun servidor. El repositorio incluye dos ficheros: uno con 500.000 canciones (14.099.707 bytes) y otro con 1.093.603 canciones (30.802.772 bytes), ambos verificables por tamano y SHA-256.

Es relevante porque demuestra un patron de despliegue de recomendacion en el borde (on-device) con un formato binario compacto (unos 28 bytes por cancion en el fichero grande) y una evaluacion ciega con modelos de lenguaje como jueces, aunque el alcance es muy acotado y el repositorio no contiene pesos de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal desplegada; paquete de embeddings (Track2Vec, modelo base `GD-Studio/embeat-track2vec`) |
| Parametros totales | No disponible (el repo no incluye pesos; tamano del repo 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Embeddings de 64 dimensiones cuantizados a int8 respecto a la media global, con paso de redondeo float32 |
| Idiomas soportados | No disponibles (no aplica; el contenido son identificadores hash de canciones) |
| Licencia | MIT (codigo y pesos de Track2Vec); el dataset de Embeat es CC-BY-NC 4.0 y no esta incluido |
| Formato de pesos | `.vsm` (VSM1), binario little-endian con columnas comprimidas en deflate |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye una red: empaqueta las salidas de Track2Vec, un modelo de GD Studio (Embeat) que proyecta cada cancion en un vector de 64 dimensiones entrenado para que canciones co-ocurrentes en playlists tengan vectores similares. Los detalles de arquitectura, numero de tokens o datos de entrenamiento de Track2Vec no se especifican en la model card y no estan disponibles en la informacion proporcionada.

El formato VSM1 se organiza asi: cabecera `VSM1`, numero de canciones (uint32), dimension 64 (uint32) y paso de redondeo (float32); a continuacion la media de todas las canciones como 64 valores float32; despues 68 columnas de un byte por cancion, cada una con longitud uint32 y comprimida con deflate crudo salvo que la longitud coincida con el numero de canciones. Las canciones se ordenan por hash: las cuatro primeras columnas contienen los huecos entre hashes (byte bajo primero) y las 64 restantes los valores int8 respecto a la media. Para comparar dos canciones se multiplica por el paso, se suma la media y se calcula el coseno.

## Capacidades

- Recuperacion de canciones compatibles por similitud coseno en un espacio de 64 dimensiones.
- Busqueda de una cancion por los cuatro primeros bytes del SHA-256 de su identificador de Spotify.
- Ejecucion completamente local en el dispositivo, sin llamadas de red.
- Integracion con el DJ de la app Vitrine para seleccionar la siguiente cancion de una sesion.
- Verificacion de integridad mediante tamano y SHA-256 de cada fichero.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Seleccion de siguiente cancion en sesiones de DJ dentro de Vitrine: la app carga el `.vsm` y elige, entre las canciones candidatas, la de mayor coseno con la cancion actual, con una latencia de microsegundos por consulta al ser un producto escalar de 64 dimensiones.
- Radio por artista: el fichero de 500.000 canciones obtiene 3,59 de 5 en las 22 pruebas de radio por artista frente a 3,09 sin fichero, por lo que es la opcion recomendada para este caso.
- Filtrado por estado de animo o genero: en las 123 peticiones de ese tipo el fichero mejora de 4,19 a 4,56 sobre 5, util para construir listas tematicas sin servidor.
- Recomendacion offline en movilidad: al residir todo en el telefono (14 MB o 30,8 MB), funciona sin conexion y sin exponer el historial de escucha.
- Prototipado de sistemas de recomendacion musical: el formato VSM1 sirve como referencia para empaquetar embeddings cuantizados a int8 con deflate y comparar por coseno.
- Evaluacion de recomendadores con LLM como juez: el metodo de la model card (145 conjuntos de cinco canciones puntuados por modelos de lenguaje) es reutilizable para medir coherencia de playlists.
- Distribucion ligera de un indice vectorial en apps moviles con verificacion criptografica de integridad en la descarga.

## Benchmarks y rendimiento

La model card reporta una prueba ciega de 145 conjuntos en la que modelos de lenguaje contaron cuantas de las cinco canciones de cada conjunto encajaban (escala sobre 5):

| Tarea | Sin fichero | 500.000 canciones | Todas las canciones |
|---|---:|---:|---:|
| 123 peticiones (estado de animo, genero) | 4,19 | 4,56 | 4,56 |
| 22 radios por artista | 3,09 | 3,59 | 3,34 |

La diferencia entre ambos ficheros en radios por artista queda dentro del margen del azar, segun el autor. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 14.099.707 bytes (fichero de 500.000 canciones) o 30.802.772 bytes (1.093.603 canciones); unos 28 bytes por cancion en el fichero grande.
- Memoria en ejecucion: no disponible de forma explicita; el indice completo descomprimido ocupa del orden de 68 bytes por cancion mas la cabecera, es decir, aproximadamente 34 MB para 500.000 canciones y 74 MB para 1.093.603.
- VRAM: no aplica; no hay inferencia de red neuronal en el dispositivo, solo productos escalares de 64 dimensiones.
- GPU: no se requiere GPU; el calculo cabe en CPU de movil.
- Cabe en cualquier iPhone compatible con el tweak Vitrine; no hay requisitos de GPU de escritorio.
- Opciones de despliegue: la app Vitrine en iOS; el formato VSM1 es documentado y legible por cualquier implementacion propia. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del calculo (coseno de 64 dimensiones con busqueda por hash) se espera del orden de microsegundos por consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del embedding | Cobertura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vitrine DJ (este repo) | Paquete de embeddings cuantizados | 64 (int8) | 500.000 o 1.093.603 canciones | MIT | Hugging Face, 0 descargas |
| GD-Studio/embeat-track2vec | Modelo base de embeddings | 64 | Todas las canciones de Track2Vec | MIT (codigo y pesos) | Hugging Face |
| Dataset Embeat | Dataset de playlists | No aplica | No especificada | CC-BY-NC 4.0 | Hugging Face (no incluido en este repo) |

No se dispone de informacion sobre otros recomendadores musicales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye canciones publicadas despues del entrenamiento de Track2Vec.
- No incluye titulos, artistas ni identificadores de cancion: solo los cuatro primeros bytes del SHA-256 del identificador de Spotify, lo que implica colisiones teoricas y la imposibilidad de auditar que cancion es cada vector.
- El fichero grande no mejora al pequeno en radios por artista (3,34 frente a 3,59, diferencia dentro del azar), por lo que el autor recomienda empezar por el de 500.000 canciones.
- La evaluacion se basa en 145 conjuntos puntuados por modelos de lenguaje, una muestra pequena y con juez automatico, no en metricas de recuperacion estandar ni en pruebas con usuarios.
- La licencia MIT cubre codigo y pesos de Track2Vec, pero el dataset de Embeat es CC-BY-NC 4.0 y no esta incluido; cualquier uso que reconstruya datos derivados del dataset debe respetar esa restriccion no comercial.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB en la metadata de Hugging Face, lo que sugiere que los ficheros pueden no estar realmente alojados o que la metadata no refleja su contenido; conviene verificar antes de depender de el.
- El modelo base esta marcado como `quantized` respecto a `GD-Studio/embeat-track2vec`, de modo que la precision numerica es inferior a la de los embeddings originales en float32.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/My-Name-Is-Jeff/vitrine-dj
- Modelo base Track2Vec: https://huggingface.co/GD-Studio/embeat-track2vec
- Proyecto Vitrine (tweak de Spotify para iOS): https://github.com/My-Name-Is-Jeff/vitrine
