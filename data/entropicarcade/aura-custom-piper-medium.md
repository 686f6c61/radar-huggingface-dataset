# entropicarcade/Aura-Custom-Piper-Medium

## Resumen

Aura-Custom-Piper-Medium es un modelo de sintesis de voz (text-to-speech) de un solo hablante en ingles, desarrollado por entropicarcade para el companero a bordo del videojuego Entropic Arcade. La exportacion corresponde al modelo VITS original de Aura Medium, preservado en precision FP32 completa junto con su tabla de tokens correspondiente.

El modelo se distribuye en formato ONNX y esta disenado para ejecutarse con Piper, un motor TTS ligero basado en VITS y ONNX Runtime que emplea fonemizacion con eSpeak NG. Con un tamano de repositorio de 0,1 GB, esta pensado para inferencia local de baja latencia en el contexto de un videojuego, no como un sistema TTS generalista multilingue.

Su relevancia es acotada: se trata de un artefacto de voz especifico de un proyecto, publicado para que terceros puedan reproducir la voz del personaje con las escalas de entrega recomendadas (`[0.667, 1.0, 0.8]`). No incluye el motor de dialogo ni el sistema de decision del companero, que son componentes separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | no disponible (exportacion en FP32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) + tabla de tokens (`tokens.txt`) |
| Frecuencia de salida | 22.050 Hz, mono, float |
| Muestreo | no aplica (TTS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un esquema text-to-speech end-to-end que combina un codificador de texto, un prior variacional y un decodificador generativo para producir audio directamente a partir de fonemas. La exportacion a ONNX permite ejecutar la inferencia con ONNX Runtime sin dependencias de PyTorch.

La entrada esperada es una secuencia de IDs de tokens construida a partir de texto en ingles fonemizado con eSpeak NG en modo IPA (`en-us`). El procedimiento indicado en la model card es: comenzar con `[1, 0]`, anadir cada ID de simbolo mapeado seguido de `0`, y terminar con `2`. La tabla de tokens debe dividirse por el ultimo espacio para preservar el simbolo de espacio. Las entradas del grafo ONNX son `input` (int64, `[1, N]`), `input_lengths` (int64, `[1]`) y `scales` (float32, `[3]`), con escalas recomendadas `[0.667, 1.0, 0.8]` para la entrega del juego. No se especifica el hablante porque el modelo es de un solo hablante y no requiere ID de speaker.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo ajuste fino o tecnicas de alineamiento. La model card solo indica que es la exportacion original de Aura Medium en FP32.

## Capacidades

- Sintesis de voz en ingles a partir de texto, con salida mono a 22.050 Hz.
- Fonemizacion mediante eSpeak NG en modo IPA (`en-us`), con tabla de tokens propia en lugar de configuracion JSON de Piper CLI.
- Control de prosodia y velocidad mediante el tensor `scales` de tres valores.
- Voz de un solo hablante, sin seleccion de speaker.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Voces de personaje en videojuegos: el modelo reproduce la voz de Aura para el companero a bordo de Entropic Arcade con las escalas `[0.667, 1.0, 0.8]`, pensadas para la cadencia de entrega del juego.
- Integracion en motores de juego con ONNX Runtime: al ser un grafo ONNX de 0,1 GB, puede cargarse en el cliente y sintetizar lineas de dialogo en local sin depender de servicios en la nube.
- Prototipado de interfaces de voz para personajes: permite generar locuciones en ingles durante el desarrollo de dialogos y ajustar prosodia cambiando los valores de `scales`.
- Sistemas de narracion embebidos: util para avisos o narraciones en ingles en aplicaciones con requisitos de baja latencia y sin conexion.
- Reproduccion de la voz original en herramientas de terceros: al publicarse en FP32 con su tabla de tokens, permite verificar fidelidad respecto a la exportacion de referencia.
- Pruebas de regresion de audio: la hash SHA-256 del modelo permite comprobar que la copia descargada coincide con la version publicada antes de integrarla en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,1 GB y la inferencia VITS en ONNX Runtime es ligera, por lo que cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 3060 o superiores) es suficiente, aunque no es necesario para el tamano del modelo.
- Cabe en GPU de consumo: si, con margen amplio dado el tamano del artefacto.
- Opciones de despliegue: ONNX Runtime con un runner VITS y eSpeak NG para fonemizacion; la model card indica que este export usa tabla de tokens en lugar de configuracion JSON de Piper CLI, por lo que la integracion directa con la CLI de Piper no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Aura-Custom-Piper-Medium | VITS TTS | en | ONNX | no disponible | Voz unica, escalas `[0.667, 1.0, 0.8]` |
| Piper voces estandar (rhasspy/piper) | VITS TTS | multi | ONNX | MIT (proyecto Piper) | Configuracion JSON, CLI propia |
| Coqui TTS (VITS) | VITS TTS | multi | PyTorch | MPL 2.0 | Ecosistema mas amplio, mayor huella |
| Kokoro TTS | TTS neuronal | multi | ONNX/PyTorch | Apache 2.0 | Voces multiples, mayor calidad percibida |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue.
- Voz unica de un solo hablante: no permite cambiar de speaker ni clonar voces.
- La licencia no esta disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La integracion requiere un runner VITS con ONNX Runtime y eSpeak NG en modo IPA (`en-us`); el procedimiento de tokenizacion es manual y debe respetarse exactamente (inicio `[1, 0]`, fin `2`, separacion por el ultimo espacio).
- El audio de salida es a 22.050 Hz; Entropic Arcade lo remuestrea a 24 kHz para reproduccion, por lo que en otros usos habra que aplicar el remuestreo adecuado.
- No se han publicado benchmarks ni evaluaciones subjetivas de calidad (MOS) en la informacion disponible.
- El modelo no incluye el motor de dialogo ni el sistema de decision del companero; son componentes separados.

## Enlaces

- Hugging Face: https://huggingface.co/entropicarcade/Aura-Custom-Piper-Medium
- Modelo ONNX: https://huggingface.co/entropicarcade/Aura-Custom-Piper-Medium/resolve/main/model.onnx
- Tabla de tokens: https://huggingface.co/entropicarcade/Aura-Custom-Piper-Medium/resolve/main/tokens.txt
- Entropic Arcade: https://entropicarcade.com/
- Proyecto Piper: https://github.com/rhasspy/piper
