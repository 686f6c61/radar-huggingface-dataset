# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantizacion mixta de terceros del checkpoint de diciembre de DeepSeek, DeepSeek-V4.1-Flash-1214, publicada por el usuario IndrasMirror el 14 de diciembre de 2026 y actualizada el 31 de diciembre. El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek; esta version redistribuye las capas expertas en un formato hibrido propietario XQ + EXL3 que comprime el modelo hasta 126 GiB y lo hace ejecutable en un PC de gama consumidora (una RTX 4090 con una RTX 3060 como tarjeta auxiliar, segun el autor).

La relevancia de la publicacion radica en dos caracteristicas: primero, la asignacion de bits por experto se hace midiendo el dano de cuantizacion de cada uno (sensibilidad por gradiente sobre el modelo padre), lo que el autor cifra en un 23 % menos de error modelado frente a un mapa solo EXL3 a 125 GiB; segundo, incluye un LoRA de "uncensor" que elimina los filtros de rechazo del modelo original. Todo ello va acompanado de un motor de inferencia propio, Xolotl, porque el formato de los expertos enrutados (tensores EXL3 trellis de tipo 254 en un fichero sidecar) no es compatible con llama.cpp, Ollama ni LM Studio.

La ficha se centra en los datos disponibles en la informacion publicada. No se han divulgado parametros totales ni activos, longitud de contexto, idiomas ni resultados de benchmarks estandar; todos esos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); atencion y capas compartidas no detalladas en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 12.861 expertos enrutados EXL3 (trellis, profundidad de codebook variable por experto), 1.512 expertos en XQ (ternario / 2 bits / 3 bits, estilo GPTQ), resto en MXFP4 nativo; denso en Q8_0 (servido como q6_K con `STRATA_DENSE_REQUANT=q6_K`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `DeepSeek-V4.1-Flash-1214-XQ-EXL3.xolotl` (fichero unico de 155 GB) y GGUF en `DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF/` (126 GiB); ambos requieren el motor Xolotl y un sidecar `V41-XQ-EXL3-1214.exl3/` |

Tamano del repositorio: 567,0 GB. Descargas: 21.363. Likes: 13.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (checkpoint interno 1214, de diciembre de 2026). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. La model card solo indica que 1214 es una actualizacion real respecto al checkpoint 1017: todos los expertos enrutados comparados cambiaron, por lo que calibracion, analisis de sensibilidad, sonda y asignacion de bits se rehicieron para 1214.

La innovacion principal de esta cuantizacion es su proceso de asignacion por dano medido. Cada banda de 5 capas se evaluo volviendo a los pesos del padre y puntuando el modelo contra la API de DeepSeek; con esos pesos se reasignaron los bits. El 20 de diciembre de 2026 se rehizo la asignacion con el metodo llamado Kintsugi: cambiaron de tipo 5.087 expertos (4.370 encodes EXL3 nuevos), con lo que en el conjunto `api1214` (238 casos) la NLL bajo de 0,7227 a 0,7145 y el top-1 subio de 0,8100 a 0,8118. Las capas 5-14 fueron las mas sensibles y recibieron mas bits. Ademas, el autor incluye archivos de "focus" (`focus/ds41-1214-focus-v2.str`, 160 KB, 8 capas) que actuan como direccion de direccionamiento en espacio de pesos para acortar las trazas de razonamiento: una direccion de fin de pensamiento combinada con una segunda direccion ortogonalizada contra bucles de comprobacion posteriores a la respuesta. Segun la model card, con los mismos seis task de agente, v2 reduce los tokens a un tercio respecto a Off y un 24 % por debajo de v1 Strong, con puntuacion media de 5,42 frente a 4,83 de Off y 4,50 de la API de DeepSeek.

## Capacidades

- Generacion de texto y razonamiento de cadena larga; el autor documenta trazas de pensamiento mas largas que la API de DeepSeek (1,32 a 1,43 veces mas tokens en 40 problemas de matematicas) y el fichero de focus las acorta.
- Razonamiento matematico: 39,5 de 40 problemas correctos con focus Off y 40 de 40 en el mejor ajuste; AIME 2025 (15 primeras) 15 de 15 con Off, 13-15 con focus.
- Tareas de agente multi-paso: bucle de llamada a herramientas en el entorno Xolotl, con puntuacion en Gauntlet v3-small (sin foco: 4,83; con focus v2: 5,42).
- Capacidad "uncensored": el autor aplica un LoRA de uncensor y la model card afirma que no hay filtros de rechazo, lo que convierte al modelo en una alternativa para tareas donde el modelo base declinaria responder.
- No se documentan capacidades de vision, audio ni soporte de function calling estandar mas alla del bucle de agente de Xolotl.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos y red-teaming: la version "uncensored" permite evaluar la robustez de los filtros del modelo base y estudiar elicitation de contenido sin rechazo. Es el caso de uso natural de este artefacto y el que el autor implica al aplicar el LoRA.
- Ejecucion local de un MoE grande en una estacion de trabajo con una RTX 4090 y una RTX 3060 (o 3090) como auxiliar: la cuantizacion XQ + EXL3 esta pensada para encajar 126 GiB en ese tipo de configuracion, con reparto de pesos entre tarjetas.
- Razonamiento matematico de tipo competicion en local: con los datos publicados (AIME 2025 y 40 problemas de nivel alto) el modelo puede servir para reproducir y comparar trazas de razonamiento de un modelo de la clase de DeepSeek sin pagar la API.
- Tareas de agente de larga duracion con control de coste de tokens: el fichero de focus v2 reduce las trazas de pensamiento a un tercio en los task de agente medidos, lo que abarata ejecuciones con muchos pasos.
- Experimentos de alineacion con direccionamiento en espacio de pesos: el repositorio incluye los ficheros de focus y documenta la edicion de las trazas de razonamiento sobre pesos congelados, un material directo para estudiar weight-space editing.
- Generacion de codigo en pipelines internos: no hay benchmark publico de codigo para este cuantizado, por lo que cualquier uso en CI/CD debe validarse antes; la cuantizacion mixta reduce la memora pero no se han medido tasas de acierto en lenguajes de programacion.

## Benchmarks y rendimiento

Los unicos resultados publicados se refieren a los experimentos propios del autor sobre el modelo cuantizado (no a benchmarks estandar). Se recogen tal cual:

| Prueba | Off | v1 Medium | v1 Strong | v2 | API de DeepSeek |
| --- | ---: | ---: | ---: | ---: | ---: |
| Seis task de agente (Gauntlet v3-small), puntuacion | 4,83 | 4,73 | 4,83 | 5,42 | 4,50 |
| Task de agente, tokens | 84,9K | 50,1K | 37,0K | 28,0K | 62,5K |
| Task de agente, tiempo (split 25 dic / 27 dic) | 1.251 s / — | 729 s / — | 554 s / 767 s | — / 593 s | no disponible |
| 40 problemas de matematicas, tokens frente a la API | 1,37 | 1,11 | 0,98 | no ejecutado | 1 |
| 40 problemas de matematicas, aciertos | 39,5 | 40 | 39 | no ejecutado | 40 |
| AIME 2025, problemas 1 a 15, aciertos | 15 | 14 | 13 | no ejecutado | 15 |
| AIME 2025, problemas 16 a 30, aciertos | 13 | 15 | 15 | no ejecutado | 15 |

El autor anota que en los task de agente la media es de tres ejecuciones a temperatura 1 (salvo API y v1 Strong en el split del 27 de diciembre), y que AIME es una sola ejecucion, por lo que una diferencia de uno o dos problemas puede ser azar. No se ha publicado nada de MMLU, HumanEval, GSM8K ni ningun otro benchmark comun. Tampoco hay comparativa con otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- Peso en disco: 155 GB para el fichero `.xolotl` unico; 126 GiB para la variante GGUF mas sidecar. El repositorio completo ocupa 567 GB.
- Configuracion minima publicada: RTX 4090 (tarjeta principal) mas una segunda tarjeta RTX 30 o 40 (por ejemplo 3060 o 3090) como auxiliar. El autor mide sobre 4090 + 3060.
- Existe una medicion de la comunidad con una RTX 5090 en el repositorio de Xolotl (`bench/results/2026-12-25-community-rtx-5090-ada-1214/README.md`).
- No es apto para GPU consumidoras unicas: el autor no reporta ninguna configuracion de una sola tarjeta de 24 GB.
- Opciones de despliegue: solo el motor Xolotl (libreria `xolotl`). La model card advierte explicitamente de que no es compatible con llama.cpp, Ollama ni LM Studio, aunque la variante GGUF tambien necesita Xolotl.
- Prestaciones: en los datos publicados, 593 s de media para seis task de agente con focus v2 sobre 4090 + 3060, con un reparto de RAM y build de motor fijos; no hay throughput en tokens/s publicado.
- Para usar los ficheros de focus hay que anteponer `XOLOTL_STEER=focus/ds41-1214-focus-v2.str` al comando de arranque; la variable acepta sufijo `:0` para dejarlo apagado hasta peticion explicita (`"focus": 0` o `1` en el cuerpo de la peticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor de inferencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored | no disponible (base MoE) | no disponible | `.xolotl` y GGUF+sidecar | MIT | Xolotl exclusivamente |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | pesos originales de DeepSeek, no disponibles en la informacion | no disponible | no disponible |
| Otras cuantizaciones del mismo padre (EXL3 puro a 125 GiB, citada en la model card) | no disponible | no disponible | EXL3 | no disponible | Xolotl |
| Llama.cpp / Ollama / LM Studio GGUF | no disponible | no disponible | GGUF estandar | no disponible | incompatible con este fichero |

El unico punto de comparacion documentado es el mapa EXL3 puro a 125 GiB, frente al cual el mapa mixto XQ + EXL3 reporta un 23 % menos de error modelado. No hay datos para comparar con alternativas de otro autor ni con modelos de otra familia.

## Limitaciones y advertencias

- Formato no estandar: los expertos enrutados estan en tensores EXL3 trellis (tipo 254) dentro de un sidecar. No funciona en llama.cpp, Ollama, LM Studio ni vLLM; solo con Xolotl. Si se cambia de motor de inferencia, hay que recuantizar.
- La cuantizacion introduce perdida medida: en el conjunto `api1214` la NLL es 0,7145 y el top-1 0,8118, frente a la API de DeepSeek. Es un modelo degradado, no una replica exacta del checkpoint original.
- Las trazas de razonamiento son mas largas que las de la API (1,32 a 1,43 veces mas tokens sin focus), lo que encarece en tiempo y contexto las tareas de razonamiento; el focus v2 corrige parte pero "cambia las respuestas" y viene desactivado por defecto.
- Los resultados de Agente y AIME son pocos casos y ejecuciones unicas en varios puntos; el propio autor advierte de que las diferencias de uno o dos aciertos pueden ser azar. No hay benchmarks estandar (MMLU, HumanEval, GSM8K).
- Version "uncensored": se eliminan los filtros de rechazo. El uso comercial y la exposicion de la salida a usuarios finales debe revisarse por riesgo de contenido inapropiado o danino, pese a la licencia MIT.
- Licencia MIT en el fichero, pero la model card no documenta las obligaciones derivadas del modelo base ni de los datos de entrenamiento. No hay informacion sobre uso comercial del checkpoint original.
- El reensamblado de ficheros (`reassemble.sh`) depende de `SHA256SUMS`; la actualizacion del 20 de diciembre reescribio los ficheros en el sitio, de modo que las descargas anteriores a esa fecha estan obsoletas.
- No se documentan sesgos, idiomas soportados ni longitud de contexto; no hay forma de evaluar riesgos de alucinacion ni comportamiento multilingue a partir de la informacion disponible.
- No existe soporte oficial de function calling estandar documentado; el bucle de agente depende de Xolotl y del entorno Gauntlet, con resultados medidos en un unico setup.
- El autor no publica el numero de parametros totales ni activos, lo que dificulta estimar capacidad residual del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Directorio GGUF: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored/tree/main/DeepSeek-V4.1-Flash-1214-XQ-EXL3-GGUF
- Repositorio del motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Medicion comunitaria con RTX 5090: https://github.com/Indras-Mirror/Xolotl/blob/main/bench/results/2026-12-25-community-rtx-5090-ada-1214/README.md
- Documentacion del metodo Xolotl Focus: https://github.com/Indras-Mirror/Xolotl/blob/main/src/ada/docs/models/deepseek41.md#xolotl-focus-shorter-thinking
- Metodo de direccionamiento en espacio de pesos (Concept Country): https://concept.country/research/weight-space-programming
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (sin URL proporcionada en la informacion disponible)
