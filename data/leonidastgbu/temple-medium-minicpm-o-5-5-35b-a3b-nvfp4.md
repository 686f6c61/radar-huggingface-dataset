# LeonidasTGBU/Temple-Medium-MiniCPM-o-5.5-35B-A3B-NVFP4

## Resumen

Temple-Medium-MiniCPM-o-5.5-35B-A3B-NVFP4 es una redistribución en formato NVFP4 del modelo MiniCPM-o 5.5, publicado por el usuario LeonidasTGBU en Hugging Face. El modelo base, desarrollado por OpenBMB, es un agente omni-modal nativo de duplexo completo construido sobre una arquitectura MoE de tipo 35B-A3B: 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El repositorio declara 21.677.672.818 parámetros en los metadatos del Hub, lo que sugiere una cuantización de 8 bits sobre los pesos publicados.

El propósito de esta versión concreta es ofrecer los pesos ya cuantizados en NVFP4 (8 bits) para ejecutar inferencia con menor huella de memoria respecto al checkpoint original. La model card destaca la capacidad de procesamiento continuo de vídeo y audio en directo mientras el modelo habla, razona y ejecuta herramientas sobre una línea temporal unificada, así como la integración con entornos de escritorio y agentes de programación externos.

Su relevancia actual radica en que el modelo base se presenta como SOTA de código abierto en modelos omni-modales por debajo de 100.000 millones de parámetros en los benchmarks de duplexo completo, con soporte de despliegue en vLLM, llama.cpp, SGLang-Omni y adaptaciones a hardware variado (Huawei Ascend, Intel, MetaX, Houmo AI). La licencia Apache 2.0 facilita el uso comercial, aunque la redistribución no oficial y la cuantización personalizada exigen validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (minicpm-o / minicpm-v), pipeline any-to-any |
| Parámetros totales | 35B-A3B según la model card; 21.677.672.818 según los metadatos del Hub |
| Parámetros activos | 3B (aproximadamente, según la denominación 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 con etiqueta 8-bit; no se detallan otros formatos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |
| Tamaño del repositorio | 25,0 GB |
| Idiomas de la modelo card | Inglés y chino |
| Fecha de creación | 30 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) de tipo 35B-A3B dentro de la familia MiniCPM-o, que integra codificadores visuales y de audio junto con un decodificador de lenguaje. La model card describe un flujo omni-modal (Omni-Flow) extendido a un flujo de agente con herramientas (OmniAgent-Flow) mediante multiplexación por división de tiempo (TDM), que intercala percepción continua de vídeo y audio, generación de habla, razonamiento de longitud variable y ejecución de herramientas en una única línea temporal.

Se menciona también LES 2.0 (Lookahead Expert Scheduling 2.0), una técnica de planificación de expertos con anticipación entre capas que se extiende desde la decodificación hasta la fase de prefill, reduciendo la memoria en un 82 % (de 42,4 GiB a 7,58 GiB) y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni la existencia de fases de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y comprensión visual y auditiva en un modelo único.
- Procesamiento any-to-any: entrada de vídeo y audio en directo con salida de texto y habla.
- Duplexo completo nativo: percibe y responde simultáneamente, con gestión de interrupciones del usuario (barge-in).
- Llamada a herramientas (tool calling) nativa de tipo omni-modal integrada en el flujo de tiempo real.
- Modo agente con razonamiento multi-paso y ejecución de acciones mientras continúa percibiendo la escena.
- Interacción personalizable mediante DuFlex, con control de percepción en tiempo real, turnos de palabra y políticas de acción.
- Ejecución paralela de agentes en primer plano (conversación de baja latencia) y en segundo plano (tareas de largo horizonte con Codex o Claude Code).
- Capacidades multilingües limitadas a inglés y chino.
- Acepta contextos multimodales configurables mediante esquemas de herramientas y prompts de comportamiento.

## Casos de uso

