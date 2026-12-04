# kalvaa/trolleytalk-m1

## Resumen

TrolleyTalk M1 es un modelo de reconocimiento de fonemas en streaming para indonesio, publicado por el usuario kalvaa en Hugging Face. Se trata de un fine-tune del modelo `bookbot/pruned-transducer-stateless7-streaming-id`, que a su vez deriva de la familia pruned-transducer-stateless7 de icefall. El modelo está pensado para un asistente de compra de cocina por voz llamado TrolleyTalk, y su función es transcribir comandos hablados a fonemas y, a partir de ahí, inferir la intención del usuario.

Técnicamente es un transducer Zipformer en modo streaming, exportado a ONNX en cuantización int8 y empaquetado también para sherpa-onnx WebAssembly. El repositorio ocupa 0,3 GB e incluye los tres componentes habituales del transducer (encoder, decoder y joiner) junto con el fichero `tokens.txt`. El autor reporta un fine-tune sobre grabaciones de comandos de compra, con un resultado de F1 de ítem de 0,966 y una precisión de intención del 98,8% sobre 80 grabaciones de prueba.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un componente ASR especializado y ligero para un dominio concreto (comandos de compra en indonesio). Resulta interesante como ejemplo de despliegue de ASR en streaming sobre CPU y en navegador mediante WebAssembly, con latencias p50/p95 de 31/38 ms en un portátil con 2 hilos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (pruned-transducer-stateless7), streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR en streaming, sin ventana de contexto de texto) |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner en ONNX) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx) y WebAssembly (sherpa-onnx-wasm) |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer en configuración streaming, dentro de la familia pruned-transducer-stateless7 de icefall. Un transducer combina un encoder acústico, un decoder predictivo y un joiner que produce la distribución sobre unidades de salida; en este caso la salida es a nivel de fonema, no de carácter o subpalabra. La variante "pruned" reduce el tamaño del modelo respecto a la versión completa y "stateless" elimina el estado recurrente del decoder, lo que simplifica el despliegue en streaming. Los pesos se exportan a ONNX con cuantización int8 para los tres componentes y se empaquetan para sherpa-onnx, incluyendo una versión WebAssembly para ejecución en navegador.

El entrenamiento parte de `bookbot/pruned-transducer-stateless7-streaming-id` y aplica un fine-tune con grabaciones de comandos de compra del dominio TrolleyTalk. El autor indica que se trata de la "putaran 2" (ronda 2) en la época 16, con una pérdida de validación de 0,145. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset de fine-tune, ni si hubo etapas de RLHF o DPO (poco habituales en modelos ASR). La innovación destacable es el empaquetado dual ONNX int8 y WASM, que permite el mismo modelo tanto en servidor ligero como en cliente web.

## Capacidades

- Reconocimiento de fonemas en streaming para indonesio.
- Inferencia de intención a partir de la secuencia de fonemas (el autor reporta 98,8% de precisión de intención en su conjunto de prueba).
- Ejecución en CPU con latencia baja (p50/p95 de 31/38 ms con 2 hilos en un portátil).
- Despliegue en navegador mediante sherpa-onnx WebAssembly.
- Integración con el ecosistema sherpa-onnx (ONNX runtime, sin dependencias de Python en producción).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento; es un modelo ASR especializado.

## Casos de uso

- Asistente de compra por voz en cocina: el modelo transcribe comandos hablados a fonemas y permite mapear la intención (añadir producto, consultar precio, cerrar lista) con la precisión reportada del 98,8% en el dominio de entrenamiento.
- Aplicación web de lista de la compra: la versión WASM permite ejecutar el reconocimiento íntegramente en el navegador, sin enviar audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Despliegue en dispositivos de bajo consumo: al ser un modelo pruned en int8 y ejecutarse en CPU con 2 hilos, encaja en mini-PC, Raspberry Pi o terminales de punto de venta sin GPU.
- Prototipado rápido de ASR en indonesio: sirve como punto de partida para fine-tunes en otros dominios de comandos (domótica, atención al cliente) reutilizando el pipeline sherpa-onnx.
- Transcripción de comandos en entornos ruidosos con restricciones de latencia: la latencia p95 de 38 ms en CPU permite interacción conversacional casi inmediata.
- Evaluación de pipelines de fonemas a intención: útil para investigadores que quieran comparar enfoques de clasificación de intención sobre salidas fonéticas en indonesio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 80 grabaciones de prueba (hablantes y frases nuevos, 5 rondas):

| Metrica | Valor |
|---|---|
| F1 de ítem | 0,966 |
| Precisión de intención | 98,8% |
| Frases correctas | 86,2% |
| Latencia p50 | 31 ms |
| Latencia p95 | 38 ms |
| Entorno de medida | portátil, CPU, 2 hilos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU y en navegador.
- GPU recomendadas: no necesarias; el despliegue objetivo es CPU.
- Cabe en cualquier equipo consumer: el repositorio completo ocupa 0,3 GB y la versión int8 es aún menor.
- Opciones de despliegue: sherpa-onnx (ONNX runtime) en servidor o escritorio, y sherpa-onnx WebAssembly en navegador.
- Latencia: p50/p95 de 31/38 ms con 2 hilos en CPU según el autor; el throughput no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrolleyTalk M1 (kalvaa) | Zipformer transducer streaming, fonemas | id | no disponible | Apache 2.0 | Hugging Face, ONNX + WASM |
| bookbot/pruned-transducer-stateless7-streaming-id | Zipformer transducer streaming (modelo base) | id | no disponible | no disponible en la información | Hugging Face |
| Familia icefall pruned-transducer-stateless7 | Zipformer transducer streaming | varios (según checkpoint) | no disponible | Apache 2.0 (icefall) | Repositorio icefall |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada; la comparación se limita a tipo de arquitectura, idioma y licencia.

## Limitaciones y advertencias

- Modelo especializado en un dominio muy concreto (comandos de compra de cocina); el rendimiento fuera de ese dominio no está documentado.
- Solo soporta indonesio; no hay capacidades multilingües.
- El conjunto de evaluación es pequeño (80 grabaciones) y del mismo dominio que el entrenamiento, por lo que las métricas reportadas pueden no generalizar.
- Riesgo de errores en hablantes con acentos no representados en los datos de fine-tune.
- No es un LLM: no genera texto libre, no razona y no soporta tool calling ni agentes.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `bookbot/pruned-transducer-stateless7-streaming-id` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica en el sentido de generación de texto, pero sí posibles falsos positivos en la clasificación de intención).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalvaa/trolleytalk-m1
- Modelo base: https://huggingface.co/bookbot/pruned-transducer-stateless7-streaming-id
- Repositorio icefall: https://github.com/k2-fsa/icefall
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
