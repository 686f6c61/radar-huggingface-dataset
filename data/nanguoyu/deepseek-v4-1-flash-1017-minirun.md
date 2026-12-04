# nanguoyu/DeepSeek-V4.1-Flash-1017-minirun

## Resumen

DeepSeek-V4.1-Flash-1017-minirun es un reempaquetado byte a byte del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicado por el usuario nanguoyu. No se trata de un modelo nuevo ni de una cuantizacion adicional: cada byte de peso del repositorio es identico al del checkpoint original en la revision fijada, solo reordenado en un formato de contenedor que la aplicacion Minirun puede leer en streaming desde un SSD externo. El objetivo es permitir ejecutar un modelo de gran tamano en hardware Apple Silicon sin que los pesos tengan que caber en memoria.

El modelo base emplea una arquitectura MoE con expertos enrutados almacenados en FP4 empaquetado con escalas ue8m0, matrices cuantizadas en FP8 e4m3 con escalas de bloque 32x32, y dos tablas de memoria condicional (engram) de 768.022.850 filas en total. El repositorio ocupa 517,3 GB distribuidos en 44 directorios y 557 ficheros de datos, con manifiestos por directorio que describen formas, anchos de elemento y offsets.

La relevancia de esta ficha es doble: documenta una tecnica de empaquetado orientada a inferencia por streaming en macOS e iOS, y sirve como referencia de acceso a un modelo de frontera con licencia MIT. La aplicacion Minirun lee los pesos desde disco con un presupuesto de memoria configurable y verifica cada fichero contra el arbol publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con expertos enrutados en FP4 y matrices FP8; incluye tablas de memoria condicional (engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 empaquetado con escalas ue8m0 (expertos enrutados); FP8 e4m3 con escalas de bloque 32x32 (matrices cuantizadas); BF16/F32 (resto de tensores) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2023 DeepSeek) |
| Formato de pesos | Contenedor Minirun: ficheros `.mxfp4tile`, `.fp8tile` y `.engrampage` con `manifest.json` por directorio e `index.json` global |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE). Los pesos de los expertos enrutados se almacenan como valores FP4 empaquetados con sus escalas ue8m0; el resto de matrices cuantizadas usan FP8 e4m3 con escalas de bloque de 32x32. Ademas, el modelo incorpora dos tablas de memoria condicional ("engram") que suman 768.022.850 filas, almacenadas en el repositorio como paginas fijas de 4096 bytes con 15 filas cada una (256 bytes de valor y 8 bytes de escala por fila, mas relleno de ceros). Este reempaquetado agrupa cada fila con sus escalas en una unica lectura alineada, algo que el formato original no ofrecia al estar en dos runs separados.

