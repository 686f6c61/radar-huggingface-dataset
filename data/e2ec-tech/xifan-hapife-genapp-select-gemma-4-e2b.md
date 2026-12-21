# e2ec-tech/XiFan-Hapife-genapp-select-gemma-4-e2b

## Resumen

XiFan-Hapife-genapp-select-gemma-4-e2b es un ajuste fino derivado de google/gemma-4-E2B-it, publicado por e2ec-tech para la aplicacion Android XiFan Family Assistant (XiFan-Hapife). No es un modelo de proposito general: tras el ajuste fino solo emite un objeto JSON de cuatro campos enumerados (`template`, `period`, `category`, `cuisine`) que selecciona una plantilla de pagina integrada en la aplicacion. El modelo se distribuye en formato LiteRT-LM (`.litertlm`), pensado para inferencia en dispositivo.

El ajuste fino se realizo con LoRA (rango 8, 300 pasos) sobre frases sinteticas generadas a partir de plantillas de texto en chino, japones e ingles, y posteriormente se fusiono en los pesos. Despues se exporto a LiteRT-LM con cuantizacion de rango dinamico (pesos de 4 bits en los bloques transformer). El archivo final ocupa 3,1 GB e incluye tambien los codificadores de imagen y audio del modelo original, aunque la aplicacion no los utiliza.

Su relevancia es acotada pero ilustrativa: muestra un caso real de modelo derivado de Gemma 4 E2B desplegado en un telefono Android de gama media con 8 GB de RAM, con verificacion de integridad por SHA-256 y sin ejecucion de texto libre por parte de la aplicacion (solo se validan y reparan los campos del JSON).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E2B-it; ajuste fino LoRA fusionado y exportado a LiteRT-LM |
| Parametros totales | no disponible (el modelo base es Gemma 4 E2B; el autor no publica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion de rango dinamico en LiteRT-LM, con pesos de 4 bits en los bloques transformer |
| Idiomas soportados | Chino (zh), japones (ja) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); un unico archivo `genapp-select-gemma.litertlm` de 3.115.614.208 bytes |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y aplica un ajuste fino LoRA con PEFT (rango 8, 300 pasos) sobre una tarea muy estrecha: dada una frase, producir un JSON con cuatro campos enumerados. El LoRA se fusiona en los pesos base y el resultado se exporta a LiteRT-LM con cuantizacion de rango dinamico, dejando los bloques transformer en 4 bits. El archivo conserva los codificadores de imagen y audio del modelo original, si bien la aplicacion no los invoca.

Los datos de entrenamiento son exclusivamente frases sinteticas generadas a partir de plantillas de texto escritas para el proyecto, en chino, japones e ingles. El autor declara que no se usaron datos de usuario, registros de chat ni informacion personal. No se documenta el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; el procedimiento descrito es unicamente un LoRA supervisado fusionado.

## Capacidades

- Generacion de un objeto JSON de cuatro campos (`template`, `period`, `category`, `cuisine`) a partir de una frase de entrada.
- Salida restringida al esquema JSON: la aplicacion valida y repara los campos antes de usarlos y nunca ejecuta ni muestra texto libre generado por el modelo.
- Soporte multilingue limitado a chino, japones e ingles, segun la model card.
- Capacidades de chat general, razonamiento abierto, generacion de codigo, matematicas o tool calling: no disponibles tras el ajuste fino (el autor indica explicitamente que el modelo no es apto para chat ni para otros usos).
- Vision y audio: los codificadores estan presentes en el archivo, pero la aplicacion no los utiliza y no se documenta su funcionamiento tras el ajuste fino.

## Casos de uso

- Seleccion de plantilla de pagina en la aplicacion XiFan-Hapife: el modelo recibe una frase del usuario y devuelve el JSON con los cuatro campos enumerados que determinan que plantilla integrada se muestra; es el unico uso previsto.
- Clasificacion de intencion en dispositivos Android con unos 8 GB de RAM: el modelo se ejecuta en CPU con LiteRT-LM 0.19.x y permite resolver la seleccion de plantilla sin enviar la frase a un servidor.
- Extraccion de parametros estructurados en local: los campos `period`, `category` y `cuisine` se validan y reparan en la aplicacion, de modo que el modelo actua como un clasificador de campos mas que como un generador de texto.
- Funcionalidad opcional descargable: la aplicacion descarga el archivo en una revision fijada y verifica tamano y SHA-256 antes de usarlo, lo que encaja en un flujo de actualizacion de modelos en dispositivo.
- Prototipo de referencia para ajustar Gemma 4 E2B a una tarea de salida JSON estricta con LoRA y exportarla a LiteRT-LM.
- Evaluacion de latencia y memoria en telefono de gama media: el autor publica medidas en un Xiaomi 11T (8 GB de RAM, Android 14) que sirven como referencia para planificar despliegues similares.

## Benchmarks y rendimiento

