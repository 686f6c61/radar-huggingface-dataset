# Barium3/Bimo

## Resumen

Bimo es un modelo generativo especializado en escritura manual china que produce trazos como secuencias de movimiento de lapiz en lugar de imagenes rasterizadas. Cada punto de la secuencia incluye coordenadas x e y ademas de una marca de inicio de trazo, lo que permite dibujar, reproducir o exportar los resultados como SVG. Lo desarrolla el autor independiente Barium3 y la version publicada en este repositorio es la 0.1.0, con un tamano de repositorio de 0,1 GB.

El modelo resuelve un problema especifico: generar trayectorias de escritura plausibles para caracteres chinos, incluyendo caracteres no presentes en el vocabulario nativo mediante un planificador estructural compartido. El vocabulario base cubre 3.961 simbolos, de los cuales 3.876 son caracteres han nativos; la lista estandar de 8.105 caracteres han utiliza 3.870 etiquetas nativas y las 4.235 restantes se generan con el planificador estructural. Ademas, el repositorio incluye tablas de 8.097 descomposiciones basicas, 8.105 codigos de orden de trazos y 90.405 descomposiciones adicionales para busqueda y composicion recursiva.

Es relevante ahora por su enfoque ligero y portable: los mismos recursos congelados se usan desde Python (paquete `bimo-ink` en PyPI, con nombre de importacion y comando `bimo`) y desde el navegador (paquete `@barium3/bimo` en npm, con Node.js 20 o superior), lo que permite ejecutar la generacion de trazos tanto en servidor como en cliente web sin infraestructura de GPU dedicada descrita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la model card; el repo contiene pesos backbone en safetensors) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (el repo distribuye 7 archivos de modelo) |

Datos adicionales del repositorio y de la model card:

| Elemento | Detalle |
|---|---|
| Vocabulario base | 3.961 simbolos, incluidos 3.876 caracteres han |
| Lista estandar de caracteres han | 8.105 caracteres (3.870 nativos, 4.235 via planificador estructural) |
| Estilo | Un unico vector de estilo por defecto de 128 dimensiones |
| Descomposiciones | 8.097 basicas + 90.405 extendidas |
| Codigos de orden de trazos | 8.105 |
| Limite de puntos por glifo | 550 puntos (verificable en `glyph["cap"]`) |
| Version en el repo | Bimo 0.1.0 |
| Tamano del repositorio | 0,1 GB |
| Entradas y salidas | Texto en chino, expresiones de componentes (p. ej. `⿰氵木`) y caracteres mixtos (p. ej. `山[沐⿰]水`) como entrada; secuencias de puntos x, y y marca de inicio de trazo como salida |

## Arquitectura y entrenamiento

La model card describe un backbone de generacion de trayectorias de lapiz entrenado sobre CASIA-OLHWDB, la base de datos de escritura manual china en linea y fuera de linea de Liu et al. (ICDAR 2011). El backbone se distribuye en el directorio `base`, junto con su configuracion y su vocabulario de 3.961 simbolos. No se especifica en la informacion disponible el tipo exacto de arquitectura del backbone (transformer, SSM u otra), ni el numero de parametros, ni la composicion detallada del dataset o el numero de tokens de entrenamiento.

El sistema incorpora un planificador estructural compartido (directorio `structure`) para caracteres no codificados y expresiones de componentes. Segun la model card, este planificador se entreno por separado a partir de planes nativos y de trayectorias sinteticas producidas por el backbone congelado. El vector de estilo por defecto (128 dimensiones, directorio `style`) se codifico a partir de escritura generada condicionada aguas arriba por un unico escritor de estudio. El repositorio no contiene muestras crudas de escritura, mapeos de identidad de escritores, estado del optimizador ni vectores de extension por caracter.

No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion. Los recursos se distribuyen con verificacion de revision fijada: el cliente Python fija una revision concreta de recursos y comprueba descriptor, manifiestos y hashes de archivos, con opcion offline (`local_files_only=True` / `--offline verify`).

## Capacidades

