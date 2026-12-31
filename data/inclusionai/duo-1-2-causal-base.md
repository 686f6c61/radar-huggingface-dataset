# inclusionAI/Duo-1.2-causal-base

## Resumen

Duo-1.2-causal-base es un modelo del mundo multimodal de tipo world model desarrollado por inclusionAI (Ant Group) para interaccion audio-visual en tiempo real en modo full-duplex. Resuelve el problema de generar respuestas audiovisuales reciprocas y sincronizadas, es decir, que el sistema pueda percibir y emitir video y audio de forma simultanea y causal, algo que los modelos generativos convencionales no abordan.

Se distribuye como un paquete completo de 223,2 GB que incluye pesos de realization (denominados Realization weights), un backbone compartido FL2VA, un modelo Intent v2.1.3 con adaptador Step16 y pesos C2 Full Step384, codecs de video y audio, un reconocedor de voz (speech recognizer) y un forzado alineador (forced aligner). Los pesos se empaquetan en formato PyTorch Distributed Checkpoint (DCP) y el sampler por defecto es Euler con 50 pasos y flow shift 1,0.

Su relevancia ahora radica en que propone un enfoque de world model reciproco para agentes conversacionales audiovisuales en tiempo real, con un arXiv asociado (2611.15131) y una coleccion de modelos en Hugging Face. La licencia es la MiniMax H3 Community License, y los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model multimodal causal full-duplex; backbone compartido FL2VA; modelo Intent v2.1.3 con adaptador Step16 y pesos C2 Full Step384 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP); repo con safetensors y diffusers como tags |

## Arquitectura y entrenamiento

La arquitectura se describe como un world model multimodal reciproco para interaccion full-duplex. El paquete incluye un backbone compartido denominado FL2VA en `realization/backbone/`, y un modulo de intencion (`intent_adapter/`) que empaqueta Intent v2.1.3 con su tokenizer, adaptador Step16, pesos C2 Full Step384 y un protocolo de serving. En tiempo de ejecucion, el runtime lee dicho protocolo para activar C2 en modo `clock_off`.

El modelo integra ademas codecs de video y audio, un reconocedor de voz y un forzado alineador, lo que indica que el pipeline completo cubre percepcion y generacion audiovisual. Los pesos fueron inicializados a partir de MiniMax H3 y entrenados posteriormente por el equipo de Duo. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El sampler por defecto es Euler con 50 pasos y flow shift 1,0, lo que sugiere un esquema de generacion basado en flow matching.

## Capacidades

- Generacion de video y audio de forma conjunta y causal (full-duplex).
- Interaccion audiovisual reciproca en tiempo real, con percepcion y emision simultaneas.
- Modelado de intencion mediante Intent v2.1.3 y adaptador Step16.
- Reconocimiento de voz integrado en el paquete (speech recognizer).
- Forzado alineador (forced aligner) para sincronizacion audio-texto.
- Codecs de video y de audio incluidos en el bundle.
- Modo de operacion `clock_off` para C2 segun el protocolo de serving.
- Capacidad de world model: prediccion de estados audiovisuales futuros.
- Soporte de tool calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking con etiquetas think: no disponible.

## Casos de uso

- Avatares conversacionales en tiempo real: el modelo puede generar video y audio sincronizados y responder de forma reciproca a la entrada del usuario, adecuado por su naturaleza full-duplex y su causalidad.
- Videollamadas asistidas por IA: integrar el modelo en un pipeline de comunicacion para producir respuestas audiovisuales naturales mientras se percibe la conversacion en curso.
- Generacion de contenido audiovisual interactivo: produccion de clips con audio y video coherentes mediante el sampler Euler de 50 pasos y los codecs incluidos.
- Sistemas de atencion al cliente con presencia visual: combinar el reconocedor de voz y el forzado alineador para transcribir y responder con una representacion audiovisual generada.
- Investigacion en world models: uso del backbone FL2VA y del modelo Intent como base para experimentos de prediccion de estados multimodales y evaluacion de interaccion causal.
- Prototipado de agentes multimodales: emplear el adaptador Step16 y los pesos C2 Full Step384 para activar modos de control (`clock_off`) en entornos de simulacion.
- Sincronizacion y alineacion audiovisual: aprovechar el forzado alineador y los codecs para tareas de post-procesado de video y audio en pipelines de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 223,2 GB, lo que implica que la carga completa en precision nativa requiere hardware de centro de datos; no se especifican cuantizaciones.
- GPU recomendadas: no disponible. Por el tamano del bundle, se requiere hardware de clase centro de datos (A100/H100 o superiores) para cargar el paquete completo.
- Cabe en consumer GPU: no disponible; el tamano de 223,2 GB hace inviable la carga completa en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion, que no se documenta.
- Opciones de despliegue: runtime propio de Duo (repositorio inclusionAI/Duo) con preparacion mediante `--model-root` y `--realization-dcp`; vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo-1.2-causal-base | no disponible | no disponible | no disponible | minimax-h3-community-license | Hugging Face, ModelScope, GitHub |
| MiniMax H3 (modelo base de inicializacion) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de world models audiovisuales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo generativo de video y audio, existe riesgo inherente de contenido no fiel a la entrada, pero no se documenta en la model card.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles en la informacion.
- Restricciones de licencia: la licencia es la MiniMax H3 Community License (license: other). Los pesos se inicializaron desde MiniMax H3 y se entrenaron posteriormente; es necesario revisar `LICENSE` y `NOTICE` del repositorio para conocer los terminos aplicables al uso comercial.
- Caveats para produccion: el paquete es un bundle completo de 223,2 GB que incluye codecs, reconocedor de voz, forzado alineador y adaptadores; el despliegue requiere el runtime de Duo y el formato PyTorch Distributed Checkpoint (DCP), no siendo directamente compatible con formatos estandar como GGUF.
- El modo C2 depende de la activacion `clock_off` leida desde el protocolo de serving; cambios en el runtime pueden afectar al comportamiento.
- No se documentan parametros totales, contexto ni cuantizaciones, lo que dificulta la planificacion de recursos.

## Enlaces

- [Hugging Face: inclusionAI/Duo-1.2-causal-base](https://huggingface.co/inclusionAI/Duo-1.2-causal-base)
- [arXiv: 2611.15131](https://arxiv.org/abs/2611.15131)
- [Homepage del proyecto Duo](https://duo-v1.github.io/)
- [Coleccion de modelos en Hugging Face](https://huggingface.co/collections/inclusionAI/duo-v1)
- [ModelScope: coleccion Duo-v1](https://www.modelscope.cn/collections/inclusionAI/Duo-v1)
- [Repositorio de codigo en GitHub](https://github.com/inclusionAI/Duo)
