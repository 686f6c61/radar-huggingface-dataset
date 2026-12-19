# AmphionLive/AmphionLive-VoiceControl-9B

## Resumen

AmphionLive-VoiceControl-9B es un modelo de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por AmphionLive y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino del backbone XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B orientado a un caso de uso muy concreto: escuchar voz en streaming y producir llamadas a herramientas (tool calls) y texto en pantalla, sin sintetizar voz. El modelo está pensado para integrarse en aplicaciones de escritorio que ejecutan acciones en cuanto reciben una tool call completa y validada.

La propuesta diferencial frente a AmphionLive-1.0-9B es que VoiceControl escribe respuestas en lugar de hablarlas, genera texto y tool calls en XML a velocidad de decodificador (independientemente del reloj de entrada de audio de 80 ms) y prioriza la tool call antes que la respuesta cuando un turno incluye ambas. Comparte con la versión 1.0 el backbone MiMo-V2.6-Distill-Qwen-9B, el encoder de voz en streaming y el reloj de audio de 80 ms.

El modelo se publica como checkpoint fusionado en BF16 con 248 actualizaciones LoRA ya integradas, junto con el proyector de audio y las cabezas de control. Para ajuste fino adicional, el autor ofrece una revisión separada con los pesos LoRA sin fusionar. No es un modelo de texto genérico: requiere el runtime nativo de VoiceControl y el encoder de streaming Nemotron para procesar la entrada de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5 / MiMo-V2.6-Distill-Qwen-9B) con encoder de voz en streaming y cabezas de control (yield head, proyector de audio) |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint publicado en BF16; el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta) |
| Idiomas soportados | No disponible (los tests de seguridad mencionados son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,1 GB; revisión `a0fdc6f4` con LoRA sin fusionar) |

## Arquitectura y entrenamiento

El modelo parte del backbone XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (etiquetado en el Hub como `qwen3_5_text`), al que se añaden un encoder de voz en streaming (Nemotron streaming encoder, `nvidia/nemotron-3.5-asr-streaming-0.6b`), un proyector de audio y cabezas de control, con un reloj de entrada de audio de 80 ms. El entrenamiento de esta release corresponde a una nueva ejecución de "Stage 3" iniciada desde el checkpoint final de Stage 2 del modelo de 9B (step 98.000), y esta publicación es el step 10.000 de Stage 3.

Durante el entrenamiento se usó EmiliaDuplex (en representación compacta) para question answering, delegación y uso de herramientas, junto con ejemplos adicionales de diálogo emparejado. Se ajustó el Thinker con LoRA y se entrenaron el proyector de audio y las cabezas de control. Una innovación destacable es el mecanismo de interrupciones: la yield head sigue procesando audio entrante mientras el modelo escribe texto o tool calls, entrenada con un estado nulo aprendido en lugar del estado del Thinker durante la generación, y con state dropout en otros frames de entrenamiento; en inferencia usa el estado real del Thinker cuando está idle y el estado nulo aprendido durante la generación. El checkpoint BF16 incluye las 248 actualizaciones LoRA fusionadas.

## Capacidades

