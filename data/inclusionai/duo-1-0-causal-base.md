# inclusionAI/Duo-1.0-causal-base

## Resumen

Duo-1.0-causal-base es un modelo del mundo multimodal de tipo full-duplex desarrollado por inclusionAI (equipo vinculado a Ant Group) para interacción audio-visual en tiempo real. No es un modelo de lenguaje al uso: se trata de un world model que genera y predice flujos conjuntos de vídeo y audio de forma causal, lo que permite mantener una conversación bidireccional continua con un interlocutor sintético. El repositorio contiene el bundle completo del modelo en su variante "causal base", es decir, los pesos base antes de posibles ajustes específicos de tarea.

El paquete integra varias piezas: los pesos de "Realization" (el generador audio-visual), un modelo de "Intent" con su adaptador, códecs de vídeo y audio, un reconocedor de voz y un alineador forzado. Esta composición refleja la arquitectura de un sistema completo de interacción, donde el modelo de intención interpreta la entrada del usuario y el modelo de realización sintetiza la respuesta audiovisual de forma causal, paso a paso.

Es relevante porque aborda el problema de la interacción full-duplex real (escuchar y generar simultáneamente), un régimen que los modelos de vídeo generativo convencionales no cubren. El repo ocupa 153,4 GB y se distribuye en formato PyTorch Distributed Checkpoint (DCP), con muestreador Euler de 50 pasos y flow shift 1.0 por defecto. Los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo causal multimodal (Realization + Intent + codecs); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch DCP) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP) |
| Tamano del repositorio | 153,4 GB |
| Muestreador por defecto | Euler, 50 pasos, flow shift 1,0 |
| Pipeline | any-to-any |
| Version | Duo 1.0, variante causal base |

## Arquitectura y entrenamiento

La informacion disponible describe Duo como un modelo del mundo multimodal full-duplex para interaccion audio-visual en tiempo real. El bundle empaqueta varios componentes diferenciados: los pesos de Realization (generador audiovisual), un modelo de Intent con adaptador, codecs de video y audio, un reconocedor de voz y un alineador forzado. La variante "causal-base" indica que el modelo opera de forma causal, condicionando cada paso generativo en el historial previo, lo que es coherente con un escenario de interaccion en streaming donde la respuesta debe producirse mientras el interlocutor sigue hablando.

Los pesos se inicializaron a partir de MiniMax H3 y se entrenaron posteriormente por el equipo de Duo. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna (transformer, MoE, hibrida) mas alla de la descripcion funcional como world model causal. El muestreador por defecto (Euler, 50 pasos, flow shift 1,0) sugiere un esquema de generacion basado en flow matching.

## Capacidades

- Generacion de video y audio conjuntos de forma causal, orientada a interaccion en tiempo real.
- Interaccion full-duplex: el modelo esta disenado para escuchar y generar simultaneamente, no en turnos estrictos.
- Modelado del mundo audiovisual: predice la evolucion del entorno y del interlocutor a partir del contexto.
- Reconocimiento de voz integrado mediante el recognizer incluido en el bundle.
- Alineacion forzada audio-texto mediante el forced aligner empaquetado.
- Modelo de Intent con adaptador para interpretar la intencion del usuario antes de la realizacion audiovisual.
- Pipeline any-to-any, lo que implica flexibilidad en las modalidades de entrada y salida (detalle exacto no disponible).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Avatares conversacionales en tiempo real: el caracter causal y full-duplex permite que el avatar responda mientras el usuario habla, sin esperar al final del turno, usando Realization para generar cara, voz y gestos de forma sincronizada.
- Demos interactivas de atencion al cliente: un agente audiovisual sintetico puede mantener una conversacion continua con contexto visual, adecuado para entornos de soporte donde la presencia visual mejora la experiencia.
- Investigacion en interaccion humano-maquina: el modelo sirve como banco de pruebas para estudiar protocolos full-duplex, latencia percibida y naturalidad en la alternancia de turnos.
- Generacion de contenido audiovisual condicionada: el pipeline any-to-any y los codecs incluidos permiten sintetizar clips con audio coherente a partir de entradas multimodales.
- Prototipado de asistentes embodied: al modelar el mundo audiovisual, puede integrarse en simuladores donde un agente debe reaccionar visual y sonoramente a su entorno.
- Transcripcion y alineacion de material audiovisual: el recognizer y el forced aligner empaquetados permiten construir pipelines de subtitulado o sincronizacion labial sobre video existente.
- Evaluacion de sistemas de dialogo multimodal: util como referencia para comparar latencia, coherencia audio-video y naturalidad frente a pipelines en cascada (ASR + LLM + TTS + generador de video).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 153,4 GB en DCP, por lo que la inferencia completa requiere un entorno multi-GPU de alta capacidad; no se especifica el minimo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del bundle, es razonable esperar GPUs de datacenter (A100/H100 o superiores), pero el autor no lo confirma.
- Cabe en GPU consumer: no disponible; el tamano del paquete hace improbable un despliegue monogpu en consumer sin conversion de formato.
- Opciones de despliegue: el autor remite al repositorio de GitHub (inclusionAI/Duo) para codigo, configuracion e instrucciones de integracion en runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El muestreador por defecto es Euler con 50 pasos y flow shift 1,0, lo que condiciona el coste por paso generativo, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, se puede situar frente a generadores audiovisuales y modelos de dialogo full-duplex, pero sin cifras verificables:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo-1.0-causal-base | World model audiovisual causal full-duplex | no disponible | no disponible | minimax-h3-community-license | Hugging Face, ModelScope, GitHub |
| Alternativas de generacion audiovisual | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de dialogo full-duplex | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es minimax-h3-community-license (license: other), no una licencia open source estandar; es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Los pesos derivan de MiniMax H3, por lo que pueden heredar restricciones y sesgos del modelo original.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad, latencia ni robustez.
- El formato DCP y el tamano de 153,4 GB complican el despliegue; se requiere conversion o infraestructura multi-GPU.
- Al ser un modelo generativo audiovisual, existe riesgo de sintetizar contenido falso o suplantaciones; debe usarse con salvaguardas y transparencia.
- No hay informacion sobre sesgos demograficos, alucinacion visual o limites de duracion de la interaccion.
- La variante "causal base" es un checkpoint base; puede requerir ajuste adicional para tareas de produccion concretas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Duo-1.0-causal-base
- Paper (arXiv): https://arxiv.org/abs/2611.15131
- Homepage: https://duo-v1.github.io/
- Coleccion de modelos: https://huggingface.co/collections/inclusionAI/duo-v1
- ModelScope: https://www.modelscope.cn/collections/inclusionAI/Duo-v1
- Codigo: https://github.com/inclusionAI/Duo
