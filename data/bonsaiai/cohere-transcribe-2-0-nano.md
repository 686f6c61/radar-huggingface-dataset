# bonsaiai/cohere-transcribe-2.0-nano

## Resumen

cohere-transcribe-2.0-nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros desarrollado originalmente por CohereLabs. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato transformers o llama.cpp, sino una conversion cuantizada a 8 bits disenada para ejecutarse exclusivamente sobre unidades de procesamiento neuronal (NPU): la NPU AMD Ryzen AI (XDNA2, Strix Point y posteriores) y el Apple Neural Engine de los Mac con Core AI. El modelo transcribe 14 idiomas, no traduce ni genera marcas de tiempo.

La relevancia de esta publicacion radica en el formato de despliegue: empaqueta los pesos en artefactos especificos por acelerador (exportacion IRON para AMD, exportacion Core AI para Apple) junto con tablas de embeddings y tokenizer compartidas, de modo que el modelo se ejecuta en la NPU sin necesidad de conversion previa. El repositorio ocupa 1,2 GB, pero cada maquina descarga entre 0,49 y 0,65 GB segun el acelerador.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. La model card reporta un CER de 4,2 en japones sobre el conjunto de evaluacion FLEURS, dato que sirve como referencia de calidad para el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; pesos convertidos a artefactos NPU: IRON para AMD XDNA2 y Core AI para Apple) |
| Parametros totales | 450 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tablas de embeddings en 8 bits, LUT8 en la exportacion Core AI) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos propietarios de bonsaiai: `amd-xdna2` (IRON), `coreai` / `coreai-<chip>` (Core AI), `tables.safetensors` (tablas compartidas) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo original (tipo de transformer, mecanismo de atencion, etc.) en la informacion proporcionada. La model card del repositorio derivado se limita a indicar que se trata de un modelo ASR de 450 M de parametros y remite a la model card de CohereLabs para los detalles de arquitectura y entrenamiento.

Lo que si documenta esta publicacion es el proceso de conversion: los pesos originales se cuantizan a 8 bits y se exportan a dos formatos de NPU. La exportacion para AMD usa IRON y genera un artefacto de 0,65 GB identico en Linux y Windows. La exportacion para Apple usa Core AI y produce un artefacto de 0,46 GB que se compila en el Mac la primera vez, salvo que exista una carpeta `coreai-<chip>` precompilada para el chip concreto (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d). Las tablas de embeddings y el tokenizer se almacenan aparte en `any/tables.safetensors` (0,03 GB) para evitar descargar el checkpoint completo. No se detallan datos de entrenamiento, numero de tokens ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas.
- Reconocimiento automatico del habla sin traduccion: transcribe en el idioma de origen, no traduce.
- Sin generacion de marcas de tiempo (timestamps) en la salida.
- Ejecucion en NPU de bajas prestaciones: AMD Ryzen AI XDNA2 y Apple Neural Engine.
- Inferencia con cuantizacion a 8 bits, lo que reduce el consumo de memoria (1 GB en Apple, 1,3 GB en AMD en ejecucion).
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.
- Capacidades multilingues limitadas a los 14 idiomas soportados (no se detalla la lista).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion local en portatiles con NPU AMD Ryzen AI: el modelo se ejecuta integramente en la NPU XDNA2 sin GPU dedicada, lo que permite transcribir reuniones o notas de voz en un equipo de 8 GB de RAM con una descarga de 0,65 GB.
- Dictado en macOS sobre Apple Silicon: en Macs con Core AI (macOS 27 o posterior) el modelo se compila para el Neural Engine del chip y transcribe audio en local, sin enviar datos a la nube, con un consumo de memoria de 1 GB.
- Subtitulado offline de contenido en 14 idiomas: util para generar transcripciones de video o podcasts en entornos sin conectividad, aunque sin marcas de tiempo habria que alinear los segmentos por otros medios.
- Cumplimiento y privacidad en sectores regulados: al ejecutarse en NPU local y no requerir servicios externos, encaja en flujos donde el audio no puede salir del dispositivo (sanidad, legal, administracion publica).
- Procesamiento por lotes en equipos de bajo consumo: la cuantizacion a 8 bits y la ejecucion en NPU reducen el consumo energetico frente a GPU, adecuado para transcribir grandes volumenes de audio en servidores con aceleradores AMD.
- Integracion en aplicaciones de escritorio mediante la CLI de bonsaiai: el comando `bonsaiai-audio transcribe -m cohere-transcribe-2.0-nano` permite incorporar transcripcion a herramientas de linea de comandos o scripts de automatizacion.
- Evaluacion de calidad ASR en japones: el CER de 4,2 en FLEURS sirve como referencia para comparar pipelines de transcripcion en ese idioma sobre hardware NPU.

## Benchmarks y rendimiento

| Benchmark | Idioma | Resultado | Modelo comparado |
|---|---|---|---|
| FLEURS (CER) | Japones | 4,2 | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos alternativos. El unico dato de rendimiento aportado es el CER de 4,2 en japones sobre FLEURS, correspondiente al modelo original.

## Requisitos de hardware

- VRAM/RAM en ejecucion: 1,3 GB en AMD Ryzen AI NPU; 1 GB en Apple Neural Engine.
- Memoria minima de la maquina: 8 GB en ambos casos.
- Descarga e instalacion: 0,65 GB en AMD XDNA2; 0,49 GB en Apple Core AI.
- GPU recomendadas: no aplica; el modelo esta disenado para NPU. No se ejecuta en GPU convencionales ni en CPU mediante llama.cpp u ONNX.
- Aceleradores soportados: AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores) en Linux (verificado) y Windows via XRT (no verificado); Apple Neural Engine en macOS 27 y posteriores.
- Cabe en equipos de consumo: si, en portatiles con NPU AMD Ryzen AI o en cualquier Mac con Core AI.
- Opciones de despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-audio transcribe`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos alternativos de ASR comparables (parametros, contexto, rendimiento, licencia o disponibilidad), por lo que no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de artefactos de bonsaiai, no una configuracion de transformers.
- No realiza traduccion: transcribe en el idioma de origen.
- No genera marcas de tiempo, lo que limita su uso directo en subtitulado sincronizado.
- La lista concreta de los 14 idiomas soportados no esta disponible en la informacion proporcionada.
- El soporte en Windows para AMD XDNA2 no esta verificado (solo Linux esta comprobado).
- En Apple, si no existe una carpeta precompilada para el chip, la primera ejecucion compila el modelo, lo que anade latencia inicial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero cualquier uso debe respetar las condiciones del modelo original de CohereLabs.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
