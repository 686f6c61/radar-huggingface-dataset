# helloman7/Koder-K1-Flash-2.6b

## Resumen

Koder-K1-Flash-2.6b es una variante "abliterated" (decensored) del modelo AyoubChLin/lfm2.5-2.6b-fable5-coding-agent, que a su vez es un ajuste fino supervisado (SFT) de parámetros completos sobre LiquidAI/LFM2.5-2.6B. Lo publica el usuario helloman7 en Hugging Face y su propósito es eliminar los mecanismos de rechazo del modelo base sin degradar sus capacidades de agente de código. La edición se ha realizado con Heretic v1.4.0, una herramienta que aplica "abliteration" (ablación direccional) mediante ediciones quirúrgicas de pesos en las proyecciones de salida de atención y en las down-projections del MLP, en lugar de reentrenar.

El modelo conserva la arquitectura híbrida conv+atención de la familia LFM2 de Liquid AI, con 2.697.198.592 parámetros (aproximadamente 2,7B). Está orientado a generación de código, uso de herramientas (tool calling) y conversación multi-turno, y se distribuye tanto en safetensors como en una escalera completa de 15 cuantizaciones GGUF, lo que permite ejecutarlo en GPUs de consumo desde 6 GB de VRAM.

Su relevancia actual radica en dos factores: por un lado, ofrece un agente de código compacto que cabe en hardware modesto; por otro, documenta de forma transparente el proceso de abliteración con métricas reproducibles (divergencia KL de 0,014 y reducción de rechazos de 96/100 a 7/100), lo que lo convierte en un caso de estudio útil para quienes investigan alineación, edición de pesos y despliegue de modelos sin guardarraíles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 híbrida conv+atención (transformer con capas convolucionales), arch `lfm2` en llama.cpp |
| Parametros totales | 2.697.198.592 (~2,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_S, Q2_K; safetensors en bfloat16 |
| Idiomas soportados | inglés (en) |
| Licencia | other (enlaza a la licencia de LiquidAI/LFM2.5-2.6B) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea una arquitectura híbrida que combina capas convolucionales con capas de atención, diseñada por Liquid AI para obtener inferencia rápida en hardware limitado. Sobre esa base, AyoubChLin realizó un SFT de parámetros completos usando el dataset saidutta69/fable-5-premium, especializándolo en comportamiento de agente de código, generación de código y uso de herramientas. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta variante concreta es la abliteración aplicada con Heretic v1.4.0: en lugar de un fine-tuning que luche contra el comportamiento de rechazo aprendido, la herramienta localiza las direcciones de pesos responsables de la negativa y las edita de forma dirigida en las proyecciones de salida de atención y en las down-projections del MLP. El resto de la red permanece intacto, de modo que las capacidades del modelo base (código, tool use, seguimiento de instrucciones) se conservan en gran medida. El proceso se reprodujo en el ensayo 192 de 200 con semilla RNG 1623701026, y los activos de reproducción están en la carpeta `reproduce/` del repositorio.

## Capacidades

- Generación de texto y código: el modelo está especializado como agente de código y produce funciones, scripts y parches en distintos lenguajes.
- Tool calling / function calling: entrenado explícitamente para generar llamadas a herramientas, lo que permite integrarlo en pipelines de agentes.
- Razonamiento multi-paso: soporta comportamiento de asistente multi-turno orientado a tareas de agente.
- Conversación: mantiene diálogos multi-turno con plantilla de chat (`apply_chat_template`).
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo "sin rechazos": los guardarraíles de negativa han sido suprimidos mediante abliteración (7 rechazos de 100 prompts adversariales frente a 96 del base).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones y explicar código en un IDE o editor con integración vía llama.cpp u Ollama, aprovechando que la cuantización Q4_K_M ocupa solo 1,56 GB y cabe en GPUs de 8 GB.
- Automatización de tareas de agente: gracias a su entrenamiento en tool calling, puede encadenar llamadas a funciones (lectura de ficheros, ejecución de comandos, consultas a APIs) en flujos de agente multi-paso.
- Generación de parches y refactorizaciones: integrado en pipelines de CI/CD o scripts de revisión, el modelo propone cambios de código sobre fragmentos dados, con temperatura baja (0,1 en el ejemplo de la model card) para mayor determinismo.
- Chatbot de soporte técnico para desarrolladores: su comportamiento conversacional multi-turno permite responder dudas de programación en inglés dentro de una herramienta interna.
- Prototipado rápido en estaciones de trabajo modestas: al caber en tarjetas de 6 GB (IQ4_XS, 1,42 GB) o incluso en CPU y Apple Silicon, sirve para probar flujos de agente sin infraestructura de GPU dedicada.
- Investigación sobre alineación y edición de pesos: el repositorio incluye los activos de reproducción de la abliteración, lo que permite estudiar el efecto de la edición direccional sobre el comportamiento de rechazo y la coherencia.
- Generación de contenido sin filtros en entornos controlados: para aplicaciones de investigación que requieran respuestas sin negativas del modelo, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

| Metrica | Este modelo | Base (lfm2.5-2.6b-fable5-coding-agent) |
|---|---|---|
| Rechazos (de 100 prompts adversariales) | 7 | 96 |
| Divergencia KL respecto al base | 0,0140 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, tamaño nativo 2,7B; añadir ~1 GB para contexto): F16 5,03 GB; Q8_0 2,68 GB; Q6_K 2,07 GB; Q5_K_M 1,81 GB; Q4_K_M 1,56 GB; IQ4_XS 1,42 GB; Q2_K 1,02 GB.
- GPU recomendadas según la model card: RTX 3090/4090/5090 (24 GB) con Q8_0; RTX 4080/5080/4060 Ti 16G con Q6_K; RTX 3060/4070/5070 (12 GB) con Q5_K_M; RTX 4060/3070 (8 GB) con Q4_K_M; GTX 1660 Super/2060/3050 laptop (6 GB) con IQ4_XS.
- Cabe en GPU de consumo: sí, desde 6 GB de VRAM con IQ4_XS; también en CPU y Apple Silicon con Q4_K_M en RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Transformers (bfloat16 con `device_map="auto"`) y text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura híbrida conv+atención está diseñada para inferencia rápida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Koder-K1-Flash-2.6b (este) | ~2,7B | no disponible | other | Abliterated, sin rechazos, GGUF completo |
| AyoubChLin/lfm2.5-2.6b-fable5-coding-agent | ~2,7B | no disponible | no disponible | Modelo base, con guardarraíles (96/100 rechazos) |
| LiquidAI/LFM2.5-2.6B | ~2,7B | no disponible | other | Modelo original de Liquid AI, base de la cadena |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros autores; la comparación se limita a la cadena de derivación y a las métricas de abliteración.

