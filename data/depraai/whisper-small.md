# DepraAI/whisper-small

## Resumen

DepraAI/whisper-small es un espejo (mirror) del archivo `ggml-small.bin` del modelo Whisper small de OpenAI, publicado en el repositorio `ggerganov/whisper.cpp` de Hugging Face. El repositorio lo mantiene el usuario DepraAI con la etiqueta `bekai` y `mirror`, y su unica finalidad declarada en la model card es que la aplicacion BekAI pueda descargar el modelo. Los archivos no han sido modificados: el SHA256 del binario coincide con el del original (`1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b`).

Whisper small es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz de OpenAI, con arquitectura encoder-decoder transformer y aproximadamente 244 millones de parametros. Este repositorio concreto no contiene pesos en formato safetensors ni una model card tecnica propia: solo distribuye el binario cuantizado en formato GGML/whisper.cpp de 487.601.967 bytes (unos 465 MiB), lo que lo hace adecuado para inferencia en CPU y en equipos de gama media.

Es relevante ahora porque los binarios GGML de whisper.cpp permiten ejecutar transcripcion de audio local sin GPU y sin dependencias de Python, y este espejo facilita la descarga desde un identificador de Hugging Face estable. No obstante, al tratarse de una copia sin documentacion tecnica adicional, cualquier evaluacion debe remitirse al modelo original Whisper small de OpenAI y a la documentacion de whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper small de OpenAI) |
| Parametros totales | Aproximadamente 244 millones (modelo original Whisper small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 segundos en Whisper) |
| Tipos de cuantizacion | GGML (binario `ggml-small.bin`); no se indican otras variantes en este repo |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGML (`ggml-small.bin`, 487.601.967 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small, un transformer encoder-decoder disenado para tareas de reconocimiento automatico del habla, traduccion de voz a texto y deteccion de idioma. El encoder procesa espectrogramas log-Mel de audio de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. El modelo original fue entrenado por OpenAI sobre una gran coleccion de audio supervisado multilingue y datos de traduccion, aunque la model card de este repositorio no aporta detalles sobre el dataset, el numero de tokens de entrenamiento ni el proceso de ajuste.

Este repositorio no documenta ningun entrenamiento propio ni innovacion tecnica: es una copia byte a byte del binario publicado en `ggerganov/whisper.cpp`. La unica informacion tecnica verificable es la tabla de integridad de la model card, que vincula el archivo a la revision `5359861c73` del repositorio de whisper.cpp y confirma que el SHA256 es identico al original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el runtime whisper.cpp.
- Traduccion de voz a texto (capacidad heredada de Whisper small, sujeta a las limitaciones del modelo original).
- Deteccion de idioma en el audio de entrada (capacidad heredada de Whisper).
- Ejecucion local en CPU sin necesidad de GPU ni de Python, gracias al formato GGML.
- Integracion en aplicaciones de escritorio y moviles mediante la libreria whisper.cpp.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el binario GGML de unos 465 MiB puede cargarse con whisper.cpp en un portatil sin GPU y transcribir audio en segmentos de 30 segundos, evitando enviar datos a servicios en la nube.
- Subtitulado de video en aplicaciones de escritorio: al integrarse como libreria C/C++ mediante whisper.cpp, el modelo permite generar subtitulos sin depender de APIs externas y con control total sobre el despliegue.
- Aplicaciones moviles de dictado: el tamano reducido del binario cuantizado facilita su empaquetado en apps Android o iOS que usen el binding de whisper.cpp, con inferencia en el propio dispositivo.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: el formato GGML y la ejecucion en CPU permiten transcribir grandes volumenes de grabaciones en maquinas economicas, siempre que la latencia no sea critica.
- Prototipado rapido de pipelines ASR: los desarrolladores pueden descargar el binario desde este identificador de Hugging Face y validar la transcripcion antes de decidir si migran a variantes mayores de Whisper.
- Distribucion reproducible en entornos con requisitos de integridad: la model card publica el SHA256 del archivo, lo que permite verificar la descarga en pipelines de CI o en instaladores de la aplicacion BekAI.
- Transcripcion offline en entornos con restricciones de privacidad: al no requerir conexion a internet una vez descargado el binario, encaja en escenarios sanitarios, legales o industriales donde el audio no puede salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el formato GGML de whisper.cpp, que esta pensado para ejecucion en CPU; en GPU, el binario de 465 MiB ocupa menos de 1 GB de memoria.
- GPU recomendadas: no se especifican en la informacion disponible; whisper.cpp admite aceleracion opcional por CUDA, Metal, Vulkan y otras backends.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: whisper.cpp (formato nativo del binario), bindings de whisper.cpp para Python, Node, Android e iOS; no es compatible directamente con vLLM, TGI ni Ollama en su formato actual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DepraAI/whisper-small (este repo) | Aproximadamente 244 M (Whisper small) | Segmentos de 30 s (heredado) | GGML | MIT | Espejo en Hugging Face, 0 descargas |
| ggerganov/whisper.cpp (`ggml-small.bin`) | Aproximadamente 244 M | Segmentos de 30 s | GGML | MIT | Repositorio original, ampliamente usado |
| openai/whisper-small | Aproximadamente 244 M | Segmentos de 30 s | PyTorch / safetensors | MIT | Repositorio oficial de OpenAI en Hugging Face |
| whisper.cpp `ggml-medium.bin` | Aproximadamente 769 M | Segmentos de 30 s | GGML | MIT | Repositorio original, mayor precision a costa de mas recursos |

La diferencia practica entre este repositorio y el original de whisper.cpp es unicamente el identificador de descarga y la verificacion de integridad publicada; el contenido binario es identico.

## Limitaciones y advertencias

- Es un espejo sin model card tecnica propia: no documenta idiomas, datos de entrenamiento ni evaluaciones, por lo que cualquier afirmacion sobre rendimiento debe contrastarse con el modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso comunitario y de mantenimiento continuado.
- El binario GGML no es directamente compatible con frameworks de inferencia GPU como vLLM o TGI; requiere whisper.cpp o bindings especificos.
- Whisper small tiene una ventana de audio de 30 segundos por segmento, lo que obliga a trocear audios largos y puede degradar la coherencia en transcripciones extensas.
- Riesgo de alucinacion en audio con ruido, silencios prolongados o idiomas poco representados, comportamiento conocido del modelo Whisper original.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright y remitirse al texto de licencia del proyecto original.
- Al ser una copia no modificada, cualquier correccion o actualizacion del modelo debe obtenerse del repositorio original de whisper.cpp u OpenAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/whisper-small
- Origen del binario (whisper.cpp): https://huggingface.co/ggerganov/whisper.cpp/blob/5359861c739e955e79d9a303bcbc70fb988958b1/ggml-small.bin
- Repositorio de whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
