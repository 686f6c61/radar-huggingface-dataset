# FnvmEcZ/MiniCPM-o-5_5

## Resumen
MiniCPM-o 5.5 es un modelo multimodal ómnium ("any-to-any") desarrollado por el equipo OpenBMB (y publicado en el Hub bajo el espacio de usuario FnvmEcZ), presentado como el primer agente ómnium nativo de interacción full-duplex. Se construye sobre una arquitectura MoE de tipo 35B-A3B: según los metadatos del Hub, el checkpoint suma 35.944.829.138 parámetros, aunque la model card indica que solo una fracción muy pequeña (3B, en la nomenclatura "A3B") está activa por token. El modelo combina percepción continua de vídeo y audio, generación de voz, razonamiento de longitud variable y uso de herramientas sobre una línea temporal unificada mediante multiplexación por división de tiempo (TDM).

El problema que resuelve es la interacción en tiempo real con agentes que deben percibir mientras hablan y actúan: en lugar de alternar entre escucha, razonamiento y acción, el modelo procesa flujos vivos de audio/vídeo, responde con voz y ejecuta herramientas de forma continua, adaptándose a interrupciones del usuario. Resulta relevante ahora porque desplaza la conversación full-duplex hacia un agente autónomo ("OmniAgent-Flow") y porque sus optimizaciones de inferencia reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión por fotograma de 2,28 s a 0,88 s, lo que permite interacción local en tiempo real en dispositivos como el iPad M4.

El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y ONNX, pipeline `any-to-any` y librería `transformers` (con `custom_code`), y soporta explícitamente los idiomas inglés y chino.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal ómnium con inferencia full-duplex y planificación de expertos con lookahead (LES 2.0); familia MiniCPM-o |
| Parámetros totales | 35.944.829.138 (según metadatos del Hub) |
| Parámetros activos | 3B (nomenclatura "35B-A3B"; valor no desglosado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona optimizaciones de cuantización y ahorro de memoria, sin detallar formatos) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (según tags del Hub) |

## Arquitectura y entrenamiento
MiniCPM-o 5.5 emplea una arquitectura de mezcla de expertos (MoE) de gran escala con 35.944.829.138 parámetros totales y una fracción activa de 3B por token. La model card describe una extensión de su paradigma Omni-Flow hacia OmniAgent-Flow, en la que percepción continua de vídeo y audio, generación de habla, razonamiento de longitud variable y ejecución de herramientas se intercalan sobre una única línea temporal mediante multiplexación por división de tiempo (TDM). Este diseño permite que el modelo siga percibiendo la escena y conversando mientras se ejecutan herramientas, adaptándose dinámicamente a interrupciones ("barge-in") y cambios de intención del usuario.

En el plano de la eficiencia, incorpora "Lookahead Expert Scheduling 2.0" (LES 2.0), que amplía la planificación anticipada de expertos entre capas desde la decodificación hasta la fase de prefill. La model card indica que, junto con optimizaciones de memoria y cuantización para dispositivo, esto reduce la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s, habilitando interacción full-duplex local en un iPad M4. También se menciona el paradigma DuFlex, que hace dirigibles mediante un harness ligero las políticas de percepción en tiempo real, toma de turnos y acción (sin orquestación externa de máquinas de estado), y CPM-o Desktop, que desacopla la interacción full-duplex de baja latencia de la ejecución asíncrona en segundo plano mediante AgentBus y memoria compartida. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades
- Percepción continua de vídeo y audio en flujos en directo, con procesamiento simultáneo mientras el modelo habla o ejecuta acciones.
- Generación de voz (habla) integrada en la interacción full-duplex.
- Razonamiento de longitud variable y ejecución de herramientas sobre la misma línea temporal que la percepción.
- Llamada a herramientas nativa (tool calling) en modo ómnium y full-duplex ("OmniAgent-Flow").
- Interacción full-duplex con adaptación a interrupciones del usuario y cambios de intención en tiempo real.
- Comprensión multimodal ómnium (audio y vídeo) y capacidades de visión-lenguaje.
- Soporte multilingüe declarado para inglés y chino.
- Paradigma DuFlex para configurar qué monitoriza el modelo, cuándo habla de forma proactiva o actúa en silencio y si la salida se renderiza como voz o como UI estructurada.
- Ejecución paralela de agentes en primer y segundo plano (CPM-o Desktop) con integración de agentes externos de código y trabajo como Codex y Claude Code.
- Decodificación/planificación eficiente con LES 2.0 para inferencia MoE de baja latencia en dispositivo.

