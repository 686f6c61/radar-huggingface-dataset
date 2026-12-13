# bonsaiai/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros desarrollado originalmente por CohereLabs. Este repositorio concreto, publicado por bonsaiai, no contiene los pesos originales en formato transformers, sino una conversion cuantizada a 8 bits preparada para ejecutarse sobre unidades de procesamiento neuronal (NPU) de tres familias de hardware: AMD XDNA2 (Ryzen AI Strix Point y posteriores), Apple Neural Engine (via Core AI) y Qualcomm Hexagon (Snapdragon X y X2). El modelo transcribe 14 idiomas y no ofrece traduccion ni marcas de tiempo.

La relevancia de esta ficha radica en que el artefacto publicado no es un modelo de inferencia convencional: solo funciona con la herramienta bonsaiai, y su `config.json` es una lista de contenidos del repositorio, no una configuracion de transformers. Para quien necesite ejecutar ASR en el dispositivo (on-device) sobre NPU, este repositorio evita el paso de conversion previa y ofrece paquetes ya compilados por arquitectura de acelerador.

El tamano del repositorio es de 2,2 GB, aunque cada maquina descarga unicamente la carpeta correspondiente a su NPU (entre 0,49 GB y 0,98 GB segun el caso). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; pesos cuantizados a 8 bits) |
| Parametros totales | 450 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tablas lut8) |
| Idiomas soportados | 14 idiomas (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones nativas bonsaiai: IRON para AMD XDNA2, Core AI para Apple Neural Engine, paquetes QNN para Hexagon; tablas en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de encoder/decoder, mecanismo de atencion, composicion del dataset o proceso de alineacion) en la informacion proporcionada. La model card del repositorio derivado remite explicitamente a la ficha del modelo original de CohereLabs para conocer el comportamiento y el rendimiento del modelo.

La innovacion tecnica destacable de este repositorio no esta en el modelo en si, sino en el proceso de despliegue: bonsaiai exporta el modelo a formatos nativos de NPU (IRON para AMD, Core AI para Apple, contextos precompilados por el driver HTP para Qualcomm) e incluye tablas de embeddings y tokenizer compartidas en la carpeta `any`, de modo que la maquina no descarga el checkpoint original ni compila en tiempo de ejecucion. Para Apple, la carpeta `coreai` se compila la primera vez en el Mac, mientras que las carpetas `coreai-<chip>` estan compiladas por adelantado para cada Neural Engine concreto (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d).

## Capacidades

- Transcripcion automatica del habla en 14 idiomas.
- Ejecucion sobre NPU: AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon.
- Sin traduccion: el modelo transcribe, no traduce.
- Sin marcas de tiempo (timestamps no soportadas).
- No soporta tool calling ni function calling (no documentado; no es un modelo de proposito general).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking ni de capacidades de vision o audio mas alla de la transcripcion.
- Calidad reportada: CER de 4,2 en japones sobre el benchmark FLEURS.

## Casos de uso

- Transcripcion local en portatiles con Ryzen AI: el paquete `amd-xdna2` (0,65 GB de descarga, 1,3 GB en ejecucion) permite transcribir audio sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Dictado en macOS sobre Apple Silicon: la carpeta `coreai-<chip>` precompilada reduce el arranque en Macs con M1 a M5, util para herramientas de dictado integradas en el sistema.
- Notas de reunion en portatiles Windows on Arm: los paquetes `qnn-v73` y `qnn-v81` cubren Snapdragon X y X2, permitiendo transcripcion en segundo plano con bajo consumo energetico al ejecutarse en el Hexagon NPU.
- Subtitulado asistido en produccion audiovisual: aunque el modelo no genera timestamps, puede transcribir por segmentos previamente cortados y servir como paso previo a la alineacion manual o con otra herramienta.
- Procesamiento por lotes de archivos de audio en servidores con acelerador AMD: el export IRON es identico en Linux y Windows, lo que simplifica el despliegue homogeneo en flotas mixtas.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones en el propio dispositivo, sin dependencia de conectividad ni de servicios externos.
- Investigacion en ASR multilingue: el modelo cubre 14 idiomas y sirve como referencia de calidad en japones (CER 4,2 en FLEURS) para comparaciones con otros sistemas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| FLEURS (japones) | CER | 4,2 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- Memoria de maquina minima: 8 GB en las tres plataformas.
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 1,3 GB de memoria en ejecucion, 0,65 GB de descarga. Linux verificado; Windows via XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): 1 GB de memoria en ejecucion, 0,49 GB de descarga.
- Qualcomm Hexagon NPU (qnn-v73 en Snapdragon X, qnn-v81 en Snapdragon X2, Windows on Arm): 0,9 GB de memoria en ejecucion, 0,98 GB de descarga.
- No requiere GPU dedicada: el modelo esta disenado para NPU integradas.
- Opciones de despliegue: exclusivamente la herramienta bonsaiai (`bonsaiai-audio transcribe -m cohere-transcribe-2.0-nano`). No es compatible con transformers, llama.cpp, vLLM, Ollama, TGI ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos ASR comparables en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio solo funciona con bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es una configuracion de transformers.
- No realiza traduccion ni genera marcas de tiempo.
- La lista concreta de los 14 idiomas soportados no esta disponible en la informacion proporcionada.
- La cobertura de plataformas es parcial: Windows via XRT en AMD no esta verificado; Apple requiere macOS 27 o posterior; Qualcomm requiere Windows on Arm.
- El rendimiento medido solo consta para japones (CER 4,2 en FLEURS); no hay datos para el resto de idiomas.
- Riesgo de sesgos y de alucinacion: no documentado en la informacion disponible; como todo sistema ASR, puede producir transcripciones incorrectas en audio con ruido, acentos no representados en el entrenamiento o vocabulario especializado.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto derivado hereda la licencia del modelo original y conviene verificar los terminos en la ficha de CohereLabs.
- Para produccion, la dependencia de una unica herramienta (bonsaiai) y de drivers de NPU concretos limita la portabilidad y complica el soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
