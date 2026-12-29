# ai-forever/russian-omni-duplex

## Resumen

OMNIVIA (Omni-Modal Neural Interactive Voice & Intelligence Assistant) es el primer sistema omnicanal full-duplex de codigo abierto para ruso, desarrollado por ai-forever (Sber). Combina escucha y habla simultaneas con comprension visual en tiempo real mediante una arquitectura en tandem: un componente Talker que procesa audio en tramas de 80 ms y un componente Thinker (LLM intercambiable) que gestiona razonamiento, llamadas a herramientas y comprension visual.

La relevancia del modelo radica en su caracter full-duplex: permite interrupciones naturales y respuestas solapadas con la escucha, algo inusual en asistentes de voz open source. El Talker incluye clonacion de voz a partir de grabaciones de referencia y el Thinker puede ser sustituido por distintos backbones (Qwen local, GigaChat u OpenRouter) sin reentrenar el modelo de voz.

El checkpoint Talker en BF16 ocupa 8,35 GB en disco y existe una variante INT8 de 5,68 GB; el repositorio completo suma 14,5 GB. El reconocimiento de voz se delega a GigaAM v4 y el sistema requiere Linux x86-64 con GPU NVIDIA y driver compatible con CUDA 13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tandem Talker-Thinker: Talker full-duplex (transformer compartido con dos cabezas de salida y codec de audio) + Thinker LLM intercambiable; reconocimiento con GigaAM v4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos) e INT8 (solo proyecciones del transformer compartido del Talker; cabezas y codec en BF16) |
| Idiomas soportados | ruso (ru) |
| Licencia | other (russian-omni-duplex, con enlace a LICENSE en el repositorio) |
| Formato de pesos | CKPT (BF16), PT (INT8); interoperabilidad ONNX en tags del repositorio |
| Tamano en disco (Talker BF16) | 8,35 GB |
| Tamano en disco (Talker INT8) | 5,68 GB |
| Tamano total del repositorio | 14,5 GB |
| Framing de audio | 80 ms |
| Libreria | NeMo |
| Plataforma requerida | Linux x86-64, GPU NVIDIA con driver CUDA 13 |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas acopladas. El **Talker** procesa el audio en tramas de 80 ms y cuenta con un transformer compartido cuyas proyecciones, en la variante INT8, son las unicas cuantizadas. Sobre ese transformer hay dos cabezas de salida: una predice cuando empieza y termina de hablar el asistente (control de turno en modo full-duplex) y la otra sintetiza la voz, condicionada por un codificador de hablante y un codec de audio comunes a ambos checkpoints. El **Thinker** recibe la transcripcion del audio producida por GigaAM v4, ejecuta razonamiento y llamadas a herramientas, y transmite su respuesta en streaming al Talker. Si el Thinker es capaz de vision, un clasificador decide cuando adjuntar una imagen a la pregunta del usuario.

La arquitectura en tandem permite intercambiar el backbone LLM del Thinker sin reentrenar el modelo de voz, lo que separa la calidad de la conversacion de la del razonamiento. El sistema admite system prompts para controlar estilo de habla y comportamiento conversacional, clonacion de voz mediante referencias de audio, comprension de video en tiempo real y tool calling personalizado. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de inferencia como decodificacion especulativa.

## Capacidades

- Dialogo full-duplex natural: escucha y habla simultaneas con interrupciones del usuario.
- Control de turno de palabra mediante una cabeza dedicada del Talker.
- Clonacion de voz a partir de una grabacion de referencia (codificador de hablante compartido).
- Comprension visual en tiempo real de video, con clasificador que decide cuando incluir imagenes en la consulta.
- Tool calling: soporte de herramientas personalizadas en el Thinker.
- System prompts para ajustar estilo de respuesta y comportamiento conversacional.
- Intercambio del backbone LLM del Thinker (Qwen local, GigaChat, OpenRouter) sin reentrenar el Talker.
- Reconocimiento de voz en ruso mediante GigaAM v4.
- Salida de audio sintetizada con codec comun a los checkpoints BF16 e INT8.
- Capacidades multilingues: solo ruso segun los metadatos del repositorio.

## Casos de uso

