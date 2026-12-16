# bonsaiai/cohere-transcribe-2.0-nano

## Resumen

`bonsaiai/cohere-transcribe-2.0-nano` es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 nano (aproximadamente 450 millones de parámetros), publicada por el usuario bonsaiai. El modelo original lo desarrolla CohereLabs y esta variante está empaquetada específicamente para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD (XDNA2, Ryzen AI), Apple (Neural Engine) y Qualcomm (Hexagon), mediante la librería bonsaiai.

El modelo resuelve transcripción de voz a texto en 14 idiomas, sin traducción ni marcas de tiempo. Su relevancia actual reside en que permite ejecutar un modelo ASR de calidad razonable (CER de 4,2 en japonés sobre FLEURS) directamente en el NPU de portátiles y equipos de sobremesa con aceleradores integrados, sin necesidad de GPU dedicada ni de conversión previa por parte del usuario.

La arquitectura concreta del modelo base no se detalla en la información disponible; los metadatos del Hub indican 442.463.232 parámetros de pesos completos y un tamaño de repositorio de 2,6 GB, repartido entre múltiples carpetas de exportación para cada plataforma NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR; arquitectura del modelo base no detallada) |
| Parametros totales | 442.463.232 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits ("8 bit tables") |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes propietarios de bonsaiai por plataforma NPU: IRON (AMD XDNA2), Core AI (Apple), QNN (Qualcomm Hexagon v73/v81), ggml-hexagon (GGUF), más tablas en safetensors |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base Cohere Transcribe 2.0 nano ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se detalla es el proceso de conversión: los pesos originales del checkpoint `CohereLabs/cohere-transcribe-2.0-nano` (commit `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`) se han cuantizado a tablas de 8 bits y se han exportado a formatos específicos para cada NPU.

El repositorio contiene seis carpetas de artefactos: `amd-xdna2` (exportación IRON para NPU de AMD, 0,65 GB), `coreai` (exportación Core AI para Apple Neural Engine, 0,46 GB, con variantes precompiladas `coreai-<chip>` para M1 a M5), `qnn-v73` y `qnn-v81` (paquetes para Hexagon NPU de Snapdragon X y X2, 0,54 GB cada uno), `ggml-hexagon` (paquete GGUF para Hexagon vía ggml, 0,47 GB) y `any` (tablas de embeddings y tokenizador compartidos, 0,03 GB). La innovación técnica destacable es precisamente este empaquetado multi-NPU que evita al usuario descargar el checkpoint original y compilar nada en la mayoría de plataformas.

## Capacidades

- Transcripción de voz a texto en 14 idiomas.
- No soporta traducción (transcribe en el idioma original, no traduce).
- No genera marcas de tiempo (timestamps).
- Ejecución en NPU de AMD Ryzen AI (XDNA2: Strix Point y posteriores), Apple Neural Engine (macOS 27 y posteriores) y Qualcomm Hexagon (Snapdragon X y X2 en Windows on Arm).
- No es un modelo de propósito general: no hay información sobre generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se mencionan capacidades multilingües más allá de los 14 idiomas de transcripción.

## Casos de uso

- Transcripción de reuniones en portátiles con NPU: el modelo se ejecuta en el NPU integrado de equipos Ryzen AI o Snapdragon X, permitiendo transcribir audio localmente sin GPU dedicada y con un consumo de memoria de entre 1 y 1,3 GB.
- Subtitulado offline en macOS: mediante la exportación Core AI para Apple Neural Engine, se puede transcribir audio en Macs con chips M1 a M5 sin conexión a internet.
- Dictado por voz en aplicaciones de escritorio: la inferencia en NPU libera la CPU y la GPU para la aplicación principal, con descargas de entre 0,47 y 0,65 GB según plataforma.
- Procesamiento por lotes de grabaciones en Windows on Arm: los paquetes QNN v73/v81 y ggml-hexagon permiten integrar la transcripción en flujos de trabajo sobre Snapdragon X/X2.
- Accesibilidad en tiempo real: transcripción de audio para personas con discapacidad auditiva en entornos donde no hay GPU disponible, aprovechando el NPU de bajo consumo.
- Archivado y búsqueda de contenido hablado: transcripción de 14 idiomas para indexar audio almacenado, aunque sin marcas de tiempo la alineación temporal deberá resolverse por otros medios.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es el CER (Character Error Rate) de 4,2 en japonés sobre el conjunto FLEURS, citado en la model card del repositorio de bonsaiai. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- Memoria en ejecución: 1,3 GB en AMD Ryzen AI NPU, 1 GB en Apple Neural Engine, 1,2 GB en Qualcomm Hexagon (tanto vía QNN como vía ggml).
- Memoria mínima de máquina: 8 GB en todas las plataformas.
- Descarga por plataforma: 0,65 GB (AMD XDNA2), 0,49 GB (Apple Core AI), 0,47 GB (Qualcomm QNN y ggml-hexagon).
- GPU dedicadas: no aplica; el modelo está diseñado exclusivamente para NPU y no se menciona soporte en A100, H100, RTX 4090 ni otras GPU.
- Opciones de despliegue: únicamente la herramienta `bonsaiai` (`bonsaiai-audio transcribe -m cohere-transcribe-2.0-nano`). La model card indica explícitamente que no es un modelo de transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (Whisper, otros modelos ASR) para establecer una comparativa con parámetros, contexto, rendimiento o licencia. La única referencia cuantitativa es el CER de 4,2 en japonés sobre FLEURS del propio modelo.

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su integración en pipelines estándar.
- El `config.json` del repositorio no es una configuración de transformers, sino la lista de artefactos de bonsaiai.
- No soporta traducción ni marcas de tiempo, lo que restringe su uso a transcripción pura.
- La lista concreta de los 14 idiomas soportados no está disponible en la información proporcionada.
- El modelo base está cuantizado a 8 bits, por lo que puede haber una pérdida de precisión respecto al checkpoint original no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero los artefactos derivados dependen de la herramienta bonsaiai y de los drivers NPU de cada fabricante (XRT en Windows para AMD no está verificado según la model card).
- No hay información sobre sesgos, riesgo de alucinación en transcripción ni comportamiento en audio ruidoso.
- El número de descargas (121) y de likes (0) indica un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face (repositorio cuantizado): https://huggingface.co/bonsaiai/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de la herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
