# avinash2468/SmolVLM-256M-GUI-Grounding-CoreML

## Resumen

SmolVLM-256M-GUI-Grounding-CoreML es la conversion a Core ML del modelo de grounding de interfaz grafica SmolVLM-256M-GUI-Grounding, publicada por Avinash Puppala (usuario avinash2468) el 27 de diciembre de 2026. El modelo recibe una captura de pantalla y una peticion en lenguaje natural (por ejemplo, "click the export button") y devuelve un unico punto en coordenadas relativas (x, y) expresadas en porcentaje del ancho y del alto de la imagen. Su proposito es actuar como "puntero" (pointer) de un agente de escritorio, concretamente como componente del asistente de voz Skyfall para macOS.

El modelo base es un SmolVLM de 256 millones de parametros ajustado para grounding de elementos de GUI, y esta version lo empaqueta en dos modulos Core ML: `eyes.mlmodelc` (codificador de imagen que procesa baldosas de 512 x 512 y produce 256 caracteristicas) y `words.mlmodelc` (que consume esas caracteristicas y la peticion y emite el punto). Ademas incluye una segunda cabeza, `check`, anadida mediante LoRA y no presente en la publicacion original, que realiza una comprobacion binaria si/no sobre dos recortes cercanos al punto propuesto.

Su relevancia es practica: el repositorio completo ocupa 0.5 GB (519 MB segun la model card), se ejecuta en el Neural Engine y la GPU de macOS sin dependencias de Python, y alcanza un tiempo mediano de 0.83 s por peticion en un M4 Pro, con un pico de memoria de 0.7 GB. Es un ejemplo de despliegue on-device de un modelo vision-language de tamano muy reducido para automatizacion de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en SmolVLM (modelo base: avinash2468/SmolVLM-256M-GUI-Grounding); empaquetado Core ML en dos submodelos (`eyes.mlmodelc` para vision, `words.mlmodelc` para fusion y decodificacion del punto) |
| Parametros totales | 256M (segun el nombre del modelo base y la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el paquete Core ML comprimido pesa 519 MB |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), mas `tokenizer.json` |
| Entrada de imagen | baldosas de 512 x 512 |
| Salida | punto (x, y) en porcentaje del ancho y del alto; funcion `check` devuelve si/no |
| Requisito de sistema | macOS 15 o posterior (probado solo en macOS 27 con M4 Pro) |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

La arquitectura hereda la de SmolVLM-256M adaptada al grounding de GUI: un codificador de imagen que trabaja por baldosas de 512 x 512 y produce 256 caracteristicas por baldosa (`eyes.mlmodelc`), y un modulo de lenguaje/fusion (`words.mlmodelc`) que recibe esas caracteristicas junto a la peticion tokenizada (`tokenizer.json`) y emite un punto normalizado. No se dispone de informacion sobre el numero de capas, dimensiones de atencion ni longitud de contexto en la documentacion proporcionada.

El ajuste especifico para GUI grounding se realizo en el modelo base SmolVLM-256M-GUI-Grounding, del mismo autor. Sobre el se anadio una segunda funcion, `check`, implementada con un pequeno adaptador LoRA que no esta en la publicacion original y que se utiliza para verificar si el control solicitado aparece realmente en dos recortes ampliados alrededor del punto candidato. La model card no detalla los datasets de entrenamiento del modelo base ni si hubo fases de RLHF o DPO; unicamente indica que cada dataset de entrenamiento conserva su propia licencia.

## Capacidades

- Grounding visual de GUI: dado un screenshot y una instruccion textual, devuelve las coordenadas del control solicitado en porcentaje del ancho y alto.
- Procesamiento por baldosas de 512 x 512, lo que permite manejar pantallas de alta resolucion dividiendolas en recortes.
- Verificacion secundaria (`check`): clasificacion binaria si/no sobre dos recortes cercanos al punto propuesto para reducir falsos positivos.
- Salida siempre definida: el modelo devuelve un punto aunque el control no exista en la imagen, delegando la validacion en la funcion `check`.
- Ejecucion on-device en macOS usando Neural Engine y GPU, sin Python ni dependencias de framework de inferencia adicionales.
- Integracion con agentes de escritorio: pensado para el asistente de voz Skyfall y comandos del tipo "click the export button".
- Idiomas: solo ingles.

## Casos de uso

- Asistentes de voz para macOS: el modelo actua como capa de percepcion visual de un asistente que traduce ordenes habladas ("pulsa exportar") en clics sobre el escritorio, con latencia compatible con interaccion conversacional (0.83 s medianos).
- Automatizacion de tareas repetitivas en aplicaciones de escritorio: localizar botones o campos concretos en pantalla para secuencias de acciones guiadas, usando `check` como paso de confirmacion antes de ejecutar el clic.
- Agentes de computer-use en entornos Mac: componente de puntuacion para politicas de navegacion de aplicaciones que necesitan un modelo ligero ejecutable en el propio portatil, sin enviar capturas a la nube.
- Pruebas de regresion de interfaz: deteccion automatica de si un control esperado sigue apareciendo en una pantalla tras un cambio de UI, aprovechando la salida si/no de `check`.
- Accesibilidad asistida: guiar a usuarios con dificultades motoras o visuales hacia el control solicitado en pantalla con una senal de punto, procesando todo localmente en el equipo.
- Prototipado de agentes de escritorio en proyectos de codigo abierto como Skyfall: el modelo sirve como referencia reproducible para validar pipelines de grounding con `skyfall bench pointing` antes de escalar a modelos mayores.
- Investigacion en GUI grounding con restricciones de recursos: linea base de 256M parametros ejecutable en Apple Silicon para comparar estrategias de recorte por baldosas y verificacion secundaria.