- Atencion al cliente telefonicamente en ruso: el modo full-duplex permite que el asistente escuche y responda de forma simultanea, gestionando interrupciones y correcciones del cliente sin turnos rigidos de pausa.
- Asistente de voz embebido en aplicaciones de escritorio o movil en Linux x86-64 con GPU NVIDIA: el Talker puede ejecutarse localmente en GPU mientras el Thinker se delega a OpenRouter o GigaChat, reduciendo requisitos de VRAM.
- Videollamadas asistidas con comprension visual: el Thinker con capacidad de vision, apoyado por el clasificador, decide cuando adjuntar imagenes del video a la pregunta del usuario, habilitando asistencia en tiempo real sobre lo que muestra la camara.
- Clonacion de voz para accesibilidad: pacientes con deterioro del habla pueden generar respuestas con una voz personalizada a partir de una grabacion de referencia, usando el codificador de hablante y el codec compartidos.
- Integracion de agentes con herramientas en flujos de trabajo de voz: el tool calling del Thinker permite que el asistente ejecute acciones (consultas a APIs, gestion de calendarios) mientras mantiene la conversacion hablada en curso.
- Evaluacion e investigacion en interaccion vocal full-duplex: el checkpoint INT8 de 5,68 GB reduce el consumo de memoria y facilita experimentos comparativos sobre politicas de turno de palabra en entornos de investigacion con una sola GPU.
- Prototipos de asistentes con system prompts personalizados: el control del estilo de habla y comportamiento conversacional permite adaptar el asistente a dominios especificos (educacion, soporte tecnico) sin reentrenar el modelo de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con driver compatible con CUDA 13 y sistema Linux x86-64; el Talker se ejecuta en GPU local incluso cuando el Thinker es alojado.
- VRAM estimada para el Talker: aproximadamente 8,35 GB de pesos en BF16 mas las cabezas y el codec; aproximadamente 5,68 GB en INT8, ya que solo se cuantizan las proyecciones del transformer compartido.
- El repositorio completo ocupa 14,5 GB en disco, incluyendo Talker BF16 e INT8, codec, codificador de hablante, tokenizador y GigaAM v4; los pesos adicionales del Thinker (Qwen) se descargan por separado via vLLM.
- Cabe en GPU consumer con al menos 10-12 GB de VRAM efectiva para el Talker BF16 (por ejemplo, RTX 3080 10 GB puede quedar al limite; RTX 4090 24 GB con holgura); la version INT8 reduce el piso a aproximadamente 8 GB.
- Opciones de despliegue documentadas: demo de navegador del repositorio de GitHub, ejemplos en Python para audio, video y tool calling; vLLM para el Thinker Qwen local; GigaChat u OpenRouter como Thinker alojado.
- Latencia y throughput: no disponibles. El modelo procesa audio en tramas de 80 ms, lo que fija la granularidad de interaccion, pero no se publican cifras de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| OMNIVIA (russian-omni-duplex) | Full-duplex voz + vision en ruso | no disponible | no disponible | other (russian-omni-duplex) | Disponible en HF (14,5 GB) |
| Moshi (Kyutai) | Full-duplex voz-multimodal | no disponible en la informacion disponible | no disponible | no disponible | no disponible |
| Ultravox (fixie-ai) | Voz a texto con LLM backbone | no disponible en la informacion disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo solo soporta ruso segun los metadatos del repositorio; no se documentan otras lenguas.
- La licencia es "other" con nombre russian-omni-duplex: es obligatorio revisar el archivo LICENSE en el repositorio para conocer los terminos exactos de uso comercial antes de desplegar en produccion.
- Requiere Linux x86-64 y GPU NVIDIA con driver CUDA 13; no hay soporte documentado para GPUs AMD ni para ejecucion en CPU.
- El Thinker por defecto puede delegarse a servicios externos (OpenRouter, GigaChat); el uso de estos servicios implica enviar transcripciones y potencialmente imagenes fuera del entorno local, con los consiguientes riesgos de privacidad y dependencia de terceros.
- La clonacion de voz a partir de una grabacion de referencia plantea riesgos de suplantacion de identidad y requiere consentimiento explicito del hablante en aplicaciones reales.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que el rendimiento cuantitativo frente a alternativas no puede evaluarse con cifras.
- No se documentan sesgos conocidos, datos de entrenamiento ni mecanismos de mitigacion de alucinacion; la calidad del reconocimiento depende de GigaAM v4 incluido en el repositorio.
- La variante INT8 cuantiza solo las proyecciones del transformer compartido del Talker, de modo que las cabezas de salida y el codec permanecen en BF16 y mantienen su huella de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/russian-omni-duplex
- Licencia: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/LICENSE
- Repositorio GitHub: https://github.com/ai-forever/russian-omni-duplex
- Informe tecnico arXiv: https://arxiv.org/abs/2612.45296
- Demo: https://mlrnd.ru/?technology=omnivia
- Checkpoint Talker BF16: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/talker/weights.ckpt
- Checkpoint Talker INT8: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/talker/weights-int8.pt
- Clasificador de vision: https://huggingface.co/ai-forever/russian-omni-duplex/tree/main/vision
- GigaAM v4 (reconocimiento de voz): https://huggingface.co/ai-sage/GigaAM-v4
