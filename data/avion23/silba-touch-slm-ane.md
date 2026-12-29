# avion23/silba-touch-slm-ane

## Resumen

`silba-touch-slm-ane` es un repositorio de Hugging Face publicado por el usuario avion23 que contiene un paquete de modelos precompilados en CoreML para su ejecución sobre la Apple Neural Engine (ANE) en dispositivos iOS. Forma parte del proyecto Silba (`ane-dictate-ios`) y se distribuye como directorios `.mlmodelc` ya compilados para evitar que el dispositivo tenga que invocar `ANECompilerService` y compilar grafos grandes en local.

El repositorio incluye dos artefactos diferenciados: un modelo neuronal de autocorrección táctil 2D (`touch_context`), activo durante la escritura y con una inferencia medida de 1,02 ms p50 en un iPhone 14 Pro Max con A16 e iOS 27.3.1, y un pequeño modelo de lenguaje (`lfm2.5-350m-q4`) opcional para la función "Smart Cleanup", basado en LFM2.5-350M con backbone cuantizado a 4 bits y ventana de estado estática de 192 tokens.

Su relevancia reside en que ejemplifica el despliegue de modelos de lenguaje y de corrección ortográfica totalmente en el dispositivo, sin conexión y sobre hardware especializado (ANE), con un paquete de apenas 270,83 MiB para el SLM y 3,00 MiB para el modelo táctil. No se dispone de información sobre licencia, idiomas soportados ni benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos paquetes CoreML: red neuronal táctil 2D (`touch_context`) y LFM2.5-350M stateful (`lfm2.5-350m-q4`) |
| Parametros totales | LFM2.5-350M: no disponible de forma explícita; por nombre, 350M. Modelo táctil: no disponible (pesos de 2.153.472 bytes) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 192 tokens (ventana estática stateful del SLM) |
| Tipos de cuantizacion | Backbone 4-bit LUT (`q4`); LM head y KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | CoreML compilado (`.mlmodelc`, `weight.bin`, `model.mil`, `coremldata.bin`), `tokenizer.json` |

## Arquitectura y entrenamiento

El paquete `touch_context` implementa una red neuronal de contexto táctil en 2D pensada para autocorrección mientras el usuario escribe. Se distribuye como grafo CoreML compilado (`SilbaTouchSLM_Q4.mlmodelc` para el SLM y `SilbaTouchHot.mlmodelc` para el modelo táctil) junto con un fichero de embeddings (`touch_context_embeddings.bin`, 789.888 bytes) y un vocabulario JSON (`touch_context_vocab.json`, 14.927 bytes). El tamaño total del bundle es de 3.143.609 bytes (3,00 MiB) repartidos en nueve ficheros.

El paquete `lfm2.5-350m-q4` encapsula un LFM2.5 de 350 millones de parámetros en formato CoreML stateful, con backbone cuantizado a 4 bits mediante tablas de consulta (LUT) y cabeza LM y KV cache en FP16. Emplea una ventana de estado estática de `seq_len = 192`. El bundle completo ocupa 283.981.648 bytes (270,83 MiB) en seis ficheros, con pesos de 278.653.120 bytes. No se detalla el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Autocorrección y predicción táctil en tiempo real durante la escritura, con inferencia en 1,02 ms p50 sobre ANE en iPhone 14 Pro Max (A16, iOS 27.3.1).
- "Smart Cleanup": limpieza o reescritura de texto dictado mediante el SLM LFM2.5-350M, ejecutado de forma stateful con ventana de 192 tokens.
- Ejecución completamente en el dispositivo sobre Apple Neural Engine, sin necesidad de compilar grafos en local al estar los `.mlmodelc` precompilados.
- Descarga bajo demanda del SLM por parte de la aplicación (`SLMDownloader.swift`), lo que permite tratar el modelo de limpieza como componente opcional.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni visión.

## Casos de uso

