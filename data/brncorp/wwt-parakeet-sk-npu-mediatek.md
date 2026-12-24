# BrnCorp/wwt-parakeet-sk-npu-mediatek

## Resumen
`wwt-parakeet-sk-npu-mediatek` es un paquete de reconocimiento automático del habla (ASR) en eslovaco desarrollado por BrnCorp.ie para su aplicación Android "What was that?", orientada a transcripción offline de llamadas y reuniones. Se trata de una conversión del modelo base `kinit/parakeet-tdt-0.6b-v3-sk` al formato LiteRT para ejecutarse en la NPU de MediaTek (chipsets Dimensity 9300, 9400 y 9500 con 8 GB de RAM o más), sin reentrenamiento adicional.

El interés radica en su enfoque de inferencia completamente local: los pesos son los del modelo base en fp16 o int8, empaquetados en un ZIP de 1,32 GB que la aplicación descarga y verifica mediante SHA-256. El modelo mide un 6,2 % de WER sobre 40 clips del corpus FLEURS en eslovaco, ejecutando el pipeline en un PC, lo que lo convierte en una alternativa práctica para ASR en dispositivo en eslovaco sin salida de datos a la nube.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer) convertido a LiteRT / sherpa-onnx |
| Parametros totales | 0.6B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 e int8 (almacenamiento de pesos) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT (paquete `wwt-parakeet-sk-npu.zip`, 1,32 GB) |

## Arquitectura y entrenamiento
El modelo parte de `kinit/parakeet-tdt-0.6b-v3-sk`, un modelo de la familia Parakeet basado en arquitectura transducer (TDT, Token-and-Duration Transducer), de aproximadamente 0,6 mil millones de parámetros. La conversión se ha realizado para inferencia en dispositivo mediante LiteRT / sherpa-onnx, con almacenamiento de pesos en fp16 o int8 y compilación por partes en el propio teléfono durante el primer uso sobre la NPU de MediaTek.

No se ha realizado entrenamiento adicional: los pesos son los del modelo base. La model card indica que el modelo base fue entrenado con texto normalizado, por lo que las transcripciones pueden aparecer en minúsculas y sin puntuación. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades
- Reconocimiento automático del habla en eslovaco, orientado a transcripción de llamadas y reuniones.
- Inferencia completamente offline en el dispositivo (la aplicación no envía datos fuera del teléfono).
- Ejecución sobre la NPU de MediaTek en chipsets Dimensity 9300, 9400 y 9500.
- Empaquetado con verificación SHA-256 del paquete descargado.
- Salida en minúsculas y potencialmente sin puntuación, según la normalización del modelo base.
- No se documentan capacidades de traducción, identificación de hablante ni diarización en la información disponible.

## Casos de uso
- Transcripción offline de llamadas en eslovaco: la aplicación graba y transcribe localmente sin conexión, adecuada para entornos con requisitos de privacidad.
- Actas de reuniones en dispositivo: el modelo puede transcribir reuniones en eslovaco directamente en el teléfono, eliminando la dependencia de servicios en la nube.
- Cumplimiento normativo y confidencialidad: al no salir los datos del dispositivo, encaja en contextos donde la transcripción no puede enviarse a servidores externos.
- Aplicaciones Android para personas con discapacidad auditiva: subtitulación de audio en tiempo real sobre terminales con NPU MediaTek.
- Procesamiento por lotes de grabaciones eslovacas en el dispositivo: transcripción de notas de voz almacenadas localmente por el usuario.
- Integración en sistemas de documentación personal: generación de transcripciones de entrevistas o notas de campo sin conexión en dispositivos Dimensity compatibles.

## Benchmarks y rendimiento
| Conjunto / tarea | Resultado | Contexto de medición |
|---|---|---|
| FLEURS sk (40 clips) | 6,2 % WER | Pipeline del paquete ejecutado en un PC |

No se han publicado resultados adicionales de benchmarks ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- NPU MediaTek: chipsets Dimensity 9300, 9400 y 9500.
- RAM: 8 GB o más según la model card.
- Almacenamiento: paquete de 1,32 GB (`wwt-parakeet-sk-npu.zip`).
- No se documenta ejecución en GPU de consumo (RTX, etc.) ni VRAM estimada para escritorio.
- Compilación de partes del modelo en el propio teléfono durante el primer uso.
- Opciones de despliegue: LiteRT / sherpa-onnx (formato del paquete); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| `wwt-parakeet-sk-npu-mediatek` | 0,6B | eslovaco | LiteRT / NPU MediaTek | CC-BY-4.0 | Conversión de Parakeet TDT; 6,2 % WER en FLEURS sk |
| `kinit/parakeet-tdt-0.6b-v3-sk` | 0,6B | eslovaco | Safetensors (modelo base) | no disponible | Modelo base original sin conversión |
| Otros ASR en eslovaco | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la información disponible |

## Limitaciones y advertencias
- Licencia CC-BY-4.0: exige atribución a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversión y pruebas.
- Solo soporta eslovaco (`sk`); no hay soporte multilingüe documentado.
- La salida puede ser en minúsculas y sin puntuación debido a la normalización del texto de entrenamiento del modelo base.
- Riesgo de errores o alucinaciones en audio ruidoso, con acentos marcados o terminología especializada; no se documentan métricas en esos escenarios.
- Restricción de hardware: requiere NPU MediaTek de las series indicadas y al menos 8 GB de RAM; no se garantiza funcionamiento en otros dispositivos Android.
- El paquete necesita descargarse (1,32 GB) y verificarse por SHA-256 antes de usarse.
- No se dispone de información sobre sesgos lingüísticos o demográficos específicos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-sk-npu-mediatek
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
