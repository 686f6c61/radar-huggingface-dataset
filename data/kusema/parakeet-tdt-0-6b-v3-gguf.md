# kusema/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA. Emplea una arquitectura híbrida basada en FastConformer (encoder) combinada con un decodificador Token-and-Duration Transducer (TDT), que predice de forma conjunta tokens de texto y duraciones de emisión, lo que acelera la decodificación frente a un transducer convencional. Con 627 millones de parámetros, está diseñado para transcripción de alta precisión en inglés con un coste computacional contenido.

El repositorio que nos ocupa, `kusema/parakeet-tdt-0.6b-v3-gguf`, no es el modelo original: es un espejo de un único archivo GGUF cuantizado a Q8_0, alojado por los autores de Kusema (una aplicación de dictado para Windows) para garantizar que el SHA-256 del archivo coincida con lo que la app verifica tras la descarga. La conversión a GGUF y la cuantización las realizó el proyecto transcribe.cpp, y este repo no introduce cambios adicionales.

Es relevante ahora porque permite ejecutar un modelo ASR de calidad de producción en entornos locales y ligeros mediante el runtime transcribe.cpp, sin depender de infraestructura GPU en la nube. La licencia CC-BY-4.0 facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + Token-and-Duration Transducer (TDT) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivo `parakeet-tdt-0.6b-v3-Q8_0.gguf`, 739.508.576 bytes) |

## Arquitectura y entrenamiento

El modelo se apoya en un encoder FastConformer, una variante de Conformer optimizada para reducir el coste de atención en secuencias de audio largas, y en un decodificador TDT. El decodificador TDT emite simultáneamente un token de texto y una predicción de duración, lo que permite avanzar varios fotogramas por paso y acelerar la inferencia frente a los transducers clásicos (RNN-T). Esta combinación es la base de la familia Parakeet de NVIDIA para ASR.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. Tampoco se documentan innovaciones adicionales más allá de la propia arquitectura TDT. El archivo GGUF es una conversión directa del modelo original de NVIDIA realizada por transcribe.cpp; no se ha reentrenado ni modificado el modelo, solo cuantizado a Q8_0.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Decodificación TDT con predicción conjunta de tokens y duraciones, orientada a baja latencia.
- Ejecución local mediante el runtime transcribe.cpp sobre pesos GGUF.
- Integración en aplicaciones de dictado (caso de uso principal declarado por Kusema).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible (no aplica a un modelo ASR).
- Soporte de agentes o razonamiento multi-paso: no disponible (no aplica).
- Modo thinking, visión o audio como entrada más allá del propio audio ASR: no disponible.

## Casos de uso

- Dictado por voz en escritorio: Kusema lo emplea como motor de transcripción en una app de Windows; el archivo GGUF se descarga y verifica por SHA-256, lo que garantiza integridad en la distribución.
- Transcripción local sin nube: al ejecutarse con transcribe.cpp sobre GGUF, permite transcribir audio en máquinas sin GPU dedicada, preservando la privacidad del contenido.
- Subtitulado y actas de reuniones: un modelo ASR de 0,6 B parámetros puede generar transcripciones de audio de forma continua con coste de cómputo moderado.
- Procesamiento por lotes de archivos de audio: la cuantización Q8_0 reduce el peso a ~0,74 GB, lo que facilita procesar grandes volúmenes en servidores modestos.
- Integración en pipelines de accesibilidad: transcripción en tiempo real para aplicaciones de subtitulado o asistencia a personas con discapacidad auditiva.
- Prototipado de aplicaciones de voz: al ser un espejo con hash fijo, sirve como dependencia reproducible en pruebas automatizadas de software de dictado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa ~0,74 GB; la inferencia cabe holgadamente en memoria de sistemas con 2 GB o más de RAM/VRAM.
- GPU recomendadas: no se especifican en la información; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 en adelante) es suficiente, aunque también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del modelo cuantizado.
- Opciones de despliegue: transcribe.cpp (runtime oficial del archivo); otros runtimes compatibles con GGUF no se documentan en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de benchmarks ni comparativas con otros modelos ASR, por lo que no es posible establecer una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Es un espejo, no el modelo original: los autores de Kusema no entrenaron ni son afiliados a NVIDIA; para usos distintos de la app Kusema se recomienda acudir al modelo original.
- Solo se publica una cuantización (Q8_0); no hay variantes de menor precisión ni pesos en otros formatos en este repo.
- Idiomas soportados no documentados en la información disponible; no asumir multilingüismo.
- Riesgo de alucinación y errores de transcripción inherente a todo modelo ASR, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- Sesgos: no documentados en la información proporcionada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar la atribución a NVIDIA y respetar los términos de la licencia.
- El archivo está pensado para verificación por SHA-256; cualquier alteración del binario rompería la comprobación de Kusema.

## Enlaces

- Repositorio del espejo: https://huggingface.co/kusema/parakeet-tdt-0.6b-v3-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión GGUF de origen: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Kusema: https://github.com/neulinc/kusema
