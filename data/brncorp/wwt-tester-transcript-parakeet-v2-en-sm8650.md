# BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8650

## Resumen

`wwt-tester-transcript-parakeet-v2-en-sm8650` es un paquete de reconocimiento automático del habla (ASR) en inglés derivado de `nvidia/parakeet-tdt-0.6b-v2`, convertido por BrnCorp.ie para ejecutarse en el NPU de Qualcomm mediante LiteRT y QNN. No es un modelo entrenado desde cero: los pesos son los del modelo base de NVIDIA, almacenados en fp16 o int8, sin entrenamiento adicional. Su propósito es alimentar la app Android "What was that?", que transcribe llamadas y reuniones de forma totalmente offline, sin enviar audio fuera del teléfono.

La build es de tipo tester y está precompilada exclusivamente para Snapdragon 8 Gen 3 (SM8650), con un requisito de 8 GB de RAM o más. El repositorio ocupa 1,3 GB y distribuye un único archivo `wwt-parakeet-v2-en-snapdragon-SM8650-split8.zip` de 1,29 GB que la app descarga y verifica por sha256. El autor indica explícitamente que no se ha medido todavía en un teléfono real: solo se ha comprobado que la transcripción de un clip de prueba en el simulador QNN coincide con la del modelo original.

Su relevancia es acotada pero clara: demuestra el flujo de conversión de un modelo ASR de NVIDIA a LiteRT/QNN para NPU móvil, un caso poco documentado frente a las rutas habituales de CPU/GPU con llama.cpp o ONNX Runtime. Al ser una build de pruebas con 0 descargas y 0 likes, debe tratarse como material experimental, no como un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Parakeet TDT, transcripción con token-and-duration transducer) |
| Parametros totales | 0,6 B (según el nombre del modelo base `parakeet-tdt-0.6b-v2`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 e int8 (almacenamiento de pesos del modelo base) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT/QNN precompilado para Snapdragon 8 Gen 3 (SM8650), empaquetado en ZIP; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v2`, un sistema ASR de NVIDIA basado en la arquitectura TDT (token-and-duration transducer), que predice conjuntamente tokens de texto y su duración, lo que permite alinear audio y transcripción sin un modelo de alineamiento separado. El paquete de BrnCorp no introduce cambios de arquitectura: convierte los pesos del base a un formato ejecutable en dispositivo mediante LiteRT y sherpa-onnx, con almacenamiento en fp16 o int8.

No hubo entrenamiento adicional ni ajuste fino: la model card afirma que los pesos son los del modelo base. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en la información disponible. La única validación reportada es cualitativa: la transcripción de un clip de prueba en el simulador QNN es idéntica a la del modelo original. Se advierte que la salida puede aparecer en minúsculas y sin puntuación, porque el modelo base se entrenó sobre texto normalizado.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text), orientada a llamadas y reuniones.
- Ejecución completamente offline en el dispositivo: el audio no sale del teléfono.
- Inferencia en NPU de Qualcomm (LiteRT + QNN), precompilada para Snapdragon 8 Gen 3 (SM8650).
- Procesamiento de audio con salida en texto normalizado (posiblemente en minúsculas y sin puntuación).
- No se documenta soporte de traducción, diarización de hablantes, resumen, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte multilingüe: solo inglés.

## Casos de uso

- Transcripción de llamadas telefónicas en Android: la app captura el audio de la llamada y lo pasa por el paquete LiteRT/QNN en el NPU, obteniendo texto sin conexión y sin enviar datos a servidores, lo que encaja con requisitos de privacidad en entornos corporativos.
- Actas de reuniones presenciales: grabación continua en el teléfono con transcripción incremental offline; el modelo de 0,6 B y su formato int8/fp16 reducen el consumo de memoria frente a alternativas en la nube.
- Subtitulado en directo de conversaciones cara a cara: latencia baja al ejecutarse en NPU y no depender de red, útil en zonas sin cobertura.
- Pruebas de integración de ASR en pipelines móviles: sirve como banco de pruebas para validar la conversión LiteRT/QNN de modelos NVIDIA Parakeet antes de desplegar versiones estables.
- Evaluación de privacidad y cumplimiento (RGPD): al no salir el audio del dispositivo, facilita auditorías de tratamiento de datos en aplicaciones de notas de voz.
- Benchmarking de NPU en Snapdragon 8 Gen 3: el paquete permite medir velocidad y memoria reales de un modelo ASR de 0,6 B en el NPU, aunque el autor aún no ha publicado esas mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la transcripción de un clip de prueba en el simulador QNN coincide con la del modelo original, y que la velocidad, el uso de memoria y la precisión en un teléfono real están pendientes de medir.

## Requisitos de hardware

- Dispositivo: Qualcomm Snapdragon 8 Gen 3 (SM8650) exclusivamente; el paquete está precompilado para ese NPU y no se indica compatibilidad con otras plataformas.
- Memoria: 8 GB de RAM o más en el teléfono.
- Tamaño en disco: archivo ZIP de 1,29 GB (repositorio de 1,3 GB).
- VRAM estimada: no disponible; al ejecutarse en NPU móvil no aplica el concepto de VRAM de GPU de escritorio.
- GPU de escritorio recomendadas: no aplica; no se documenta ejecución en CUDA, ROCm ni Metal.
- Opciones de despliegue: LiteRT + QNN dentro de la app Android "What was that?" de BrnCorp.ie; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en dispositivo real según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wwt-tester-transcript-parakeet-v2-en-sm8650 | 0,6 B (base) | no disponible | en | CC-BY-4.0 | Paquete LiteRT/QNN solo para SM8650 |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | en | CC-BY-4.0 | Pesos originales en Hugging Face |
| Whisper small (OpenAI) | 244 M | 30 s de audio por ventana | multilingüe | MIT | Amplia disponibilidad (GGUF, ONNX, etc.) |
| Whisper large-v3 (OpenAI) | 1,55 B | 30 s de audio por ventana | multilingüe | MIT | Amplia disponibilidad |

La comparativa se limita a datos de catálogo: no hay benchmarks publicados para este paquete que permitan contrastar precisión frente a Whisper u otros ASR. La diferencia principal es el formato de despliegue (NPU Qualcomm) y el carácter experimental de la build.

## Limitaciones y advertencias

- Build de pruebas ("TESTER"): el autor advierte que puede fallar o ser reemplazada en cualquier momento; no es apta para producción.
- Sin mediciones en teléfono real: velocidad, memoria y precisión en dispositivo están sin verificar; solo hay una comprobación en simulador QNN.
- Hardware restringido: solo Snapdragon 8 Gen 3 (SM8650); no funcionará en otros SoC ni en otros NPU.
- Solo inglés: no se documenta soporte de otros idiomas.
- Salida normalizada: puede aparecer en minúsculas y sin puntuación.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede producir palabras inexistentes en audio con ruido o acentos no cubiertos; no se documentan tasas de error.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a los autores del modelo base (NVIDIA) y a BrnCorp.ie por la conversión.
- Sin datos de sesgos, composición del dataset ni evaluación de robustez.
- Repositorio sin tracción (0 descargas, 0 likes): no hay evidencia comunitaria de uso ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8650
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- App "What was that?" (BrnCorp.ie): no disponible como enlace directo en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
