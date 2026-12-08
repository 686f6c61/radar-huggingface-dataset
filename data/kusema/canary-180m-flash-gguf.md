# kusema/canary-180m-flash-gguf

## Resumen

Canary 180M Flash es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA, distribuido bajo licencia CC-BY-4.0. Este repositorio concreto, `kusema/canary-180m-flash-gguf`, no es el modelo original sino un espejo (mirror) de una conversión a formato GGUF realizada por el proyecto transcribe.cpp, empaquetada para la aplicación de dictado por voz Kusema en Windows. El modelo base cuenta con 189.083.776 parámetros y está pensado para transcripción de audio en entornos con recursos limitados.

La relevancia de esta ficha radica en que el artefacto publicado es una cuantización Q8_0 lista para ejecutarse con el runtime transcribe.cpp, lo que permite desplegar un sistema ASR de tamaño reducido (un único fichero de aproximadamente 218 MB) en hardware modesto. El repositorio no añade modificaciones sobre la conversión original: solo aloja el fichero que la aplicación descarga y verifica mediante SHA-256.

Al tratarse de un espejo, la información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks no está incluida en esta página y remite a la model card de NVIDIA. Los datos que sí se conocen con certeza son los del artefacto: tamaño, cuantización, licencia, runtime y hash de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; detalles en la model card original) |
| Parametros totales | 189.083.776 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`canary-180m-flash-Q8_0.gguf`, 218.447.648 bytes) |
| Runtime | transcribe.cpp |
| SHA-256 | `f942ab746040b531a29ab78ca3afc8dc9564efd8e4c942b5541e53644be9c408` |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO, ya que esta página es un espejo y delega esos detalles a la model card de `nvidia/canary-180m-flash`. Lo único documentado es el proceso de conversión: el modelo original fue transformado a GGUF y cuantizado por el proyecto transcribe.cpp, en la revisión `46b86384d1db59108d6e060a0fc00924cb58499f` del repositorio `handy-computer/canary-180m-flash-gguf`, sin cambios posteriores por parte de Kusema.

La innovación técnica relevante en este artefacto no está en el modelo sino en el formato de distribución: una cuantización Q8_0 de un ASR de 189 millones de parámetros que cabe en un solo fichero de 218 MB, con hash SHA-256 publicado para verificación de integridad tras la descarga. El runtime asociado es transcribe.cpp, una implementación en C++ orientada a inferencia local ligera.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), según el pipeline declarado `automatic-speech-recognition`.
- Ejecución local en Windows mediante la aplicación de dictado Kusema.
- Inferencia con el runtime transcribe.cpp sobre pesos GGUF cuantizados en Q8_0.
- Verificación de integridad del fichero descargado mediante SHA-256.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio de entrada): entrada de audio para transcripción; el resto no disponible.

## Casos de uso

- Dictado por voz en escritorio Windows: es el caso de uso para el que se empaquetó este espejo; Kusema descarga el fichero, comprueba su SHA-256 y ejecuta la transcripción en local con transcribe.cpp, sin depender de servicios en la nube.
- Transcripción local con requisitos de privacidad: al ejecutarse sobre un fichero GGUF de 218 MB con un runtime C++, el audio no sale del equipo, lo que encaja en entornos con datos sensibles donde no se permite enviar grabaciones a APIs externas.
- Integración en aplicaciones de escritorio ligeras: el tamaño reducido del modelo (189 M de parámetros) permite incluirlo como dependencia opcional en instaladores de software de notas, correo o edición de texto.
- Prototipado de pipelines ASR en C++: transcribe.cpp ofrece una vía de integración nativa para proyectos que no quieren depender de Python ni de frameworks pesados.
- Subtitulado y notas de reuniones en local: con la latencia propia de un modelo de este tamaño, resulta adecuado para transcripciones diferidas de audio ya grabado más que para streaming de baja latencia estricta.
- Verificación de cadena de suministro de modelos: el repositorio publica el hash exacto del fichero y su procedencia (conversión original y revisión), lo que sirve como ejemplo de trazabilidad para pipelines que validan artefactos antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este espejo remite explícitamente a la página del modelo original de NVIDIA para consultar benchmarks, usos previstos y limitaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero Q8_0 ocupa 218 MB, por lo que la huella de pesos es de aproximadamente 0,2 GB y el consumo total depende del runtime y del buffer de audio.
- GPU recomendadas: no disponible; al ser un modelo de 189 M de parámetros, es previsible que funcione en CPU, pero no hay datos oficiales de rendimiento por GPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos (0,2 GB), aunque no se documentan cifras de latencia ni compatibilidad específica con modelos concretos de GPU.
- Opciones de despliegue: transcribe.cpp (runtime declarado); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kusema/canary-180m-flash-gguf | 189.083.776 | no disponible | GGUF Q8_0 | CC-BY-4.0 | Espejo para app Kusema; runtime transcribe.cpp |
| nvidia/canary-180m-flash | 189.083.776 (mismo modelo base) | no disponible | no disponible | CC-BY-4.0 | Modelo original de NVIDIA; referencia para benchmarks y limitaciones |
| handy-computer/canary-180m-flash-gguf | 189.083.776 (mismo modelo base) | no disponible | GGUF Q8_0 | CC-BY-4.0 | Conversión original de la que deriva este espejo |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial de una conversión de terceros: Kusema no entrenó el modelo ni está afiliado a NVIDIA; para usos distintos del dictado en esa aplicación conviene acudir al modelo original.
- Solo se publica un fichero en cuantización Q8_0; no hay variantes de menor precisión ni pesos en otros formatos en este repositorio.
- Los detalles de arquitectura, idiomas, contexto y benchmarks no están en esta página y deben consultarse en la model card de NVIDIA.
- Riesgo de errores de transcripción inherente a un modelo ASR de 189 M de parámetros; no se documentan tasas de error en la información disponible.
- Sesgos: no documentados en la información proporcionada; al depender del dataset original de NVIDIA, los sesgos serían los del modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar la atribución a NVIDIA y respetar el aviso del conversor recogido en `NOTICE`.
- Para producción, validar el SHA-256 del fichero descargado antes de ejecutarlo, tal como hace la propia aplicación Kusema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusema/canary-180m-flash-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/canary-180m-flash
- Conversión original a GGUF: https://huggingface.co/handy-computer/canary-180m-flash-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Kusema: https://github.com/neulinc/kusema
