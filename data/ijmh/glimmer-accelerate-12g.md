# ijmh/Glimmer-Accelerate-12G

## Resumen

Glimmer Accelerate 12G es un kit de herramientas de inferencia local en Windows publicado por el usuario ijmh, distribuido como repositorio companion (lanzadores, benchmarks y ficheros de medicion) para ejecutar los pesos GGUF del modelo Muse Glimmer 1.5 30B Mix-12G del proveedor OrcaRouter sobre una unica GPU de 12 GB, con la RTX 3060 como plataforma de referencia. El repositorio no contiene pesos: los el articulo describe lanzadores que arrancan `llama-server` de llama.cpp con seis perfiles distintos de contexto y decodificacion especulativa.

La propuesta resuelve un problema concreto de despliegue local: conseguir que un modelo de 30B en cuantizacion Mix-12G quepa enteramente en 12 GB de VRAM, manteniendo la mayor parte de las capas en GPU (49/53 en 4K, 53/53 en 8K y 16K, 52/53 en 32K con cache KV Q8_0) y documentando el compromiso entre velocidad, longitud de contexto y calidad de respuesta. Los perfiles pasan de 4.096 a 32.768 tokens de contexto y usan decodificacion especulativa de coincidencia repetida para acelerar la generacion.

Es relevante ahora porque los pesos del modelo base se han publicado recientemente (la instalacion del toolkit se documento el 20 de diciembre de 2026) y porque el autor publica mediciones reproducibles (tasas de decodificacion, tiempo hasta el primer token, tiempos totales) en lugar de estimaciones teoricas, con la ventana de contexto, el numero de capas en GPU y los resultados de acierto como variables de control. El repositorio tiene 0 descargas y 0 likes: es un artefacto muy reciente y con poca validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base del orden de 30B descrito como Mix-12G; el toolkit solo documenta los parametros de inferencia) |
| Parametros totales | 30B (segun el nombre de los pesos base: Muse Glimmer 1.5 30B Mix-12G) |
| Parametros activos | no disponible (no se indica que sea MoE en la informacion disponible) |
| Longitud de contexto | 4.096, 8.192, 16.384 y 32.768 tokens segun el perfil del lanzador |
| Tipos de cuantizacion | GGUF Mix-12G (weights del modelo base); cache KV Q8_0 en el perfil 32K, con Q4_0 probado solo de forma experimental |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | MIT (repositorio); licencia de los pesos base no indicada en la informacion disponible |
| Formato de pesos | GGUF (weights descargados aparte desde OrcaRouter); el repositorio no contiene pesos (tamano 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base: los pesos corresponden a Muse Glimmer 1.5 30B Mix-12G de OrcaRouter, una variante abliterated en GGUF con cuantizacion denominada Mix-12G, nomenclatura que sugiere un empaquetado mixto de precisiones pensado para encajar en 12 GB de VRAM. No se detallan numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF, DPO o similar. Todo el contenido tecnico del repositorio se refiere a la pila de inferencia, no al entrenamiento.

La innovacion tecnica visible esta en la capa de ejecucion sobre llama.cpp: los lanzadores ajustan el objetivo de reserva de memoria de la GPU (de 768 a 160 MiB en los perfiles de 8K frente al perfil original), habilitan decodificacion especulativa mediante coincidencia de texto repetido (los perfiles "Fast" usan coincidencias mas cortas) y controlan la colocacion de capas en GPU. En el perfil de 32K se introduce una cache KV en Q8_0 para que 52 de las 53 capas quepan en GPU; reducirla a Q4_0 permitiria 53/53 y ahorraria un 4,3% en tres peticiones, pero el autor descarta Q4_0 para el lanzador distribuido por falta de evidencia sobre la calidad de razonamiento. No se modifican los pesos en ningun perfil.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno local, con ventana de contexto configurable de 4K a 32K tokens.
- Razonamiento de tipo tecnico en los dominios evaluados por el autor: aritmetica, calculo, circuitos electronicos, Python y logica (20/20 respuestas correctas en el conjunto de pruebas de ingenieria).
- Seguimiento de instrucciones de longitud acotada y generacion con limite de tokens (los benchmarks usan un tope de 4.096 tokens de respuesta).
- Recuperacion de informacion concreta en documentos largos: el autor demuestra localizacion de un valor de seis digitos al inicio, en medio y al final de documentos de 28.146 a 28.150 tokens de entrada.
- Decodificacion especulativa activada desde los lanzadores "Fast" para reducir latencia sin cambiar los pesos.
- Capacidad multilingue: no disponible; la model card declara unicamente ingles.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no documentado en la informacion disponible.

## Casos de uso

- Ingenieria asistida local sin conexion: ejecutar un modelo de 30B en una RTX 3060 de 12 GB con el perfil 16K Fast permite responder preguntas de calculo, circuitos y Python con 21,96 tokens/s de mediana y 9,31 s hasta el primer texto, con 20/20 respuestas correctas en el conjunto de prueba del autor.
- Analisis de documentos extensos en escritorio: el perfil 32K con cache KV Q8_0 procesa documentos de unas 28.000 palabras y localiza valores concretos al inicio, en medio y al final, util para contratos, informes o registros donde la posicion de la informacion es arbitraria.
- Privacidad en el tratamiento de datos: al ejecutarse contra `127.0.0.1` con llama.cpp, los mensajes no salen del equipo, lo que encaja en flujos con datos personales o propiedad intelectual que no pueden pasar por API en la nube.
- Prototipado offline y desarrollo de aplicaciones: el toolkit expone un servidor `llama-server` local con seis perfiles, de modo que un desarrollador puede fijar uno por aplicacion y reproducir las mediciones del autor con los mismos parametros.
- Evaluacion comparativa de configuraciones de inferencia: los ficheros de benchmark incluidos permiten medir el efecto de la decodificacion especulativa, la reserva de memoria y la precision de cache KV sobre el mismo modelo, sin tocar los pesos.
- Entornos con GPU modesta y requisito de contexto largo: para equipos con 12 GB de VRAM, el perfil 32K acepta 52/53 capas en GPU con 15,21 tokens/s de decodificacion, frente a quedarse en 8K con 22,03 tokens/s; el usuario elige en funcion de si prioriza longitud de contexto o velocidad.
- Segunda ronda de preguntas sobre un documento ya leido: en cuatro conversaciones sinteticas de dos turnos con entradas de hasta unos 14.000 tokens, los perfiles 16K y 16K Fast resolvieron 8/8 y el tiempo de seguimiento fue de 10,34 s en Fast frente a 11,51 s en el estandar.

## Benchmarks y rendimiento

Los datos provienen de una sola maquina Windows con RTX 3060 12 GB y un conjunto de pruebas propio del autor. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks publicos en la informacion disponible.

Prueba de ingenieria, 20 preguntas, tope de 4.096 tokens de respuesta, mismas semillas:

| Metrica | 16K | 16K Fast |
|---|---:|---:|
| Respuestas correctas | 20/20 | 20/20 |
| Respuestas truncadas | 0 | 0 |
| Velocidad mediana de decodificacion | 19,82 tok/s | 21,96 tok/s |
| Mediana tiempo al primer texto visible | 11,00 s | 9,31 s |
| Tiempo total de las 20 respuestas | 237,60 s | 219,54 s |
| Capas en GPU | 53/53 | 53/53 |

Comparativa de perfiles con seis peticiones de longitud fija (128 tokens generados por peticion, sin carga de modelo):

| Perfil | Contexto | Capas en GPU | Decodificacion mediana | Tiempo total |
|---|---:|---:|---:|---:|
| 4K original | 4.096 | 49/53 | 12,47 tok/s | 63,96 s |
| 8K | 8.192 | 53/53 | 20,32 tok/s | 36,13 s |
| 8K Fast | 8.192 | 53/53 | 22,03 tok/s | 33,31 s |

Perfil 32K con documentos de 28.146 a 28.150 tokens de entrada:

| Cache KV | Capas en GPU | Correctas | Decodificacion mediana | Tiempo mediano por peticion |
|---|---:|---:|---:|---:|
| Q8_0 (incluida) | 52/53 | 3/3 | 15,21 tok/s | 61,88 s |
| Q4_0 (solo experimento) | 53/53 | 3/3 | 16,74 tok/s | 58,77 s |

Dos turnos con entradas de hasta unos 14.000 tokens: 8/8 correctas en ambos perfiles, 87,42 s en Fast frente a 89,46 s en estandar; mediana de tiempo al primer texto de 6,38 s (Fast) frente a 6,17 s (estandar).

## Requisitos de hardware

- VRAM: 12 GB es el requisito de referencia (RTX 3060 12 GB). Los pesos Mix-12G estan empaquetados para ese presupuesto; no se documenta el uso exacto de memoria por perfil.
- Colocacion: 49/53 capas en GPU en 4K, 53/53 en 8K y 16K, 52/53 en 32K con cache KV Q8_0.
- Ajuste de memoria: la reserva objetivo de VRAM en los perfiles 8K y 16K baja de 768 a 160 MiB, lo que exige cerrar otras aplicaciones de GPU si la memoria es ajustada.
- GPU compatible: una RTX 3060 de 12 GB; no se documentan H100, A100 ni otras GPU en la informacion disponible.
- Entorno de ejecucion: Windows, Python 3.10 o superior con Tcl/Tk y una build CUDA de llama.cpp (release b13494) con las librerias de runtime junto a `llama-server.exe`.
- Despliegue: llama.cpp (`llama-server.exe`) con lanzadores `.cmd`; no se mencionan vLLM, Ollama, TGI ni otros backends.
- Latencia y throughput medidos: velocidad de decodificacion mediana entre 12,47 y 22,03 tok/s segun perfil; tiempo al primer texto entre 6,17 s y 11,00 s; en 32K el procesamiento del prompt consume unos 58 s de los 61,88 s de mediana por peticion.
- El servidor de chat escucha en `127.0.0.1` en un puerto libre; la configuracion persistente se reduce a dos rutas de fichero en `%LOCALAPPDATA%\GlimmerAccelerate\files.json`.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos comparables en la informacion disponible. El autor compara exclusivamente perfiles propios sobre el mismo modelo y el mismo hardware, por lo que no hay referencias frente a otros modelos de 30B, cuantizaciones de 12 GB o toolkits alternativos.

| Criterio | Glimmer Accelerate 12G (toolkit) | Modelo base Muse Glimmer 1.5 30B Mix-12G | Aplicacion chat de llama.cpp sin perfil optimizado |
|---|---|---|---|
| Tipo | Lanzadores, benchmarks y mediciones | Pesos GGUF | Uso manual de llama.cpp |
| Contexto | 4K a 32K por perfil | Limitado por la cache KV configurada | Definido por el usuario |
| Licencia | MIT | no disponible | MIT (llama.cpp) |
| Benchmark publico | no disponible | no disponible | no disponible |
| Datos de rendimiento | Mediciones propias en RTX 3060 | no disponibles | no disponibles |

## Limitaciones y advertencias

- El repositorio no contiene pesos (0,0 GB): sin descargar el GGUF de OrcaRouter, previo cumplimiento de sus requisitos de acceso, el toolkit no funciona.
- Las mediciones provienen de un unico PC Windows y de conjuntos de prueba reducidos (20 preguntas, tres documentos sinteticos, seis peticiones fijas); el propio autor advierte que tres consultas no bastan para concluir sobre la calidad de razonamiento con cache KV Q4_0.
- En el perfil 32K no se lleno la ventana completa de 32.768 tokens en las pruebas, de modo que el comportamiento en el limite no esta verificado.
- La decodificacion especulativa puede alterar la salida: en el benchmark de 8K Fast, cuatro de seis continuaciones coincidieron exactamente con el texto original, lo que implica divergencia en dos casos.
- Los pesos base declarados son una variante abliterated, lo que puede degradar la coherencia en dominios sensibles o aumentar la probabilidad de contenido inapropiado; no hay evaluaciones de seguridad publicadas.
- El idioma declarado es unicamente ingles; el rendimiento en castellano no esta documentado.
- La licencia MIT declarada en el repositorio cubre el toolkit, no los pesos del modelo base, cuya licencia no se indica en la informacion disponible; conviene verificar las condiciones de uso comercial en la pagina de OrcaRouter.
- El impacto de la decodificacion especulativa y de la cache KV reducida sobre la calidad del razonamiento se evaluo solo con puntuaciones de respuesta correcta en conjuntos pequenos, sin pruebas de alucinacion ni de sesgo.
- El proyecto es Beta 2, con 0 descargas y 0 likes en Hugging Face; no hay evidencia externa de estabilidad en produccion.
- El flujo de instalacion depende de reunir manualmente Python, una build CUDA concreta de llama.cpp y los pesos, con verificacion SHA-256 por parte del lanzador; cualquier desajuste de version del runtime puede romper la ejecucion.
- Los sesgos conocidos del modelo base no estan documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ijmh/Glimmer-Accelerate-12G
- Toolkit Windows: https://huggingface.co/ijmh/Glimmer-Accelerate-12G/resolve/main/Glimmer-Accelerate-12G-Windows.zip?download=true
- Pesos GGUF en OrcaRouter: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Proyecto en GitHub: https://github.com/ijmh2/glimmer-accelerate
- Guia de linea de comandos: https://huggingface.co/ijmh/Glimmer-Accelerate-12G/blob/main/GUIDE.md
- Release de llama.cpp para CUDA: https://github.com/ggml-org/llama.cpp/releases/tag/b13494
- Python para Windows: https://www.python.org/downloads/windows/
