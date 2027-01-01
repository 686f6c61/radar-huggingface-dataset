# Hewale/Mistral-5-Nano-95B-FitQ

## Resumen

Mistral-5-Nano-95B-FitQ es una cuantización de 2,5 bits del modelo Mistral-5-Nano-95B, publicada por Hewale bajo el identificador Hewale/Mistral-5-Nano-95B-FitQ en Hugging Face. Se trata de una compilación cuantizada con el método FitQ, descrito en la model card como una cuantización de 2,5 bits «Fisher-informed», orientada a inferencia zero-copy en Apple silicon sobre equipos Mac con 48–64 GB de memoria unificada o más, con un objetivo explícito de 0 bytes de escrituras en SSD en régimen estable.

El paquete ocupa aproximadamente 34,1 GB en disco (el repositorio de Hugging Face declara 36,4 GB de tamaño total). La model card reporta velocidades medidas en un Apple M5 Pro con 64 GB: 70–88 tok/s en decodificación con DFlash2 y 1.025 tok/s de prefill para un prompt de 5.000 tokens.

Su relevancia radica en que reduce el peso de un modelo de 95.000 millones de parámetros a 2,5 bits para que quepa y se ejecute con fluidez en hardware de consumo de Apple sin tráfico de disco, lo que habilita despliegues locales de un modelo de ese calibre en un portátil o un Mac de escritorio equipado con memoria unificada de 64 GB. El repositorio no incluye resultados de benchmarks de calidad ni lista de idiomas soportados, y la licencia es la Mistral 5 Ecosystem Open-Weight License, incluida en el archivo LICENSE.md del propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se denomina Mistral-5-Nano-95B; la arquitectura no se explicita en la informacion proporcionada) |
| Parametros totales | 95B (según la denominacion del modelo base; no se detalla si es denso o MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits, metodo FitQ (cuantizacion informada por la matriz de Fisher, «Fisher-informed») |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (archivo LICENSE.md en el repositorio) |
| Formato de pesos | no disponible (la libreria declarada es `dade`, propia de Hewale; no se especifica safetensors ni GGUF) |
| Tamano en disco | ~34,1 GB (repositorio de 36,4 GB en Hugging Face) |
| Hardware objetivo | Apple silicon, Metal4, Macs con 48–64 GB o más de memoria unificada |
| Velocidad medida (Apple M5 Pro, 64 GB) | 70–88 tok/s en decodificacion con DFlash2; 1.025 tok/s de prefill para 5.000 tokens |
| Escrituras en SSD | 0 B en regimen estable |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo base ni el proceso de entrenamiento: no se indican tipo de red (transformer denso, MoE, hibrido), numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico que se describe es el proceso de cuantizacion posterior: una compresion a 2,5 bits mediante FitQ, un esquema «Fisher-informed», es decir, que emplea informacion de Fisher para decidir la precision o importancia de los pesos comprimidos.

La model card menciona ademas DFlash2 como componente implicado en la velocidad de decodificacion reportada, pero no se explica en el texto proporcionado que tecnica implementa (por ejemplo, decodificacion especulativa u otra forma de aceleracion). Tampoco se especifican los detalles del motor de inferencia que hace posible la ejecucion zero-copy con 0 B de escrituras en SSD, mas alla de que se ejecuta a traves de la aplicacion Hewale para Apple silicon y de que el campo `library_name` del repositorio es `dade`.

## Capacidades

- Generacion de texto autoregresiva mediante inferencia local en Apple silicon (la model card reporta decoding a 70–88 tok/s y prefill a 1.025 tok/s con 5.000 tokens en un M5 Pro de 64 GB).
- Ejecucion zero-copy con Metal4 sobre Macs con 48–64 GB o mas de memoria unificada.
- Inferencia con 0 B de escrituras sostenidas en SSD, lo que segun la model card evita desgaste y latencia asociados al paginado en disco.
- Aceleracion de decodificacion mediante DFlash2 (mecanismo no detallado en la informacion disponible).
- Soporte de prompts largos: se reporta un prefill medido con 5.000 tokens de entrada.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues y modos especiales: no disponible (la model card no declara ninguna de estas capacidades ni el modelo base las detalla).

## Casos de uso

- Despliegue local en un Mac de sobremesa o portatil con 64 GB de memoria unificada: instalar la aplicacion Hewale, seleccionar Mistral-5-Nano-95B (FitQ) en el catalogo y ejecutar el modelo sin conexion, con 34,1 GB de disco y sin trafico de escritura en el SSD.
- Asistentes privados sin salida a red: al caber en un Mac de 48–64 GB y ejecutarse integramente en memoria unificada, el modelo permite procesar texto que no puede salir a la nube, por ejemplo borradores de documentacion interna o correos corporativos.
- Prototipado de aplicaciones sobre Apple silicon: usar los 1.025 tok/s de prefill medidos para iterar sobre prompts de hasta 5.000 tokens con una latencia de primera respuesta baja en una maquina de desarrollo.
- Generacion por lotes en local: el rendimiento de 70–88 tok/s en decodificacion hace viable generar varios cientos de miles de tokens por hora en un unico M5 Pro de 64 GB para tareas de resumen, clasificacion o reescritura de documentos.
- Evaluacion de calidad de cuantizaciones: comparar las salidas de este build de 2,5 bits frente al modelo base para medir la degradacion introducida por FitQ en tareas concretas antes de adoptarlo en produccion.
- Despliegue en entornos con restricciones de desgaste de almacenamiento: el requisito declarado de 0 B de escrituras en SSD encaja en estaciones de trabajo con discos de estado solido gestionados de forma centralizada o con politicas de limitacion de escrituras.
- Demostraciones y formacion: llevar un modelo de 95B a un portatil para talleres o auditorias tecnicas donde no hay GPUs ni acceso a servidores.
- Integracion en aplicaciones nativas de macOS: el soporte declarado de Metal4 y el formato de la libreria `dade` permiten acoplar el modelo directamente en apps de Apple silicon, siempre que se disponga de la aplicacion Hewale.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad del autor, recogidas en la tabla siguiente:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion (con DFlash2) | 70–88 tok/s | Apple M5 Pro, 64 GB |
| Prefill, prompt de 5.000 tokens | 1.025 tok/s | Apple M5 Pro, 64 GB |
| Escrituras en SSD en regimen estable | 0 B | Apple M5 Pro, 64 GB |

No se han publicado comparaciones frente al modelo base sin cuantizar ni frente a otras cuantizaciones de 2–4 bits, por lo que no es posible medir la perdida de calidad derivada de FitQ con los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 48–64 GB o mas, segun la model card; el peso en disco es de ~34,1 GB, por lo que se necesita ese espacio mas el margen de runtime y contexto.
- GPU recomendadas: Apple silicon con soporte de Metal4; el rendimiento medido corresponde a un Apple M5 Pro con 64 GB de memoria unificada. No hay datos para GPUs NVIDIA, AMD ni otros aceleradores.
- Cabe en GPU de consumo: si, en los Macs de Apple silicon con 48–64 GB de memoria unificada y Metal4. No hay informacion sobre GPUs de consumo NVIDIA (RTX 4090, etc.).
- Opciones de despliegue: la model card indica la aplicacion Hewale (nativa para Apple silicon) y la seleccion del modelo en su catalogo. La libreria declarada es `dade`, propia de Hewale. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70–88 tok/s de decodificacion y 1.025 tok/s de prefill con 5.000 tokens, medidos en un M5 Pro de 64 GB. La latencia al primer token no se reporta de forma explicita.
- Almacenamiento: ~34,1 GB de pesos; 0 B de escrituras en SSD en regimen estable.

## Comparativa con modelos similares

No dispongo de datos en la informacion proporcionada sobre modelos cuantizados comparables (por ejemplo, otros builds de 2–4 bits de modelos de ~95B para Apple silicon), ni sobre el modelo base Mistral-5-Nano-95B sin cuantizar. La tabla siguiente recoge unicamente lo que la model card permite afirmar sobre este build frente a los requisitos generales de ejecucion de un modelo de 95B en precision alta.

| Criterio | Mistral-5-Nano-95B-FitQ | Modelo base Mistral-5-Nano-95B | Otras cuantizaciones | 
|---|---|---|---|
| Parametros | 95B (segun denominacion) | 95B (segun denominacion) | no disponible |
| Precision | 2,5 bits (FitQ) | no disponible | no disponible |
| Tamano en disco | ~34,1 GB | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Velocidad | 70–88 tok/s decode; 1.025 tok/s prefill (M5 Pro, 64 GB) | no disponible | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License | Mistral 5 Ecosystem Open-Weight License | no disponible |
| Disponibilidad | Hugging Face (Hewale/Mistral-5-Nano-95B-FitQ) | no disponible | no disponible |

En la categoria de modelos de 90–100B cuantizados a 2–3 bits para ejecucion local, los comparables habituales no aparecen en la informacion proporcionada, por lo que esta comparativa queda incompleta: no disponible.

## Limitaciones y advertencias

- No hay evaluacion de calidad publicada: el repositorio no reporta MMLU, HumanEval, GSM8K ni comparaciones con el modelo base, por lo que no se conoce la degradacion introducida por la cuantizacion a 2,5 bits.
- Cuantizacion muy agresiva: 2,5 bits por parametro es una precision muy baja. Aunque el metodo use informacion de Fisher, el riesgo de alucinacion y de errores sistematicos en tareas de razonamiento, matematicas y codigo es mayor que en builds de 4 bits o en el modelo sin cuantizar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: no se declara ningun idioma soportado; no se puede confirmar el rendimiento en castellano u otros idiomas distintos del ingles.
- Restricciones de licencia: la licencia es Mistral 5 Ecosystem Open-Weight License, no una licencia de codigo abierto estandar. Cualquier uso comercial debe revisarse en el archivo LICENSE.md del repositorio; la model card no resume los terminos.
- Dependencia de ecosistema propietario: la libreria declarada es `dade` y la model card remite a la aplicacion Hewale, lo que puede limitar la portabilidad a otros runtimes (vLLM, llama.cpp, TGI) no mencionados.
- Hardware muy especifico: la ejecucion se describe exclusivamente para Apple silicon con Metal4 y 48–64 GB de memoria unificada; no hay datos ni garantias para GPUs NVIDIA o AMD.
- Mecanismos poco documentados: DFlash2 y el propio FitQ solo aparecen nombrados, sin descripcion tecnica en la model card; el hardware de referencia es un Apple M5 Pro, y extrapolar las cifras de velocidad a otros chips no es seguro.
- Fecha de publicacion: el repositorio se creo el 2027-01-01 y no consta actividad ni descargas (0 descargas, 0 likes), lo que implica una ausencia total de validacion por parte de la comunidad.
- Capacidades no declaradas: no se especifica si el modelo soporta tool calling, vision, agentes o modo de razonamiento; no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hewale/Mistral-5-Nano-95B-FitQ
- Aplicacion Hewale para Apple silicon: https://hewale.ai
- Licencia (archivo del repositorio): LICENSE.md en https://huggingface.co/Hewale/Mistral-5-Nano-95B-FitQ
- Paper, blog tecnico, repositorio de codigo o demo: no disponible en la informacion proporcionada.
