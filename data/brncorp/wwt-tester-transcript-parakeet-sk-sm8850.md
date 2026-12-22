# BrnCorp/wwt-tester-transcript-parakeet-sk-sm8850

## Resumen

`wwt-tester-transcript-parakeet-sk-sm8850` es un paquete de reconocimiento automatico del habla (ASR) en eslovaco, derivado de `kinit/parakeet-tdt-0.6b-v3-sk` y publicado por BrnCorp para la aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones. El modelo no ha sido reentrenado: se trata de una conversion de los pesos del modelo base a un formato de inferencia en dispositivo (LiteRT + QNN) precompilado para la NPU Qualcomm del Snapdragon 8 Elite Gen 5 (SM8850).

El interes practico reside en que demuestra un flujo de despliegue de ASR en NPU movil sin salida de datos a la nube, con un artefacto empaquetado de 1,34 GB y verificacion por sha256. Es, sin embargo, una compilacion de pruebas ("tester") dirigida a evaluadores internos: no hay mediciones de velocidad, memoria ni precision en telefono real, y el autor advierte de que puede fallar o ser reemplazada en cualquier momento.

La arquitectura subyacente corresponde al modelo base Parakeet TDT de 0,6 mil millones de parametros, con decodificacion TDT (Token-and-Duration Transducer) y soporte exclusivo del idioma eslovaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) heredada del modelo base; inferencia via LiteRT + QNN |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (almacenamiento fp16 o int8 segun la model card) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / sherpa-onnx, empaquetado en `wwt-parakeet-sk-snapdragon-SM8850-split8.zip` (1,34 GB) |

## Arquitectura y entrenamiento

El paquete no incorpora entrenamiento adicional: los pesos son los del modelo base `kinit/parakeet-tdt-0.6b-v3-sk`, convertidos para inferencia en dispositivo mediante LiteRT y sherpa-onnx. La arquitectura del modelo base es un transducer TDT, un esquema de reconocimiento de voz que predice simultaneamente tokens y su duracion, lo que permite decodificacion no autoregresiva por emisiones y reduce el coste computacional frente a transductores clasicos.

La conversion esta orientada a la NPU Qualcomm mediante el backend QNN y esta precompilada unicamente para el SoC Snapdragon 8 Elite Gen 5 (SM8850). El autor indica que el texto generado para un clip de prueba en el simulador QNN es identico al del modelo original, pero no hay datos de entrenamiento, composicion del dataset ni detalles de ajuste fino mas alla de lo que figure en la model card del modelo base.

## Capacidades

- Reconocimiento automatico del habla en eslovaco a partir de audio.
- Transcripcion offline en dispositivo, sin envio de audio a servidores externos.
- Ejecucion sobre NPU Qualcomm (QNN) mediante LiteRT, con requisito de 8 GB de RAM o mas.
- Empaquetado con verificacion de integridad por sha256 (`52f4fad8d65c350d72dcde16ff2b8882e691535acb4f61886ab92e05ff12727c`).
- Salida potentialmente en minusculas y sin puntuacion, segun la model card, cuando el modelo base fue entrenado con texto normalizado.
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripcion de llamadas telefonicas en eslovaco dentro de la app "What was that?": el modelo procesa el audio localmente en la NPU del telefono, de modo que el contenido de la llamada no abandona el dispositivo.
- Transcripcion de reuniones presenciales: la app graba y transcribe en el terminal, util en entornos con requisitos de confidencialidad o sin conectividad.
- Evaluacion de ASR en dispositivo para desarrolladores Android: el paquete sirve como referencia de integracion LiteRT + QNN sobre Snapdragon 8 Elite Gen 5.
- Pruebas de rendimiento y memoria en hardware real: el autor lo distribuye explicitamente como build de pruebas para medir velocidad, consumo de memoria y precision en telefono.
- Flujos de accesibilidad: generacion de subtitulos o transcripciones en tiempo real para usuarios eslovacos sin depender de servicios en la nube.
- Verificacion de pipelines de despliegue movil: el zip con sha256 permite validar descarga, integridad y carga del modelo en un proceso de CI/CD de la app.
- Prototipado de funciones de notas de voz transcritas en aplicaciones Android de productividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la precision, la velocidad y el uso de memoria en un telefono real aun no se han medido; el unico dato reportado es que la transcripcion de un clip de prueba en el simulador QNN coincide con la del modelo original.

## Requisitos de hardware

- VRAM/RAM: 8 GB de RAM o mas en el dispositivo, segun la model card.
- GPU/NPU recomendada: NPU Qualcomm del Snapdragon 8 Elite Gen 5 (SM8850) exclusivamente; el paquete esta precompilado para ese SoC.
- No cabe en GPU consumer de escritorio en el formato distribuido: el artefacto es un zip LiteRT/QNN para Android, no un checkpoint generico.
- Opciones de despliegue: LiteRT + QNN en Android; el modelo base puede desplegarse con sherpa-onnx u otras herramientas compatibles con Parakeet, pero este paquete concreto no.
- Latencia y throughput: no disponibles; pendientes de medicion en telefono real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-parakeet-sk-sm8850 | 0,6 B (base) | no disponible | sk | CC-BY-4.0 | Android, NPU SM8850 |
| kinit/parakeet-tdt-0.6b-v3-sk | 0,6 B | no disponible | sk | CC-BY-4.0 | Hugging Face, formato generico |
| Whisper small (referencia) | 244 M | 30 s de audio | multilingue | MIT | Amplia, CPU/GPU |
| Whisper large-v3 (referencia) | 1,55 B | 30 s de audio | multilingue | MIT | Amplia, CPU/GPU |

La comparativa con Whisper es orientativa: no se dispone de datos de benchmarks del paquete de BrnCorp ni del modelo base en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de precision o latencia.

## Limitaciones y advertencias

- Build de pruebas: el autor advierte de que puede fallar o ser reemplazada en cualquier momento; no es apta para produccion sin validacion previa.
- Sin mediciones en telefono real: velocidad, memoria y precision en hardware real estan pendientes.
- Hardware muy restringido: solo funciona en Snapdragon 8 Elite Gen 5 (SM8850) con 8 GB de RAM o mas; no es portable a otros SoC.
- Un solo idioma: eslovaco exclusivamente.
- Salida de texto posiblemente en minusculas y sin puntuacion, segun la model card.
- Riesgo de alucinacion propio de modelos ASR en audio ruidoso o con acentos no representados en el entrenamiento del modelo base; no cuantificado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversion.
- El paquete no incluye el modelo base en formato generico; para otros entornos hay que acudir al repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-sk-sm8850
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
