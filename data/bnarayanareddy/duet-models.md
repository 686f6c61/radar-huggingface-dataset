# BNarayanaReddy/duet-models

## Resumen

Duet model packages no es un unico modelo de lenguaje, sino un repositorio de paquetes de modelos de voz empaquetados para Duet, una aplicacion Android desarrollada por Nyquist que ejecuta reconocimiento de voz, deteccion de actividad de voz, diarizacion de hablantes y verificacion de hablante integramente en el dispositivo, sin enviar audio a servidores externos. El repositorio actua como catalogo firmado del que la app descarga los paquetes segun la gama del telefono.

El contenido combina modelos de reconocimiento de voz de la familia Moonshine (variantes tiny y base, cuantizadas e int8) con el detector de actividad de voz Silero VAD, los modelos de diarizacion fastdiar en tres tamanos (2,4 M, 4,6 M y 10,4 M de parametros) y los extractores de embeddings de hablante ReDimNet2 B3 y B6 (4,1 M y 12,3 M de parametros). Todos los pesos estan en formato ONNX, exportados mediante sherpa-onnx, y las licencias de los componentes son MIT.

La relevancia de este repositorio es practica: demuestra un patron de distribucion de modelos de voz para movil basado en un catalogo firmado con Ed25519 y verificacion de integridad por sha256, ademas de ofrecer exports ONNX de fastdiar con el estado de streaming como entradas y salidas explicitas, algo poco comun en los checkpoints originales de PyTorch. Esta pensado exclusivamente para ingles y para inferencia on-device, no para servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Variada: Moonshine (ASR encoder-decoder), Silero VAD (red recurrente ligera), fastdiar (diarizacion en streaming), ReDimNet2 (extractor de embeddings de hablante) |
| Parametros totales | Por paquete: fastdiar-small 2,4 M; fastdiar-medium 4,6 M; fastdiar-large 10,4 M; ReDimNet2 B3 4,1 M; ReDimNet2 B6 12,3 M; Moonshine tiny/base no disponible |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | Quantized e int8 en las variantes Moonshine; fastdiar y ReDimNet2 segun export ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (componentes individuales MIT: Moonshine AI / Useful Sensors, snakers4/silero-vad, Microsoft, Silero Team, Palabra.ai) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrupa releases upstream sin cambios salvo el empaquetado, con la excepcion de fastdiar, que se exporta a ONNX desde los checkpoints PyTorch de la version v0.1.0 y se valida contra PyTorch. En ese export, el estado de streaming se expone como entradas y salidas explicitas del grafo ONNX, lo que permite diarizacion incremental en el telefono sin mantener estado oculto fuera del runtime.

Los componentes cubren cuatro tareas: reconocimiento de voz (Moonshine v2 tiny y base, y Moonshine tiny y base en int8), deteccion de actividad de voz (Silero VAD), diarizacion de hablantes (fastdiar small, medium y large, cada uno acompanado de Silero VAD v6) y extraccion de voiceprints (ReDimNet2 B3 y B6). Los exports ONNX los realiza sherpa-onnx bajo Apache-2.0. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion de los datasets ni si hubo RLHF o DPO, ya que son modelos de audio y los datos corresponden a los releases upstream.

## Capacidades

- Reconocimiento de voz en ingles con las variantes Moonshine tiny y base, en versiones cuantizadas e int8.
- Deteccion de actividad de voz (VAD) con Silero VAD para segmentar audio y reducir computo.
- Diarizacion de hablantes en streaming con fastdiar en tres tamanos, con estado explicito en el grafo ONNX.
- Extraccion de embeddings de hablante (voiceprints) con ReDimNet2 B3 y B6 para verificacion de hablante.
- Inferencia completamente on-device en Android, sin envio de audio a servidores.
- Distribucion mediante catalogo firmado: verificacion Ed25519 de `catalog.json` y comprobacion sha256 de cada archivo del manifiesto.
- Asignacion de paquetes por gama de telefono con porcentajes de rollout definidos en el catalogo.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling; es un conjunto de modelos de audio.

## Casos de uso

