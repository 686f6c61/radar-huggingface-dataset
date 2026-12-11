# flowmind-app/ai4bharat-indicconformer-ur-onnx

## Resumen

ai4bharat-indicconformer-ur-onnx es un modelo de reconocimiento automatico del habla (ASR) para urdu, exportado a formato ONNX. Se trata de una copia sin modificaciones del repositorio OpenVoiceOS/ai4bharat-indicconformer-ur-onnx (revision c93610bb), alojada por FlowMind para que su aplicacion no dependa de repositorios de terceros. El modelo original es IndicConformer de AI4Bharat, un sistema ASR basado en arquitectura Conformer pensado para lenguas indias.

El modelo esta disenado para integrarse en la libreria onnx-asr y en el plugin de reconocimiento de voz ovos-stt-plugin-onnx-asr de OpenVoiceOS, por lo que su uso principal es la transcripcion de audio en urdu dentro de pipelines de asistentes de voz y aplicaciones de dictado. Se distribuye con pesos en fp32 e int8, lo que permite elegir entre precision y eficiencia en el despliegue.

La relevancia actual radica en su caracter ligero y su empaquetado ONNX, que facilita la inferencia en entornos sin GPU dedicada y su integracion en aplicaciones de escritorio o sistemas embebidos. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (CTC/RNNT hibrido, exportado a ONNX) |
| Parametros totales | 30M (segun IndicConformer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | urdu |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

IndicConformer es un modelo ASR basado en Conformer, una arquitectura que combina bloques de atencion por transformer con convoluciones, disenada para capturar dependencias locales y globales en secuencias de audio. Segun la informacion disponible, el modelo original contiene aproximadamente 30 millones de parametros y esta orientado a sistemas ASR en tiempo real para lenguas indias. El modelo base del que se exporta esta identificado como indicconformer_stt_ur_hybrid_ctc_rnnt_large, lo que sugiere un entrenamiento hibrido con funciones de perdida CTC y RNNT.

No se dispone de informacion sobre el numero de horas de audio empleadas, la composicion del dataset, el uso de aumentacion de datos ni si se aplicaron tecnicas de ajuste fino adicionales. La exportacion a ONNX la realiza OpenVoiceOS para su uso con onnx-asr, y no modifica los pesos originales. La innovacion practica del artefacto es el empaquetado en ONNX con variantes fp32 e int8, que habilita inferencia portable en CPU y GPU mediante runtimes ONNX.

## Capacidades

- Reconocimiento automatico del habla en urdu a partir de audio.
- Transcripcion de audio a texto mediante la API de onnx-asr.
- Inferencia con pesos fp32 o int8 segun el equilibrio precision/eficiencia deseado.
- Integracion como plugin STT en el ecosistema OpenVoiceOS (ovos-stt-plugin-onnx-asr).
- Ejecucion portable mediante runtime ONNX, sin dependencia de frameworks de deep learning completos.
- No se ha documentado soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en urdu: el modelo puede transcribir las ordenes del usuario y alimentar el modulo de intenciones de un asistente tipo OpenVoiceOS, gracias a su empaquetado como plugin STT.
- Subtitulado de audio en urdu: se puede procesar un fichero de audio y generar transcripciones para subtitulos, usando la API `model.recognize("audio.wav")` de onnx-asr.
- Dictado en aplicaciones de escritorio: al ser un modelo de 30M de parametros y formato ONNX, puede ejecutarse en CPU en equipos sin GPU dedicada para convertir voz en texto en tiempo casi real.
- Indexacion y busqueda de contenido audiovisual: transcripcion de archivos de audio en urdu para generar indices de texto que permitan busquedas posteriores.
- Sistemas de atencion al cliente con entrada de voz: transcripcion de llamadas o mensajes de voz en urdu para su procesamiento posterior por un sistema de gestion de tickets.
- Investigacion en ASR para lenguas de bajos recursos: servir como linea base ligera y reproducible en formato ONNX para experimentos con urdu.
- Despliegue en dispositivos con recursos limitados: la variante int8 reduce el tamano y el coste computacional, lo que facilita su uso en entornos embebidos o de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 30M de parametros, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de runtime ONNX; no se requiere una GPU de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1050 o superior, RTX 3060, RTX 4090, etc.), aunque tambien puede ejecutarse en CPU.
- Opciones de despliegue: onnx-asr, ovos-stt-plugin-onnx-asr, ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ai4bharat-indicconformer-ur-onnx | 30M | no disponible | urdu | MIT | ONNX |
| ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large | 30M (aproximado) | no disponible | urdu | no disponible en la informacion | pesos originales (no ONNX) |
| OpenVoiceOS/ai4bharat-indicconformer-ur-onnx | 30M (aproximado) | no disponible | urdu | MIT | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal entre el modelo de FlowMind y el de OpenVoiceOS es unicamente el alojamiento; los pesos son identicos.

## Limitaciones y advertencias

- Solo soporta urdu; no se ha documentado cobertura multilingue.
- No hay informacion publica sobre sesgos, tasa de alucinacion o calidad en dominios especificos (ruido, acentos, audio telefonico).
- Al ser una copia de un repositorio de terceros, la responsabilidad de mantenimiento y actualizaciones recae en el proyecto original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo original de AI4Bharat, ya que la informacion sobre su licencia no esta disponible en los datos proporcionados.
- No se documentan limitaciones de longitud de audio ni de contexto; se desconoce el comportamiento con grabaciones largas.
- El modelo esta pensado para inferencia ONNX; no se garantiza compatibilidad con otros formatos o frameworks sin conversion adicional.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la informacion habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/flowmind-app/ai4bharat-indicconformer-ur-onnx
- Repositorio original: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ur-onnx
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Plugin OpenVoiceOS: https://github.com/OpenVoiceOS/ovos-stt-plugin-onnx-asr
