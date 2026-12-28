# BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8850

## Resumen
`wwt-tester-transcript-whisper-sk-q8-sm8850` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, derivado mediante conversion y cuantizacion de `kinit/whisper-large-v3-turbo-sk` (a su vez un ajuste fino de Whisper Large v3 Turbo). Lo publica BrnCorp.ie como compilacion de prueba para su aplicacion Android "What was that?", que transcribe llamadas y reuniones de forma totalmente offline: el modelo se descarga en el dispositivo y nada sale del telefono.

El paquete esta preparado para ejecutarse en la NPU de Qualcomm mediante LiteRT y QNN, compilado especificamente para el Snapdragon 8 Elite Gen 5 (SM8850), con pesos de 8 bits en el codificador y activaciones de 16 bits. El repositorio ocupa 1,2 GB y contiene el archivo `wwt-whisper-sk-snapdragon-SM8850-q8.zip` (1,18 GB), cuya integridad se verifica con sha256 en la aplicacion.

Su relevancia es acotada pero concreta: es una compilacion de evaluacion ("tester") para medir velocidad, memoria y precision reales en un telefono, no un modelo listo para produccion. El autor advierte de que puede fallar o ser reemplazado en cualquier momento y que aun no se ha medido en dispositivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 Turbo (transformer encoder-decoder de ASR), convertido a LiteRT / sherpa-onnx para inferencia en dispositivo |
| Parametros totales | no disponible (heredados de Whisper Large v3 Turbo; no se indica cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | q8: pesos de 8 bits y activaciones de 16 bits en el codificador; almacenamiento de pesos fp16 o int8 |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | paquete LiteRT / QNN optimizado para NPU, distribuido como `wwt-whisper-sk-snapdragon-SM8850-q8.zip` (1,18 GB) |

## Arquitectura y entrenamiento
El modelo parte de `kinit/whisper-large-v3-turbo-sk`, un ajuste fino de Whisper Large v3 Turbo para eslovaco. Sobre esa base no se realizo ningun entrenamiento adicional: la conversion solo transforma los pesos para inferencia en dispositivo con LiteRT / sherpa-onnx, manteniendo los pesos originales en almacenamiento fp16 o int8. En el paquete `-q8`, el codificador usa pesos de 8 bits con activaciones de 16 bits, y la ejecucion se delega en la NPU de Qualcomm a traves de QNN.

La innovacion here es de despliegue, no de modelado: compilacion previa para un SoC concreto (SM8850) con el objetivo de reducir consumo de memoria y latencia frente a ejecucion en CPU o GPU del telefono. La integridad del artefacto se controla con el sha256 `a0b10794e764bb35632073a59678afef2b962cab9b8bc3069461c898975f514f`. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO.

## Capacidades
- Transcripcion de voz a texto en eslovaco (pipeline `automatic-speech-recognition`).
- Transcripcion offline en dispositivo de llamadas y reuniones dentro de la app "What was that?".
- Ejecucion acelerada en NPU Qualcomm (LiteRT + QNN) en Snapdragon 8 Elite Gen 5 (SM8850).
- Verificacion de integridad del paquete descargado mediante sha256.
- Salida de texto en minusculas y sin puntuacion en algunos casos, cuando el modelo base fue entrenado con texto normalizado.
- No se declaran capacidades de vision, audio aparte de ASR, tool calling, agentes, traduccion ni modo de razonamiento.

## Casos de uso
- Transcripcion de llamadas en el telefono: la app graba o procesa el audio localmente y el modelo genera el texto sin enviar datos a la nube, lo que encaja con requisitos de privacidad.
- Actas de reuniones presenciales: transcripcion completa en eslovaco durante o despues de la reunion en un dispositivo compatible, con memoria gestionada por la NPU.
- Notas de voz dictadas: conversion rapida de voz a texto para usuarios eslovacos en movilidad.
- Accesibilidad auditiva: subtitulado aproximado de conversaciones en tiempo real en Android, sujeto a la latencia que se mida en dispositivo.
- Evaluacion de calidad ASR en eslovaco: banco de pruebas para comparar precision y velocidad entre compilaciones y cuantizaciones.
- Validacion de pipelines on-device: verificar integracion LiteRT/QNN y gestion de memoria en SM8850 antes de publicar versiones estables para la app.
- Pruebas de regresion: comparar transcripciones del paquete q8 frente a otras variantes (fp16/int8) del mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se ha medido en un telefono y que solo se comprobo un clip de prueba en el simulador QNN; el mismo paquete para Snapdragon 8 Elite paso pruebas en dispositivo. No se aportan cifras de velocidad, memoria ni WER.

## Requisitos de hardware
- SoC: Snapdragon 8 Elite Gen 5 (SM8850) exclusivamente, con NPU Qualcomm y QNN.
- Memoria: 8 GB de RAM o mas.
- Paquete: 1,18 GB en disco para `wwt-whisper-sk-snapdragon-SM8850-q8.zip`.
- No hay soporte indicado para GPU NVIDIA, Apple Silicon, x86 ni otras NPU; no se distribuye GGUF ni pesos safetensors para llama.cpp, vLLM, TGI u Ollama.
- Despliegue previsto: aplicacion Android de BrnCorp "What was that?", con LiteRT / sherpa-onnx y QNN.
- Latencia y throughput: no disponibles (sin mediciones en dispositivo).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8850 | no disponible (deriva de Whisper Large v3 Turbo) | no disponible | sin benchmarks publicados; no medido en telefono | MIT | Hugging Face, paquete para SM8850 |
| kinit/whisper-large-v3-turbo-sk (modelo base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| whisper-large-v3-turbo (OpenAI, base original) | no disponible en la informacion | 30 s de audio por ventana (estandar de Whisper) | no disponible en la informacion | MIT (modelo redistribuido bajo licencia permisiva) | Hugging Face |

No se dispone en la informacion proporcionada de datos suficientes para comparar cifras de rendimiento entre estos modelos.

## Limitaciones y advertencias
- Compilacion de prueba ("TESTER"): el autor avisa de que puede fallar o desaparecer en cualquier momento; no apta para produccion sin validacion propia.
- No medida en telefono: solo se ha verificado un clip en el simulador QNN; velocidad, memoria y precision en dispositivo siguen pendientes.
- Exclusiva de SM8850: no funciona en otros snapdragon, en GPU ni en CPU; no hay artefactos portables.
- Solo eslovaco: no se declaran otros idiomas.
- Salida posiblemente en minusculas y sin puntuacion en algunos casos, por el entrenamiento del modelo base con texto normalizado.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos ASR de tipo Whisper, especialmente con audio ruidoso o voces superpuestas; no hay metricas WER publicadas.
- Requiere Android con al menos 8 GB de RAM y la NPU accesible; el consumo de bateria y latencia no estan documentados.
- Licencia MIT, permisiva para uso comercial, pero se pide atribuir a los autores del modelo base original.
- La integridad del paquete depende del sha256 indicado; conviene verificarlo antes de distribuirlo a usuarios.

## Enlaces
- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-whisper-sk-q8-sm8850
- Modelo base: https://huggingface.co/kinit/whisper-large-v3-turbo-sk
- Aplicacion "What was that?" de BrnCorp.ie: no disponible (no se incluye URL en la informacion)