- Generacion de escritura manual china como secuencias ordenadas de puntos (x, y, marca de inicio de trazo), con reproduccion trazo a trazo.
- Exportacion de los resultados a SVG, tanto dibujando el resultado (`to_svg`) como preparando una reproduccion animada (`replay`).
- Generacion de caracteres nativos del vocabulario de 3.876 caracteres han y de simbolos del vocabulario de 3.961 entradas.
- Generacion de caracteres no codificados en el backbone (4.235 de la lista estandar de 8.105) mediante el planificador estructural compartido.
- Composicion de expresiones de componentes: la API `compose("⿰氵木")` implica soporte de expresiones de ideogramas IDS (izquierda-derecha, entre otras consultadas en las tablas).
- Entrada mixta de texto y expresiones de componentes en una misma frase, como `山[沐⿰]水`, util para escritura a media frase con componentes intercalados.
- Escritura continua: los ejemplos publicos incluyen "continuous writing" (escritura continua), aunque la propia model card advierte que puede derivar y omitir trazos.
- Continuacion a media palabra: los ejemplos publicos incluyen "handwriting completion" (半字续写).
- Ejecucion local multiplataforma: cliente Python 3.11+ (macOS y Linux) con `bimo-ink[inference]`, y cliente de navegador con `@barium3/bimo` sobre Node.js 20+.
- Ejecucion offline con servidor de recursos del propio cliente y verificacion por hashes.
- No se indica soporte de tool calling, modo de razonamiento, vision, audio, ni otras modalidades en la informacion disponible.

## Casos de uso