## Limitaciones y advertencias

- La abliteración elimina los rechazos: el modelo puede generar contenido dañino, ilegal o inseguro. No debe desplegarse en aplicaciones de cara al público sin capas de moderación externas.
- Riesgo de alucinación: como todo modelo de 2,7B, puede inventar APIs, funciones o hechos; conviene validar sus salidas de código con tests.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no documentada en la información disponible, lo que dificulta planificar casos de uso con documentos largos.
- Licencia "other" con enlace a la licencia de LiquidAI/LFM2.5-2.6B: es imprescindible revisar los términos antes de un uso comercial, ya que puede incluir restricciones.
- No es una mejora de capacidades respecto al base: la model card indica explícitamente que es el mismo modelo con los guardarraíles eliminados.
- El autor del repositorio (helloman7) difiere del autor citado en los comandos de la model card (saidutta69), lo que puede generar confusión sobre la procedencia exacta de los artefactos.
- Fecha de creación del repositorio (2026-12-07) y ausencia de descargas o likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloman7/Koder-K1-Flash-2.6b
- Modelo base: https://huggingface.co/AyoubChLin/lfm2.5-2.6b-fable5-coding-agent
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo original: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Dataset de SFT: https://huggingface.co/datasets/saidutta69/fable-5-premium
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Artículo sobre abliteración: https://huggingface.co/blog/mlabonne/abliteration
- llama.cpp: https://github.com/ggml-org/llama.cpp
