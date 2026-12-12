# jesdga/Inkling-2-Mini-Basalt

## Resumen

Inkling-2-Mini-Basalt es un empaquetado cuantizado y repaquetado del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El paquete contiene en un unico fichero los pesos, el codificador de vision, el tokenizer, la plantilla de chat y el drafter DSpark, lo que simplifica el despliegue en una sola tarjeta.

Se trata de un modelo de arquitectura MoE (mixture of experts) con enrutamiento top-8 y 128 expertos por capa en las capas 0-19, segun los datos de la model card. El paquete pesa 19,6 GB en formato NVFP4/MXFP8 y admite hasta 1.048.576 tokens de contexto con la opcion `--max-context`, con soporte de vision dinamica y llamadas a herramientas a traves del servidor.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal de gran contexto en una unica GPU consumer de gama alta (RTX 5090) con velocidades de decodificacion de 287-613 tok/s en flujo unico, algo poco habitual en modelos de este tipo. La licencia Apache-2.0 del modelo original facilita su uso comercial, aunque este paquete concreto no es una release oficial de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), enrutamiento top-8, 128 expertos por capa en capas 0-19; transformer con atencion y convoluciones cortas k/v |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 128 expertos por capa en capas 0-19) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones de atencion, gate y salida, y proyecciones de las convoluciones cortas k/v), BF16 (cabeza de salida, embeddings, vision encoder, projector y drafter DSpark), F32 (norms, router, biases, taps de convolucion corta y tensores pequenos del loop) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo original); este paquete es una forma modificada no oficial |
| Formato de pesos | `.basalt` (fichero unico autocontenido de 19,6 GB; SHA-256 `28ec70723feaa037942a02f55b9d5e898276f3e62a3b1fa083745f932a041b99`) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, es un transformer con mezcla de expertos (MoE) que usa enrutamiento top-8 sobre 128 expertos por capa en las capas 0-19, mientras que las capas 20-23 emplean un formato de cuantizacion distinto (MXFP8). La arquitectura incluye proyecciones de atencion, gate y salida, ademas de convoluciones cortas para las claves y los valores (k y v), y un componente denominado "loop" con controladores y tensores pequenos. El modelo es multimodal: incorpora un codificador de vision y un projector en BF16.

El empaquetado de jesdga no reentrena el modelo: toma los expertos enrutados de la cuantizacion propia de Thinking Machines sin redondear de nuevo, y redondea una sola vez el resto de componentes. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable del paquete es el drafter DSpark, que propone hasta siete tokens por pasada y cuya salida se verifica, de modo que el texto final es el del propio modelo; ademas, el motor mueve a RAM los expertos menos enrutados cuando el contexto solicitado no cabe junto a todos ellos en la tarjeta.

## Capacidades

- Generacion de texto y razonamiento, con niveles de esfuerzo de razonamiento configurables a traves de la plantilla de chat (etiquetas think).
- Vision: procesa imagenes con `--vision dynamic`, codificadas dentro del motor; cada imagen se lee a su tamano propio con un token por celda de 40 x 40 pixeles.
- Llamadas a herramientas (tool calling / function calling) a traves del servidor con API compatible con OpenAI y Anthropic.
- Contexto largo de hasta 1.048.576 tokens, con opcion `--kv fp8` para reducir a la mitad la cache KV.
- Decodificacion especulativa mediante el drafter DSpark (hasta siete tokens por pasada), desactivable con `--spec 1`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no se detallan explicitamente en la model card, aunque el soporte de tool calling y contexto largo lo habilita.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1.048.576 tokens, lo que permite arrastrar historiales extensos o documentacion de producto sin truncar.
- Analisis de documentos extensos: con contexto de hasta 1M de tokens y capacidad de encontrar needles a 131K y 400K (segun la model card), es adecuado para resumir o extraer informacion de informes, contratos o expedientes completos en una sola pasada.
- Generacion de codigo en produccion: el soporte de tool calling y la API compatible con OpenAI y Anthropic permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones y herramientas externas.
- Procesamiento de imagenes y documentos escaneados: la vision dinamica con un token por celda de 40 x 40 pixeles permite leer capturas, graficos o formularios a su resolucion nativa dentro del mismo flujo de texto.
- Despliegue local en estacion de trabajo: al caber en una unica RTX 5090 con todos los expertos en la tarjeta, sirve para prototipado y desarrollo sin depender de la nube, con 287-613 tok/s en flujo unico.
- Razonamiento con esfuerzo configurable: los niveles de esfuerzo de razonamiento de la plantilla de chat permiten ajustar el coste computacional segun la tarea, desde respuestas rapidas hasta cadenas de razonamiento mas largas.
- Servidores compatibles con OpenAI y Anthropic: el motor expone una API compatible, lo que facilita sustituir endpoints en aplicaciones existentes sin reescribir el cliente.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de velocidad y de calidad frente a la release oficial:

