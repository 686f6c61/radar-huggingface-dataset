# BrnCorp/wwt-tester-transcript-parakeet-sk-sm8750

## Resumen

`wwt-tester-transcript-parakeet-sk-sm8750` es un paquete de reconocimiento automático del habla (ASR) en eslovaco para la aplicación Android "What was that?" de BrnCorp.ie, orientada a transcripción offline de llamadas y reuniones sin salida de datos del dispositivo. No se trata de un modelo entrenado desde cero: es una conversión del modelo base `kinit/parakeet-tdt-0.6b-v3-sk` (familia Parakeet TDT, 0,6 mil millones de parámetros) a formato LiteRT con kernels precompilados para la NPU Hexagon del Qualcomm Snapdragon 8 Elite (SM8750) mediante QNN.

El paquete está marcado explícitamente como build de pruebas para testers: el propio autor indica que velocidad, consumo de memoria y precisión en un teléfono real aún no se han medido, y que puede fallar o ser reemplazado en cualquier momento. Su relevancia es acotada pero concreta: muestra el patrón de despliegue de ASR en NPU móvil con LiteRT/sherpa-onnx, un caso cada vez más habitual para transcripción privada en dispositivo.

El repositorio ocupa 1,3 GB y distribuye un ZIP de 1,32 GB (`wwt-parakeet-sk-snapdragon-SM8750-split8.zip`) verificado por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Transducer) del modelo base; conversión a LiteRT + QNN para NPU Hexagon |
| Parametros totales | 0,6 B (según nombre del modelo base `parakeet-tdt-0.6b-v3-sk`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos (según model card) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT/QNN precompilado; distribución en ZIP (`wwt-parakeet-sk-snapdragon-SM8750-split8.zip`) |
| Modelo base | kinit/parakeet-tdt-0.6b-v3-sk |
| Hardware objetivo | Qualcomm Snapdragon 8 Elite (SM8750) exclusivamente, 8 GB RAM o más |
| Librería | litert |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 1,3 GB |
| SHA-256 del ZIP | f68411977230682bc83a1217bce9d4d295a0599528359fac030fadac6f837e20 |

## Arquitectura y entrenamiento

El modelo subyacente es Parakeet TDT (Transducer) de 0,6 B parámetros en su variante eslovaca (`kinit/parakeet-tdt-0.6b-v3-sk`). La conversión realizada por BrnCorp.ie no incluye entrenamiento adicional: los pesos son los del modelo base, almacenados en fp16 o int8, y recompilados para inferencia en dispositivo con LiteRT y sherpa-onnx sobre la NPU Hexagon vía QNN.

El único dato de validación aportado es que la transcripción de un clip de prueba en el simulador QNN coincide con la salida del modelo original. No se documentan datos de entrenamiento, composición del dataset, ni técnicas de ajuste (RLHF/DPO) específicas de esta conversión. El autor advierte que la salida puede aparecer en minúsculas y sin puntuación en los casos en que el modelo base fue entrenado con texto normalizado.

## Capacidades

- Reconocimiento automático del habla en eslovaco, orientado a transcripción literal (no resúmenes).
- Transcripción offline en dispositivo: el paquete se descarga desde la app y se verifica por SHA-256; ningún audio sale del teléfono.
- Ejecución en NPU Qualcomm (Hexagon, Snapdragon 8 Elite / SM8750) mediante LiteRT + QNN.
- Integración con la app Android "What was that?" de BrnCorp.ie para transcripción de llamadas y reuniones.
- No se documenta soporte de tool calling, agentes, visión, audio adicional ni modo de razonamiento.
- No se documenta multilingüismo más allá del eslovaco.

## Casos de uso

- Transcripción de llamadas telefónicas en Android: la app captura el audio de la llamada y lo pasa al paquete LiteRT en la NPU, produciendo texto en eslovaco sin conexión y sin enviar audio a servidores.
- Actas de reuniones presenciales: grabación en el dispositivo y transcripción posterior con el modelo, útil en entornos con requisitos de privacidad o sin cobertura.
- Notas de voz dictadas en eslovaco: conversión a texto en tiempo real o diferido en el propio teléfono para apps de productividad.
- Accesibilidad para personas con dificultades auditivas: subtitulado aproximado de conversaciones en directo en eslovaco sobre hardware Snapdragon 8 Elite.
- Evaluación de despliegue en NPU: el paquete sirve como referencia para equipos que quieran medir latencia, memoria y precisión de Parakeet TDT convertido a LiteRT/QNN en un dispositivo real.
- Pruebas de integración en la app "What was that?": los testers validan la descarga del ZIP, la verificación SHA-256 y la ejecución del modelo antes de un despliegue estable.
- Transcripción de entrevistas o grabaciones periodísticas en eslovaco con requisito de confidencialidad, al no requerir red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cualitativo aportado por el autor es que la transcripción de un clip de prueba en el simulador QNN es idéntica a la del modelo original. No hay mediciones de WER, latencia ni consumo de memoria en dispositivo.

## Requisitos de hardware

- Dispositivo con Qualcomm Snapdragon 8 Elite (SM8750) y NPU Hexagon compatible con QNN; el paquete está precompilado exclusivamente para ese SoC.
- 8 GB de RAM o más, según la model card.
- Almacenamiento: el ZIP distribuido ocupa 1,32 GB (repositorio de 1,3 GB).
- No cabe en GPU de consumo ni en aceleradores de escritorio: la conversión es específica para NPU móvil, no para CUDA/ROCm.
- Opciones de despliegue: LiteRT con backend QNN y sherpa-onnx; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (el autor indica que aún no se han medido en un teléfono real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-parakeet-sk-sm8750 | 0,6 B | no disponible | sk | CC-BY-4.0 | Hugging Face (BrnCorp), build de pruebas |
| kinit/parakeet-tdt-0.6b-v3-sk | 0,6 B | no disponible | sk | CC-BY-4.0 (según model card) | Hugging Face (modelo base) |
| Whisper (variantes pequeñas) | 39 M - 244 M | 30 s de audio por ventana | multilingüe | MIT (según variante) | Hugging Face, ampliamente soportado |
| Whisper large-v3 | 1,55 B | 30 s de audio por ventana | multilingüe | MIT | Hugging Face |

La comparativa se limita a referencias conocidas del ecosistema ASR; no se dispone de benchmarks comparativos publicados para este paquete concreto.

## Limitaciones y advertencias

- Build de pruebas para testers: el autor advierte que puede fallar o ser reemplazado en cualquier momento y que no está medido en un teléfono real.
- Hardware restringido: solo funciona en Snapdragon 8 Elite (SM8750); no es portable a otros SoC ni a GPU de escritorio.
- Idioma único: eslovaco exclusivamente; no hay soporte multilingüe documentado.
- Salida potencialmente en minúsculas y sin puntuación cuando el modelo base se entrenó con texto normalizado.
- Sin datos de sesgo, alucinación ni tasas de error (WER) publicados.
- Licencia CC-BY-4.0: permite uso comercial con atribución a los autores del modelo base (kinit) y a BrnCorp.ie por la conversión; es obligatorio acreditar.
- No apto para producción sin validación previa en dispositivo: no hay mediciones de latencia, memoria ni precisión.
- Dependencia de la app "What was that?" para la descarga y verificación del paquete; el flujo de integración no está documentado fuera de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-sk-sm8750
- Modelo base: https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Autor de la conversión: BrnCorp.ie (sin URL directa en la información proporcionada)
