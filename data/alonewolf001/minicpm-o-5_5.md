# alonewolf001/MiniCPM-o-5_5

## Resumen

MiniCPM-o 5.5 es un modelo multimodal omnímodo ("any-to-any") desarrollado por OpenBMB, distribuido en Hugging Face a través del repositorio del usuario alonewolf001. Se presenta como el primer modelo agente omni-modal nativo de duplex completo (*full-duplex*): procesa de forma continua flujos de vídeo y audio en directo mientras habla, razona y ejecuta acciones de manera concurrente. Está construido sobre una arquitectura MoE de 35B de parámetros totales con 3B activos (35B-A3B).

El modelo resuelve el problema de la interacción en tiempo real con agentes que deben percibir el entorno, mantener una conversación hablada y llamar a herramientas sin bloquearse mutuamente. Su innovación principal es OmniAgent-Flow, que emplea multiplexación por división temporal (TDM) para intercalar percepción, generación de habla, razonamiento de longitud variable y ejecución de herramientas sobre una única línea temporal. El autor declara que alcanza SOTA entre modelos omni-modales de menos de 100B de parámetros.

Es relevante ahora porque combina inferencia MoE de baja latencia en dispositivo (Lookahead Expert Scheduling 2.0) con un ecosistema de despliegue amplio (vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni) y adaptaciones de día cero a aceleradores Ascend, Intel, MetaX y Houmo AI. El repositorio ocupa 73,2 GB y los metadatos del Hub indican 35.944.829.138 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B) multimodal omni-modal con duplex completo; transformer con codificadores de visión y audio (detalle de bloques no disponible) |
| Parametros totales | 35.944.829.138 (según metadatos del Hub) |
| Parametros activos | 3B (nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona optimizaciones de cuantización y memoria en dispositivo, sin detallar formatos) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (tags del Hub); también GGUF vía llama.cpp-omni según la model card |
| Pipeline | any-to-any |
| Librería | transformers (con custom_code) |
| Tamaño del repositorio | 73,2 GB |
| Modalidades | texto, imagen, vídeo y audio (entrada); texto, habla y salida estructurada (salida) |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 se basa en una arquitectura MoE con 35B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso equivalente. El modelo es omni-modal: incorpora percepción de vídeo, audio y texto y generación de habla en un mismo espacio de interacción. La novedad de arquitectura es OmniAgent-Flow, una extensión de Omni-Flow basada en multiplexación por división temporal (TDM) que intercala en una única línea temporal la percepción continua de vídeo y audio, la generación de habla, el razonamiento de longitud variable y la ejecución de herramientas. Esto permite que el modelo siga percibiendo y conversando mientras las herramientas se ejecutan, adaptándose a interrupciones del usuario (*barge-in*) y cambios de intención en tiempo real.

En el plano de eficiencia, Lookahead Expert Scheduling 2.0 (LES 2.0) extiende la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill. Según la model card, esto reduce la huella de memoria un 82% (de 42,4 GiB a 7,58 GiB) y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, habilitando interacción full-duplex local en un M4 iPad. No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Tampoco se detalla la configuración de atención (ventana, decodificación especulativa, etc.).

## Capacidades

- Percepción continua de vídeo y audio en tiempo real, con generación concurrente de habla.
- Generación de texto y razonamiento de longitud variable.
- Comprensión omni-modal (audio, vídeo, imagen, texto) y salida any-to-any.
- Llamada a herramientas nativa en modo full-duplex (OmniAgent-Flow): ejecución de herramientas sin bloquear la percepción ni la conversación.
- Soporte de agentes con ejecución en primer plano y en segundo plano (CPM-o Desktop, AgentBus, memoria compartida), con integración de agentes externos como Codex y Claude Code.
- Interacción configurable mediante DuFlex: definición de qué vigila el modelo, cuándo habla de forma proactiva o actúa en silencio y si la salida se renderiza como habla o como interfaz estructurada.
- Capacidades multilingües limitadas a inglés y chino.
- Gestión de interrupciones del usuario y cambios de intención en tiempo real.

## Casos de uso