| Metrica | Valor |
|---|---|
| Tokens/s, conversacion (RTX 5090, 400 W, todos los expertos en tarjeta) | 338 |
| Tokens/s, structured | 613 |
| Tokens/s, prose | 287 |
| Prefill, prompt de 16K | 12.240 tok/s |
| Prefill, prompt de 2K / 32K / 128K | ~14.100 / ~12.200 / ~8.900 tok/s |
| Tokens/s con `--max-context 1048576 --kv fp8` (expertos a RAM), chat corto / 131K / 400K | 264 / 173 / 108 |
| Lectura de prompt de 400K | ~97 s |
| PPL Wikitext-2 (100 chunks) | 7,0695 (referencia 7,0633) |
| PPL Wikitext-2 (20 chunks) | 7,6642 (referencia 7,6534) |
| KLD media (100 chunks) | 0,00305 |
| Mismo top-1 (100 chunks) | 97,76 % |
| KLD media (20 chunks) | 0,00264 |
| Mismo top-1 (20 chunks) | 97,80 % |

La propia model card advierte que la referencia de calidad no es un modelo BF16 real (la release no incluye pesos BF16), por lo que su KLD no es comparable con la de otros modelos.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 19,6 GB; con `--kv fp8` la cache KV se reduce a la mitad. Con contexto muy largo los expertos menos enrutados se mueven a RAM del sistema, por lo que se necesita RAM adicional proporcional al contexto solicitado.
- GPU recomendadas: NVIDIA Blackwell (sm_120); la model card cita explicitamente una RTX 5090 a 400 W como referencia de rendimiento.
- Cabe en GPU consumer: si, en una RTX 5090 (Blackwell) con todos los expertos en la tarjeta para contextos moderados.
- Opciones de despliegue: motor Basalt (fork de Strata, MIT), con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: 338 tok/s en conversacion, 613 en structured y 287 en prose en flujo unico; prefill de 16K a 12.240 tok/s; con contexto de 1M y expertos en RAM, 264 tok/s en chat corto, 173 a 131K y 108 a 400K.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) con parametros, contexto, rendimiento y licencia que permitan una comparacion rigurosa. La model card solo compara el paquete con la release oficial de Thinking Machines (thinkingmachines/Inkling-2-Mini), que es su propio modelo base y no una alternativa independiente.

## Limitaciones y advertencias

- Este paquete no es una release oficial de Thinking Machines Lab: es una forma modificada (cuantizada y repaquetada) de los pesos originales, aunque el modelo base es Apache-2.0.
- La referencia de calidad usada en la model card no es un modelo BF16 real, por lo que su KLD no es comparable con la de otros modelos; la evaluacion de calidad es limitada.
- El motor Basalt esta disenado para GPU NVIDIA Blackwell (sm_120); no se indica compatibilidad con otras arquitecturas de GPU.
- Con contextos muy largos, los expertos se mueven a RAM del sistema, lo que reduce el throughput (de 264 a 108 tok/s entre chat corto y 400K) y exige RAM suficiente.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de licencia para uso comercial mas alla de Apache-2.0.
- El modelo depende de un formato de fichero propietario (`.basalt`) y de un motor concreto, lo que limita la portabilidad frente a formatos como safetensors o GGUF.
- La fecha de creacion (2026-11-21) y la de actualizacion (2026-12-12) figuran en los metadatos del repositorio; conviene verificar la vigencia de los datos antes de usarlo en produccion.

## Enlaces

- [Hugging Face: jesdga/Inkling-2-Mini-Basalt](https://huggingface.co/jesdga/Inkling-2-Mini-Basalt)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Sitio web de Basalt](https://basaltllm.com)
- [Repositorio Basalt en GitHub](https://github.com/jesdga95/basalt)
- [README de Basalt](https://github.com/jesdga95/basalt#readme)
- [Documentacion: Inkling 2 Mini en Basalt](https://github.com/jesdga95/basalt/blob/main/docs/models/inkling2.md)
- [Documentacion: modelos y el router](https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md)
- [Strata (fork base de Basalt)](https://github.com/Niko1221/Strata)
