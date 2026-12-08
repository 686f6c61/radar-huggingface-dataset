# azrouisghi/azrou-modeles

## Resumen

Azrou-modeles es un repositorio de modelos empaquetados para la aplicacion movil Azrou Voix, un asistente de voz en frances que funciona integramente en el dispositivo, sin conexion a la nube. Lo publica el usuario azrouisghi en Hugging Face y agrupa varios artefactos heterogeneos: un modelo de lenguaje para seleccion de acciones, dos motores de reconocimiento de voz (STT) y cuatro voces sinteticas (TTS). No se trata de un unico modelo entrenado desde cero, sino de una coleccion de componentes derivados de terceros y adaptados para inferencia local en telefono.

El componente central es `azrou-agent-qwen3-0.6b-q8_0.gguf`, un Qwen3-0.6B afinado con LoRA sobre frases en frances para emitir acciones en formato compacto `action;cle=valeur`. El modelo base tiene 596.049.920 parametros y se distribuye cuantizado en Q8_0 dentro de un fichero GGUF. El resto del repositorio son binarios de sherpa-onnx y Piper para STT y TTS, con licencias dispares (Apache 2.0, MIT, OpenRAIL-M, CC BY-SA 4.0 y AGPL 3.0).

Su relevancia es acotada pero concreta: ilustra un patron de despliegue on-device para asistentes de voz en los que la privacidad es requisito (ningun dato sale del telefono) y el modelo de lenguaje solo propone acciones que la aplicacion valida antes de ejecutar. No es un modelo de proposito general ni compite en benchmarks abiertos; es infraestructura de producto empaquetada como artefacto descargable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) para el agente; Zipformer streaming (sherpa-onnx) para STT; VITS/Piper y Supertonic para TTS |
| Parametros totales | 596.049.920 (modelo de lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en el agente (GGUF); int8 en los componentes STT y TTS |
| Idiomas soportados | fr (frances) |
| Licencia | other (agregada); componentes individuales: Apache 2.0, MIT, OpenRAIL-M, CC BY-SA 4.0, AGPL 3.0 |
| Formato de pesos | GGUF (agente), tar.bz2 con binarios ONNX (STT y TTS) |

## Arquitectura y entrenamiento

El agente se construye sobre Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 0,6 mil millones de parametros, afinado mediante LoRA sobre un conjunto de frases en frances. El objetivo del ajuste no es la generacion libre de texto, sino la clasificacion estructurada: dada una frase del usuario, el modelo emite una accion en el formato compacto `action;cle=valeur`. La model card indica explicitamente que el agente solo propone la accion y que la aplicacion la verifica antes de actuar; el modelo nunca redacta la respuesta final a la persona. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Los componentes de voz no son transformers generativos: el STT es un zipformer en streaming de sherpa-onnx (variante fr 2023-04-14 de k2-fsa), y el TTS combina Supertonic 3 (via sherpa-onnx) con varias voces Piper (fr_FR-upmc-medium, fr_FR-tom-medium, fr_FR-tjiho-model2). Todos los binarios de voz se distribuyen en int8. La innovacion practica del paquete es el empaquetado on-device: todo corre en el telefono sin conexion, y cada archivo conserva la licencia y la ficha de su modelo de origen.

## Capacidades

- Seleccion de acciones conversacionales: dado un enunciado en frances, emite una accion estructurada en formato `action;cle=valeur` que la aplicacion interpreta y valida.
- Reconocimiento de voz continuo en frances mediante zipformer streaming (encodeador y joiner en int8).
- Sintesis de voz en frances con varias voces (Supertonic 3, Piper upmc, tom y tjiho).
- Ejecucion completamente on-device y sin conexion, orientada a privacidad.
- No realiza generacion de texto libre ni redaccion de respuestas al usuario.
- Soporte de tool calling: no disponible como capacidad general; el mecanismo de acciones es un sustituto acotado y validado por la app.
- Capacidades multilingues: solo frances.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio como entrada multimodal del LLM: no disponible (el audio se gestiona con componentes STT separados).

## Casos de uso

- Asistente de voz movil sin conexion: el paquete permite montar un asistente que escucha (STT), decide una accion (agente Qwen3-0.6B) y responde con voz (TTS) sin enviar audio ni texto a servidores externos.
- Seleccion de comandos por voz en aplicaciones de accesibilidad: el agente traduce una frase en frances a una accion estructurada que la app valida, lo que reduce el riesgo de ejecutar comandos erroneos.
- Dictado y transcripcion en frances en tiempo real: el zipformer streaming de sherpa-onnx permite transcripcion continua con baja latencia sobre audio capturado en el dispositivo.
- Interfaces de voz para entornos con conectividad intermitente o nula: al no requerir red, el paquete es adecuado para uso en campo, transporte o zonas rurales.
- Prototipado de asistentes de voz privados: util para equipos que necesitan un pipeline STT + agente + TTS completo y con licencias conocidas por componente.
- Lectura de contenido en voz alta: las voces Piper y Supertonic permiten sintetizar texto en frances con distintas voces y estilos para aplicaciones de lectura.
- Investigacion sobre agentes de accion compactos: el agente Qwen3-0.6B afinado con LoRA sirve como caso de estudio de como un modelo pequeno puede emitir acciones validadas por el cliente en lugar de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el agente: el fichero Q8_0 de un modelo de 0,6 mil millones de parametros ocupa del orden de 0,6-0,7 GB; la inferencia cabe holgadamente en memoria unificada de moviles modernos.
- GPU recomendadas: no aplica para el caso de uso principal (movil); en escritorio puede ejecutarse en CPU y en GPUs consumer como RTX 3060 o superiores sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, y en CPU.
- Opciones de despliegue: llama.cpp / Ollama para el GGUF del agente; sherpa-onnx para STT y TTS; no se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Azrou-modeles (agente) | 596 M | no disponible | other (componente Apache 2.0) | Acciones estructuradas on-device en frances |
| Qwen3-0.6B base | 596 M | no disponible | Apache 2.0 | LLM generalista |
| Whisper (variantes pequenas) | 39 M - 244 M | no aplica | MIT / Apache 2.0 | STT multilingue |
| Piper (voces fr) | no disponible | no aplica | AGPL / CC BY-SA segun voz | TTS local |

La comparativa directa es limitada porque Azrou-modeles no es un modelo unico sino un paquete de componentes con proposito de producto. Frente a Qwen3-0.6B base, la diferencia es el ajuste LoRA para emitir acciones y el empaquetado Q8_0; frente a Whisper, el STT es streaming y especifico de frances; frente a otras voces Piper, el paquete agrega varias con licencias distintas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar afinado solo con frases en frances, el comportamiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: el agente puede proponer acciones invalidas o mal formadas; la model card exige que la aplicacion valide la accion antes de ejecutarla.
- Limitaciones de contexto e idioma: solo frances; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia agregada es "other" y los componentes tienen licencias incompatibles entre si para uso comercial (Apache 2.0, MIT, OpenRAIL-M, CC BY-SA 4.0 y AGPL 3.0). El uso comercial del paquete completo requiere revisar cada componente; las voces Piper tom y tjiho estan bajo AGPL 3.0, lo que impone obligaciones de copyleft.
- El agente no redacta respuestas al usuario; no debe emplearse como generador de texto conversacional.
- El STT y el TTS son binarios precompilados para sherpa-onnx; la portabilidad a otras plataformas depende de ese runtime.
- El repositorio tiene un numero muy bajo de descargas (35) y ningun "like", sin senales de validacion por parte de la comunidad.
- Fecha de creacion y actualizacion en 2026, posteriores a la mayoria de los datos de referencia; conviene verificar la vigencia de los modelos base citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azrouisghi/azrou-modeles
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Piper (voces fr): https://github.com/rhasspy/piper
- Modelo de voz Tjiho: https://github.com/tjiho/French-tts-model-piper
- espeak-ng (datos de pronunciacion): https://github.com/espeak-ng/espeak-ng
- Supertonic 3 (Supertone): no disponible como enlace en la informacion proporcionada
- Qwen3-0.6B: no disponible como enlace en la informacion proporcionada
