# AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-FP16-MLX-4bit

## Resumen

AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-FP16-MLX-4bit es una conversión de pesos publicada por AMAImediacom (Ilia Bolotnikov) a partir de MiniCPM-o 5.5 de OpenBMB, un modelo ómnium multimodal y agéntico con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos ("35B-A3B"). El repositorio se distribuye en formato MLX cuantizado a 4 bits con conversión FP16 intermedia, orientado a inferencia local en hardware Apple Silicon, y declara la pipeline `any-to-any`.

La relevancia del modelo original reside en ser un agente ómnium de dúplex completo nativo: procesa simultáneamente flujos de vídeo y audio en directo mientras habla, razona y ejecuta herramientas, combinando percepción continua con generación de voz y llamadas a herramientas sobre una única línea temporal mediante multiplexación por división temporal. Declara resultados de estado del arte entre los modelos ómnium de menos de 100.000 millones de parámetros en las evaluaciones de streaming.

Este repositorio concreto es una cuantización de terceros, no la publicación oficial de OpenBMB: el tamaño declarado del repositorio es de 0,0 GB, cuenta con 0 descargas y 0 me gusta, y la model card mezcla la documentación del modelo original con texto promocional de donaciones del publicador. Debe tratarse, por tanto, como un artefacto no verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo ómnium multimodal con flujo de dúplex completo. Detalle de capas y configuración de atención no disponible |
| Parámetros totales | 35B (según el nombre del modelo y la model card) |
| Parámetros activos | 3B (aproximadamente 3.000 millones, según el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (sufijo MLX-4bit) con conversión FP16 intermedia; el modelo original referencia optimizaciones de cuantización para dispositivo, sin detalle de formatos disponibles |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (formato de Apple para Apple Silicon), cuantizado a 4 bits |
| Biblioteca declarada | transformers |
| Pipeline | any-to-any |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Fecha de publicación | 2026-12-23 (modelo original); repositorio creado el 2026-12-30 |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 se construye sobre una arquitectura MoE de 35B totales y 3B activos que combina percepción de vídeo y audio en streaming con generación de voz, razonamiento de longitud variable y ejecución de herramientas. La innovación central es OmniAgent-Flow, una extensión de Omni-Flow que emplea multiplexación por división temporal (TDM) para intercalar percepción continua, síntesis de voz, razonamiento y ejecución de herramientas en una misma línea temporal, permitiendo que el modelo siga percibiendo el entorno y conversando mientras las herramientas se ejecutan y reaccione a interrupciones del usuario.

En el plano de eficiencia destaca Lookahead Expert Scheduling 2.0 (LES 2.0), que amplía la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill. Según la model card, esto reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, lo que permite interacción local en tiempo real en un iPad con chip M4. Se menciona también el paradigma DuFlex para configurar políticas de percepción, toma de turno y acciones mediante prompts multimodales y esquemas de herramientas, y CPM-o Desktop con AgentBus para ejecutar agentes en segundo plano (Codex, Claude Code) sin bloquear la conversación en primer plano.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las referencias arXiv incluidas en las etiquetas (2604.27393, 2509.18154, 2408.01800) no se detallan en la información proporcionada.

## Capacidades

- Percepción multimodal any-to-any: entrada y salida de texto, imagen, vídeo y audio.
- Dúplex completo nativo: procesa vídeo y audio en directo mientras genera voz, con capacidad de reacción a interrupciones (barge-in).
- Llamada a herramientas (tool calling) en modo ómnium: ejecución de herramientas intercalada con percepción continua en la línea temporal.
- Comportamiento agéntico multi-paso: razonamiento de longitud variable y ejecución de acciones encadenadas.
- Despacho de tareas en segundo plano mediante CPM-o Desktop y AgentBus, con integración de agentes externos de programación.
- Generación de voz (speech-to-speech) con salida hablada o estructurada de interfaz.
- Comprensión de audio y multimodal competitiva en la franja de menos de 100B parámetros, según las cifras declaradas.
- Soporte multilingüe limitado a inglés y chino.
- Capacidades generales de visión-lenguaje y razonamiento preservadas según la model card.

## Casos de uso

- **Doblaje y automatización de voz multilingüe**: el repositorio se publica dentro de la plataforma NOESIS de automatización de doblaje de AMAImedia; el modelo puede percibir audio en directo y generar voz en la misma línea temporal, lo que encaja en flujos de doblaje con latencia baja.
- **Asistente de atención en tiempo real**: dúplex completo con reacción a interrupciones permite gestionar conversaciones habladas donde el usuario cambia de tema a mitad de respuesta, sin esperar a que el modelo termine de hablar.
- **Agente de escritorio con percepción de pantalla**: entrada de vídeo en streaming (captura de pantalla) combinada con ejecución de herramientas permite supervisar una interfaz y actuar sobre ella mientras se conversa con el usuario.
- **Programación asistida con agentes en segundo plano**: mediante CPM-o Desktop y AgentBus, el modelo puede despachar tareas largas a Codex o Claude Code sin bloquear la interacción en primer plano, útil en entornos de desarrollo interactivos.
- **Análisis de vídeo con narración simultánea**: casos de accesibilidad o retransmisión donde se describe en voz alta un contenido audiovisual en directo mientras se razona sobre él.
- **Inferencia local en Apple Silicon**: el empaquetado MLX a 4 bits está pensado para ejecutar el modelo en equipos Apple (portátil o iPad con chip M4 según la model card), habilitando prototipos y demos sin GPU de centro de datos.
- **Control de interfaz por voz y gesto visual**: DuFlex permite definir qué vigilancia, cuándo se actúa de forma proactiva y si la salida es hablada o una interfaz estructurada, aplicable a asistentes de aplicación de escritorio.

## Benchmarks y rendimiento

Resultados declarados en la model card del modelo original:

| Benchmark | MiniCPM-o 5.5 | Referencia citada | Modelo comparado |
|---|---|---|---|
| Omni-StreamingEval | 76,6 | 61,5 | Doubao-Seed-Realtime-1.0 |
| FDB v1.5 | 86,4 | 80,1 | GPT-Live-1 |
| FDB v3 | 60,0 | 59,0 | Gemini 4 Live |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este modelo ni para esta cuantización concreta. Las cifras anteriores corresponden al modelo MiniCPM-o 5.5 original y no se han verificado de forma independiente; la cuantización a 4 bits de este repositorio puede degradarlas.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma directa. El modelo original activa unos 3B parámetros por token sobre 35B totales, por lo que en peso completo en FP16 el requisito rondaría los 70 GB; la versión cuantizada a 4 bits de este repositorio en formato MLX estructuralmente ocuparía aproximadamente entre 18 y 20 GB de memoria unificada, cifra estimada y no declarada por el autor.
- **GPU recomendadas**: la model card cita explícitamente el iPad con chip M4 como objetivo de inferencia en tiempo real gracias a LES 2.0 y las optimizaciones de memoria (42,4 a 7,58 GiB). Para Apple Silicon, los equipos con 24 GB o más de memoria unificada son el escenario natural del formato MLX.
- **GPU de consumo**: un único equipo con RTX 4090 (24 GB) podría albergar una cuantización de 4 bits, aunque este repositorio concreto está en formato MLX y no es ejecutable en CUDA sin conversión previa.
- **Opciones de despliegue**: MLX (formato de este repositorio), biblioteca transformers, y, para iteraciones GGUF del autor o del modelo original, llama.cpp y Ollama. La model card menciona la librería transformers y la disponibilidad de pesos en Hugging Face. Se menciona vLLM/TGI como opciones generales del ecosistema, pero no se aporta soporte específico en la información disponible.
- **Latencia y throughput**: la model card declara una latencia P95 de decisión a nivel de fotograma de 0,88 s en iPad con chip M4 tras LES 2.0. No se publican valores de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (y esta cuantización MLX) | 35B / 3B activos (MoE) | No disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | Hugging Face (repo de terceros MLX 4 bits) |
| Doubao-Seed-Realtime-1.0 | No disponible | No disponible | Omni-StreamingEval 61,5 | No disponible | No disponible (comercial) |
| GPT-Live-1 | No disponible | No disponible | FDB v1.5 80,1 | No disponible | No disponible (comercial) |
| Gemini 4 Live | No disponible | No disponible | FDB v3 59,0 | No disponible | No disponible (comercial) |

La comparativa es asimétrica: los tres modelos de referencia son propietarios y solo se dispone de su puntuación en una métrica de streaming concreta. No se dispone de parámetros, contexto ni licencia de los mismos en la información proporcionada; en el caso de Gemini 4 Live no se indica si la cifra corresponde a una variante concreta del modelo.

## Limitaciones y advertencias

- **Artefacto de terceros no verificado**: el repositorio pertenece a AMAImediacom, no a OpenBMB. El tamaño declarado del repositorio es de 0,0 GB, lo que sugiere que los pesos podrían no estar efectivamente disponibles; verificar antes de usarlo en producción.
- **Riesgo de cuantización**: la conversión a MLX 4 bits con FP16 intermedio puede degradar la calidad del modelo original, especialmente en tareas de audio y visión sensibles a precisión. No hay evaluación de esta cuantización concreta.
- **Idiomas**: solo inglés y chino; no hay soporte declarado de español, lo que limita su uso directo en mercados hispanohablantes sin adaptación o fine-tuning.
- **Licencia**: el modelo original y el repositorio declaran Apache 2.0, que permite uso comercial con atribución. Sin embargo, la documentación de terceros mezcla la licencia con texto promocional de donaciones y enlaces de patrocinio, lo que refuerza la necesidad de revisar las condiciones del origen.
- **Procedencia y fecha**: el modelo se fecha en 2026-12-23, con un día de diferencia respecto a la creación del repositorio. Los benchmarks mencionados se comparan con modelos que no aparecen documentados en la información disponible, y no se han podido contrastar.
- **Contexto desconocido**: no se publica la longitud de ventana de contexto, un parámetro crítico para casos de uso agénticos y conversacionales.
- **Alucinación**: no se dispone de datos sobre tasas de alucinación ni sobre mecanismos de mitigación en la información proporcionada.
- **Sesgos**: no se dispone de información sobre evaluación de sesgos para la versión 5.5.
- **Hardware específico**: el formato MLX limita la ejecución a Apple Silicon; para GPU NVIDIA o AMD se requeriría convertir a otro formato (GGUF, safetensors) y adaptar la cuantización.
- **Restricciones de uso**: al tratarse de un modelo de terceros con documentación ambigua, conviene validar la integridad de los pesos (hashes, firmas) antes de cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/Qwen3.5-35B-A3B-MiniCPM-o-5_5-FP16-MLX-4bit
- MiniCPM-o 5.5 (OpenBMB): https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Blog de MiniCPM-o 5.5: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- Repositorio CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Playground en directo (global): https://platform.modelbest.ai/playground/duplex
- Playground en directo (CN): https://platform.modelbest.cn/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Organización AMAImedia: https://www.amaimedia.com
- Perfil de AMAImediacom en X: https://x.com/AMAImediacom
- Perfil de Ilia Bolotnikov en LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Canal de Telegram de AMAImediacom: https://t.me/AMAImediacom
- Páginas de donaciones del publicador: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
- Referencias arXiv citadas en las etiquetas: https://arxiv.org/abs/2604.27393, https://arxiv.org/abs/2509.18154, https://arxiv.org/abs/2408.01800
