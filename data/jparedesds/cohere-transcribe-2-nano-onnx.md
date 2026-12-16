# jparedesDS/cohere-transcribe-2-nano-onnx

## Resumen

`jparedesDS/cohere-transcribe-2-nano-onnx` es una réplica del repositorio de ficheros WebGPU de `rjwittams/cohere-transcribe-2-nano-onnx-q4`, una conversión a ONNX con cuantización de 4 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano (450 millones de parámetros) de CohereLabs. El autor, jparedesDS, mantiene los ficheros sin modificar y lo utiliza en subany.site para generar subtítulos en directo ejecutando `onnxruntime-web` con WebGPU directamente en el navegador.

El interés de esta ficha radica en que demuestra que un modelo ASR de 450 M de parámetros puede ejecutarse íntegramente en el cliente, sin backend, con un peso total de unos 270 MB para la variante fp16 y unos 295 MB para la fp32. No es una publicación oficial de Cohere: los pesos y la licencia pertenecen a Cohere, y la exportación y cuantización son obra de rjwittams. El modelo base es multilingüe (14 idiomas, incluido el español) y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base encoder-decoder de CohereLabs; exportado a ONNX con encoder y decoder separados) |
| Parametros totales | 450 M (según model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (pesos int4) con activaciones fp16 o fp32 en el encoder; decoder en formato propio para WebGPU |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base de Cohere) |
| Formato de pesos | ONNX (`encoder-fp16.onnx` + `.data`, `encoder.onnx` + `.data`) y `decoder.bin` + `decoder.json` para decoder WebGPU personalizado |

## Arquitectura y entrenamiento

El modelo base Cohere Transcribe 2 Nano es un sistema ASR de 450 M de parámetros desarrollado por CohereLabs. Esta réplica no aporta información sobre la arquitectura interna del modelo original (número de capas, tipo de atención, datos de entrenamiento o si hubo ajuste fino con RLHF/DPO), por lo que esos datos deben consultarse en la model card de `CohereLabs/cohere-transcribe-2.0-nano`.

Lo que sí documenta esta réplica es el proceso de conversión: exportación a ONNX y cuantización a 4 bits realizada por rjwittams con los scripts del proyecto Earshot (revisión `9cc0018099d977756fb517f2f03c118a7661b661`). El encoder se ofrece en dos variantes (activaciones fp16 para WebGPU con `shader-f16` y fp32 para WebGPU sin esa extensión) y el decoder se distribuye en un formato binario propio (`decoder.bin` + `decoder.json`) que consume el código WebGPU de Earshot. El modelo de timestamps por palabra y el decoder de ONNX Runtime no están incluidos en esta réplica; están en el repositorio original de rjwittams.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas, incluido español, inglés, francés, alemán, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, coreano, vietnamita y chino.
- Ejecución en navegador mediante `onnxruntime-web` con WebGPU, sin servidor ni backend.
- Dos perfiles de precisión del encoder según el soporte de `shader-f16` del navegador: fp16 (213,2 MB de pesos) o fp32 (237,5 MB).
- Decoder WebGPU personalizado con pesos en `decoder.bin` (57,7 MB).
- No incluye, en esta réplica, el modelo de timestamps por palabra ni el decoder de ONNX Runtime (disponibles en el repositorio original).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtítulos en directo en el navegador: es exactamente el uso para el que se creó esta réplica (subany.site). El modelo se carga con `onnxruntime-web` y WebGPU y transcribe audio del micrófono o de un stream en tiempo real sin enviar datos a un servidor.
- Transcripción de reuniones con privacidad: al ejecutarse íntegramente en el cliente, el audio no sale del dispositivo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Accesibilidad web: integración en reproductores de vídeo o aplicaciones de videollamada para generar subtítulos automáticos en 14 idiomas sin coste de backend.
- Aplicaciones educativas offline: transcripción de clases o apuntes de audio en dispositivos con GPU integrada y navegador moderno, aprovechando que el peso total ronda los 270 MB.
- Prototipado rápido de pipelines ASR: al estar en ONNX, se puede integrar en flujos de inferencia locales con ONNX Runtime (no solo web) para validar ideas antes de desplegar el modelo completo.
- Transcripción multilingüe de contenido corto: notas de voz, entrevistas o clips en cualquiera de los 14 idiomas soportados, con la ventaja de no requerir infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta réplica remite a la de CohereLabs/cohere-transcribe-2.0-nano para la evaluación del modelo base, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no hay datos específicos de VRAM publicados. El peso total de los ficheros es de unos 270 MB en la variante fp16 (213,2 MB encoder + 57,7 MB decoder) y unos 295 MB en la fp32 (237,5 MB encoder + 57,7 MB decoder), más overhead de activaciones y del runtime.
- GPU recomendadas: no disponibles. El diseño está orientado a WebGPU, por lo que funciona en GPUs integradas y dedicadas con soporte WebGPU en el navegador (Chrome, Edge, etc.).
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 300 MB), aunque no hay cifras oficiales de latencia ni throughput.
- Opciones de despliegue: `onnxruntime-web` con WebGPU es el objetivo principal; también puede ejecutarse con ONNX Runtime en otros entornos, aunque el decoder de esta réplica está pensado para el código WebGPU de Earshot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| jparedesDS/cohere-transcribe-2-nano-onnx (esta réplica) | 450 M | No disponible | 14 | Apache 2.0 | ONNX 4-bit + decoder.bin | Orientado a WebGPU en navegador; réplica no oficial |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | 450 M | No disponible | 14 | Apache 2.0 | Pesos originales de Cohere | Publicación oficial; incluye timestamps y decoder ONNX Runtime |
| rjwittams/cohere-transcribe-2-nano-onnx-q4 | 450 M | No disponible | 14 | Apache 2.0 | ONNX 4-bit | Repositorio original del que esta réplica copia los ficheros WebGPU |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Esta réplica no es una publicación oficial de Cohere: los pesos y la licencia son de Cohere, la conversión es de rjwittams y el alojamiento es de jparedesDS. Para descripción del modelo, evaluación y limitaciones debe consultarse la model card de CohereLabs/cohere-transcribe-2.0-nano.
- No incluye el modelo de timestamps por palabra ni el decoder de ONNX Runtime; si se necesitan, hay que acudir al repositorio original de rjwittams.
- El decoder se distribuye en un formato binario propio (`decoder.bin` + `decoder.json`) que requiere el código WebGPU de Earshot; no es un grafo ONNX estándar.
- La variante fp16 requiere soporte de `shader-f16` en WebGPU; en navegadores sin esa extensión debe usarse la variante fp32, con mayor peso (237,5 MB frente a 213,2 MB).
- No hay datos publicados de sesgos, tasa de alucinación, latencia ni throughput en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una réplica no oficial conviene verificar la procedencia y los términos del modelo base antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jparedesDS/cohere-transcribe-2-nano-onnx
- Modelo base oficial: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio original de la conversión ONNX 4-bit: https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4
- Proyecto Earshot (scripts de conversión y código WebGPU del decoder): https://github.com/rjwittams/earshot
- Aplicación que usa esta réplica: https://subany.site
- Sitio del autor: https://jparedesds.com/
- Perfil de Hugging Face del autor: https://huggingface.co/jparedesDS
- Perfil de GitHub del autor: https://github.com/jparedesDS
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
