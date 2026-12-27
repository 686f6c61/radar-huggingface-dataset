# bonsaiai/gemma-4-E4B-it

## Resumen

`bonsaiai/gemma-4-E4B-it` es una redistribucion del modelo Gemma 4 E4B instruction-tuned de Google, en su version de cuantizacion-aware (QAT), adaptada por el usuario bonsaiai para ejecutarse directamente sobre NPUs de consumo en lugar de GPUs. No es un checkpoint en formato transformers, llama.cpp ni ONNX: los ficheros solo funcionan con el runtime [bonsaiai](https://github.com/shibukawa/bonsaiai), que compila o carga los grafos especificos de cada acelerador.

El modelo parte de `google/gemma-4-E4B-it-qat-q4_0-unquantized` (commit `476025a01dbf99361c062bbeca3d6a76bb4c4566`) y se empaqueta en tres carpetas de despliegue: `amd-xdna2` para NPUs AMD Ryzen AI con arquitectura XDNA2, `coreai` para el Neural Engine de Apple y `ggml-hexagon` para NPUs Qualcomm Hexagon mediante ggml. Los metadatos del Hub reportan 7.463.013.674 parametros de pesos completos y un tamano de repositorio de 22,2 GB, resultado de contener multiples conversiones del mismo modelo base.

Su relevancia reside en trasladar un modelo de aproximadamente 7,5 mil millones de parametros a hardware sin GPU dedicada, con licencia Apache 2.0 y soporte de conversacion. La model card del autor no documenta datos de arquitectura, contexto ni idiomas mas alla de recomendar leer la ficha del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de Gemma 4 E4B de Google; la model card no detalla la arquitectura interna) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT q4_0 (modelo base); NPU AMD en overlay FastFlowLM Q4_1; Apple en tablas de 6 bits con proyecciones y embeddings en 4 bits; Qualcomm en GGUF de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | IRON (AMD XDNA2), Core AI (Apple), GGUF/ggml-hexagon (Qualcomm), tablas safetensors (`any/tables.safetensors`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo original: no se indican tipo de transformer, atencion, mecanismo de mezcla de expertos ni detalles de preentrenamiento. Lo unico conocido es que se trata de Gemma 4 E4B instruction-tuned en version quantisation-aware, lo que implica que el ajuste se realizo teniendo en cuenta la cuantizacion a 4 bits para reducir la perdida de calidad respecto a un modelo cuantizado a posteriori.

La conversion realizada por bonsaiai no altera el entrenamiento, sino el formato de despliegue. Para AMD se exporta en IRON (`amd-xdna2/gemma-4-E4B-it.amd-npu2/v1`, 7,31 GB); para Apple se generan exportaciones Core AI con tablas LUT de 4 y 6 bits (`coreai/gemma4-r1-lut6-h-p8192-c131072-q8-q128-kv.coreai/v6`, 3,50 GB y la variante con LUT4 en gate/up/embeddings de 2,77 GB), acompanadas de un asistente fp16 de 0,16 GB que la model card atribuye a "Google's MTP assistant's drafts"; para Qualcomm se publica un paquete ggml-hexagon de 4,28 GB. Todos los aceleradores leen un directorio `any` con tablas de embeddings y tokenizador (4,18 GB) para no descargar el checkpoint completo. La vision y el audio no se han convertido en la version de Apple.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: heredadas de Gemma 4 E4B instruction-tuned, aunque no se detallan en la informacion disponible.
- Capacidades multilingues: no disponible.
- Ejecucion en NPUs de AMD (XDNA2, Ryzen AI Strix Point y posteriores), Apple (Neural Engine, macOS 27 o superior) y Qualcomm Hexagon (Windows on Arm) mediante el runtime bonsaiai.
- Descarga selectiva por carpeta: solo se obtiene la conversion que el NPU de la maquina puede ejecutar.
- Modo conversacional: la model card indica `bonsaiai-chat -m gemma-4-E4B-it`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` aparece en los metadatos del Hub.

## Casos de uso

- Asistentes locales en portatiles con NPU AMD Ryzen AI: el modelo se descarga en 6,65 GB y se ejecuta con 5 GB de memoria sobre un equipo de 24 GB, permitiendo un asistente sin GPU dedicada.
- Aplicaciones para Mac con Neural Engine: los Mac con Core AI de 16 GB o mas pueden ejecutar la conversion `coreai` (7,78 GB de descarga, 4,3 GB en ejecucion), por ejemplo para resumen y generacion de texto en herramientas ofimaticas.
- Aplicaciones Windows on Arm: en equipos Snapdragon con 24 GB, el paquete ggml-hexagon ocupa 4,28 GB de descarga y 6,1 GB en memoria, adecuado para asistentes integrados en aplicaciones nativas.
- Procesamiento de textos en el borde (edge): al no requerir GPU, permite tareas de clasificacion, extraccion y resumen en equipos con restricciones termicas y de consumo.
- Chat conversacional offline: la embarcacion en runtime bonsaiai evita la latencia de red y el coste de API para uso personal o en entornos aislados.
- Prototipado de pipelines de IA local: el runtime descarga solo la carpeta del acelerador presente, lo que simplifica pruebas en flotas heterogeneas con AMD, Apple y Qualcomm.
- Generacion de codigo asistida en entornos de desarrollo sin GPU: con un modelo instructivo de ~7,5B, es viable para autocompletado y explicacion de fragmentos en editores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 24 GB minimos de maquina, 5 GB en ejecucion; descarga de 6,65 GB. Comprobado en Linux; Windows via XRT aun no verificado.
- Apple Neural Engine (cualquier Mac con Core AI): macOS 27 o superior, 16 GB de maquina, 4,3 GB en ejecucion; descarga de 7,78 GB. Carpetas por chip (`h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y variantes c/s/d); si no existe carpeta para el chip, `coreai` se compila la primera vez.
- Qualcomm Hexagon NPU via ggml (Windows on Arm): 24 GB de maquina, 6,1 GB en ejecucion; descarga de 4,28 GB en GGUF de 4 bits.
- No requiere GPU dedicada: no hay soporte en la informacion para A100, H100 ni RTX 4090, ya que el formato no es transformers, llama.cpp ni ONNX.
- Despliegue: exclusivamente con el runtime bonsaiai (`bonsaiai-chat -m gemma-4-E4B-it`), que localiza el repositorio en `models.yaml` y descarga solo la parte que el NPU puede ejecutar. Descarga manual: `hf download bonsaiai/gemma-4-E4B-it --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bonsaiai/gemma-4-E4B-it` | 7.463.013.674 | No disponible | IRON, Core AI, GGUF (Hexagon) | Apache 2.0 | Hub HF, runtime bonsaiai |
| `google/gemma-4-E4B-it-qat-q4_0-unquantized` | No disponible | No disponible | Checkpoint google | Apache 2.0 | Hub HF |
| Gemma 4 E2B | No disponible | No disponible | No disponible | Apache 2.0 (indicado en la card como version menor) | Hub HF |

