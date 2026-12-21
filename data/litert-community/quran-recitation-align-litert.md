# litert-community/quran-recitation-align-litert

## Resumen

`quran-recitation-align-litert` es un modelo de alineamiento forzado (forced alignment) y detección de omisiones en recitación coránica, publicado por la comunidad `litert-community`. Deriva de `ridloabelian/quran-recitation-align-onnx` y se distribuye en formato LiteRT (`.tflite`) para ejecución 100 % offline en Android e iOS, orientado a aplicaciones de memorización del Corán (tahfizh).

El modelo combina un encoder Whisper-Base de 20,6 M de parámetros con una cabeza CTC de 32 clases para árabe coránico. Procesa ventanas de audio de 10 segundos (1.000 frames mel que se traducen en 500 frames CTC a 20 ms por frame). Su función principal es alinear transcripciones con audio recitado y señalar omisiones de palabras y errores en los pasajes mutasyabihat.

Es relevante porque ofrece un pipeline de inferencia en dispositivo con pesos cuantizados de apenas 20 MB, latencias por debajo de los 300 ms para 10 segundos de audio en CPU, y métricas verificadas de paridad numérica frente a las versiones de referencia en PyTorch y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-Base (20,6 M) + cabeza CTC de 32 clases para árabe |
| Parametros totales | 20,6 M (solo encoder + cabeza CTC) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 s (1.000 frames mel, 500 frames CTC a 20 ms/frame) |
| Tipos de cuantizacion | FP32, weight-only INT8, dynamic INT8 |
| Idiomas soportados | Árabe (árabe coránico) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT (`.tflite`); modelo base en ONNX y PyTorch |
| Tamano del repo | 0,1 GB |
| Libreria | litert |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un alineador CTC construido sobre el encoder de Whisper-Base (20,6 M de parámetros), al que se añade una cabeza de clasificación CTC de 32 clases para el alfabeto del árabe coránico. La entrada son ventanas de audio de 10 segundos convertidas a 1.000 frames mel, que la red proyecta a 500 frames CTC con una resolución temporal de 20 ms por frame. La conversión a LiteRT se realizó mediante `litert-torch` y `ai-edge-quantizer`, generando tres variantes: FP32, weight-only INT8 y dynamic INT8.

Según la model card, el entrenamiento se realizó con audio público de recitación coránica con separación de hablantes (speaker-disjoint) y se evaluó sobre el conjunto `ridloabelian/quran-mutashabihat-lahn-bench`. La model card declara que el modelo está libre de información personal identificable (PII) y que el audio de recitación no abandona el dispositivo del usuario. No se detallan el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de alineamiento CTC).

## Capacidades

- Alineamiento forzado (forced alignment) entre transcripción y audio de recitación coránica.
- Detección de omisiones de palabras (word-omission detection).
- Verificación de pasajes mutasyabihat.
- Salida a nivel de carácter mediante CTC, con resolución temporal de 20 ms por frame.
- Ejecución 100 % offline en Android e iOS mediante LiteRT.
- Procesamiento de ventanas de audio de 10 segundos.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento (thinking) ni capacidades de agente multi-paso.
- No soporta visión ni audio más allá de la tarea de alineamiento.

## Casos de uso

- Aplicaciones de memorización del Corán (tahfizh) en móvil: el modelo alinea la recitación del usuario con el texto esperado y señala omisiones en tiempo real, con latencia inferior a los 300 ms para ventanas de 10 s en CPU, lo que permite corrección interactiva sin conexión.
- Detección de errores en pasajes mutasyabihat: con un AUROC de verificación de 0,9971, el modelo puede alertar al recitador de discrepancias en versículos con similitudes textuales que suelen confundirse.
- Evaluación automática de recitaciones en plataformas educativas: integrado en un backend o en la app, permite puntuar la fidelidad de la recitación mediante CER (0,0398) y detectar palabras omitidas sin enviar audio a servidores externos.
- Herramientas de accesibilidad para personas con discapacidad auditiva o del habla: alineamiento de audio a texto para generar subtítulos sincronizados de recitaciones coránicas.
- Aplicaciones de bajo consumo en dispositivos con recursos limitados: la variante dynamic INT8 (20,4 MB) cabe en móviles de gama media y permite inferencia en CPU sin GPU.
- Sistemas de control de calidad en la grabación de recitaciones: alineamiento automático para segmentar y etiquetar grabaciones largas en fragmentos verificados, con un MAE de frontera de palabra de 106,7 ms.
- Integración en pipelines de investigación sobre árabe coránico: el modelo sirve como componente de alineamiento para construir datasets anotados a nivel de palabra y carácter.