- Asistente de atención al cliente por voz y vídeo: el modelo mantiene una conversación hablada en full-duplex mientras percibe la escena del usuario y consulta el sistema de tickets mediante tool calling sin cortar el audio.
- Agente de escritorio con ejecución en segundo plano: con CPM-o Desktop y AgentBus, el modelo atiende la conversación en primer plano y delega tareas largas a agentes como Codex o Claude Code, cancelando o actualizando tareas sin bloquear la interacción.
- Guía en directo por vídeo: en industrias de campo (mantenimiento, montaje), el modelo observa el flujo de vídeo y da instrucciones habladas mientras llama a herramientas que consultan manuales o registran incidencias.
- Interacción en dispositivo con baja latencia: con LES 2.0 y cuantización en dispositivo, el modelo puede ejecutarse localmente (la model card cita un M4 iPad) para aplicaciones privadas donde no se puede enviar audio o vídeo a la nube.
- Automatización de reuniones y llamadas: transcripción y comprensión de audio en streaming, generación de respuestas habladas y extracción de acciones estructuradas en paralelo.
- Robots e interfaces físicas: como interfaz natural de un robot o kiosco, con percepción de vídeo/audio y control de actuadores vía tool calling, ajustándose a interrupciones del usuario.
- Prototipado de agentes full-duplex configurables: usando DuFlex, los desarrolladores definen políticas de turno y esquemas de herramientas sin construir máquinas de estado externas, útil para prototipar asistentes de voz proactivos.

## Benchmarks y rendimiento

La model card reporta resultados de interacción full-duplex y agentes:

| Benchmark | MiniCPM-o 5.5 | Comparativa citada | Nota |
|---|---|---|---|
| Omni-StreamingEval | 76,6 | no disponible | SOTA declarado en <100B |
| FDB v1.5 | 86,4 | GPT-Live-1: 80,1; Doubao-Seed-Realtime-1.0: 61,5 | Según la model card |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 | Según la model card |

Los resultados de comprensión visión-lenguaje, lenguaje y omni-modal se presentan en la model card únicamente como tablas e imágenes enlazadas (simplex_table_1.png y simplex_table_2.png), sin cifras textuales accesibles en la información disponible. Por tanto, no se reproducen números de MMLU, HumanEval ni GSM8K: **no disponibles**.

## Requisitos de hardware

- VRAM estimada en precisión completa (35B en BF16/FP16): aproximadamente 70 GB de pesos, más overhead de activaciones y KV cache; no cabe en GPU de consumo.
- La model card cita una huella de memoria en dispositivo de 7,58 GiB tras las optimizaciones de LES 2.0 (partiendo de 42,4 GiB), lo que indica que con cuantización y optimizaciones puede ejecutarse en hardware modesto, incluido un M4 iPad.
- GPUs de centro de datos recomendadas: no disponibles en la información; por tamaño, A100/H100 de 80 GB permiten inferencia en precisión completa.
- GPU de consumo: no disponible confirmación de qué modelos concretos soporta; con cuantización de 4 bits, los 35B MoE serían candidatos para RTX 4090 (24 GB) a nivel teórico, pero no está verificado en la información.
- Despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp, llama.cpp-omni, ONNX; formatos safetensors y GGUF.
- Aceleradores: adaptaciones día cero para Huawei Ascend, Intel, MetaX y Houmo AI; soporte multichip vía FlagOS (FlagRelease).
- Latencia: P95 de decisión a nivel de fotograma de 0,88 s (down from 2,28 s) según la model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35B-A3B MoE | no disponible | Sí (nativo) | Apache 2.0 | Hugging Face, vLLM/SGLang/llama.cpp |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | Sí | propietaria (no disponible confirmación) | API (comparativa citada en model card) |
| GPT-Live-1 | no disponible | no disponible | Sí | propietaria | API (comparativa citada en model card) |
| Gemini 4 Live | no disponible | no disponible | Sí | propietaria | API (comparativa citada en model card) |

Los tres modelos propietarios aparecen únicamente como referencia en los benchmarks FDB de la model card; no se dispone de sus parámetros, contexto ni licencias. Otros modelos omni-modales abiertos comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el español no está soportado oficialmente.
- El repositorio pertenece al usuario alonewolf001 (0 descargas, 1 like en el momento de la consulta); el origen "OpenBMB" se deduce de la model card copiada, pero la republicación levanta dudas sobre integridad y trazabilidad de los pesos.
- Tamaño del repositorio de 73,2 GB, que implica una descarga pesada y requisitos de almacenamiento significativos.
- La model card contiene marcados de código propios de la documentación original (tags, badges); parte del contenido multimodal de evaluación solo está en imágenes, sin cifras textuales verificables.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles; por el entrenamiento en inglés y chino, es esperable sesgo lingüístico y cultural en esos idiomas.
- Las capacidades full-duplex y de agentes dependen de un harness (DuFlex, CPM-o Desktop, AgentBus) y de esquemas de herramientas bien definidos; no se garantiza su comportamiento sin esa infraestructura.
- Los números de SOTA declarados provienen de la propia model card y no se han verificado externamente.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar la cadena de autoría dado que el repositorio es un espejo de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/MiniCPM-o-5_5
- GitHub del proyecto: https://github.com/OpenBMB/MiniCPM-o
- Blog: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Papers citados en tags: arXiv:2604.27393, arXiv:2509.18154, arXiv:2408.01800
