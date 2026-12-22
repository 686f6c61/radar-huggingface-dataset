# BrnCorp/wwt-tester-transcript-parakeet-sk-sm8550

## Resumen

`wwt-tester-transcript-parakeet-sk-sm8550` es un paquete de reconocimiento automático del habla (ASR) en eslovaco, empaquetado por BrnCorp.ie para su aplicación Android "What was that?", que realiza transcripción offline de llamadas y reuniones sin enviar datos fuera del teléfono. Se trata de una build de prueba destinada a testers internos, no de un modelo entrenado desde cero: los pesos provienen del modelo base `kinit/parakeet-tdt-0.6b-v3-sk`, de aproximadamente 0,6 mil millones de parámetros, y no se ha aplicado entrenamiento adicional.

El repositorio contiene un archivo de 1,33 GB (`wwt-parakeet-sk-snapdragon-SM8550-split8.zip`) con el modelo convertido para inferencia en dispositivo mediante LiteRT y sherpa-onnx, precompilado exclusivamente para la NPU Qualcomm del Snapdragon 8 Gen 2 (SM8550) usando el backend QNN. La relevancia actual radica en que ejemplifica el despliegue de ASR de código abierto en hardware móvil con aceleración NPU, aunque su estado es experimental: el rendimiento en un teléfono real aún no se ha medido y el paquete puede fallar o ser reemplazado en cualquier momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es Parakeet TDT (transducer, familia TDT de NVIDIA) según el identificador `parakeet-tdt-0.6b-v3-sk` |
| Parametros totales | ~0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Almacenamiento fp16 o int8 en los pesos convertidos |
| Idiomas soportados | Eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Paquete LiteRT / sherpa-onnx para QNN (archivo ZIP de 1,33 GB con split8) |
| Hardware objetivo | NPU Qualcomm, Snapdragon 8 Gen 2 (SM8550) únicamente; 8 GB de RAM o más |
| Tarea | Automatic speech recognition (speech-to-text) |

## Arquitectura y entrenamiento

El modelo base `kinit/parakeet-tdt-0.6b-v3-sk` pertenece a la familia Parakeet TDT (Token-and-Duration Transducer), una arquitectura de reconocimiento del habla de tipo transducer con predicción conjunta de tokens y duraciones. El paquete publicado no introduce ningún entrenamiento nuevo: según la model card, los pesos son los del modelo base (almacenados en fp16 o int8) y únicamente se han convertido para inferencia en dispositivo mediante LiteRT y sherpa-onnx, con compilación específica para la NPU QNN del Snapdragon 8 Gen 2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó técnicas de ajuste como RLHF o DPO. La model card advierte de que la salida puede aparecer en minúsculas y sin puntuación en aquellos casos en que el modelo base fue entrenado con texto normalizado.

## Capacidades

- Reconocimiento automático del habla en eslovaco (speech-to-text), orientado a transcripción de llamadas y reuniones.
- Ejecución completamente offline en dispositivo: el procesamiento no sale del teléfono.
- Inferencia acelerada por NPU Qualcomm (QNN) en Snapdragon 8 Gen 2.
- Integración con la aplicación Android "What was that?" mediante descarga del ZIP y verificación de su hash sha256.
- No se documentan capacidades de resumen, traducción, diarización de hablantes, tool calling ni razonamiento multi-paso; la model card indica explícitamente que el propósito es speech-to-text, no summaries.

## Casos de uso

- Transcripción offline de llamadas telefónicas: la aplicación "What was that?" puede convertir el audio de una llamada en texto en el propio dispositivo sin conexión a red, lo que resulta adecuado para escenarios de privacidad donde no se permite enviar audio a servidores externos.
- Actas de reuniones en eslovaco: el modelo transcribe reuniones grabadas en un teléfono con Snapdragon 8 Gen 2, aprovechando la NPU para reducir el consumo energético frente a inferencia en CPU.
- Pruebas de campo (tester builds): BrnCorp distribuye este paquete a testers para medir velocidad, memoria y precisión en un teléfono real antes de una versión estable.
- Prototipado de ASR en dispositivo para desarrolladores Android: sirve como referencia de integración de LiteRT + QNN + sherpa-onnx con un modelo Parakeet TDT de 0,6 B.
- Evaluación de privacidad en entornos regulados: al no requerir conectividad, encaja en flujos de trabajo con requisitos de residencia de datos en el dispositivo.
- Validación de conversiones de modelos ASR: permite comparar la salida del modelo convertido frente al original (la model card indica que un clip de prueba en el simulador QNN produce el mismo texto que el modelo original).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la precisión, velocidad y uso de memoria en un teléfono real aún no se han medido; únicamente se reporta que la transcripción de un clip de prueba en el simulador QNN es idéntica a la del modelo original.

## Requisitos de hardware

- Requisito mínimo documentado: Snapdragon 8 Gen 2 (SM8550) con NPU Qualcomm y 8 GB de RAM o más.
- La compilación está restringida a esa NPU concreta (LiteRT + QNN); no se documenta soporte para otras GPU, NPU o CPU.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); el paquete está orientado exclusivamente a móvil.
- Opciones de despliegue: aplicación Android "What was that?" que descarga `wwt-parakeet-sk-snapdragon-SM8550-split8.zip` y verifica su sha256; conversión realizada con LiteRT y sherpa-onnx.
- Latencia y throughput: no disponibles (no medidos en teléfono real).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este paquete ni de comparativas publicadas frente a alternativas. Como referencia estructural, el modelo base `kinit/parakeet-tdt-0.6b-v3-sk` pertenece a la familia Parakeet TDT de ~0,6 B parámetros, pero no hay cifras de benchmarks en la información proporcionada para comparar con otros modelos ASR en eslovaco.

## Limitaciones y advertencias

- Build de prueba para testers: puede fallar o ser reemplazada en cualquier momento; no apta para producción sin validación previa.
- Rendimiento no medido en un teléfono real: velocidad, memoria y precisión están pendientes de evaluación.
- Restricción de hardware severa: solo funciona en Snapdragon 8 Gen 2 (SM8550) con NPU Qualcomm; no es portable a otros dispositivos.
- Salida potencialmente en minúsculas y sin puntuación, debido al entrenamiento del modelo base con texto normalizado.
- Idioma único: eslovaco; no se documenta soporte multilingüe.
- Riesgo de errores de transcripción y alucinación propio de modelos ASR, especialmente con audio ruidoso o acentos no vistos en entrenamiento; no hay datos de sesgo disponibles.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a los autores del modelo base (`kinit/parakeet-tdt-0.6b-v3-sk`) y a BrnCorp.ie por la conversión.
- No se documentan mecanismos de diarización, puntuación automática ni resumen; el propósito declarado es únicamente speech-to-text.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-sk-sm8550
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicación "What was that?" (BrnCorp.ie): no se proporciona URL en la información disponible.