- Generacion de caligrafia en aplicaciones educativas de aprendizaje de chino: el modelo produce el orden y la trayectoria de cada trazo, lo que permite animar la escritura correcta de los 8.105 caracteres han de la lista estandar y de caracteres no nativos via planificador estructural, con `replay` para reproducir la animacion.
- Integracion en editores y herramientas de anotacion: exportacion directa a SVG (`to_svg`) para incrustar trazos como vector en documentos, plantillas o interfaces, manteniendo escalabilidad sin perdida.
- Renderizado en el navegador sin servidor de inferencia: con `@barium3/bimo` y los siete archivos del modelo copiados a `public/assets/`, se puede generar trazos en HTML5/canvas o SVG sirviendo la aplicacion por HTTPS o localhost, con el mismo modelo congelado que en Python.
- Generacion de conjuntos de datos sinteticos de trayectorias para entrenar o evaluar reconocedores de escritura en linea: las secuencias de puntos con marca de inicio de trazo son comparables en formato a los datos de CASIA-OLHWDB, aunque sin presion ni tiempos reales.
- Escritura a media frase o continuacion de caracteres incompletos: los ejemplos de "handwriting completion" permiten completar trazos parciales en demostraciones interactivas; se debe validar visualmente el resultado porque, segun la model card, la continuacion parcial puede derivar.
- Composicion de caracteres poco comunes o fuera de la lista: mediante las 90.405 descomposiciones extendidas y la composicion recursiva se pueden construir glifos que no estan en el vocabulario nativo, util en herramientas de ensenanza de caracteres raros o en tipografias personalizadas.
- Aplicaciones artisticas y de firma estilizada: el vector de estilo de 128 dimensiones condiciona el estilo de la escritura, lo que permite una estetica consistente y reproducible en catalogos o generacion de carteles.
- Demostraciones web ligeras: el tamano del repositorio (0,1 GB) facilita distribuir el modelo en paginas estaticas o instalaciones locales sin GPU de gran formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de evaluacion y limitaciones del repositorio GitHub (`MODEL_CARD.md` / `MODEL_CARD.zh-CN.md`), pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0,1 GB, por lo que el peso de los archivos es reducido, pero no se especifica la memoria necesaria en ejecucion. (Dato derivado de los archivos, no de una cifra publicada.)
- GPU recomendadas: no disponible; la informacion proporcionada no enumera GPU.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos que indiquen si requiere CUDA o si funciona en CPU; la existencia de un cliente JavaScript para navegador sugiere ejecucion en entornos ligeros, pero no se detalla el backend.
- Opciones de despliegue: paquete Python `bimo-ink` con extra `inference` (Python 3.11+, macOS/Linux), comandos `python -m bimo download` y `python -m bimo --offline verify`; y paquete npm `@barium3/bimo` con Node.js 20+, comando `bimo-copy` y servicio de `public/` por HTTPS o localhost.
- Latencia y throughput estimados: no disponibles.
- Restricciones de ejecucion: el cliente fija una revision concreta de recursos y verifica descriptor, manifiestos y hashes; al mover archivos hay que conservar la estructura de directorios.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada modelos comparables documentados con parametros, contexto, rendimiento y licencia. No disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bimo 0.1.0 | No disponible | No disponible | No disponible | No disponible | Hugging Face, PyPI (`bimo-ink`), npm (`@barium3/bimo`) |
| Alternativas de generacion de escritura china | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Fidelidad del glifo no garantizada: la model card advierte explicitamente que "un lookup o un paro normal no garantiza escritura legible"; el resultado debe inspeccionarse visualmente.
- Limite de 550 puntos por glifo: el campo `glyph["cap"]` permite comprobar si un glifo alcanza este limite, lo que puede produnde truncamientos en trazos complejos.
- Escritura continua y continuacion parcial: la propia documentacion senala que pueden aparecer derivas o trazos omitidos.
- Ausencia de presion y de tiempos reales: la salida son puntos x, y y marca de inicio de trazo; no contiene presion de lapiz ni temporalizacion fiable, lo que limita su uso para tareas que dependan de dinamica de la pluma.
- Cobertura de caracteres: de la lista estandar de 8.105 caracteres han, 3.870 son nativos y 4.235 dependen del planificador estructural, con mayor riesgo de ilegibilidad.
- Unico idioma soportado: chino (`zh`). No hay evidencia de soporte multilingue.
- Unico estilo por defecto: el repositorio solo incluye un vector de estilo de 128 dimensiones; no se distribuyen vectores de extension por caracter.
- Licencia no disponible: el repositorio no declara licencia, lo que impide confirmar las condiciones para uso comercial o redistribucion; debe consultarse con el autor antes de integrarlo en produccion.
- Sin datos de sesgo documentados: la informacion disponible no describe sesgos conocidos.
- Riesgo de alucinacion en sentido estricto: no aplica al formato generativo de trazos, pero la model card advierte de trazos incorrectos, omitidos o derivados; el riesgo es de incoherencia grafica, no de contenido textual.
- Dependencia de revision fijada: el cliente Python comprueba hashes y revision; cambiar o mover archivos sin conservar la estructura rompe la ejecucion.
- No se distribuyen datos crudos de escritura ni mapeos de escritor, lo que puede limitar la reproducibilidad de estudios sobre estilos.
- Informacion tecnica incompleta para produccion: no hay datos publicados de arquitectura del backbone, parametros, licencia, benchmarks, VRAM, latencia o throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Barium3/Bimo
- Revision de recursos fijada por el cliente: https://huggingface.co/Barium3/Bimo/tree/542d77e85394d3f308589e56c58b58c09b2003be
- Repositorio GitHub: https://github.com/barium3/Bimo
- Subcarpeta Bimo.js: https://github.com/barium3/Bimo/tree/main/js
- Guia de despliegue (ingles): https://github.com/barium3/Bimo#deployment
- Guia de despliegue (chino): https://github.com/barium3/Bimo/blob/main/README.zh-CN.md#部署
- Evaluacion y limitaciones (ingles): https://github.com/barium3/Bimo/blob/main/MODEL_CARD.md
- Evaluacion y limitaciones (chino): https://github.com/barium3/Bimo/blob/main/MODEL_CARD.zh-CN.md
- Inventario de fuentes (ingles): https://github.com/barium3/Bimo/blob/main/THIRD_PARTY.md
- Inventario de fuentes (chino): https://github.com/barium3/Bimo/blob/main/THIRD_PARTY.zh-CN.md
- Paquete PyPI: https://pypi.org/project/bimo-ink/
- Paquete npm: https://www.npmjs.com/package/@barium3/bimo
- Demo de "handwriting completion": https://editor.p5js.org/barium1022/full/CO3nbthYz
- Demo de "continuous writing": https://editor.p5js.org/barium1022/full/ItHQX9_sW
- Base de datos CASIA-OLHWDB: https://nlpr.ia.ac.cn/databases/handwriting/Home.html
- Referencia: C.-L. Liu, F. Yin, D.-H. Wang y Q.-F. Wang, "CASIA online and offline Chinese handwriting databases", ICDAR 2011, pp. 37-41.