## Benchmarks y rendimiento

Evaluación upstream sobre Juz 30 con separación de hablantes (3 qaris no vistos):

| Metrica | Valor |
|---|---|
| Character Error Rate (CER) | 0,0398 |
| Word-Omission Detection AUROC | 0,9997 |
| Mutasyabihat Verification AUROC | 0,9971 |
| Word-Boundary MAE | 106,7 ms |

Paridad y latencia de los artefactos LiteRT (audio de 10 s, CPU):

| Variante | Tamano (MB) | Latencia CPU (10 s) | Coseno vs PyTorch FP32 | Coseno vs ONNX INT8 |
|---|---:|---:|---:|---:|
| FP32 | 76,767 | 294,76 ms | 1,0 | 0,997031 |
| Weight-Only INT8 | 20,462 | 415,54 ms | 0,999864 | 0,996911 |
| Dynamic INT8 | 20,445 | 299,37 ms | 0,999763 | 0,996786 |

No se han publicado resultados de benchmarks comparativos con otros modelos de alineamiento en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra de VRAM; el modelo está pensado para CPU en móvil. El artefacto FP32 ocupa 76,8 MB y las variantes INT8 unos 20,4 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU en Android e iOS mediante LiteRT.
- Cabe en GPU de consumo: no disponible (no es el escenario de despliegue previsto).
- Opciones de despliegue: LiteRT (`.tflite`) en Android e iOS; el modelo base está disponible en ONNX y PyTorch, lo que permite servir con runtimes de ONNX o PyTorch en servidor.
- Latencia estimada: 294,76 ms (FP32), 415,54 ms (weight-only INT8) y 299,37 ms (dynamic INT8) para 10 s de audio en CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de alineamiento forzado para árabe coránico en LiteRT en la información proporcionada. Como referencia estructural, el modelo deriva de `ridloabelian/quran-recitation-align-onnx`, que comparte arquitectura (Whisper-Base + CTC) y se distribuye en ONNX; la diferencia principal es el formato de despliegue y la cuantización.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `quran-recitation-align-litert` | 20,6 M | 10 s de audio | Apache 2.0 | LiteRT (`.tflite`) |
| `ridloabelian/quran-recitation-align-onnx` | 20,6 M | 10 s de audio | no disponible | ONNX |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo está entrenado exclusivamente con recitación coránica en árabe y puede no generalizar a otras variedades del árabe ni a otros dominios.
- Riesgo de alucinación: al ser un modelo CTC de alineamiento, no genera texto libre; el riesgo principal es un alineamiento incorrecto en audio ruidoso o con recitadores fuera de la distribución de entrenamiento.
- Limitaciones de contexto: ventana fija de 10 segundos; audios más largos requieren segmentación previa.
- Limitaciones de idioma: solo árabe coránico (tag `ar`); no se ha verificado soporte para árabe dialectal ni estándar moderno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `ridloabelian/quran-recitation-align-onnx`, cuya licencia no se detalla en la información disponible.
- Caveat para producción: las variantes INT8 presentan latencias ligeramente superiores a FP32 en weight-only INT8 (415,54 ms frente a 294,76 ms); dynamic INT8 ofrece el mejor equilibrio entre tamaño y latencia (20,4 MB, 299,37 ms).
- La model card declara ausencia de PII y procesamiento local del audio, pero no se aportan detalles sobre el dataset de entrenamiento que permitan verificar esa afirmación de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/quran-recitation-align-litert
- Modelo base en ONNX: https://huggingface.co/ridloabelian/quran-recitation-align-onnx
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/quran-mutashabihat-lahn-bench
- LiteRT (Google AI Edge): https://developers.google.com/edge/litert
- LiteRT en GitHub: https://github.com/google-ai-edge/litert
- LiteRT.org: https://litert.org/
- LiteRT-LM Overview: https://developers.google.com/edge/litert-lm/overview
- Comunidad LiteRT en Hugging Face: https://huggingface.co/litert-community
