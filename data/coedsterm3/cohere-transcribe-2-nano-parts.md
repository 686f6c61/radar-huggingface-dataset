# coedsterm3/cohere-transcribe-2-nano-parts

## Resumen

`coedsterm3/cohere-transcribe-2-nano-parts` es una redistribución en partes del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2 Nano, desarrollado originalmente por Cohere Labs. El repositorio no contiene un modelo nuevo: empaqueta en ficheros de 8 MiB comprimidos con gzip los pesos ONNX `encoder_q4.onnx` y `decoder_int8.onnx` de la versión ONNX publicada por `ryusei-46`, derivada a su vez del modelo base `CohereLabs/cohere-transcribe-2.0-nano`.

El propósito es práctico: reducir el tamaño de descarga de 333 MB a 256 MB y permitir descargas reanudables por partes en dispositivos con conexión inestable, como teléfonos. Es el formato que consume el plugin de Obsidian Offline Dictation para dictado sin conexión.

Por tanto, la ficha describe el modelo subyacente (Cohere Transcribe 2 Nano en formato ONNX cuantizado) y las particularidades de este empaquetado. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original es muy limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | encoder en Q4 (`encoder_q4.onnx`), decoder en INT8 (`decoder_int8.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, dividido en 29 partes gzip de 8 MiB para el encoder y 12 partes para el decoder |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura del modelo base. Se trata de un sistema de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) con estructura encoder-decoder, según se deduce de los nombres de los ficheros (`encoder_q4.onnx`, `decoder_int8.onnx`). El encoder está cuantizado a 4 bits y el decoder a 8 bits, lo que reduce el tamaño del artefacto a 256 MB comprimido.

No hay información disponible sobre el número de parámetros, los datos de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo original (por ejemplo, tipo de atención o estrategia de decodificación). La única modificación documentada en este repositorio es el troceado en partes de 8 MiB y la compresión gzip, sin cambios internos en los pesos.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), según el pipeline declarado.
- Ejecución offline mediante ONNX, orientada a dispositivos con recursos limitados (el empaquetado está pensado para un plugin de dictado en Obsidian).
- Cuantización agresiva (Q4 en encoder, INT8 en decoder) para reducir huella de memoria y tamaño de descarga.
- Descarga reanudable por partes, útil en conexiones móviles pobres.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Dictado offline en escritorio: el plugin Offline Dictation de Obsidian descarga estas partes y reconstruye los ficheros ONNX para transcribir voz a texto localmente, sin enviar audio a servicios externos.
- Dictado en dispositivos móviles con conexión intermitente: el troceado en partes de 8 MiB permite reanudar la descarga desde el último fragmento recibido, lo que resulta adecuado para redes móviles inestables.
- Transcripción local con requisitos de privacidad: al ejecutarse en ONNX sobre el dispositivo, el audio no sale del equipo, lo que encaja en flujos con datos sensibles.
- Integración en aplicaciones de notas o productividad: al ser un artefacto ONNX de 256 MB comprimido, puede incrustarse en aplicaciones de escritorio o móvil que necesiten transcripción sin dependencias de red.
- Prototipado de pipelines ASR en entornos con poca memoria: la cuantización Q4/INT8 reduce el consumo de RAM frente a pesos en precisión completa.
- Distribución reproducible de modelos: el repositorio fija la revisión concreta (`6166e6d4a54f07f5d8a3524961d9edbc5cfc8502`) del modelo ONNX de origen, lo que facilita la trazabilidad en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible con precisión; el artefacto comprimido ocupa 256 MB y los ficheros reconstruidos suman 333 MB, por lo que el modelo cabe holgadamente en memoria de dispositivos móviles y equipos de escritorio.
- GPU recomendadas: no disponible. Al ser un modelo ONNX cuantizado de pequeño tamaño, es plausible su ejecución en CPU, pero la información proporcionada no lo confirma.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño reducido sugiere que puede ejecutarse en hardware modesto.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| coedsterm3/cohere-transcribe-2-nano-parts | no disponible | no disponible | ONNX en partes gzip | Apache 2.0 | Redistribución troceada del ONNX de ryusei-46 |
| ryusei-46/cohere-transcribe-2-nano-ONNX | no disponible | no disponible | ONNX | no disponible | Versión ONNX de origen, sin trocear |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | Modelo base original de Cohere Labs |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo: es un empaquetado de otro modelo, por lo que hereda todas las limitaciones del modelo base Cohere Transcribe 2 Nano.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma en la información disponible.
- El proceso de reconstrucción requiere ejecutar los comandos de concatenación y descompresión gzip indicados en la model card; un uso incorrecto de los índices de parte puede producir ficheros corruptos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original antes de desplegarlo en producción.
- No hay información sobre el rendimiento real en producción, latencia ni precisión de transcripción; conviene evaluarlo con datos propios antes de adoptarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/coedsterm3/cohere-transcribe-2-nano-parts
- Modelo ONNX de origen: https://huggingface.co/ryusei-46/cohere-transcribe-2-nano-ONNX
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Plugin Offline Dictation: https://github.com/scriptgenerator64/offline-dictation