- Autocorrección de escritura en iOS: el bundle `touch_context` se integra en el flujo de entrada del teclado y corrige pulsaciones en tiempo real con latencia sub-2 ms en ANE, lo que hace viable la corrección sin degradar la sensación de escritura.
- Limpieza de dictado por voz: la función Smart Cleanup emplea LFM2.5-350M (4 bits) para reescribir transcripciones con una ventana de 192 tokens, suficiente para frases y párrafos cortos generados por dictado.
- Aplicaciones de productividad offline: al ejecutarse íntegramente en el dispositivo, ambos modelos permiten funciones de asistencia textual en avión, zonas sin cobertura o entornos con requisitos de privacidad estrictos.
- Privacidad y cumplimiento: el procesamiento local evita enviar texto del usuario a servidores externos, lo que resulta adecuado para aplicaciones con datos sensibles (notas médicas, mensajes personales).
- Distribución de aplicaciones iOS con tamaño controlado: el SLM se descarga bajo demanda (270,83 MiB) y el modelo táctil ocupa solo 3,00 MiB, lo que permite mantener el binario inicial pequeño y ofrecer la mejora como opción.
- Integración en el proyecto Silba (`ane-dictate-ios`): los bundles están pensados para ser consumidos directamente por dicha aplicación iOS, sirviendo como referencia para otros desarrolladores que quieran empaquetar modelos CoreML para ANE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la latencia de inferencia del modelo táctil: 1,02 ms p50 en bucle local sobre ANE en un iPhone 14 Pro Max (A16, iOS 27.3.1).

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine en dispositivos iOS; la medición de latencia se realizó en iPhone 14 Pro Max (A16, iOS 27.3.1).
- El modelo táctil (`touch_context`) ocupa 3,00 MiB, por lo que cabe holgadamente en cualquier dispositivo iOS con ANE.
- El SLM (`lfm2.5-350m-q4`) ocupa 270,83 MiB en disco, con backbone 4-bit y KV cache FP16 para 192 tokens; la VRAM/unified memory necesaria no está cuantificada en la información disponible.
- Despliegue: CoreML sobre ANE (formato `.mlmodelc` precompilado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Throughput del SLM: no disponible. Latencia del modelo táctil: 1,02 ms p50 en el dispositivo citado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia del propio repositorio, los dos componentes son:

| Componente | Tipo | Tamano | Ventana | Formato | Licencia |
|---|---|---|---|---|---|
| `touch_context` | Red neuronal táctil 2D | 3,00 MiB | no aplica | CoreML `.mlmodelc` | no disponible |
| `lfm2.5-350m-q4` | SLM LFM2.5-350M, 4-bit | 270,83 MiB | 192 tokens | CoreML `.mlmodelc` | no disponible |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del repositorio ni de los modelos subyacentes (LFM2.5-350M), por lo que el uso comercial no puede confirmarse sin consultar al autor y la licencia original de LFM2.5.
- Idiomas no documentados: no se indica qué idiomas soporta el SLM ni el modelo táctil, lo que impide asumir cobertura multilingüe.
- Ventana de contexto muy reducida (192 tokens) en el SLM, lo que limita la limpieza a fragmentos cortos.
- Riesgo de alucinación: al ser un SLM de 350M cuantizado a 4 bits, puede introducir reescrituras incorrectas en la limpieza de texto; no se documentan mecanismos de mitigación.
- Sesgos: no se aporta información sobre datos de entrenamiento ni evaluación de sesgos.
- Alta dependencia de plataforma: los artefactos son CoreML para ANE y no son portables a GPU NVIDIA ni a entornos de servidor.
- Repositorio con 0 descargas y 1 like en el momento de la consulta, sin pipeline declarado; madurez y soporte comunitario limitados.
- No se documentan métricas de calidad (WER, precisión de autocorrección, MMLU u otras) que permitan validar el rendimiento más allá de la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/avion23/silba-touch-slm-ane
- Repositorio Silba (`ane-dictate-ios`): https://github.com/avion23/ane-dictate-ios
