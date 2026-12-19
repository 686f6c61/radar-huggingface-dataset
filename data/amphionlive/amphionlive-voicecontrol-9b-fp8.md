# AmphionLive/AmphionLive-VoiceControl-9B-FP8

## Resumen

AmphionLive-VoiceControl-9B-FP8 es la version cuantizada en FP8 del modelo AmphionLive-VoiceControl-9B, desarrollado por AmphionLive. Se trata de un modelo multimodal especializado en el control de interfaces por voz: recibe audio en streaming y genera texto en pantalla y llamadas a herramientas (tool calls) en formato XML, sin sintetizar voz de salida.

El modelo parte de una arquitectura de backbone textual de la familia Qwen 3.5 (etiqueta `qwen3_5_text`) con aproximadamente 8.950 millones de parametros, y anade un frontend de audio separado basado en el encoder streaming Nemotron de NVIDIA. La version FP8 cuantiza las capas de texto a E4M3 con escalas FP32 por tensor y cuantizacion dinamica de activaciones, manteniendo los embeddings de entrada y la proyeccion de salida en BF16, lo que reduce el tamano del repositorio a 11,5 GB.

Su relevancia actual radica en que aborda un caso de uso emergente: agentes de voz que interpretan ordenes habladas en tiempo real y las traducen en acciones ejecutables sobre el escritorio mediante tool calling. El checkpoint corresponde al paso 10.000 de la etapa 3 del entrenamiento, con un reloj de entrada de 80 ms y generacion de texto independiente de ese reloj. No incluye ejecutor de escritorio ni sintesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (familia Qwen 3.5, tag `qwen3_5_text`) con frontend de audio streaming separado (Nemotron streaming encoder) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 en capas de texto con escalas FP32 por tensor y cuantizacion dinamica de activaciones; embeddings de entrada y proyeccion de salida en BF16; existe version BF16 fusionada y modulos LoRA/audio sin fusionar |
| Idiomas soportados | No disponibles (la model card menciona pruebas sinteticas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone textual de la familia Qwen 3.5 (identificado por el tag `qwen3_5_text`) de unos 8,95 mil millones de parametros, sobre el que se integran modulos de audio y LoRA que en el checkpoint publico aparecen fusionados en la version BF16 y disponibles sin fusionar en la rama `lora-10k`. El frontend de voz es un encoder streaming externo, el Nemotron streaming encoder de NVIDIA (`nemotron-3.5-asr-streaming-0.6b`), que convierte el audio entrante en representaciones consumibles por el modelo.

El checkpoint corresponde al paso 10.000 de la etapa 3 del entrenamiento. En esa etapa el modelo utiliza llamadas a herramientas en XML con enfoque "tool-first", un reloj de entrada de 80 ms y generacion de texto desacoplada de dicho reloj. La cabeza de rendimiento (yield head) emplea un estado nulo aprendido durante la generacion de texto. La cuantizacion FP8 aplica E4M3 a los pesos de las capas de texto con escalas FP32 por tensor y cuantizacion dinamica de activaciones, dejando embeddings de entrada y proyeccion de salida en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Procesamiento de audio en streaming con un reloj de entrada de 80 ms.
- Generacion de texto en pantalla a partir de voz, independiente del reloj de audio.
- Llamadas a herramientas (tool calling) en formato XML con enfoque tool-first.
- Control de interfaz por voz orientado a agentes que ejecutan acciones sobre el escritorio.
- Estado nulo aprendido en la cabeza de rendimiento durante la generacion de texto.
- Capacidades multilingues: no disponibles (solo se documentan pruebas sinteticas en ingles).
- No sintetiza voz de salida.
- No incluye ejecutor de escritorio; el despacho de acciones debe implementarse aparte.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de voz para escritorio: el modelo convierte ordenes habladas en llamadas XML a herramientas que un ejecutor externo traduce en acciones sobre la interfaz, con un reloj de entrada de 80 ms adecuado para interaccion en tiempo real.
- Automatizacion de tareas ofimaticas por dictado: integrado en un runtime VoiceControl, permite dictar comandos como abrir, cerrar o manipular ventanas y documentos mediante tool calling estructurado.
- Agentes de accesibilidad: personas con movilidad reducida pueden controlar aplicaciones mediante voz, ya que el modelo genera texto en pantalla y llamadas a herramientas sin requerir sintesis de voz.
- Pipelines de agentes multi-paso: el formato XML tool-first facilita el encadenamiento de llamadas sucesivas en un runtime que gestione el estado de la conversacion y verifique argumentos antes de despachar.
- Prototipado de interfaces manos libres: en entornos como laboratorios o cabinas donde no se puede usar teclado, el modelo actua como capa de interpretacion de comandos hablados hacia un ejecutor propio.
- Evaluacion e investigacion en control por voz: el checkpoint del paso 10.000 y la rama `lora-10k` permiten reproducir el entrenamiento y comparar variantes cuantizadas frente a la version BF16 fusionada.
- Integracion en entornos con GPU de memoria limitada: la version FP8 reduce el repositorio a 11,5 GB y mantiene embeddings y proyeccion de salida en BF16, lo que facilita el despliegue en hardware con menos VRAM que la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una prueba sintetica de seguridad: en cinco pruebas de negacion en ingles, el checkpoint original de 10k emitio cuatro comandos de cierre no deseados, sin que se ejecutara ninguna accion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8,95 mil millones de parametros en FP8 (1 byte por peso) mas embeddings y proyeccion en BF16, el peso ronda los 9-10 GB, a lo que hay que sumar el encoder de audio Nemotron y las cachés de activacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPU de datacenter como A100 o H100 y, en el limite, GPU consumer de gama alta con 16 GB o mas.
- Cabe en GPU consumer: previsiblemente en tarjetas con 16 GB o mas de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: requiere un runtime VoiceControl compatible con kernels FP8; un pipeline de texto generico no puede procesar audio con estos archivos por si solo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el reloj de entrada de 80 ms.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (control de voz con tool calling en streaming).

## Limitaciones y advertencias

- Requiere confirmacion para acciones con efectos secundarios: en las pruebas sinteticas de negacion en ingles, el checkpoint de 10k emitio cuatro comandos de cierre no deseados de cinco, por lo que hay que verificar de forma independiente el objetivo y los argumentos antes de despachar herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta al modelo original; el aviso de seguridad aplica especialmente a FP8.
- No incluye ejecutor de escritorio: el modelo solo genera texto y llamadas a herramientas, la ejecucion corre a cargo del integrador.
- No sintetiza voz de salida.
- Necesita un runtime VoiceControl compatible y el encoder streaming Nemotron separado; un pipeline de texto generico no funciona con estos archivos.
- Los kernels FP8 deben ser compatibles con E4M3 y escalas FP32 por tensor.
- Idiomas soportados no documentados; las pruebas de seguridad son solo en ingles.
- Longitud de contexto no disponible, lo que impide evaluar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- Checkpoint intermedio (paso 10.000 de la etapa 3): puede no representar el estado final del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B-FP8
- Modelo base (BF16 fusionado): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Rama con LoRA y modulos de audio sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/lora-10k
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Pagina de demo EmiliaDuplex: https://emiliaduplex.github.io/
- Repositorio GitHub AmphionLive: https://github.com/AmphionTeam/AmphionLive
- Sitio AmphionLive: https://amphionlive.github.io/
- Encoder streaming Nemotron: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
