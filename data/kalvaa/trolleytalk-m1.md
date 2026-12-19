# kalvaa/trolleytalk-m1

## Resumen

TrolleyTalk M1 es un modelo de reconocimiento de voz (ASR) en streaming especializado en fonemas del indonesio, desarrollado por el usuario kalvaa para un asistente de compra de cocina por voz llamado TrolleyTalk. Se trata de un fine-tune del modelo base `bookbot/pruned-transducer-stateless7-streaming-id`, que a su vez deriva de la familia Zipformer de Icefall (k2-fsa), una arquitectura de transducer pruned-stateless orientada a decodificacion en streaming con baja latencia.

El modelo no es un LLM generativo: es un reconocedor fonemico que emite transcripciones a nivel de fonema, pensado para alimentar un pipeline de comprension de intenciones en un asistente de voz. Su relevancia practica radica en que ofrece un artefacto listo para desplegar en sherpa-onnx (ONNX int8) y en WebAssembly, con metricas reportadas por el autor sobre un conjunto de prueba propio: F1 de items de 0,966, precision de intencion del 98,8% y latencias p50/p95 de 31/38 ms en CPU de portatil con 2 hilos.

El repositorio ocupa aproximadamente 0,5 GB e incluye los componentes encoder, decoder y joiner en ONNX con cuantizacion int8, el fichero `tokens.txt` y un paquete WebAssembly para uso en navegador. La licencia es Apache 2.0 y el unico idioma declarado es el indonesio (`id`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer pruned-stateless (encoder-decoder-joiner), streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming por fotogramas, sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner en ONNX) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (sherpa-onnx) y WebAssembly (`sherpa-onnx-wasm-main-asr.data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer en configuracion transducer pruned-stateless, la variante de Icefall/k2-fsa disenada para ASR en streaming con decodificacion por fotogramas y sin necesidad de grafo de decodificacion externo en el modo stateless. El modelo base es `bookbot/pruned-transducer-stateless7-streaming-id`, un checkpoint ya adaptado al indonesio; TrolleyTalk M1 aplica un fine-tune adicional sobre grabaciones de comandos de compra.

Segun la model card, el fine-tune corresponde a la ronda 2, epoca 16, con una perdida de validacion de 0,144. No se detalla el numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de aumentacion o regularizacion. Tampoco se especifica la estrategia de decodificacion (greedy, beam search) empleada en la evaluacion reportada.

La innovacion principal del artefacto no es arquitectonica sino de empaquetado: se distribuyen simultaneamente los pesos ONNX int8 para sherpa-onnx en servidor/escritorio y un paquete WebAssembly para ejecucion en navegador, lo que permite reutilizar el mismo modelo en backend y frontend web.

## Capacidades

- Reconocimiento de voz en streaming en indonesio, con salida a nivel de fonema.
- Decodificacion de baja latencia: p50 de 31 ms y p95 de 38 ms en CPU de portatil con 2 hilos, segun el autor.
- Ejecucion en CPU sin GPU, gracias a la cuantizacion int8 de encoder, decoder y joiner.
- Despliegue en navegador mediante sherpa-onnx WebAssembly.
- Integracion con el ecosistema sherpa-onnx / Icefall (k2-fsa).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento explicito: es un modelo ASR puro.
- Capacidad multilingue limitada al indonesio declarado; no se reportan otros idiomas.

## Casos de uso

- Asistente de compra de cocina por voz: el modelo transcribe comandos del usuario en streaming y alimenta un modulo de clasificacion de intencion; el autor reporta un 98,8% de precision de intencion sobre 80 grabaciones de prueba con hablantes y frases nuevas.
- Aplicacion web de dictado o comandos sin backend: el paquete WebAssembly permite ejecutar el reconocimiento integramente en el navegador, evitando enviar audio a un servidor y reduciendo costes de infraestructura.
- Kiosco o terminal de voz en tienda: con latencias p95 de 38 ms en CPU de portatil, el modelo puede ejecutarse en hardware modesto (mini-PC, Raspberry Pi de gama alta) para interacciones de voz en punto de venta.
- Transcripcion de comandos en entornos con ruido controlado: al estar afinado con grabaciones de comandos de compra, es adecuado para dominios cerrados de vocabulario acotado donde la precision de fonemas importa mas que la transcripcion abierta.
- Pipeline de voz a intencion en robotica de servicio: el modelo actua como primera etapa (ASR fonemico) que entrega fonemas a un modulo de comprension y planificacion, con la ventaja de no requerir GPU.
- Prototipado rapido de asistentes de voz en indonesio: al estar disponible en ONNX y WASM con licencia Apache 2.0, sirve como base para experimentos academicos o productos internos sin coste de licencia.
- Evaluacion comparativa de ASR en streaming: el modelo puede usarse como referencia de linea base para medir latencia y F1 en tareas de reconocimiento de comandos en indonesio.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, sobre 80 grabaciones de prueba con hablantes y frases nuevas, en 5 rondas:

| Metrica | Valor |
|---|---|
| F1 de items | 0,966 |
| Precision de intencion | 98,8% |
| Frases correctas | 86,2% |
| Latencia p50 | 31 ms |
| Latencia p95 | 38 ms |
| Entorno de medida | CPU de portatil, 2 hilos |

No se han publicado resultados de benchmarks estandar (WER/CER sobre Common Voice, MLS, etc.) en la informacion disponible. Tampoco hay comparacion con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo CPU; el modelo esta cuantizado a int8 y disenado para ejecucion en CPU. El tamano del repositorio es de aproximadamente 0,5 GB, lo que da una cota superior del espacio en disco necesario.
- GPU recomendadas: no disponibles; el modelo no requiere GPU. Cualquier GPU con soporte ONNX Runtime podria ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en GPU consumer: si, aunque el caso de uso previsto es CPU; no se reportan cifras de VRAM concretas.
- Opciones de despliegue: sherpa-onnx (ONNX Runtime) en escritorio y servidor, y sherpa-onnx WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR transducer.
- Latencia y throughput: p50 de 31 ms y p95 de 38 ms en CPU de portatil con 2 hilos, segun el autor. No se reporta throughput (por ejemplo, factor de tiempo real) ni latencia en otros hardware.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo base `bookbot/pruned-transducer-stateless7-streaming-id` es el unico punto de comparacion directo mencionado, pero no se incluyen sus metricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrolleyTalk M1 | no disponible | no disponible (streaming) | F1 items 0,966; intencion 98,8% (prueba propia, 80 grabaciones) | Apache 2.0 | Hugging Face (ONNX + WASM) |
| `bookbot/pruned-transducer-stateless7-streaming-id` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros ASR en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un ASR fonemico especializado en comandos de compra de cocina; su rendimiento fuera de ese dominio (conversacion abierta, vocabulario tecnico, otros acentos) no esta evaluado.
- Las metricas reportadas provienen de solo 80 grabaciones de prueba y de un unico autor; no hay validacion independiente ni benchmarks publicos de WER/CER.
- El idioma soportado es unicamente indonesio; no se declara cobertura de otros idiomas ni de code-switching.
- No se detallan sesgos, composicion demografica de los hablantes de entrenamiento ni posibles disparidades por acento, genero o edad.
- Riesgo de alucinacion en el sentido de transcripciones erroneas en audio ruidoso o fuera de dominio; no hay datos de robustez frente a ruido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia que no se detalla en la informacion disponible; conviene verificar la cadena de licencias antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifica la estrategia de decodificacion ni los hiperparametros de inferencia recomendados; el rendimiento puede variar con la configuracion de sherpa-onnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalvaa/trolleytalk-m1
- Modelo base: https://huggingface.co/bookbot/pruned-transducer-stateless7-streaming-id
- Proyecto sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Proyecto Icefall (k2-fsa): https://github.com/k2-fsa/icefall
