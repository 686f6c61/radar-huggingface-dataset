# connlark/mossformer2-ss-16k-onnx

## Resumen

MossFormer2 SS 16K ONNX es la conversion a formato ONNX de `alibabasglab/MossFormer2_SS_16K`, un modelo de separacion de fuentes de audio (speech separation) para grabaciones mono de 16 kHz con dos hablantes simultaneos. El modelo original lo desarrollan los autores de ClearerVoice-Studio (ModelScope), y esta conversion la mantiene el usuario `connlark`. La tarea es audio-a-audio: recibe una mezcla mono `[1, samples]` en float32 y devuelve dos pistas `[2, samples]`, una por voz.

El interes practico de esta version es el formato: un unico fichero ONNX de 225.724.531 bytes, opset 17 (IR version 8) y precision float32, ejecutable en ONNX Runtime sobre CPU sin necesidad de Python ni PyTorch. La conversion reescribe varias operaciones numericas (normalizaciones en doble precision, angulos RoPE calculados para la longitud real, convoluciones dilatadas en 1D) para que el grafo exporte de forma fiel y funcione mas alla de los cuatro segundos de audio.

No es un modelo de lenguaje: no tiene parametros de transformer generativo, ni contexto textual, ni capacidades de razonamiento. Es una red de separacion de audio con un coste de computo alto (unos 166.000 millones de multiply-adds por segundo de audio) y un rendimiento de aproximadamente 1,5 segundos de computo por segundo de audio en cuatro hilos de una CPU arm64 rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossFormer2 (red de separacion de audio; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el fichero ONNX pesa 225.724.531 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 1 a 8 segundos verificadas, longitudes mayores ejecutan pero la memoria crece con la longitud |
| Tipos de cuantizacion | float32 unicamente (se probaron float16 y int8 dinamico y se descartaron por perdida de precision) |
| Idiomas soportados | no disponible (el modelo original no declara idiomas; es independiente del idioma en la practica, pero no se confirma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, IR version 8), fichero `mossformer2-ss-16k.onnx` |

Datos adicionales del fichero:

| Parametro | Valor |
|---|---|
| SHA-256 del ONNX | `6505c08989eda1e7f3a3881aa310a98e8c065cca59e2d3c06a8b467be668ec25` |
| Entrada | `mix`, float32 `[1, samples]`, mono a 16 kHz |
| Salida | `sources`, float32 `[2, samples]` |
| Checkpoint de origen | `last_best_checkpoint.pt`, SHA-256 `00a3a48bda492db1e829b85dd443f8f43a43039a3e90f1a24962ea9caf14a11a`, revision `407cb030cd66340918ebb6c8cc63b18f8592cdbe` |
| Entorno probado | ONNX Runtime 1.28.0 y 1.28.2, CPU, arm64 (Linux y macOS) |

## Arquitectura y entrenamiento

La arquitectura corresponde a MossFormer2, la familia de modelos de separacion de voz de ClearerVoice-Studio. La model card de esta conversion no detalla el numero de capas, dimensiones ni mecanismo de atencion, por lo que esos datos figuran como no disponibles. Lo que si se documenta es que el modelo original emplea atencion con rotaciones posicionales (angulos RoPE) y convoluciones dilatadas por canal, y que la conversion ha tenido que reescribir ambos bloques para exportar correctamente: los angulos RoPE se calculan para la longitud real en lugar de leerse de una cache, y las convoluciones dilatadas se implementan en 1D en vez de 2D con anchura 1 (mismo resultado, aproximadamente diez veces mas rapido en ONNX Runtime).

Sobre el entrenamiento, la model card original indica que los datos fueron una mezcla de "open-sourced and private data" sin nombrar los conjuntos. Existe una pregunta publica en la discusion del modelo base sobre que datasets se usaron que no tenia respuesta visible a 21 de diciembre de 2026. No se documenta en la informacion disponible si hubo RLHF, DPO ni ninguna otra etapa de ajuste. Las innovaciones tecnicas destacables de esta conversion son de fidelidad numerica: las dos normalizaciones sobre toda la entrada se acumulan en doble precision (como `InstanceNormalization` de ONNX Runtime perdian unos 50 dB de concordancia en la entrada mas dificil), la mascara de padding se elimina porque las posiciones rellenadas ya son cero, y el export se hizo con el exportador por trazado de PyTorch 2.16.0 (`torch.onnx.export(..., dynamo=False)`).

## Capacidades

- Separacion de dos voces a partir de una mezcla mono de 16 kHz: entrada `[1, samples]`, salida `[2, samples]`.
- Ejecucion en CPU con ONNX Runtime, sin dependencias de Python ni PyTorch en tiempo de inferencia.
- Longitud de audio variable: verificado en ventanas de 1 a 8 segundos; ventanas mas largas ejecutan, con consumo de memoria creciente.
- Inferencia determinista en cuanto a valores: el orden de las dos salidas puede cambiar entre llamadas, pero el contenido de cada voz se mantiene.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No dispone de capacidades multilingues en el sentido de modelos de lenguaje; el comportamiento frente a distintos idiomas no esta documentado.

## Casos de uso

- Limpieza de entrevistas y podcasts con solapamiento: se pasa la mezcla mono a 16 kHz por el modelo y se obtienen dos pistas separadas que despues se pueden transcribir por separado con un ASR, reduciendo errores en tramos donde los dos hablantes se pisan.
- Preprocesado para diarizacion y reconocimiento de hablante: al separar las voces antes de la diarizacion, los embeddings de hablante se calculan sobre audio limpio y la asignacion de turnos mejora en grabaciones con solapamiento.
- Pipeline de transcripcion de reuniones: el modelo se integra como paso previo a Whisper u otro ASR, ejecutandose en CPU en servidores sin GPU; el coste de unos 1,5 segundos de computo por segundo de audio es asumible en procesamiento por lotes.
- Archivado y restauracion de grabaciones historicas: grabaciones mono de dos personas (entrevistas radiofonicas, llamadas) se separan en dos ficheros para su conservacion o reedicion.
- Sistemas de accesibilidad y audicion asistida: separar la voz de interes del ruido de fondo de otro hablante en grabaciones de conversaciones antes de aplicar mejoras o amplificacion selectiva.
- Evaluacion y generacion de datos sinteticos: usar el modelo como referencia para medir calidad de separacion (SI-SDR) en experimentos propios, o para construir conjuntos de audio separado a partir de mezclas etiquetadas.
- Integracion en aplicaciones de escritorio o moviles arm64: al ser un unico ONNX ejecutable con ONNX Runtime, se puede incrustar en apps Linux o macOS arm64 sin arrastrar el stack de PyTorch; el pico de memoria es de 650 a 890 MiB para ventanas de 3 segundos con `DisableMemPattern`.

## Benchmarks y rendimiento

La model card proporciona comparaciones numericas entre la salida ONNX y el modelo PyTorch original en CPU, sobre 32 solapamientos reales de podcast de 3 a 6 segundos, tras el reescalado descrito:

| ONNX Runtime 1.28.2, CPU | Diferencia maxima | Peor diferencia RMS | SI-SDR peor | SI-SDR mediana |
|---|---|---|---|---|
| Linux arm64 | 1,3e-4 | 5,3e-6 | 82,3 dB | 119,7 dB |
| macOS arm64 | 1,5e-4 | 6,1e-6 | 81,1 dB | 121,5 dB |

Diferencias sobre escala completa 1,0. Ambas plataformas coinciden entre si a 99,1 dB en la peor ventana. x86-64 no se ha probado. Como referencia, las salidas GPU y CPU del modelo PyTorch original coinciden a 91,7 dB en la peor de las mismas ventanas y 122,9 dB en la mediana. El orden de las dos salidas coincidio con el original en las 32 ventanas.

En 28 mezclas sinteticas con respuesta conocida, la voz no deseada cayo 29,4 dB en la mediana, el mismo resultado que con el original.

Rendimiento y memoria:

| Metrica | Valor |
|---|---|
| Computo por segundo de audio | aproximadamente 1,5 s en 4 hilos de CPU arm64 rapida |
| Multiply-adds por segundo de audio | aproximadamente 166.000 millones |
| Pico de memoria, ventana de 3 s | 890 MiB (por defecto) / 650 MiB (`DisableMemPattern`) |
| Pico de memoria, ventana de 5 s | 1.340 MiB / 910 MiB |
| Pico de memoria, ventana de 8 s | 1.770 MiB / 1.070 MiB |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de separacion de audio.

## Requisitos de hardware

- Inferencia en CPU: es el escenario documentado y probado (ONNX Runtime 1.28.0/1.28.2, arm64 Linux y macOS). No requiere GPU.
- VRAM: no aplica en el modo CPU. No se documenta el consumo en GPU ni si el grafo ONNX se ejecuta con `CUDAExecutionProvider`.
- GPU recomendadas: no disponible. El modelo no se ha probado en GPU en esta conversion.
- Cabe en cualquier equipo con CPU arm64 y al menos 1,8 GiB de RAM libre para ventanas de 8 segundos; con `DisableMemPattern`, aproximadamente 1,1 GiB.
- Opciones de despliegue: ONNX Runtime (API de Python o C API) con `CPUExecutionProvider`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: aproximadamente 1,5 segundos de computo por segundo de audio con cuatro hilos en una CPU arm64 rapida; el coste escala proporcionalmente con nucleos mas lentos. No se documenta throughput en x86-64.
- Cuantizacion: float16 e int8 dinamico se probaron y se descartaron; la concordancia con el original cayo a 34 dB y 5,5 dB respectivamente en la peor ventana. Solo se recomienda float32.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| connlark/mossformer2-ss-16k-onnx | Separacion 2 hablantes | Mono 16 kHz | 2 pistas | Apache 2.0 | ONNX float32 | Conversion fiel del modelo base, ejecucion CPU |
| alibabasglab/MossFormer2_SS_16K | Separacion 2 hablantes | Mono 16 kHz | 2 pistas | Apache 2.0 | PyTorch | Modelo original; requiere PyTorch |
| Otros modelos de separacion de ClearerVoice-Studio | Separacion | no disponible | no disponible | Apache 2.0 (segun el proyecto) | PyTorch / ONNX | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de comparativas de rendimiento frente a otros modelos de separacion (por ejemplo, SepFormer, Conv-TasNet o Demucs) en la informacion proporcionada. La unica comparacion disponible es la del propio modelo ONNX frente a su original en PyTorch, detallada en la seccion de benchmarks.

## Limitaciones y advertencias

- El orden de las dos voces de salida no es fijo: puede cambiar de una llamada a otra. Si se trocea una grabacion larga en ventanas, hay que emparejar las voces entre ventanas por cuenta propia.
- El modelo espera exactamente dos hablantes. No esta documentado el comportamiento con uno solo, con tres o mas, o con musica y ruido sin voz.
- La precision se verifico en ventanas de 1 a 8 segundos. Ventanas mas largas ejecutan, pero la memoria crece con la longitud y no se garantiza la misma calidad.
- La calidad depende de la grabacion: en la prueba de respuesta conocida, una mezcla de 28 apenas se separo, tanto en esta conversion como en el original.
- Requiere normalizar la entrada a 0,1 RMS antes de la inferencia; la salida no tiene nivel fijo y debe reescalarse para que las dos voces sumen la entrada original (el ejemplo de la model card usa minimos cuadrados).
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe el riesgo de artefactos o supresion excesiva de voz cuando la mezcla no cumple las condiciones esperadas.
- Sesgos: no se documentan sesgos conocidos, pero los datos de entrenamiento son una mezcla de "open-sourced and private data" sin identificar, por lo que no se puede evaluar la cobertura de acentos, idiomas o condiciones acusticas.
- Licencia Apache 2.0: permite uso comercial, pero hay que conservar el fichero `mossformer2.LICENSE` con el aviso de cambios si se redistribuye el modelo.
- x86-64 no se ha probado; el rendimiento y la fidelidad numerica en esa arquitectura no estan verificados.
- No se ha probado en GPU; el despliegue documentado es exclusivamente CPU.
- El modelo no tiene ninguna capacidad de lenguaje: no genera texto, no razona y no admite tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/connlark/mossformer2-ss-16k-onnx
- Modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K
- Proyecto ClearerVoice-Studio: https://github.com/modelscope/ClearerVoice-Studio
- Discusion sobre los datasets de entrenamiento del modelo base: https://huggingface.co/alibabasglab/MossFormer2_SS_16K/discussions/2