## Casos de uso
- Asistencia en vivo con vídeo y voz: el modelo percibe un flujo de cámara y audio mientras conversa y responde por voz, adaptándose a interrupciones, adecuado para soporte remoto o guiado en tiempo real gracias a su naturaleza full-duplex.
- Agente de escritorio con tareas en segundo plano: mediante CPM-o Desktop y AgentBus, el modelo mantiene una conversación de baja latencia en primer plano mientras despacha, actualiza o cancela tareas asíncronas de agentes como Codex o Claude Code.
- Automatización de atención al cliente omnicanal: combinando percepción de audio/vídeo y tool calling, el modelo puede atender llamadas o videollamadas y ejecutar acciones (consultas, cambios de estado) sin bloquear la conversación.
- Interfaces de accesibilidad en dispositivo: con la reducción de memoria del 82 % y latencia P95 de 0,88 s, puede ejecutarse localmente en hardware como un iPad M4 para asistencia por voz y visión en tiempo real.
- Agentes robóticos o de vigilancia con percepción continua: el modelo monitoriza flujos de vídeo/audio y decide cuándo actuar o hablar de forma proactiva mediante políticas DuFlex configurables.
- Orquestación de herramientas en pipelines de agentes: su tool calling nativo con razonamiento variable permite integrarlo en flujos que requieren alternar percepción, decisión y ejecución de herramientas.
- Evaluación y prototipado de interacción full-duplex: los entornos de playground y API de ModelBest permiten probar escenarios de conversación en tiempo real con agentes multimodales.

## Benchmarks y rendimiento
La model card reporta resultados en métricas de interacción full-duplex y agentes. Los datos disponibles son:

| Benchmark | MiniCPM-o 5.5 | Comparativa citada |
|---|---|---|
| Omni-StreamingEval | 76.6 | — |
| FDB v1.5 | 86.4 | GPT-Live-1: 80.1 |
| FDB v3 | 60.0 | Gemini 4 Live: 59.0 |
| (comparativa adicional) | — | Doubao-Seed-Realtime-1.0: 61.5 |

La model card afirma alcanzar SOTA entre modelos ómnium de menos de 100B parámetros en estas métricas, y menciona que mantiene capacidades de visión-lenguaje y razonamiento general. No se han publicado en la información disponible resultados numéricos de benchmarks clásicos (MMLU, HumanEval, GSM8K, etc.); las tablas de evaluación de visión-lenguaje, lenguaje y comprensión ómnium se enlazan como imágenes en el repositorio, sin valores textuales extraíbles.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa; la model card indica una huella de memoria de 7,58 GiB tras optimizaciones (frente a 42,4 GiB sin ellas) para el escenario de inferencia local full-duplex en dispositivo.
- GPU recomendadas: no se especifican modelos concretos; se mencionan adaptaciones de hardware para Huawei Ascend, Intel, MetaX y Houmo AI, además de soporte multichip vía FlagOS (FlagRelease).
- Cabe en GPU de consumo: no disponible como dato explícito; la model card destaca ejecución en dispositivo (iPad M4) con las optimizaciones de memoria y cuantización.
- Opciones de despliegue: vLLM, vLLM-Omni, SGLang-Omni, llama.cpp y llama.cpp-omni; también `transformers` (con `custom_code`) según los tags del Hub.
- Latencia y throughput estimados: latencia P95 de decisión a nivel de fotograma de 0,88 s (frente a 2,28 s antes de LES 2.0); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 | 35,9B totales / 3B activos (MoE) | no disponible | Omni-StreamingEval 76.6; FDB v1.5 86.4; FDB v3 60.0 | Apache-2.0 | Hugging Face (FnvmEcZ/MiniCPM-o-5_5), GitHub OpenBMB |
| Doubao-Seed-Realtime-1.0 | no disponible | no disponible | 61.5 (métrica comparada, no especificada) | no disponible | no disponible |
| GPT-Live-1 | no disponible | no disponible | FDB v1.5: 80.1 | no disponible | no disponible |
| Gemini 4 Live | no disponible | no disponible | FDB v3: 59.0 | no disponible | no disponible |

La comparativa se limita a las cifras citadas en la model card; no se dispone de parámetros, contexto ni licencias de los modelos comparados.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta un análisis específico; como modelo generativo multimodal, existe riesgo inherente, especialmente en razonamiento y tool calling en tiempo real.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; la longitud máxima de contexto no está disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y cumplimiento de sus términos; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: el checkpoint figura bajo el espacio de usuario FnvmEcZ con 0 descargas y 0 likes, mientras que la model card referencia el repositorio oficial OpenBMB; conviene verificar la procedencia y las versiones antes de desplegar. El tamaño del repo es de 73,2 GB y requiere `custom_code` en `transformers`, lo que implica dependencias específicas.
- Los resultados de benchmarks clásicos (visión-lenguaje y lenguaje) solo están disponibles como imágenes enlazadas, no como cifras verificables en texto.
- La latencia de 0,88 s P95 corresponde a un escenario de dispositivo concreto (iPad M4) y optimizaciones específicas; no debe extrapolarse sin medir en el hardware objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/FnvmEcZ/MiniCPM-o-5_5
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM-o
- Blog: https://openbmb.cn/en/model/minicpm-o-5-5
- Playground full-duplex (global): https://platform.modelbest.ai/playground/duplex
- Playground full-duplex (CN): https://platform.modelbest.cn/playground/duplex
- Guía de API (global): https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API (CN): https://platform.modelbest.cn/console/docs/api/o5_5
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- README en chino: https://huggingface.co/openbmb/MiniCPM-o-5_5/blob/main/README_zh.md
- Referencias arXiv citadas en los tags: arxiv:2604.27393, arxiv:2509.18154, arxiv:2408.01800 (sin títulos disponibles en la información proporcionada)