El autor no publica benchmarks generales (MMLU, GSM8K, ARC y similares) y argumenta que no aplican porque el modelo solo emite el JSON de cuatro campos. La evaluacion disponible es de tarea, sobre frases sinteticas en chino, japones e ingles, en un Xiaomi 11T (8 GB de RAM, Android 14) con LiteRT-LM 0.19.1 en CPU:

| Conjunto de prueba | Peticiones | JSON valido | Utilizable tal cual | Utilizable tras reparacion en la app |
|---|---|---|---|---|
| Conjunto original | 27 | 27 | 27 | 27 |
| Conjunto hold-out | 12 | 12 | 11 | 11 |
| Segundo conjunto nuevo | 92 | 92 | 84 | 87 |
| Tercer conjunto nuevo (sin frases compartidas con entrenamiento) | 90 | 90 | 84 | 85 |
| Total | 221 | 221 | 206 | 210 |

En escritorio con LiteRT-LM 0.19.2, el tercer conjunto dio 84/90 tal cual y 85/90 tras reparacion.

Metricas de velocidad y memoria en el mismo telefono:

| Metrica | Resultado |
|---|---|
| Tiempo de carga (archivo ya en cache del sistema) | 7,3 s |
| Tiempo por peticion | media 10,0 s; mediana 10,1 s; percentil 90 12,4 s; minimo 6,9 s; maximo 13,6 s |
| Memoria del proceso (PSS) antes de cargar, tras cargar y tras la ejecucion | 142, 1574 y 1981 MB |
| Temperatura de bateria al inicio, pico y final | 30,4, 40,4 y 34,9 °C |

En una ejecucion anterior en el mismo telefono, la primera peticion tras leer el archivo por primera vez tardo unos 73 s, y las peticiones tardaron entre 50 y 70 s cuando habia poca memoria disponible; ese caso no se volvio a medir en la ejecucion anterior. La decodificacion no estuvo restringida, solo se probo un dispositivo y no se midio el consumo energetico.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo ocupa 3,1 GB; en el telefono probado el proceso paso de 142 MB a 1574 MB tras cargar y a 1981 MB tras la ejecucion.
- Dispositivo probado: Xiaomi 11T con 8 GB de RAM y Android 14, ejecutando LiteRT-LM 0.19.1 en CPU.
- No se ha probado en dispositivos con menos de 8 GB de RAM, segun el autor.
- GPU recomendadas: no aplica; el despliegue documentado es en CPU mediante LiteRT-LM en Android. No hay datos para GPU de escritorio.
- Opciones de despliegue: LiteRT-LM 0.19.x en Android (CPU) y LiteRT-LM 0.19.2 en escritorio, segun las pruebas del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato distribuido es `.litertlm`.
- Latencia y throughput: media de 10,0 s por peticion en el telefono probado, con minimo de 6,9 s y maximo de 13,6 s; carga de 7,3 s con el archivo en cache del sistema. En condiciones de poca memoria las peticiones pueden tardar entre 50 y 70 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| e2ec-tech/XiFan-Hapife-genapp-select-gemma-4-e2b | no disponible (base Gemma 4 E2B) | no disponible | `.litertlm` | Apache 2.0 | Solo salida JSON de cuatro campos; inferencia en dispositivo |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | no disponible en la informacion | Licencia Gemma 4 | Modelo base de proposito general y chat |
| Otras variantes ajustadas de Gemma 4 E2B | no disponible | no disponible | no disponible | segun variante | No se dispone de datos para comparar |

No hay datos publicados en la informacion disponible sobre modelos comparables de la misma categoria (clasificadores JSON en dispositivo derivados de Gemma 4 E2B), por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo solo emite el JSON de cuatro campos descrito; no es apto para chat, generacion de texto libre ni otras tareas.
- Tamano de 3,1 GB y carga lenta; el rendimiento se degrada de forma notable cuando el telefono tiene poca memoria disponible (peticiones de 50 a 70 s).
- No se ha probado en dispositivos con menos de 8 GB de RAM ni en mas de un modelo de telefono.
- Evaluacion realizada solo con frases sinteticas escritas para el proyecto, en un unico dispositivo; los numeros describen unicamente esos conjuntos de prueba.
- No se publican datos sobre sesgos, riesgo de alucinacion fuera del esquema JSON ni comportamiento con entradas fuera de dominio.
- El archivo conserva los codificadores de imagen y audio del modelo original, aunque la aplicacion no los usa; su comportamiento tras el ajuste fino no esta documentado.
- Restricciones de licencia: Apache 2.0 para este derivado, con la licencia del modelo base de Google (Gemma 4) aplicable al modelo original; el resumen del autor no constituye asesoramiento legal.
- No es una publicacion oficial de Google.

## Enlaces

- Hugging Face: https://huggingface.co/e2ec-tech/XiFan-Hapife-genapp-select-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
