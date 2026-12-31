# Lokai-Sovereign/Parakeet-TDT-0.6B-v2-English-Android

## Resumen

Parakeet-TDT-0.6B-v2-English-Android es un paquete de dictado por voz en inglés para Android, distribuido por Lokai-Sovereign y pensado para integrarse en el teclado Lokai. No es un modelo entrenado desde cero por este autor: se trata de una redistribución sin cambios del export INT8 a ONNX de sherpa-onnx del modelo NVIDIA Parakeet TDT 0.6B v2, empaquetado en un ZIP de 662 MB para su importación offline en la aplicación.

El modelo subyacente es un sistema de reconocimiento automático del habla (ASR) de NVIDIA basado en la arquitectura FastConformer con decoder TDT (Token-and-Duration Transducer), con aproximadamente 600 millones de parámetros y optimizado para transcripción en inglés. La variante aquí publicada está cuantizada a INT8 y exportada a ONNX para ejecutarse con sherpa-onnx en dispositivos móviles, lo que permite reconocimiento local y sin conexión.

Su relevancia radica en que demuestra un flujo de despliegue ASR en el dispositivo con calidad de modelo grande pero huella reducida, algo útil para aplicaciones de dictado, accesibilidad y asistentes offline en Android. La licencia CC-BY-4.0 permite uso comercial con atribución, siempre que se respete el aviso de créditos a NVIDIA y sherpa-onnx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decoder TDT (Token-and-Duration Transducer), exportada a ONNX |
| Parametros totales | Aproximadamente 0,6 B (600 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio variable según sherpa-onnx) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (paquete ZIP de 662 MB para importacion en la app) |
| Tamano del repositorio | 0,7 GB |
| Modelo base | csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 |
| Pipeline | automatic-speech-recognition |
| SHA256 del ZIP | 139a7222af96eb4c00756b291628c030cffba5f01358e8c008a482f468697839 |

## Arquitectura y entrenamiento

El modelo original NVIDIA Parakeet TDT 0.6B v2 emplea una arquitectura FastConformer, una variante del Conformer con downsampling por capas que reduce la secuencia de entrada y acelera la inferencia, acoplada a un decoder TDT. El decoder TDT predice conjuntamente el token y su duración, lo que evita el paso separado de alineamiento forzado típico de los modelos CTC y reduce el número de pasos de decodificación en audio largo.

La versión publicada en este repositorio es una exportación a ONNX con cuantización INT8 realizada por el proyecto sherpa-onnx y redistribuida por Lokai sin modificaciones, acompañada de un aviso de atribución y del README original. No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que se trata de un artefacto derivado y no de una model card de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto.
- Dictado continuo en el teclado de Android con borrador en vivo mientras se habla.
- Revisión de la frase al pausar ("Enhanced"), con mayor uso de memoria que el modo estándar.
- Ejecución local y offline en el dispositivo mediante sherpa-onnx.
- Importación offline del paquete ZIP desde la aplicación Lokai.
- Conmutación entre modo estándar y modo mejorado sin reinstalar.
- No incluye traducción, síntesis de voz ni modelo de chat: el paquete es solo de dictado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Dictado en el teclado de Android: integrado en Lokai, el modelo transcribe la voz del usuario y la inserta en la aplicación activa, funcionando sin conexión gracias al paquete ONNX INT8.
- Aplicaciones de accesibilidad: personas con dificultades motoras pueden redactar mensajes y correos mediante voz en el propio dispositivo, sin enviar audio a servidores externos.
- Notas de voz y actas rápidas: grabaciones de reuniones o ideas dictadas se convierten en texto en el móvil, con la ventaja de que el audio no sale del terminal.
- Asistentes personales offline: aplicaciones que necesitan entrada por voz en entornos sin red (aviones, zonas rurales, entornos con requisitos de privacidad) pueden usar el modelo como capa ASR local.
- Transcripción de comandos por voz en apps de productividad: el modelo permite dictar listas, recordatorios o formularios dentro de aplicaciones Android que expongan un campo de texto.
- Prototipado de pipelines ASR en sherpa-onnx: desarrolladores que quieran evaluar Parakeet TDT en Android pueden reutilizar este paquete como referencia de empaquetado y configuración INT8.
- Evaluación de cuantización INT8 en ASR: útil para comparar calidad y consumo de memoria frente al modelo NVIDIA original en FP32/BF16 en un entorno móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas como WER, MMLU, HumanEval ni comparativas con otros sistemas ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,7 GB y el ZIP 662 MB; con cuantización INT8 se espera un consumo de memoria en el rango de cientos de MB a ~1 GB en el dispositivo, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no aplica en el caso de uso principal (Android); el modelo está pensado para CPU/GPU móvil mediante sherpa-onnx.
- Cabe en GPU de consumo: sí, en el sentido de que un modelo de 0,6 B en INT8 es manejable en GPUs de consumo como RTX 3060 o superiores si se ejecuta en escritorio con sherpa-onnx, aunque no es el escenario objetivo.
- Opciones de despliegue: sherpa-onnx (principal), y en escritorio podría ejecutarse con runtime ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v2-English-Android (este) | ~0,6 B | No disponible | Ingles | CC-BY-4.0 | Hugging Face, paquete ZIP para Lokai |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6 B | No disponible | Ingles | No disponible en la informacion | Hugging Face (modelo original) |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8 | ~0,6 B | No disponible | Ingles | No disponible en la informacion | Hugging Face (export ONNX INT8) |

El modelo aquí publicado es esencialmente idéntico en pesos al export de sherpa-onnx y al original de NVIDIA; las diferencias son de empaquetado, aviso de atribución y flujo de importación en la app Lokai. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo.
- Es un modelo ASR, no un modelo de lenguaje: no genera texto libre, no razona ni admite tool calling.
- La cuantización INT8 puede introducir una degradación de precisión (WER) frente al modelo original en BF16/FP32, aunque no se cuantifica en la información disponible.
- El modo "Enhanced" consume más memoria que el modo "Standard"; en dispositivos con poca RAM puede haber cierres o degradación.
- Requiere una versión de Lokai para Android 2026.12.30.1 o superior; no funciona en builds anteriores.
- El texto insertado en otra aplicación queda sujeto a las políticas de esa aplicación, según indica la propia model card.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a NVIDIA, sherpa-onnx y Creative Commons; no implica aval de NVIDIA ni de sherpa-onnx.
- No se han publicado benchmarks ni métricas de calidad; la evaluación en producción debe hacerse por cuenta del integrador.
- Riesgo de alucinación en ASR: en audio ruidoso o con acentos no representados en el entrenamiento pueden aparecer transcripciones incorrectas o inventadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lokai-Sovereign/Parakeet-TDT-0.6B-v2-English-Android
- Descarga del paquete ZIP (662 MB): https://huggingface.co/Lokai-Sovereign/Parakeet-TDT-0.6B-v2-English-Android/resolve/main/Lokai-English-Parakeet.zip?download=true
- Modelo base (export ONNX INT8 de sherpa-onnx): https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
- Modelo original NVIDIA Parakeet TDT 0.6B v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Lokai para Android (releases): https://github.com/Lokai-io/lokai-engine/releases
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
