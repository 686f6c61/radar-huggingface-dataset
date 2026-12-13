# bonsaiai/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 (bonsaiai) es una conversión cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario bonsaiai. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de Cohere se han convertido y empaquetado para ejecutarse exclusivamente sobre unidades de procesamiento neuronal (NPU) mediante el runtime bonsaiai, con soporte para AMD XDNA2 (Ryzen AI), Apple Neural Engine y Qualcomm Hexagon.

El modelo base transcribe voz a texto en 14 idiomas y, según la model card, no realiza traducción ni genera marcas de tiempo. La conversión emplea tablas de 8 bits para los pesos, lo que reduce el peso de descarga a entre 2,21 y 4,5 GB según la plataforma, frente a los aproximadamente 9,6 GB del repositorio completo. El objetivo es permitir inferencia de ASR en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada ni de convertir el modelo localmente.

Es relevante porque los modelos de reconocimiento del habla de calidad suelen requerir GPU o servicios en la nube; esta conversión traslada la inferencia a NPUs presentes en portátiles y equipos de sobremesa modernos, con licencia Apache 2.0 heredada del modelo original. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla; la conversión emplea tablas de 8 bits) |
| Parametros totales | 2B (según la model card: "Cohere Transcribe 2.0 (2B)") |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tablas de 8 bits, "lut8"); exportaciones específicas por NPU |
| Idiomas soportados | 14 idiomas (lista no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tablas) más exportaciones propietarias de bonsaiai: IRON para AMD, Core AI para Apple, QNN para Qualcomm |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0: no se especifica si es un transformer encoder-decoder, un modelo CTC, un transducer ni la composición de su dataset de entrenamiento o si se aplicaron técnicas de RLHF o ajuste fino supervisado. La model card del repositorio de bonsaiai remite explícitamente a la card del modelo original para esos detalles.

Lo que sí se documenta es la capa de conversión: los pesos se han cuantizado a tablas de 8 bits y se han exportado a formatos específicos por acelerador. Para AMD se usa el formato IRON (identificado como `amd-npu2`), para Apple el formato Core AI (con variantes precompiladas por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d), y para Qualcomm paquetes QNN compilados para las arquitecturas v73 (Snapdragon X) y v81 (Snapdragon X2). El repositorio incluye además una carpeta `any` con las tablas de embeddings y el tokenizador compartidos, de modo que la máquina no descargue el checkpoint original completo.

## Capacidades

- Transcripción de voz a texto en 14 idiomas.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Inferencia sobre NPU sin GPU dedicada: AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon.
- Ejecución mediante el runtime bonsaiai, que selecciona y descarga automáticamente solo los artefactos que la NPU de la máquina puede ejecutar.
- No realiza traducción.
- No genera marcas de tiempo (timestamps).
- Soporte de tool calling, agentes, visión, audio generativo o modo de razonamiento: no disponible (el modelo es exclusivamente ASR).

## Casos de uso

- Transcripción de reuniones en portátil: al ejecutarse sobre la NPU integrada de un equipo Ryzen AI o un Mac con Neural Engine, permite transcribir audio localmente sin enviar datos a la nube, con un consumo de memoria de 2,4 a 3,4 GB según plataforma.
- Subtitulado de contenido audiovisual: el modelo convierte pistas de audio en texto en 14 idiomas, adecuado para generar borradores de subtítulos que después se alinean temporalmente con herramientas externas, dado que el modelo no produce timestamps.
- Dictado por voz en aplicaciones de escritorio: integrable mediante el comando `bonsaiai-audio transcribe -m cohere-transcribe-2.0`, útil para funciones de dictado en editores o herramientas de productividad en Windows on Arm y macOS.
- Procesamiento de notas de voz en dispositivos de consumo: con requisitos de memoria de 16 GB de máquina y descargas de 2,21 a 4,5 GB, encaja en portátiles modernos con Snapdragon X, Apple Silicon o Ryzen AI.
- Transcripción en entornos con restricciones de privacidad: al no requerir servicio en la nube, es apto para sectores como sanidad o legal donde el audio no puede salir del dispositivo.
- Prototipado de pipelines ASR en investigación: sirve para comparar el rendimiento de inferencia en NPU frente a GPU o CPU, aunque la ausencia de benchmarks publicados en esta conversión limita la comparación cuantitativa.
- Automatización de actas en herramientas internas: combinado con el runtime bonsaiai, se puede invocar desde scripts para procesar lotes de audio en máquinas sin GPU dedicada.

## Benchmarks y rendimiento

La model card cita un único dato: error de carácter (CER) de 2,3 en japonés sobre el conjunto FLEURS. No se han publicado en la información disponible resultados comparativos de MMLU, HumanEval, GSM8K ni otros benchmarks, ni métricas de latencia o throughput para esta conversión.

| Benchmark | Resultado | Contexto |
|---|---|---|
| FLEURS (japonés, CER) | 2,3 | Dato citado en la model card del repositorio |

## Requisitos de hardware

- Memoria mínima de máquina: 16 GB en las tres plataformas documentadas.
- Memoria en ejecución: 3,4 GB en AMD Ryzen AI (XDNA2), 2,4 GB en Apple Neural Engine, 2,7 GB en Qualcomm Hexagon.
- Descarga según plataforma: 2,69 GB (AMD), 2,21 GB (Apple), 4,5 GB (Qualcomm).
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT no verificado.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; compilación en el primer uso si no existe carpeta precompilada para el chip.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- GPU dedicada: no necesaria; el modelo está diseñado para NPU.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (no compatible con transformers, llama.cpp, ONNX, vLLM, TGI ni Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos ASR comparables ni métricas que permitan una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no es un modelo transformers, llama.cpp ni ONNX: solo funciona con el runtime bonsaiai, lo que limita su portabilidad.
- No realiza traducción ni genera marcas de tiempo, lo que restringe su uso en subtitulado con alineación temporal directa.
- La lista concreta de los 14 idiomas soportados no está disponible en la información proporcionada.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto del modelo base en esta conversión.
- El soporte en Windows para AMD mediante XRT está marcado como no verificado en la model card.
- Los Mac sin carpeta precompilada para su chip deben compilar el modelo Core AI en el primer uso, lo que añade latencia inicial.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo original y conviene verificar las condiciones de CohereLabs/cohere-transcribe-2.0.
- El número de descargas (123) y de likes (0) indica adopción muy temprana; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/bonsaiai/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
