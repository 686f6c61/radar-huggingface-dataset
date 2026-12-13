# bonsaiai/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es el modelo de reconocimiento automatico del habla (ASR) de OpenAI, en su variante "turbo" optimizada para baja latencia. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato transformers, sino una conversion cuantizada a 8 bits disenada para ejecutarse exclusivamente en unidades de procesamiento neuronal (NPU) de tres familias de hardware: AMD XDNA2 (Ryzen AI), Apple Neural Engine y Qualcomm Hexagon.

El repositorio contiene los artefactos de despliegue especificos de cada plataforma, no los pesos en formatos convencionales como safetensors de transformers, GGUF o ONNX. La libreria `bonsaiai` localiza el repositorio, descarga unicamente la carpeta correspondiente a la NPU de la maquina y ejecuta la inferencia sin necesidad de conversion previa por parte del usuario.

Es relevante porque traslada un modelo ASR de referencia (99 idiomas, marcas de tiempo) al terreno de la inferencia local en NPU de bajo consumo, con descargas de entre 0,97 y 1,11 GB y un uso de memoria en ejecucion de 1,2 a 2,2 GB segun plataforma. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), cuantizado a 8 bits para NPU |
| Parametros totales | no disponible (el modelo base large-v3-turbo tiene 809 M; la conversion no declara recuento propio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s inherente a Whisper; no se explicita en la ficha) |
| Tipos de cuantizacion | 8 bits (tablas LUT8 en la exportacion Core AI; exportaciones especificas por NPU) |
| Idiomas soportados | 99 idiomas (heredado del modelo base) |
| Licencia | MIT |
| Formato de pesos | Artefactos propietarios de bonsaiai: IRON para AMD XDNA2, Core AI para Apple, paquetes QNN para Qualcomm Hexagon; tablas en safetensors (`any/tables.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder con atencion estandar, entrenado sobre pares audio-texto multilingues y ajustado con supervision para transcripcion y traduccion. La variante turbo reduce el numero de capas del decoder respecto a large-v3 para acelerar la decodificacion a costa de una ligera perdida de precision, manteniendo el encoder completo.

Esta publicacion no reentrena ni modifica el comportamiento del modelo: aplica cuantizacion a 8 bits y compila los grafos para las NPU objetivo. La exportacion AMD usa IRON (formato de AMD para su NPU XDNA2); la de Apple usa Core AI con tablas LUT8 de 448 entradas (`whisper-r0.0.0-lut8-c448.coreai`); las de Qualcomm son contextos precompilados por el driver del HTP para las arquitecturas v73 (Snapdragon X) y v81 (Snapdragon X2). No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO, ya que el autor remite a la model card original de OpenAI. No se mencionan innovaciones propias mas alla de la compilacion por plataforma y el empaquetado de tokenizer y tablas en la carpeta `any` para evitar descargar el checkpoint completo.

## Capacidades

- Transcripcion automatica del habla en 99 idiomas.
- Generacion de marcas de tiempo (timestamps) en la salida.
- Traduccion de audio a texto en ingles (capacidad heredada de Whisper).
- Ejecucion local en NPU sin GPU dedicada: AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon.
- Descarga selectiva por plataforma: solo se obtiene la carpeta que la NPU de la maquina puede ejecutar.
- Compilacion diferida en Apple: si no existe carpeta `coreai-<chip>` para el chip concreto, se compila `coreai` la primera vez.
- No se documenta soporte de tool calling, function calling, agentes ni vision en esta publicacion.

## Casos de uso

- Transcripcion de reuniones en portatiles con NPU: en un portatil con Ryzen AI (Strix Point o posterior) o un Mac con Neural Engine, el modelo transcribe audio localmente con una descarga de 1,11 GB o 0,97 GB respectivamente y 1,2-2,2 GB de memoria en ejecucion, sin enviar audio a la nube.
- Subtitulado automatico con marcas de tiempo: la salida incluye timestamps, lo que permite generar ficheros de subtitulos sincronizados para video bajo demanda en un flujo local.
- Notas de voz multilingues en movilidad: en dispositivos Windows on Arm con Snapdragon X (qnn-v73) o X2 (qnn-v81), el paquete precompilado de 1,79 GB evita compilaciones en el dispositivo y permite transcribir en 99 idiomas.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo con NPU: al ejecutarse sobre la NPU, libera la CPU y la GPU para otras tareas del pipeline.
- Transcripcion en entornos con requisitos de privacidad: al ser inferencia totalmente local y con licencia MIT, encaja en despliegues donde el audio no puede salir del dispositivo.
- Prototipado de aplicaciones de voz en macOS: con Core AI y compilacion por chip (h13g a h17g y variantes c/s/d), se puede integrar la transcripcion en apps de escritorio sin dependencias de servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite explicitamente a la model card de `openai/whisper-large-v3-turbo` para conocer el rendimiento del modelo base; esta publicacion solo documenta aspectos de despliegue (tamanos, memoria y descargas por plataforma).

## Requisitos de hardware

- Memoria en ejecucion: 2,2 GB en AMD XDNA2 y Qualcomm Hexagon; 1,2 GB en Apple Neural Engine.
- Memoria minima de maquina: 8 GB en las tres plataformas.
- Descarga por plataforma: 1,11 GB (AMD XDNA2), 0,97 GB (Apple Core AI), 1,11 GB (Qualcomm, segun tabla de descargas); los paquetes QNN ocupan 1,79 GB en el repositorio.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT aun no verificado.
- Apple: cualquier Mac con Core AI, macOS 27 o posterior; carpetas por chip h13g (M1), h14g (M2), h15g (M3), h16g (M4), h17g (M5) y variantes c/s/d.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- Despliegue: exclusivamente mediante la herramienta `bonsaiai` (`bonsaiai-audio transcribe -m whisper-large-v3-turbo`); no es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/whisper-large-v3-turbo (esta ficha) | no disponible (base 809 M) | audio de 30 s (heredado) | MIT | Solo NPU via bonsaiai | Cuantizado 8 bits, artefactos por plataforma |
| openai/whisper-large-v3-turbo | 809 M | audio de 30 s | MIT | transformers, ONNX, etc. | Modelo base sin cuantizar |
| openai/whisper-large-v3 | 1,55 mil M | audio de 30 s | MIT | transformers, ONNX, etc. | Mayor precision, mas lento |
| openai/whisper-small | 244 M | audio de 30 s | MIT | transformers, ONNX, etc. | Menor calidad, menor coste |

Los datos de parametros de whisper-large-v3 y whisper-small corresponden a las publicaciones originales de OpenAI; el rendimiento comparado no se ha publicado en la informacion disponible para esta conversion.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo funcionan con la libreria bonsaiai; no son cargables con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- Cobertura de plataformas limitada a las NPU listadas; no hay soporte documentado para GPU convencionales en esta publicacion.
- En AMD, el soporte en Windows mediante XRT no esta verificado; solo Linux esta comprobado.
- En Apple, un Mac sin carpeta precompilada para su chip debe compilar `coreai` la primera vez, lo que anade latencia inicial.
- La cuantizacion a 8 bits puede degradar la precision respecto al modelo base, especialmente en audio ruidoso o acentos poco representados; no se publican metricas de esa degradacion.
- Riesgo de alucinacion inherente a Whisper en silencios, musica o audio de baja calidad; no se documenta mitigacion especifica en esta conversion.
- Sesgos del modelo base (dominio del ingles y de variedades de habla sobrerrepresentadas en el entrenamiento) se heredan sin cambios.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- El repositorio tiene muy poca traccion (78 descargas, 0 likes) y fue creado en diciembre de 2026; no hay historial de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de la libreria bonsaiai: https://github.com/shibukawa/bonsaiai
