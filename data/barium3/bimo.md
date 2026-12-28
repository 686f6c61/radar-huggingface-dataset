# Barium3/Bimo

## Resumen
Bimo (Barium3/Bimo) es un modelo especializado en la generacion de escritura manual china como secuencia de trayectorias de boligrafo. Cada punto de la trayectoria incluye coordenadas x e y y una marca de inicio de trazo, lo que permite dibujar los trazos en orden, reproducirlos o exportarlos como SVG. Lo desarrolla el usuario Barium3 y se distribuye como un repositorio de archivos de inferencia para la version Bimo 0.1.0, con clientes en Python (paquete `bimo-ink`) y en navegador (Bimo.js) que comparten los mismos recursos congelados.

El modelo no es de proposito general: trabaja con un vocabulario de 3.961 simbolos, de los cuales 3.876 son caracteres Han nativos, y complementa la cobertura mediante un planificador estructural para caracteres no codificados y expresiones de componentes (por ejemplo, composiciones del tipo `⿰氵木`). El backbone se entreno sobre CASIA-OLHWDB y el planificador se entreno por separado con planes nativos y trayectorias sinteticas generadas por el backbone congelado.

Su relevancia actual es acotada pero especifica: cubre la sintesis de trazos de escritura china con control de orden de trazos y exportacion vectorial, util para aplicaciones de caligrafia, visualizacion educativa y generacion de SVG, aunque con limitaciones explicitas del autor (tope de 550 puntos por glifo, deriva en escritura continua, sin presion ni tiempos reales y sin garantia de legibilidad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio organiza pesos de backbone, planificador estructural y vector de estilo; no se detalla la arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Elemento | Detalle |
|---|---|
| Vocabulario base | 3.961 simbolos, con 3.876 caracteres Han nativos |
| Lista estandar de Han | 8.105 caracteres (3.870 con etiqueta nativa, 4.235 via planificador estructural) |
| Vectores de estilo | 1 vector por defecto de 128 dimensiones |
| Descomposiciones | 8.097 nucleos + 90.405 adicionales en `extended` |
| Codigos de trazo | 8.105 |
| Limite de puntos por glifo | 550 puntos (`glyph["cap"]`) |
| Tamano del repositorio | 0,1 GB |
| Version del modelo | Bimo 0.1.0 |

## Arquitectura y entrenamiento
El autor no publica detalles de la arquitectura de red del backbone (tipo de bloque, numero de capas ni dimensiones). Lo que si documenta es la organizacion de los artefactos: `base` con los pesos, la configuracion y el vocabulario de 3.961 simbolos; `style` con un unico vector de estilo de 128 dimensiones; `structure` con un planificador compartido para caracteres no codificados y expresiones de componentes; `symbols` con 8.097 descomposiciones basicas y 8.105 codigos de trazo; y `extended` con 90.405 descomposiciones adicionales para busqueda y composicion recursiva.

El backbone se entreno con CASIA-OLHWDB, la base de datos online y offline de escritura manual china de Liu et al. (ICDAR 2011). El planificador estructural se entreno de forma separada con planes nativos y trayectorias sinteticas producidas por el backbone congelado. El vector de estilo por defecto se codifico a partir de escritura generada, condicionada aguas arriba a un unico escritor de referencia del estudio. No hay datos publicados sobre numero de tokens, composicion exacta del dataset, ni sobre fases de RLHF/DPO. El repositorio no incluye muestras crudas de escritura, mapeo de identidad de escritores, estado del optimizador ni vectores de extension por caracter.

## Capacidades
- Generacion de escritura manual china como secuencia de puntos (x, y, marca de inicio de trazo), con orden de trazos.
- Dibujo progresivo de trazos, reproduccion (replay) y exportacion a SVG (metodos `to_svg` y `replay`).
- Composicion de glifos mediante expresiones de componentes, por ejemplo `⿰氵木`.
- Escritura mixta intercalando caracteres y expresiones entre corchetes, por ejemplo `山[沐⿰]水`.
- Cobertura de 3.870 caracteres Han nativos; el resto de la lista estandar de 8.105 se resuelve con el planificador estructural.
- Busqueda y composicion recursiva sobre 90.405 descomposiciones adicionales.
- Uso en Python (`bimo-ink`) y en navegador (Bimo.js), compartiendo recursos congelados.
- Verificacion offline de recursos, con comprobacion de descriptor, manifiestos y hashes.
- No documentado: tool calling, function calling, agentes, razonamiento multietapa, vision, audio o modo de pensamiento. El autor no menciona etiquetas think.

## Casos de uso
- Generacion de SVG caligrafico para web: el modelo produce trayectorias de trazos que se exportan a SVG, adecuadas para mostrar animaciones de orden de trazos en paginas educativas.
- Ensenanza de orden de trazos: la marca de inicio de trazo y la secuencia ordenada permiten reproducir la escritura trazo a trazo en aplicaciones de aprendizaje de caracteres chinos.
- Creacion de glifos para caracteres raros o fuera de cobertura: mediante las 90.405 descomposiciones adicionales y la composicion recursiva se pueden construir glifos de caracteres no presentes en la lista nativa.
- Composicion basada en radicales: la expresion de componentes (`⿰氵木`) permite construir caracteres a partir de piezas conocidas en editores o conversores de fuentes.
- Integracion en navegador sin servidor: Bimo.js usa los mismos siete archivos de la instantanea, por lo que se puede desplegar la generacion de glifos en cliente, con la condicion de servir SDK y modelo desde el mismo origen.
- Procesamiento por lotes en Python: el cliente `bimo` permite generar y verificar recursos en local, util para pipelines de generacion de SVG o de comprobacion de cobertura sobre listas de caracteres.
- Estilizacion con un estilo de referencia: el vector de estilo de 128 dimensiones, aunque fijo por defecto, permite condicionar el aspecto de la escritura a partir de un escritor de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a una seccion de evaluacion y limitaciones en el repositorio de GitHub (`MODEL_CARD.md`), pero no se recogen metricas numericas en la model card.

## Requisitos de hardware
- Tamano de pesos: el repositorio completo ocupa 0,1 GB, por lo que la huella de almacenamiento y de memoria es pequena.
- VRAM estimada: no disponible; no se especifican pesos en parametros ni requisitos de memoria.
- GPU recomendadas: no disponibles; el cliente admite ejecucion con un numero de hilos configurable (`threads=1` en el ejemplo de la documentacion).
- Inferencia en CPU: el cliente Python `bimo-ink` y el SDK de navegador estan planteados para ejecutarse sin GPU dedicada en los ejemplos del autor (macOS y Linux), aunque no se publican latencias.
- Opciones de despliegue: cliente Python (`python -m bimo`), SDK de navegador (Bimo.js) y despliegue web con SDK y modelo servidos desde el mismo origen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye comparativas con otros modelos de generacion de escritura manual o de trayectorias de boligrafo.

## Limitaciones y advertencias
- Tope de 550 puntos por glifo; el autor recomienda comprobar `glyph["cap"]` para detectar si se ha alcanzado.
- El autor advierte de que una busqueda de descomposicion o una parada normal no garantizan que la escritura sea legible.
- La escritura continua y la continuacion de glifos parcialmente dibujados pueden derivar o perder trazos.
- Las trayectorias no incluyen presion del boligrafo ni tiempos reales.
- El modelo solo esta documentado para chino (zh); no se mencionan otros idiomas.
- Licencia no disponible: no hay informacion para evaluar el uso comercial.
- El repositorio no incluye muestras de escritura, mapeo de escritores, estado del optimizador ni vectores de extension por caracter.
- El cliente fija una revision concreta de recursos y verifica descriptores, manifiestos y hashes; al mover ficheros hay que mantener la estructura de directorios.
- El SDK de navegador debe servirse desde el mismo origen que los archivos del modelo.
- El autor no publica resultados de evaluacion ni de benchmarks en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Barium3/Bimo
- Revision fijada de recursos: https://huggingface.co/Barium3/Bimo/tree/542d77e85394d3f308589e56c58b58c09b2003be
- Repositorio GitHub: https://github.com/barium3/Bimo
- Bimo.js: https://github.com/barium3/Bimo/tree/main/js
- README del SDK de navegador: https://github.com/barium3/Bimo/blob/main/js/README.md
- README del SDK de navegador (chino): https://github.com/barium3/Bimo/blob/main/js/README.zh-CN.md
- Evaluacion y limitaciones: https://github.com/barium3/Bimo/blob/main/MODEL_CARD.md
- Evaluacion y limitaciones (chino): https://github.com/Barium3/Bimo/blob/main/MODEL_CARD.zh-CN.md
- README en chino: https://github.com/barium3/Bimo/blob/main/README.zh-CN.md
- Seccion de despliegue: https://github.com/barium3/Bimo/blob/main/README.zh-CN.md#部署
- Inventario de fuentes: https://github.com/barium3/Bimo/blob/main/THIRD_PARTY.md
- Inventario de fuentes (chino): https://github.com/barium3/Bimo/blob/main/THIRD_PARTY.zh-CN.md
- CASIA-OLHWDB: https://nlpr.ia.ac.cn/databases/handwriting/Home.html
- Referencia: C.-L. Liu, F. Yin, D.-H. Wang and Q.-F. Wang, "CASIA online and offline Chinese handwriting databases", ICDAR, 2011, pp. 37-41.
