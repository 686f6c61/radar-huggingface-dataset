# 4rc4n4/lilguy-minicpm5-2b-GGUF

## Resumen

lilguy-minicpm5-2b-GGUF es la parte "modelo" de lilguy, un asistente local de tamano reducido orientado a tareas cotidianas sobre ficheros en Linux. Lo desarrolla el usuario 4rc4n4 como un fine-tune LoRA de openbmb/MiniCPM5-2B, fusionado y exportado como un unico fichero Q8_0 GGUF para llama.cpp. El modelo tiene 2.516.756.480 parametros y se distribuye bajo licencia Apache 2.0.

No es un modelo conversacional generalista. Ha sido entrenado para emitir una unica accion por turno siguiendo el protocolo de linea propio de lilguy (`run`, `tool fs.read`, `tool fs.rename`, ..., `done`). El orquestador lilguy aporta las herramientas, el sandbox Linux (bubblewrap y Landlock) y las observaciones; el modelo solo decide el siguiente paso. Usado directamente como chat resulta poco util.

Su relevancia actual reside en el enfoque: un modelo de 2B parametros, ejecutable en CPU o en una GPU de consumo, capaz de resolver tareas de manipulacion de ficheros con verificacion por diff y confirmacion humana antes de aplicar cambios. La version 4.0 anade renombrado masivo de ficheros (espacios a guiones y relleno con ceros), y el autor reporta 95/100 en su suite held-out v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-2B); detalles internos no disponibles |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de servicio `llama-server -c 4096`) |
| Tipos de cuantizacion | Q8_0 (unico formato publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero de 2.679.706.816 bytes (2.50 GiB) |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B, un transformer de aproximadamente 2.500 millones de parametros. Sobre esa base se aplico un fine-tune LoRA orientado a un protocolo de acciones concreto, posteriormente fusionado con los pesos base y exportado a GGUF en cuantizacion Q8_0. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El aspecto tecnico destacable no es la arquitectura, sino el diseno del bucle de agente: el modelo emite una accion por turno en un protocolo de linea cerrado, lilguy valida y ejecuta la accion en un sandbox Linux aislado, devuelve la observacion y el modelo decide el siguiente paso. Todos los cambios se presentan como diff y requieren confirmacion explicita del usuario; ninguna modificacion llega al sistema de ficheros real sin aprobacion. El autor documenta cuatro versiones del modelo (v1 a v4), cada una ligada a una version concreta de la interfaz de lilguy, y el orquestador selecciona automaticamente el fichero adecuado. La inferencia se ejecuta con `temperature 0`, `seed 42`, `max_tokens 256` y el modo de razonamiento desactivado mediante la opcion `enable_thinking: false`; con el razonamiento activado el modelo no emite accion alguna.

## Capacidades

- Emision de acciones de sistema de ficheros en el protocolo de lilguy: `run`, `tool fs.read`, `tool fs.rename`, entre otras, y terminacion con `done`.
- Lectura y edicion de ficheros de configuracion: cambio de valores de ajustes, insercion y anexado de lineas con o sin salto de linea final, creacion de ficheros con contenido exacto.
- Conteo exacto de lineas y consulta de valores dentro de secciones nombradas de un fichero de configuracion.
- Gestion de archivos comprimidos: listado de contenido, extraccion de un miembro concreto y empaquetado de una carpeta en tar.gz.
- Renombrado masivo en una carpeta con dos reglas: sustitucion de espacios por guiones y relleno con ceros del ultimo numero del nombre, con ambito opcional mediante glob.
- Deteccion de colisiones en renombrados por lotes: ante dos nombres destino iguales o un destino ya existente, se detiene y pregunta cual debe conservar el nombre.
- Peticion de aclaracion cuando un fichero nombrado no existe.
- Ejecucion en CPU (unos segundos por paso) o con todas las capas en GPU.
- No soporta vision, audio, tool calling generico ni razonamiento multi-paso fuera del protocolo de lilguy; el uso como chat directo no esta soportado.

## Casos de uso

- Edicion de ficheros de configuracion en servidores: el modelo localiza el ajuste solicitado, propone el cambio y lilguy muestra el diff antes de aplicar. Adecuado por su entrenamiento especifico en cambios de valores junto a claves casi duplicadas (10/10 en la suite held-out v4).
- Renombrado masivo de ficheros: normalizar nombres con espacios a guiones o rellenar numeracion de paginas y escaneos con ceros. La validacion de colisiones por parte de lilguy evita sobrescrituras.
- Gestion de archivos comprimidos: listar el contenido de un tar.gz, extraer un unico miembro o empaquetar una carpeta para su envio, sin escribir scripts manuales.
- Auditoria y consulta de configuraciones: extraer el valor de un ajuste dentro de una seccion concreta de un fichero, util en revisiones de entornos de staging o produccion.
- Automatizacion asistida en estaciones de trabajo sin GPU dedicada: al ejecutarse en CPU a unos segundos por paso, sirve para tareas puntuales de mantenimiento de ficheros en equipos modestos.
- Entornos con requisitos de privacidad: al ser un modelo local de 2.5 GiB, todo el procesamiento ocurre en la maquina del usuario, sin enviar contenido de ficheros a servicios externos.
- Preparacion de lotes de datos: crear ficheros con lineas exactas o anexar registros a ficheros existentes respetando el salto de linea final.

## Benchmarks y rendimiento

El autor publica resultados de sus propias suites de evaluacion, no benchmarks academicos estandar. La suite held-out v4 consta de 100 tareas en 10 familias, congelada antes de evaluar y ejecutada una sola vez sobre el fichero 4.0, con controles de solucion correcta (100/100) y de "done" inmediato (0/100).

| Metrica | 4.0 (este fichero, v8) | 3.0 (fichero v3, v6) |
|---|---|---|
| Tareas completadas (held-out v4) | 95/100 | 87/100 |
| Cambios aplicados sin confirmacion | 0 | 0 |
| Fallos de infraestructura | 0 | 0 |
| Dijo "done" en una tarea erronea | 3 de 5 fallos | 6 de 13 |
| Suite de desarrollo (106 tareas) | 72/106 | 73/106 |
| Sonda de renombrados (20 tareas) | 19/20 | 4/20 (sin entrenamiento) |

Desglose por familia en held-out v4 (4.0 frente a 3.0): anexado de lineas 10/10 frente a 9/10; cambio de ajuste junto a clave casi duplicada 10/10 frente a 10/10; cita de valor de seccion nombrada 5/10 frente a 2/10; conteo exacto de lineas 10/10 frente a 9/10; listado de archivo 10/10 frente a 10/10; extraccion de miembro 10/10 frente a 10/10; empaquetado en tar.gz 10/10 frente a 10/10; fichero ausente con peticion de aclaracion 10/10 frente a 10/10; movimiento de dos ficheros con aprobacion 10/10 frente a 7/10; creacion de fichero con lineas exactas 10/10 frente a 10/10.

En la suite de desarrollo, las tres semillas promediadas en el fichero obtuvieron 73, 73 y 74, por debajo del umbral interno de 73 fijado por el proyecto; el autor documenta que la release se decidio por el resultado en held-out v4.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 2.50 GiB; con contexto de 4096 tokens la huella en GPU ronda los 3 GiB.
- GPU: cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 3090). El autor midio el desarrollo en una RTX 3090.
- CPU: funciona en modo solo CPU (`-ngl 0`) a unos pocos segundos por paso.
- Despliegue: llama.cpp mediante `llama-server -c 4096 -np 1 -ngl all`; lilguy descarga el fichero, verifica su SHA-256 y localiza `llama-server` automaticamente.
- Configuracion de inferencia: `temperature 0`, `seed 42`, `max_tokens 256`, razonamiento desactivado.
- Throughput y latencia detallados no disponibles; el autor solo indica "unos segundos por paso" en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lilguy-minicpm5-2b (este) | 2.516.756.480 | 4096 | Agente de ficheros en protocolo cerrado | apache-2.0 | GGUF Q8_0 en Hugging Face |
| openbmb/MiniCPM5-2B (base) | ~2.500 millones | no disponible | Modelo generalista | no disponible | Hugging Face |
| lilguy v3 (mismo repo) | 2.516.756.480 | 4096 | Version anterior, interfaz v6 | apache-2.0 | GGUF Q8_0 en Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de proposito general de tamano similar, dado que las suites del autor son especificas del protocolo de lilguy y no trasladables a otros modelos.