La model card describe explicitamente E4B como "larger and slower than E2B", sin cifras de rendimiento comparativas. No se dispone de otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros no funcionan con transformers, llama.cpp ni ONNX: dependen del runtime bonsaiai, lo que limita su portabilidad a ese ecosistema.
- `config.json` no es una configuracion de transformers, sino el indice de contenido del repositorio; usarlo fuera de bonsaiai producira errores.
- En Apple, la conversion solo cubre texto: vision y audio no se han convertido.
- El soporte de Windows en AMD Ryzen AI via XRT esta marcado como "not checked yet" por el autor.
- No se documentan sesgos, riesgos de alucinacion, idiomas ni longitud de contexto en la ficha; al tratarse de un derivado cuantizado de Gemma 4 E4B, estas limitaciones han de consultarse en la ficha del modelo original.
- La cuantizacion a 4 bits (GGUF Hexagon, LUT4 en Apple, Q4_1 en AMD) introduce perdida de calidad frente al modelo sin cuantizar, aunque el base sea QAT para mitigarla.
- La licencia Apache 2.0 se aplica a los pesos derivados, segun la model card; cualquier uso comercial debe verificarse tambien contra la licencia de Gemma 4 de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`).
- El repositorio pesa 22,2 GB y contiene conversiones redundantes para distintos aceleradores; la descarga manual completa es innecesaria si solo se usa un NPU.
- Poca traccion observada en el Hub (68 descargas, 0 likes) en el momento de la consulta, por lo que la madurez del empaquetado no esta contrastada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bonsaiai/gemma-4-E4B-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
