# mouthful/wav2vec2-large-lv60-korean-phone-coreml

## Resumen

`mouthful/wav2vec2-large-lv60-korean-phone-coreml` es un reconocedor de fonemas en coreano derivado de `wav2vec2-large-lv60-korean-phone`, convertido a Core ML (ML Program, fp16) para ejecutarse en iPhone. Lo publica el usuario de Hugging Face `mouthful` y su uso previsto es el juego de pronunciación "Mouthful", donde el modelo verifica si la pronunciación del usuario es correcta.

Técnicamente es una red wav2vec2 Large (familia de 300M de parámetros) con cabecera CTC para predicción de fonemas, compilada como `model.mlmodelc` de 602 MB. La relevancia práctica reside en su empaquetado para despliegue on-device: entrada de audio a 16 kHz con máscara de padding, salida de logits por frame cada 20 ms y tiempos de inferencia de 22 a 101 ms en un iPhone 17 para clips de 2 a 12 segundos.

No se dispone de información sobre el entrenamiento del modelo base, los idiomas soportados ni métricas de precisión absolutas; la model card solo documenta la paridad con la versión ONNX fp16.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder) con cabecera CTC |
| Parametros totales | no disponible (familia wav2vec2-large, ~300M segun la arquitectura base; el dato no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 2, 4, 6, 8 o 12 s (n = 32000, 64000, 96000, 128000, 192000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp16 (Core ML ML Program); el modelo base dispone de versiones fp16 en ONNX |
| Idiomas soportados | no disponibles (el nombre indica coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML ML Program compilado (`model.mlmodelc`), 602 MB; el repo completo ocupa 0,6 GB |

Otros parámetros operativos:

| Parametro | Valor |
|---|---|
| Entrada | tensor `xm` float32 (1, 2, n): canal 0 onda a 16 kHz normalizada (media 0, varianza 1) y rellena con ceros; canal 1 máscara (1 real, 0 padding) |
| Salida | logits (1, n_frames, vocab); retener los primeros `(len - 400) // 320 + 1` frames |
| Paso de frame | 20 ms |
| Unidad de cómputo recomendada | `MLComputeUnitsCPUAndGPU`; desaconsejado Neural Engine |
| Ficheros incluidos | `model.mlmodelc/`, `vocab.json` (ids de token), `config.json` (`pad_token_id` es el blank de CTC) |
| Descargas / likes | 10 descargas, 0 likes |
| Fecha de creación | 20-12-2026 |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint `mouthful/wav2vec2-large-lv60-korean-phone`, un reconocedor de fonemas basado en wav2vec2-large (encoder transformer sobre representaciones convolucionales del audio) con decodificación CTC. La conversión se realizó con `coremltools` a un ML Program en fp16, y el resultado se compiló a `model.mlmodelc` (602 MB).

El preprocesado se ha integrado en la interfaz del modelo: la onda a 16 kHz se normaliza a media cero y varianza unitaria, se rellena con ceros hasta una longitud fija entre 32000 y 192000 muestras y se acompaña de una máscara binaria en el segundo canal. La salida mantiene un paso de 20 ms por frame y forma de logits sobre el vocabulario de tokens, con `pad_token_id` como blank CTC. No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Una limitación numérica documentada afecta al backend de ejecución: el Neural Engine, con aritmética de precisión media, altera los logits unas 9 veces más que la GPU, por lo que se recomienda ejecutar en CPU y GPU.

## Capacidades

- Reconocimiento de fonemas para audio en coreano a 16 kHz, mediante etiquetado por frame con CTC.
- Inferencia on-device en iPhone sobre Core ML, sin conexión a red.
- Procesamiento por lotes de un único clip de duración fija (2, 4, 6, 8 o 12 segundos) con máscara para descartar el padding.
- Verificación de pronunciación por umbral (pass/fail) en el juego Mouthful.
- No soporta, según la información disponible: generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento (etiquetas think no aplicables).
- Capacidades multilingües: no disponibles; el modelo deriva de un checkpoint específico de coreano.
- No consta evaluación de traducción, transcripción de texto ni reconocimiento de hablantes.

## Casos de uso

- Juegos de pronunciación en iOS: el uso declarado por el autor. El modelo recibe el audio del jugador normalizado, devuelve logits por frame y la aplicación compara con la secuencia de fonemas esperada para emitir un veredicto pass/fail.
- Aplicaciones de aprendizaje de coreano: práctica de fonética con corrección local en el dispositivo, sin enviar audio a servidores, mediante clips cortos de 2 a 4 segundos.
- Evaluación de dicción en entornos con conectividad limitada: la inferencia on-device (22 ms para 2 s de audio en un iPhone 17) permite corrección en tiempo real sin latencia de red.
- Pruebas de regresión de modelos de voz: la model card documenta paridad con el modelo ONNX fp16 (0 cambios de veredicto en 1222 clips, mediana de cambio de score 0), por lo que sirve como referencia de validación entre backends.
- Investigación sobre reconocimiento fonético en coreano: el modelo permite obtener etiquetas de fonemas por frame a 50 Hz (20 ms/frame) para construir datasets anotados o analizar errores de pronunciación.
- Prototipado de pipelines de audio en Apple: el formato ML Program con entrada de máscara de padding y longitudes fijas facilita integrar el modelo en Xcode sin conversión adicional.
- Límite a considerar: no es adecuado para transcripción a texto ni para idiomas distintos del coreano según la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, PER, MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica documentada es de paridad con la versión ONNX fp16:

| Medición | Resultado |
|---|---|
| Clips de test evaluados | 1222 |
| Cambios de veredicto pass/fail frente a ONNX fp16 | 0 |
| Diferencia de score | ≤ 0,1 en la mayoría de clips |
| Cambio mediano de score | 0 |
| Alteración de logits en Neural Engine frente a GPU | ~9 veces mayor |

Rendimiento medido en iPhone 17 (GPU, vocabulario coreano con el mismo tamaño de red):

| Duración del audio | Latencia |
|---|---|
| 2 s | ~22 ms |
| 4 s | ~42 ms |
| 6 s | ~54 ms |
| 8 s | ~75 ms |
| 12 s | ~101 ms |

## Requisitos de hardware

- Ejecución prevista en Apple Silicon: dispositivo iPhone (mediciones en iPhone 17) mediante Core ML y `MLComputeUnitsCPUAndGPU`.
- Uso de Neural Engine desaconsejado por deriva numérica en fp16.
- VRAM estimada en GPU de escritorio: no disponible; el formato empaquetado es Core ML (602 MB), no GPU nativa.
- Tamaño en disco del artefacto: 602 MB (`model.mlmodelc`), 0,6 GB de repositorio.
- Opciones de despliegue: Core ML en iOS/macOS; el modelo base dispone de versión ONNX fp16 como alternativa; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: 22 a 101 ms por clip en iPhone 17 (GPU) para clips de 2 a 12 s; no se publica throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamaño | Contexto/ventana | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| wav2vec2-large-lv60-korean-phone-coreml (este) | Reconocedor de fonemas coreano | Core ML fp16 | 602 MB | clips de 2 a 12 s | apache-2.0 | 22–101 ms en iPhone 17; sin métricas PER |
| mouthful/wav2vec2-large-lv60-korean-phone | Reconocedor de fonemas coreano | PyTorch/ONNX fp16 | no disponible | no disponible | no disponible | Paridad con este modelo (0 flips en 1222 clips) |
| wav2vec2-large-lv60 (original de Meta) | Modelo base de speech preentrenado | PyTorch | ~1,2 GB en fp32 (no indicado en la ficha) | no aplicable | no disponible en la información | No disponible; no es específico de coreano |

No se dispone en la información proporcionada de otros modelos comparables de reconocimiento fonético en coreano para Core ML.

## Limitaciones y advertencias

- Riesgo de alucinación y errores de etiquetado: no se publican tasas de error fonético (PER) ni de validación frente a transcripciones humanas; la única validación es la paridad con ONNX fp16.
- Sesgos conocidos: no disponibles; no se describe la procedencia ni la composición del dataset de entrenamiento.
- Idiomas: el checkpoint deriva de un modelo específico de coreano; no hay declaración de soporte para otras variedades o acentos del coreano.
- Formato cerrado a ciertas longitudes: la entrada solo admite n = 32000, 64000, 96000, 128000 o 192000 muestras; el audio debe recortarse o rellenarse antes de la inferencia.
- Preprocesado obligatorio: hay que normalizar la onda a media cero y varianza unitaria y construir la máscara; un preprocesado incorrecto invalida los resultados.
- Precisión numérica: ejecutar en Neural Engine degrada los logits unas 9 veces más que en GPU; usar `MLComputeUnitsCPUAndGPU`.
- Recorte de salida: hay que quedarse con los primeros `(len - 400) // 320 + 1` frames; conservar los del padding introduce salidas espurias.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un derivado de `mouthful/wav2vec2-large-lv60-korean-phone` conviene verificar también las condiciones del modelo base, que no están documentadas en esta página.
- Madurez: 10 descargas y 0 likes; repositorio creado en diciembre de 2026, sin comunidad ni issues documentados.
- Alcance: es un clasificador fonético, no un modelo generativo ni de traducción; no debe usarse para transcripción a texto sin una etapa adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone-coreml
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-korean-phone
- Perfil del autor: https://huggingface.co/mouthful
