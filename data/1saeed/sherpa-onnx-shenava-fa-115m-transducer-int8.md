# 1saeed/sherpa-onnx-shenava-fa-115m-transducer-int8

## Resumen

`1saeed/sherpa-onnx-shenava-fa-115m-transducer-int8` es una exportación en formato ONNX con cuantización int8 del cabezal RNNT del modelo `Reza2kn/shenava-fa-fastconformer-115m`, un sistema de reconocimiento automático del habla (ASR) en persa (farsi) de 115 millones de parámetros. Lo publica el usuario `1saeed` y no entrena pesos nuevos: únicamente convierte y cuantiza los pesos originales, que siguen bajo licencia Apache-2.0. El resultado es un paquete listo para usar con la librería sherpa-onnx, orientada a inferencia local sin conexión con ONNX Runtime en lugar de PyTorch.

El modelo resuelve la transcripción de audio persa a texto en entornos donde no se quiere depender de la nube ni de un framework pesado. Al estar dividido en tres grafos ONNX (`encoder.int8.onnx`, `decoder.int8.onnx` y `joiner.int8.onnx`) junto con `tokens.txt` y `bpe.vocab`, el repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en dispositivos con recursos limitados.

Su relevancia actual radica en que ofrece una alternativa cuantizada y portable para ASR persa, un idioma con menos cobertura que el inglés o el español, con soporte de hotwords mediante SentencePiece y decodificación `modified_beam_search`. En la evaluación publicada sobre el split de test de Persian FLEURS obtiene un 12,55 % de WER y un 4,73 % de CER, ligeramente mejor que la variante CTC int8 del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer RNNT sobre encoder FastConformer (NeMo) |
| Parametros totales | 115 M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; no se especifica ventana máxima) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Persa (fa) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en int8), más `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento

El modelo base `Reza2kn/shenava-fa-fastconformer-115m` emplea una arquitectura FastConformer con cabezal Transducer (RNNT), típica de la familia NeMo de NVIDIA. El export a sherpa-onnx separa el modelo en tres componentes: el encoder FastConformer que procesa las características acústicas (80 dimensiones, 16 kHz), la red de predicción (`decoder`) que modela el historial de tokens y la red conjunta (`joiner`) que combina ambos para emitir la siguiente unidad. Todo el pipeline se ejecuta con ONNX Runtime, sin necesidad de PyTorch.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card del export no los detalla y solo referencia el checkpoint original `shenava_fa_115m_phaseB_v4.nemo` con su SHA-256. La innovación destacable de esta publicación es la conversión a int8 con sherpa-onnx, que reduce el tamaño del repositorio a unos 0,1 GB y permite decodificación con hotwords usando SentencePiece (`modeling_unit=bpe`) y `modified_beam_search`. El script de exportación está disponible en el repositorio `www1saeed/ava-negar`.

## Capacidades

- Reconocimiento automático del habla en persa (farsi) a partir de audio de 16 kHz.
- Decodificación greedy y `modified_beam_search` (necesaria para hotwords).
- Soporte de hotwords mediante vocabulario SentencePiece (`bpe.vocab`), con la convención de escribir ZWNJ como espacio.
- Inferencia local sin conexión a Internet mediante ONNX Runtime y sherpa-onnx.
- Ejecución offline en dispositivos con recursos limitados gracias a la cuantización int8.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en persa: el modelo convierte audio de 16 kHz en texto ejecutándose localmente con sherpa-onnx, lo que evita enviar grabaciones confidenciales a servicios en la nube.
- Subtitulado de vídeo en persa: al ser un export ONNX de 0,1 GB, puede integrarse en pipelines de postproducción para generar subtítulos sin depender de APIs externas.
- Asistentes de voz embebidos: su tamaño reducido y la ausencia de dependencia de PyTorch permiten desplegarlo en dispositivos edge o Raspberry Pi con ONNX Runtime.
- Dictado en aplicaciones de escritorio: la API `OfflineRecognizer.from_transducer` de sherpa-onnx facilita la integración en herramientas de productividad para transcribir notas de voz.
- Reconocimiento con vocabulario específico: el soporte de hotwords con `modified_beam_search` y `bpe.vocab` permite sesgar la decodificación hacia nombres propios, términos técnicos o entidades de dominio en persa.
- Procesamiento por lotes de archivos de audio: la inferencia offline con ONNX Runtime permite transcribir grandes volúmenes de grabaciones en servidores sin GPU dedicada.
- Evaluación comparativa de ASR persa: al publicarse métricas WER/CER sobre Persian FLEURS, sirve como línea base reproducible para investigaciones en reconocimiento de habla en persa.

## Benchmarks y rendimiento

Evaluación sobre el split de test de Persian FLEURS (primera grabación de las 324 frases distintas), búsqueda greedy, sherpa-onnx 2.0.4, con ZWNJ contado como separador de palabra:

| Modelo | WER | CER |
|---|---|---|
| Este export (transducer int8) | 12,55 % | 4,73 % |
| Shenava Koochik CTC int8 | 13,18 % | 5,67 % |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 115 M de parámetros en int8 (aproximadamente 0,1 GB de pesos), la huella de memoria es muy baja; puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraría la inferencia, pero no es requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: sherpa-onnx con ONNX Runtime (API `OfflineRecognizer.from_transducer`), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS fa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este export (transducer int8) | 115 M | No disponible | 12,55 % | Apache-2.0 | Hugging Face, ONNX |
| Shenava Koochik CTC int8 | No disponible | No disponible | 13,18 % | No disponible | No disponible |
| Otros modelos ASR persa | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de datos comparativos frente a la variante CTC int8 del mismo proyecto; no hay información suficiente para comparar con otros modelos ASR en persa.

## Limitaciones y advertencias

- Solo soporta persa (fa); no está entrenado para otros idiomas.
- El WER del 12,55 % en FLEURS indica un margen de error apreciable en condiciones de test; el rendimiento en audio ruidoso, con acentos o con vocabulario fuera de dominio no está documentado.
- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento con hablantes de distintas variantes dialectales.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto plausible pero incorrecto en segmentos con ruido o silencios.
- La decodificación con hotwords requiere `modified_beam_search`, `modeling_unit=bpe` y `bpe.vocab`; la búsqueda greedy no los aplica.
- La convención de escribir ZWNJ como espacio en los hotwords puede afectar a la precisión en términos persas que lo contienen.
- La licencia Apache-2.0 permite uso comercial, pero los pesos originales pertenecen a los autores de `Reza2kn/shenava-fa-fastconformer-115m`; este repositorio solo convierte y cuantiza.
- No se especifica la longitud máxima de audio soportada ni el comportamiento en grabaciones muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/1saeed/sherpa-onnx-shenava-fa-115m-transducer-int8
- Modelo base: https://huggingface.co/Reza2kn/shenava-fa-fastconformer-115m
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Script de exportación: https://github.com/www1saeed/ava-negar/blob/main/scripts/export-shenava-transducer.py
- Proyecto Ava Negar: https://github.com/www1saeed/ava-negar
- Documentación de sherpa-onnx: http://go/v1/AU1myzlNQZiXaycSxAG8dwWHapH9-h7I8eC3rVIkgVwX-mTd8EDE1jRgRkWZhDvEdtxplK9exaFE58PZogrw4Co7IM-8h0egYY5HM-joF3_QnNzdyOxoh8ouK3VwQ5U844cv7q8Kx-cXtMchBLAxici1rwVPTHyS15p8NkDTIi3v4Qq9K9DDLk6ksnvREfFL1MrPICDaiPoRY4ECc2B5_AL
