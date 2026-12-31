# AtomicChat/MiniCPM-o-5_5-Uncensored-GGUF

## Resumen

MiniCPM-o 5.5 Uncensored GGUF es un repositorio de AtomicChat que anuncia una version sin censura, cuantizada en GGUF, del modelo multimodal openbmb/MiniCPM-o-5_5 de OpenBMB. El modelo base es un Mixture of Experts de 35B parametros totales con 3B parametros activos, disenado para conversaciones full-duplex: puede seguir escuchando mientras habla o ejecuta una llamada a herramienta. Segun los tags del repositorio, cubre modalidades any-to-any (texto, vision y audio), lo que lo hace relevante para despliegues locales de voz y video en tiempo real.

En el momento de la consulta, el repositorio **no contiene pesos**: es un anuncio previo con variantes planificadas (AD-IQ2_M, AD-IQ3_S, AD-Q4_K_M y AD-Q5_K_M) y una bateria de pruebas definida, no ejecutada ni verificada en la aplicacion de AtomicChat. La utilidad practica inmediata es nula para inferencia; para experimentar hoy habria que usar el modelo original de OpenBMB en GGUF con llama.cpp-omni.

La ficha describe, por tanto, el modelo base y el plan declarado del cuantizador, marcando como no disponible todo dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal any-to-any; arquitectura interna detallada no disponible |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Planificadas: AD-IQ2_M, AD-IQ3_S, AD-Q4_K_M, AD-Q5_K_M (ninguna publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (planificado; no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

El modelo base, MiniCPM-o 5.5 de OpenBMB, es un Mixture of Experts de 35B parametros totales con 3B activos por token, orientado a interaccion full-duplex con capacidades any-to-any. El repositorio cuantizado indica que la distribucion prevista incluye, junto al modelo de lenguaje, los encoders de vision y audio, un sintetizador de voz y archivos Token2Wav, lo que confirma un pipeline multimodal completo en lugar de un LLM aislado.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones de atencion del modelo base en la informacion proporcionada. Lo unico documentado del proceso de cuantizacion es el criterio de AtomicChat: reducir rechazos innecesarios manteniendo la calidad conversacional, comparando cada variante contra el modelo original con los mismos prompts y conversaciones grabadas. La app de AtomicChat no ha verificado esta edicion.

## Capacidades

- Generacion de texto y respuesta conversacional con modalidad any-to-any.
- Procesamiento de vision: entrada de imagen y video en directo (live video) con seguimiento de objetos que se mueven durante la generacion.
- Procesamiento y sintesis de voz: conversacion hablada con interrupciones (el modelo deja de hablar y sigue una correccion).
- Ejecucion full-duplex: sigue escuchando mientras habla o mientras un tool call esta en curso.
- Tool calling / function calling: la informacion del resultado de la herramienta puede incorporarse a la respuesta hablada.
- Capacidades multilingues: no disponible (los tags de idioma no estan presentes).
- Modo sin censura (uncensored): objetivo declarado del cuantizador, pendiente de evaluacion publicada.
- No hay evidencia publicada en la informacion disponible sobre rendimiento en matematicas, codigo o razonamiento multi-paso.

## Casos de uso

- Asistente de voz local en tiempo real: el modelo puede mantener una conversacion hablada y seguir escuchando mientras sintetiza voz, lo que permite interrupciones naturales en un asistente de escritorio sin dependencia de la nube.
- Videollamada asistida: con el encoder de vision activo, el modelo responde preguntas sobre objetos que cambian de posicion mientras el usuario habla, util en tutorias o soporte visual.
- Automatizacion de atencion al cliente: los 3B parametros activos sobre 35B totales reducen el coste de inferencia por turno, adecuado para volumen alto de conversaciones multi-turno si se confirma el contexto real del modelo base.
- Agentes con herramientas integradas: el modelo puede dejar corriendo un tool call y usar el resultado en su siguiente intervencion hablada, encajando en flujos de reservas, consultas de inventario o control de dispositivos.
- Extraccion de informacion de audio y video: transcripcion con comprension semantica y respuesta en una sola pasada, para resumen de reuniones o generacion de actas.
- Investigacion de seguridad y alineacion: una variante sin censura permite estudiar tasas de rechazo, jailbreaks y sesgos comparando contra el modelo original con los mismos prompts.
- Prototipado local de aplicaciones any-to-any: la distribucion GGUF prevista (voz, vision y Token2Wav en el mismo paquete) simplifica pruebas en portatil con llama.cpp-omni, aunque hoy solo son posible con los pesos de OpenBMB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio anuncia pruebas planificadas (interrupciones, live video, tool calls en paralelo a la escucha) y se compromete a publicar version de runtime, comandos de arranque y resultados junto con los pesos, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible con datos del autor. Como referencia de escala, un MoE de 35B en cuantizacion de 4 bits ronda los 18-22 GB de pesos, a los que hay que sumar los encoders de vision y audio y el sintetizador de voz.
- GPU recomendadas: no disponible. Perfiles coherentes con el tamano indicado serian A100/H100 o GPUs de 24 GB o mas para las variantes Q4_K_M y Q5_K_M; las variantes IQ2/IQ3 reduciran el requisito pero no hay mediciones.
- GPU de consumo: previsiblemente viable en RTX 4090 (24 GB) con cuantizaciones de 3-4 bits; no confirmado por el autor.
- Despliegue: llama.cpp-omni para el pipeline multimodal completo, segun la guia enlazada por AtomicChat; tecnicas habituales como vLLM, TGI u Ollama no estan mencionadas en la informacion disponible.
- Codigo de inferencia: no disponible. El repositorio no contiene pesos, por lo que no hay latencia ni throughput medibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/MiniCPM-o-5_5-Uncensored-GGUF | 35B MoE (3B activos) | no disponible | texto, vision, audio, voz | apache-2.0 | anuncio, sin pesos |
| openbmb/MiniCPM-o-5_5 | 35B MoE (3B activos) | no disponible | texto, vision, audio, voz | apache-2.0 | publicado |
| openbmb/MiniCPM-o-5_5-gguf | 35B MoE (3B activos) | no disponible | texto, vision, audio, voz | apache-2.0 | GGUF disponible |
| Otras alternativas cualquier-a-cualquiera | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento comparativos en la informacion disponible. La unica diferencia verificable frente al modelo de OpenBMB es el objetivo declarado de reducir rechazos, no evaluado ni medido.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni archivos de configuracion: ningun dato de cuantizacion, memoria o rendimiento esta confirmado.
- La edicion sin censura es una intencion anunciada; no existe evaluacion publicada sobre si conserva la calidad del modelo original.
- La propia AtomicChat afirma que no ha verificado la edicion en su aplicacion.
- Timeout y versiones de runtime: version de llama.cpp-omni, comandos de arranque y resultados de pruebas estan pendientes de publicar.
- La cuantizacion puede degradar capacidades de vision, audio y depuracion de tool calls, especialmente en variantes IQ2/IQ3; riesgo no cuantificado.
- Riesgo de alucinacion y sesgos: no disponible; el modelo base y su variante sin censura no aportan datos al respecto en la informacion proporcionada.
- Licencia apache-2.0 para el conjunto del cuantizado; los derechos y condiciones del modelo base deberian consultarse por separado en su repositorio.
- Uso comercial: permitido por la licencia declarada, pero sujeto a las restricciones del modelo base y a la ausencia de verificacion tecnica del artefacto.
- No se indican idiomas soportados; cualquier despliegue en castellano requiere validacion propia.

## Enlaces

- Repositorio del cuantizado: https://huggingface.co/AtomicChat/MiniCPM-o-5_5-Uncensored-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF del modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf/tree/main
- Guia de llama.cpp-omni: https://github.com/OpenBMB/llama.cpp-omni
- App Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API sin censura mencionada: https://aimlapi.com/uncensored-ai