No hay reentrenamiento, requantizacion ni cambio numerico alguno: el repositorio es una reordenacion byte a byte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` en la revision `08c8657f02291e11b6f6b63e0e16014f8e748518`. Los unicos bytes que no provienen del checkpoint son cabeceras de contenedor y relleno de ceros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La innovacion tecnica destacable es el formato de contenedor orientado a streaming: Minirun lee los pesos desde un SSD externo NVMe con un presupuesto de memoria configurable (el suelo indicado es de 3,4 GB), de modo que el modelo no necesita caber en RAM. La direccion de una fila de las tablas engram se calcula aritmeticamente a partir del manifiesto (fichero, pagina, offset de valor y offset de escala).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, segun el modelo base DeepSeek-V4.1-Flash.
- Inferencia por streaming desde almacenamiento externo, con presupuesto de memoria ajustable.
- Verificacion de integridad: Minirun comprueba cada fichero contra el arbol publicado.
- Ejecucion en macOS 15 o posterior sobre Apple Silicon y en iOS 18 o posterior sobre iPhone 15 Pro o superior.
- Acceso directo a las tablas de memoria condicional mediante direccionamiento aritmetico por fila.
- Conservacion exacta de los pesos originales (sin perdida numerica por reempaquetado).
- Capacidades especificas del modelo base (codigo, matematicas, tool calling, vision, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en MacBook Pro con memoria limitada: Minirun mantiene los pesos en un SSD externo NVMe y los transmite con un presupuesto de memoria de 3,4 GB, lo que permite usar un modelo de 517 GB en una maquina de 32 GB de RAM.
- Despliegue en iPhone 15 Pro o posterior: la aplicacion lee el contenedor desde almacenamiento externo o local y permite conversar con el modelo en movilidad, sin servidor.
- Evaluacion de modelos de frontera sin infraestructura de datacenter: investigadores pueden reproducir respuestas del modelo original (la model card cita coincidencia de dieciocho tokens en una pregunta de prueba) usando hardware de consumo.
- Archivado y distribucion de pesos con integridad verificable: el `index.json` y los manifiestos por directorio permiten auditar byte a byte la correspondencia con el checkpoint original.
- Desarrollo de aplicaciones de inferencia por streaming: el lector es codigo abierto en `Sources/StorageCore/Container/`, util para integrar el formato en otras herramientas.
- Pruebas de regresion numerica: al ser un reempaquetado sin cambios, sirve para comparar la salida de Minirun con el codigo de referencia de DeepSeek sobre los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida citada es cualitativa: en un MacBook Pro (M1 Pro, 32 GB) con una caja USB4 y el suelo de 3,4 GB, el modelo responde a una pregunta de prueba con los mismos dieciocho tokens que el codigo de referencia de DeepSeek.

## Requisitos de hardware

- Almacenamiento: SSD externo NVMe con espacio para 517 GB.
- VRAM/RAM: presupuesto de memoria configurable; el suelo indicado es de 3,4 GB (el modelo no se carga entero en memoria).
- Mac: Apple Silicon con macOS 15 o posterior; probado en MacBook Pro M1 Pro de 32 GB con caja USB4.
- iPhone: iPhone 15 Pro o posterior con iOS 18 o posterior.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato esta orientado a Apple Silicon.
- Despliegue: aplicacion Minirun (DMG para Mac, TestFlight para iPhone) o compilacion propia desde `nanguoyu/minirun-app`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del ancho de banda del SSD externo y del presupuesto de memoria elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-minirun | no disponible | no disponible | Contenedor Minirun (FP4/FP8/BF16) | MIT | Hugging Face, app Minirun |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Checkpoint original (FP4/FP8/BF16) | MIT | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: requiere la aplicacion Minirun o una implementacion compatible del lector de contenedores.
- El formato esta atado a Apple Silicon (macOS 15+ e iOS 18+); no hay soporte documentado para CUDA ni otras plataformas.
- Requiere 517 GB de almacenamiento externo y un SSD NVMe; el rendimiento depende del ancho de banda del bus (USB4 en el caso probado).
- La licencia MIT se reproduce del repositorio original y ampara los pesos de DeepSeek; conviene revisar el aviso de copyright al redistribuir.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; deben evaluarse sobre el modelo base.
- El reempaquetado no altera los numeros, pero cualquier fallo en la verificacion de ficheros o en el direccionamiento de paginas engram puede producir lecturas incorrectas; se recomienda ejecutar "Verify all files".
- El modelo base es de gran tamano y el streaming introduce latencia dependiente del almacenamiento; no es adecuado para escenarios de baja latencia estricta sin medir previamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanguoyu/DeepSeek-V4.1-Flash-1017-minirun
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Codigo del lector de contenedores: https://github.com/nanguoyu/minirun-app/tree/main/Sources/StorageCore/Container
- Repositorio de la aplicacion: https://github.com/nanguoyu/minirun-app
- Web de Minirun: https://minirun.dev
- Documentacion: https://minirun.dev/docs
- Pagina del modelo en Minirun: https://minirun.dev/models/deepseek-v41-flash
- Descarga de la app para Mac: https://downloads.minirun.dev/Minirun.dmg
- TestFlight (iPhone): https://apps.apple.com/app/testflight/id899247664
- Invitacion TestFlight: https://testflight.apple.com/join/QuYTybjV