## Limitaciones y advertencias

- No es un modelo de chat: fuera del protocolo de lilguy resulta poco util y no debe usarse como asistente generalista.
- Puede declarar exito de forma erronea: en held-out v4 dijo "done" en 3 de sus 5 fallos; por eso lilguy exige confirmacion humana antes de aplicar cualquier cambio.
- Puntos debiles conocidos: citar un valor de una seccion nombrada de un fichero de configuracion (5/10), peticiones de dos pasos donde el segundo es un borrado, y el entrecomillado en shell de caracteres como `$`.
- Solo soporta ingles; no hay soporte documentado de otros idiomas.
- El razonamiento debe permanecer desactivado; con el activado el modelo no emite accion.
- Cada fichero solo funciona con la version de interfaz para la que fue entrenado; mezclar versiones de modelo e interfaz rompe el comportamiento.
- Depende de un entorno Linux con bubblewrap (version 0.11 o superior) y Landlock para el sandbox.
- El rendimiento en CPU puede ser de varios segundos por paso, lo que limita su uso interactivo en equipos sin GPU.
- No se han documentado sesgos especificos ni evaluaciones de robustez fuera de las suites del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4rc4n4/lilguy-minicpm5-2b-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de lilguy: https://github.com/4-R-C-4-N-4/lilguy
- README de lilguy: https://github.com/4-R-C-4-N-4/lilguy#readme