## Benchmarks y rendimiento

Resultados declarados por el autor con `skyfall bench pointing` (una pasada por peticion) en un M4 Pro. Se trata de muestras de los datasets, no de puntuaciones oficiales de los mismos; el modelo ya habia sido evaluado en esos datasets anteriormente.

| Conjunto | Peticiones | Aciertos | Tasa de acierto |
|---|---:|---:|---:|
| UiPad, split de test | 31 | 27 | 87.1 % |
| ScreenSpot-v2, escritorio | 120 | 97 | 80.8 % |
| OSWorld-G | 100 | 30 | 30.0 % |
| ScreenSpot-Pro, macOS | 90 | 16 | 17.8 % |

Metricas de rendimiento:

| Metrica | Valor |
|---|---|
| Tiempo mediano por peticion | 0.83 s (una pasada) |
| Coste adicional de la segunda pasada (`check`) | 0.27 s |
| Arranque inicial (preparacion por macOS) | 10-15 s |
| Pico de memoria | 0.7 GB |

## Requisitos de hardware

- Memoria: pico de 0.7 GB en ejecucion; el paquete en disco ocupa 519 MB y el repositorio 0.5 GB.
- Aceleradores: usa Neural Engine y GPU de Apple Silicon; el autor lo probo solo en un M4 Pro con macOS 27.
- Sistema operativo: macOS 15 o posterior (requisito declarado por la funcion `check`).
- GPU dedicadas (A100, H100, RTX 4090) y opciones vLLM, llama.cpp, Ollama o TGI: no aplican en esta publicacion, cuyo formato es Core ML y cuyo unico camino de ejecucion documentado es el proyecto Skyfall en macOS.
- Latencia: 0.83 s medianos por peticion mas 0.27 s si se ejecuta la verificacion secundaria; primer uso de 10 a 15 s.
- Despliegue: descarga con `hf download` y ejecucion con la rama `small-pointer` de Skyfall; el codigo de referencia de fragmentacion de baldosas, construccion del prompt y ejecucion de ambas fases esta en `SmallPointer.swift`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros modelos de grounding de GUI. Las unicas referencias internas son el modelo base `avinash2468/SmolVLM-256M-GUI-Grounding` y el SmolVLM-256M original.

| Modelo | Parametros | Formato | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| SmolVLM-256M-GUI-Grounding-CoreML | 256M | Core ML | no disponible | UiPad 87.1 %; ScreenSpot-v2 80.8 %; OSWorld-G 30 %; ScreenSpot-Pro 17.8 % (muestras, M4 Pro) | Apache 2.0 |
| SmolVLM-256M-GUI-Grounding (base) | 256M | no disponible | no disponible | no disponible | Apache 2.0 |
| Otros modelos de GUI grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fallos sistematicos en objetivos pequenos: el autor indica que el modelo falla la mayoria de objetivos por debajo de 20 pixeles.
- Salida no condicionada a la existencia del control: siempre devuelve un punto, incluso cuando el elemento solicitado no esta en pantalla; la funcion `check` es obligatoria para filtrar falsos positivos en produccion.
- Rendimiento bajo en escenarios complejos: 30 % en OSWorld-G y 17.8 % en ScreenSpot-Pro, muy por debajo de los resultados en pantallas de escritorio estandar; no es adecuado para interfaces densas o de alta complejidad sin mecanismos adicionales.
- Evaluacion sobre muestras y con posible exposicion previa del modelo a los datasets evaluados: las cifras no equivalen a puntuaciones oficiales y pueden estar sesgadas al alza.
- Solo ingles: las instrucciones en otros idiomas no estan soportadas de forma declarada.
- Plataforma restringida: requiere macOS 15 o posterior y ha sido probado unicamente en macOS 27 con M4 Pro; no hay validacion en Intel ni en otros sistemas operativos.
- Riesgo de alucinacion espacial: al emitir siempre coordenadas, puede senalar controles inexistentes o parecidos; la verificacion con `check` mitigada el problema pero no lo elimina.
- Licencia: Apache 2.0 permite uso comercial, pero cada dataset de entrenamiento mantiene su propia licencia, lo que puede condicionar la redistribucion o el uso derivado.
- Repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta) y sin validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avinash2468/SmolVLM-256M-GUI-Grounding-CoreML
- Modelo base: https://huggingface.co/avinash2468/SmolVLM-256M-GUI-Grounding
- Proyecto Skyfall: https://github.com/PycKamil/skyfall
- Rama con el puntero: https://github.com/Avinash2468/skyfall/tree/small-pointer
- Codigo de referencia en Swift: https://github.com/Avinash2468/skyfall/blob/small-pointer/swift/Sources/SkyfallCore/SmallPointer.swift
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