- Escucha de voz en streaming con reloj de entrada de 80 ms.
- Generación de tool calls en formato XML y texto en pantalla a velocidad de decodificador.
- Priorización de la tool call sobre la respuesta cuando un turno incluye ambas.
- Soporte de tool calling / function calling (el modelo solicita acciones; el cliente de escritorio aporta las herramientas y gestiona permisos y ejecución).
- Gestión de interrupciones: la yield head procesa audio entrante durante la generación.
- Delegación y uso de herramientas entrenados sobre EmiliaDuplex.
- No sintetiza voz (la generación de habla está deshabilitada durante el entrenamiento).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de escritorio por voz con ejecución de acciones: el modelo escucha una petición como "Open GitHub", emite primero la tool call de sitio web, la app valida destino y permisos, ejecuta la acción y devuelve el resultado, y después el modelo muestra un reconocimiento breve en pantalla.
- Control de aplicaciones de escritorio mediante voz: integrado en un cliente macOS que expone herramientas (abrir apps, navegar, ejecutar comandos) y aplica confirmación para acciones con efectos secundarios.
- Automatización de flujos con confirmación: en tareas con side effects, el cliente exige confirmación antes de despachar la tool call; el modelo sirve como capa de interpretación de intención y emisión de llamadas estructuradas.
- Atención por voz en kioscos o terminales: el modelo transcribe la intención a tool calls y texto en pantalla sin necesidad de sintetizar voz, reduciendo la latencia del pipeline al no depender de un Talker.
- Agentes multi-paso en escritorio: la priorización de la tool call sobre la respuesta permite que la app empiece a trabajar antes del reconocimiento, útil en cadenas de acciones encadenadas.
- Integración en pipelines de voz-a-acción con interrupciones: la yield head permite seguir capturando audio mientras el modelo genera, adecuado para entornos donde el usuario corrige o interrumpe a mitad de una acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de evaluación mencionado es un test sintético de negación en inglés: en cinco pruebas, el checkpoint original de 10k emitió cuatro comandos de cierre no deseados (no se ejecutó ninguna acción).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un checkpoint BF16 de aproximadamente 9B ocupa del orden de 18 GB en pesos, a lo que hay que sumar el encoder de streaming Nemotron y las cabezas de control; el repo completo pesa 19,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta.
- Opciones de despliegue: runtime nativo de VoiceControl (servidor de inferencia nativo documentado en el repo de GitHub) con el encoder de streaming Nemotron separado. Un pipeline de texto genérico no puede procesar la entrada de audio.
- Latencia y throughput estimados: no disponibles; el autor indica que texto y tool calls se generan a velocidad de decodificador, independientemente del reloj de entrada de 80 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B | 8,95B | No disponible | Voz en streaming a tool calls y texto en pantalla | Apache 2.0 | Hugging Face (119 descargas, 4 likes) |
| AmphionLive-1.0-9B | 9B (mismo backbone) | No disponible | Voz en streaming con respuestas habladas mediante Talker separado | No disponible en la información | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible | Backbone de texto base | No disponible en la información | Hugging Face |

La diferencia clave entre VoiceControl-9B y AmphionLive-1.0-9B es el objetivo de entrenamiento: VoiceControl escribe respuestas en pantalla y emite tool calls a velocidad de decodificador, mientras que 1.0-9B produce respuestas habladas con un Talker separado y sigue la línea temporal del habla. No se dispone de datos de benchmarks comparativos entre ambos.

## Limitaciones y advertencias

- Riesgo en negación: en cinco tests sintéticos en inglés, el checkpoint original de 10k emitió cuatro comandos de cierre no deseados. El autor recomienda verificar de forma independiente el destino y los argumentos antes de despachar herramientas.
- Seguridad de ejecución: se debe exigir confirmación para acciones con efectos secundarios; el modelo solicita acciones, pero el cliente de escritorio es responsable de permisos y ejecución.
- Dependencia de runtime: no funciona con un pipeline de texto genérico; requiere el runtime nativo de VoiceControl y el encoder de streaming Nemotron.
- Cuantización: el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta al checkpoint BF16.
- Idiomas: no se especifican los idiomas soportados; los tests de seguridad documentados son en inglés.
- Contexto: la longitud de contexto no está disponible en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del backbone base y del encoder Nemotron.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Revisión con LoRA sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/a0fdc6f4413ffc285a3ab10b5016a17e0914654c
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- AmphionLive-1.0-9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Talker: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Encoder de streaming Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- GitHub: https://github.com/AmphionTeam/AmphionLive
- Demo en vivo: https://amphionlive.github.io/
- Setup macOS: https://github.com/AmphionTeam/AmphionLive/blob/c7c543cafcacf560b66d119d233c66c6033e4f9e/docs/get-started/hosts/desktop.md
- Servidor de inferencia nativo: https://github.com/AmphionTeam/AmphionLive/blob/c7c543cafcacf560b66d119d233c66c6033e4f9e/model_serving/voice_control/README.md