- Asistencia en vivo con vídeo y audio: el modelo puede monitorizar un flujo de cámara y micrófono, describir objetos o situaciones y responder verbalmente sin bloquear la conversación, gestionando interrupciones del usuario en tiempo real.
- Centros de atención con agentes de voz: sirve para gestionar conversaciones de voz de baja latencia con percepción de audio continuo y capacidad de interrumpir la respuesta, adecuado en escenarios de atención al cliente donde la latencia P95 de decisión es crítica.
- Automatización de escritorio con agentes externos: mediante CPM-o Desktop, el modelo puede despachar tareas a Codex o Claude Code en segundo plano mientras mantiene una conversación activa con el usuario.
- Análisis de vídeo industrial o de seguridad: el modelo puede procesar flujos de vídeo continuos y emitir alertas o describir cambios de escena sin detener el flujo perceptivo.
- Agentes de accesibilidad: interacción por voz y visión para usuarios con discapacidad visual, con respuesta hablada y detectando el contexto del entorno en directo.
- Prototipado de interfaces duplex con DuFlex: permite definir mediante configuración qué escucha el modelo, cuándo habla proactivamente y si la salida es habla o UI estructurada, sin construir máquinas de estado externas.

## Benchmarks y rendimiento

La model card incluye los siguientes resultados declarados por el autor del modelo base:

| Benchmark | MiniCPM-o 5.5 | Comparativa citada |
|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible |
| FDB v1.5 | 86,4 | no disponible |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |
| Comparación bajo 100B | SOTA | Doubao-Seed-Realtime-1.0: 61,5; GPT-Live-1: 80,1 |

Además, la model card indica que el modelo mantiene capacidades generales de visión-lenguaje y razonamiento, pero las tablas detalladas de benchmarks de visión y lenguaje se presentan como imágenes en el repositorio de GitHub y no se han transcrito en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 25,0 GB en disco; la cuantización NVFP4 con etiqueta 8-bit reduce la huella respecto al checkpoint en float16, pero no se publica una cifra concreta de VRAM para inferencia.
- GPU recomendadas: no se especifican GPU concretas en la información disponible.
- Consumer GPU: la model card menciona ejecución en tiempo real en un iPad con chip M4 mediante optimizaciones de memoria y cuantización, pero no detalla requisitos para GPU de consumo como RTX 4090.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni, y transformada con transformers y custom_code.
- Latencia y throughput: la página cita una latencia P95 de decisión por fotograma de 0,88 s con LES 2.0 sobre hardware de dispositivo, frente a 2,28 s sin la optimización. No se publican cifras de throughput de tokens por segundo.
- Hardware alternativo: adaptaciones oficiales para Huawei Ascend, Intel, MetaX y Houmo AI, con soporte multicón via FlagOS (FlagRelease).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o 5.5 (base, OpenBMB) | 35B-A3B | No disponible | Apache 2.0 (según la model card) | Hugging Face, ModelBest |
| Temple-Medium-MiniCPM-o-5.5-35B-A3B-NVFP4 (esta versión) | 21.677.672.818 (metadatos Hub) | No disponible | Apache 2.0 | Hugging Face (LeonidasTGBU) |
| Doubao-Seed-Realtime-1.0 | No disponible | No disponible | Propietaria | API comercial |
| Gemini 4 Live | No disponible | No disponible | Propietaria | API comercial |

No hay en la información disponible tablas comparativas con alternativas de código abierto de la misma categoría para contrastar parámetros, contexto y rendimiento con detalle.

## Limitaciones y advertencias

- La versión NVFP4 es una redistribución no oficial de LeonidasTGBU; no está claro que el autor original la haya publicado ni validado, por lo que su calidad numérica frente al modelo base debe verificarse antes de producción.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está documentado.
- No se publican datos sobre longitud de contexto ni sobre degradación en contextos largos.
- Los benchmarks de visión y lenguaje se presentan como imágenes en el repositorio, sin transcripción disponible en la información proporcionada.
- Al ser un modelo de agente con tool calling y ejecución en tiempo real, existe riesgo de alucinación de acciones o de malinterpretar el estado del entorno; se recomienda supervisión y límites estrictos en las herramientas expuestas.
- Las comparativas SOTA citadas provienen de la model card del autor original y no están verificadas de forma independiente.
- La cuantización NVFP4 requiere hardware compatible con ese formato; no se detalla compatibilidad con GPU concretas.
- En producción en tiempo real, la latencia de decisión por fotograma de 0,88 s puede ser insuficiente para escenarios críticos donde se espera respuesta instantánea.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-MiniCPM-o-5.5-35B-A3B-NVFP4
- Repositorio MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground chino: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API china: https://platform.modelbest.cn/console/docs/api/o5_5
- Model card en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- Papers citados en los tags: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800
