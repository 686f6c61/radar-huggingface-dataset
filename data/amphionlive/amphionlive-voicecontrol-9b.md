# AmphionLive/AmphionLive-VoiceControl-9B

## Resumen

AmphionLive-VoiceControl-9B es un modelo multimodal de control por voz desarrollado por AmphionLive, derivado mediante ajuste fino de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (una destilación sobre la familia Qwen de 9B). Su funcion principal es convertir habla en streaming en texto en pantalla y llamadas a herramientas (tool calls), con un reloj de entrada fijo de 80 ms y generacion de texto independiente de ese reloj. No sintetiza voz: es un modelo de comprension y accion, no de TTS.

El checkpoint publicado corresponde al paso 10.000 del entrenamiento de etapa 3, con un backbone de texto BF16 fusionado, un proyector de audio separado y cabezas de control. Las 248 actualizaciones LoRA ya estan aplicadas en los pesos publicados. Es relevante porque propone un patron poco comun: un modelo de 9B orientado a agentes controlados por voz con llamadas a herramientas en formato XML, pensado para integrarse en runtimes de VoiceControl en lugar de pipelines de texto genericos.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor. No hay informacion publica sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto Qwen (qwen3_5_text) con proyector de audio y cabezas de control separadas; backbone BF16 fusionado con LoRA |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 19,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un backbone de texto de la familia Qwen de 9B, y le anade un proyector de audio y cabezas de control especificas para la tarea de VoiceControl. La arquitectura combina el backbone de texto con un frontend de habla que depende de un encoder externo: el Nemotron streaming encoder de NVIDIA (nvidia/nemotron-3.5-asr-streaming-0.6b). El checkpoint publicado es el paso 10.000 de la etapa 3 del entrenamiento, con 248 actualizaciones LoRA ya fusionadas en los pesos BF16; el autor advierte explicitamente de que no se debe cargar el adaptador una segunda vez.

Entre las innovaciones tecnicas descritas en la model card destacan: llamadas a herramientas en formato XML con prioridad de herramienta (tool-first), un reloj de entrada de 80 ms para el audio en streaming, generacion de texto desacoplada de ese reloj y una cabeza de rendimiento (yield head) que usa un estado nulo aprendido durante la generacion de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Conversion de habla en streaming a texto en pantalla con un reloj de entrada de 80 ms.
- Generacion de llamadas a herramientas (tool calling) en formato XML con enfoque tool-first.
- Generacion de texto independiente del reloj de audio, lo que permite respuestas asincronas respecto a la entrada de voz.
- Cabeza de rendimiento (yield head) con estado nulo aprendido para gestionar turnos durante la generacion de texto.
- Integracion con un runtime de VoiceControl compatible; no funciona con un pipeline de texto generico.
- No incluye sintesis de voz (no es un modelo TTS).
- No incluye ejecutor de escritorio: el modelo emite las llamadas, pero la ejecucion de acciones corresponde al runtime.
- Capacidades multilingues: no disponible.
- Capacidades de razonamiento, codigo o matematicas: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Asistentes de voz para escritorio: el modelo recibe audio en streaming a traves del encoder Nemotron y emite texto en pantalla y llamadas XML a herramientas del sistema, con el runtime de VoiceControl encargandose de ejecutar las acciones tras la confirmacion del usuario.
- Automatizacion de tareas con confirmacion: en flujos donde una accion tiene efectos secundarios (cerrar una aplicacion, modificar un archivo), el runtime puede exigir confirmacion antes de despachar la herramienta, aprovechando que el modelo separa la generacion de texto de la emision de comandos.
- Dictado y transcripcion con comandos: el modelo puede transcribir habla a texto en pantalla y, en paralelo, interpretar ordenes habladas como llamadas a herramientas, util en entornos donde el usuario dicta y controla la aplicacion con la misma voz.
- Interfaces de accesibilidad: para usuarios que controlan un ordenador por voz, el modelo traduce instrucciones habladas en llamadas a herramientas concretas con argumentos, reduciendo la necesidad de interaccion manual.
- Copilotos de voz en entornos de desarrollo: el modelo puede emitir llamadas XML a herramientas de un IDE o de un pipeline (por ejemplo, ejecutar una tarea o consultar un estado) mientras muestra el texto reconocido en pantalla.
- Kioscos y terminales interactivos: en puntos de atencion con microfono, el modelo gestiona la entrada de voz en streaming y despacha comandos a un backend mediante tool calling, siempre que el runtime verifique destino y argumentos antes de ejecutar.
- Investigacion en agentes controlados por voz: como checkpoint de referencia para estudiar el desacoplamiento entre reloj de audio y generacion de texto, y el uso de una cabeza de rendimiento con estado nulo en tareas de turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica referencia cuantitativa de la model card es una prueba sintetica de negacion en ingles: en cinco pruebas, el checkpoint original de 10k emitio cuatro comandos de cierre no deseados (sin que se ejecutara ninguna accion). No se proporcionan metricas de precision, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~8,95B en BF16 requiere del orden de 18 GB solo para pesos, mas el proyector de audio, las cabezas de control y el encoder Nemotron externo (0,6B), por lo que no cabe en GPUs de consumo de 16 GB en BF16.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajan GPUs de centro de datos como A100 40/80 GB o H100, y GPUs de consumo de gama alta con 24 GB o mas solo si se dispone de una cuantizacion adecuada (el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta).
- Cabe en consumer GPU: no confirmado; en BF16 no cabe en 16 GB. No hay datos sobre cuantizaciones probadas.
- Opciones de despliegue: requiere un runtime de VoiceControl compatible; no es compatible con un pipeline de texto generico. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El unico dato temporal es el reloj de entrada de 80 ms del frontend de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B | ~8,95B | no disponible | Voz en streaming a texto y tool calling XML | Apache 2.0 | Hugging Face (AmphionLive) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B (modelo base) | no disponible | Backbone de texto destilado sobre Qwen | no disponible | Hugging Face (XiaomiMiMo) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | no disponible | Encoder ASR en streaming (dependencia, no alternativa) | no disponible | Hugging Face (nvidia) |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria. El modelo base MiMo-V2.6-Distill-Qwen-9B es el referente mas directo, y el encoder Nemotron es una dependencia obligatoria del frontend de habla.

## Limitaciones y advertencias

- Riesgo de comandos no deseados: en cinco pruebas sinteticas de negacion en ingles, el checkpoint de 10k emitio cuatro comandos de cierre no deseados. El autor exige confirmacion para acciones con efectos secundarios y verificacion independiente de destino y argumentos antes de despachar herramientas.
- Dependencia de runtime: no funciona con un pipeline de texto generico; requiere un runtime de VoiceControl compatible y el encoder Nemotron streaming externo.
- No incluye ejecutor de escritorio: el modelo solo emite llamadas; la ejecucion y sus salvaguardas recaen en el runtime.
- Cuantizacion: el autor advierte que las variantes cuantizadas pueden comportarse de forma distinta al checkpoint BF16 publicado.
- LoRA fusionado: las 248 actualizaciones LoRA ya estan aplicadas; cargar el adaptador de nuevo es un error.
- Idiomas: no se especifican los idiomas soportados; las pruebas de seguridad citadas son en ingles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto: no se publica la longitud de contexto, lo que impide evaluar el limite de conversaciones multi-turno largas.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y el encoder externo tienen condiciones propias que deben revisarse por separado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint corresponde a un paso intermedio (paso 10.000 de etapa 3), no a una version final declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- LoRA sin fusionar y modulos de audio (rama lora-10k): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/lora-10k
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Encoder ASR en streaming requerido: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