- Transcripcion de voz offline en Android: la app usa Moonshine tiny o base segun la gama del dispositivo para convertir dictado en texto sin conexion, con cuantizacion int8 para reducir memoria y latencia.
- Reuniones y notas de voz con separacion de interlocutores: fastdiar en streaming, combinado con Silero VAD v6, permite etiquetar quien habla en cada segmento de una grabacion local.
- Verificacion de hablante en el dispositivo: ReDimNet2 B3 o B6 genera voiceprints para comparar la identidad del usuario en funciones de desbloqueo o autenticacion local.
- Preprocesado de audio para ahorrar bateria: Silero VAD descarta silencios antes de invocar el ASR, reduciendo el consumo en telefonos de gama baja.
- Aplicaciones de accesibilidad: dictado por voz continuo en ingles con modelos ligeros que caben en dispositivos con recursos limitados.
- Distribucion controlada de modelos en produccion movil: el catalogo firmado con Ed25519 y los hashes sha256 permiten actualizar paquetes por fases y verificar integridad antes de ejecutarlos.
- Investigacion en diarizacion on-device: los exports ONNX de fastdiar con estado de streaming explicito facilitan integrar diarizacion en runtimes moviles y comparar con los checkpoints PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; son modelos para inferencia en CPU/NPU de movil. El repo completo ocupa 0,7 GB, pero cada paquete se descarga por separado.
- Huella por componente: fastdiar-small 2,4 M de parametros, fastdiar-medium 4,6 M, fastdiar-large 10,4 M, ReDimNet2 B3 4,1 M y ReDimNet2 B6 12,3 M; los modelos Moonshine tiny y base son los de mayor coste del conjunto.
- GPU recomendadas: no aplica; el objetivo es Android on-device. Para pruebas en escritorio puede ejecutarse con sherpa-onnx en CPU.
- Cabe en GPU de consumo: si, cualquier GPU moderna puede ejecutar los grafos ONNX, aunque el diseno apunta a CPU movil.
- Opciones de despliegue: sherpa-onnx (runtime principal de los exports), ONNX Runtime, y la propia app Duet en Android.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Enfoque |
|---|---|---|---|---|---|
| Duet model packages (Moonshine, fastdiar, ReDimNet2, Silero VAD) | 2,4 M a 12,3 M por componente | No aplica (audio) | Ingles | MIT | On-device Android, ONNX |
| Whisper (OpenAI) | 39 M a 1550 M | 30 s de audio por ventana | Multilingue | MIT | ASR en servidor o escritorio |
| Silero VAD (uso directo) | No disponible | No aplica | Independiente del idioma | MIT | VAD |
| pyannote.audio | No disponible | No disponible | Multilingue | MIT con condiciones | Diarizacion en servidor |

La comparativa es aproximada: Duet agrupa varios modelos especializados y ligeros para movil, mientras que Whisper y pyannote.audio estan pensados para ejecucion en servidor o escritorio con mayor coste computacional.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues en los paquetes incluidos.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Los modelos Moonshine tiny y base tienen menor precision que variantes mayores; la cuantizacion int8 puede degradar la transcripcion en audio ruidoso.
- La diarizacion con fastdiar esta limitada por el numero de hablantes y la calidad del VAD; en solapamientos puede confundir turnos.
- Los voiceprints de ReDimNet2 no deben tratarse como autenticacion biometrica fuerte sin medidas adicionales anti-spoofing.
- La licencia MIT se aplica a los componentes, pero cada paquete incluye la licencia upstream correspondiente; conviene revisarla antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El mecanismo de confianza depende de la clave publica Ed25519 embebida en la app; si se filtra, la cadena de verificacion se compromete.
- No se han publicado benchmarks ni datos de latencia, por lo que el rendimiento real por gama de telefono no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BNarayanaReddy/duet-models
- Moonshine: https://github.com/moonshine-ai/moonshine
- Silero VAD: https://github.com/snakers4/silero-vad
- fastdiar: https://github.com/microsoft/fastdiar
- Checkpoints fastdiar v0.1.0: https://github.com/microsoft/fastdiar/releases/tag/v0.1.0
- ReDimNet2: https://github.com/PalabraAI/redimnet2
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
