# alpha-coder-great/Al-Rasheed-Ai_4b_ai_model

## Resumen

Al-Rasheed-AI es un modelo de lenguaje afinado a partir de la arquitectura Llama 3, distribuido exclusivamente en formato GGUF cuantizado (Q4_K_M) y orientado a la asistencia sobre conocimiento islámico y consultas generales. Lo publica el usuario de Hugging Face alpha-coder-great (proyecto vinculado a mkaramrashid2012-code) y su propósito declarado es servir como referencia islámica offline para estudiantes de escuela, madrasa y universidad, además de adultos, en dispositivos Android con conectividad limitada. El repositorio ocupa 2,7 GB y acumula 2413 descargas, aunque no registra ningún "like".

El modelo se presenta como evolución del proyecto previo QuranGuide y se acompaña de un system prompt extenso que fija identidad, reglas anti-alucinación y pautas de conducta religiosa (priorizar referencias coránicas auténticas, no inventar aleyas ni hadices, distinguir citas de interpretaciones y derivar las cuestiones complejas a scholars cualificados). La model card menciona explícitamente que está construido sobre la arquitectura Llama 3 y que el archivo principal es `al-rasheed-ai-Q4_K_M.gguf`, con contexto configurado a 8192 tokens y temperatura recomendada de 0,3 para el perfil islámico y 0,7 para el perfil general.

La relevancia del proyecto es fundamentalmente de nicho: propone un asistente religioso empaquetado para inferencia local en telefonía Android de gama media, sin dependencia de red. No obstante, la información técnica publicada es muy escasa: no se detallan el número exacto de parámetros (el nombre del repositorio sugiere 4B), la composición del dataset de ajuste fino, los resultados de evaluación ni la licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Llama 3 (según la model card) |
| Parametros totales | no disponible (el identificador del repositorio sugiere 4B; no confirmado por el autor) |
| Parametros activos | no aplica (no se describe una arquitectura MoE) |
| Longitud de contexto | 8192 tokens (configurado vía `num_ctx` en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible (la model card está en inglés y menciona audiencia global y pakistaní, sin listar idiomas) |
| Licencia | no disponible |
| Formato de pesos | GGUF (`al-rasheed-ai-Q4_K_M.gguf`, `quran-guide Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card indica que el modelo está construido sobre la arquitectura Llama 3, es decir, un transformer decoder-only con atención causal estándar. El artefacto distribuido es una cuantización Q4_K_M en formato GGUF, lo que sitúa el modelo en el ecosistema de llama.cpp y derivados (Ollama, LM Studio, KoboldCpp). No se especifica el número exacto de parámetros, el número de capas, las dimensiones ocultas ni el vocabulario.

Respecto al entrenamiento, la información pública es mínima: se describe como un modelo "fine-tuned" del proyecto QuranGuide, pero no se documentan el número de tokens de ajuste, la composición del dataset, la existencia de RLHF/DPO ni las técnicas de alineación empleadas. Tampoco se detalla si hubo ajuste supervisado sobre pares pregunta-respuesta islámicos, destilación o continuación de preentrenamiento. La única guía operativa publicada es el system prompt, que actúa como capa de comportamiento por encima del modelo y no como evidencia de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés (idioma de la model card y del system prompt); no se documenta soporte multilingüe verificado.
- Asistencia sobre conocimiento islámico: referencias coránicas, sunna y diferencias legítimas entre escuelas jurídicas, con instrucciones explícitas de no inventar versículos, hadices ni grados de autenticidad.
- Asistencia general declarada: preguntas académicas, científicas, matemáticas, de programación y técnicas.
- Modo de identidad fijo: el system prompt obliga a responder siempre como "Al-Rasheed-AI, The Islamic Companion".
- Reglas anti-alucinación incorporadas vía prompt: reconocer incertidumbre, no fingir navegación web ni verificación externa, corregir errores.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.
- Inferencia offline en dispositivo, al estar empaquetado como GGUF Q4_K_M.

## Casos de uso

- Asistente islámico offline en Android: el modelo se integra en una app que descarga una vez el GGUF y responde sin conexión, encajando con el objetivo declarado del proyecto de servir a estudiantes con internet limitada o poco fiable.
- Consulta de referencias coránicas en contexto educativo: con 8192 tokens de ventana, un estudiante de madrasa puede mantener una conversación multi-turno sobre un pasaje y pedir aclaraciones sucesivas sin perder el hilo.
- Companion de estudio para preguntas generales: el system prompt indica que responda también a matemáticas, ciencia y programación, por lo que puede usarse como tutor básico en el mismo dispositivo.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF local, las consultas no salen del dispositivo, lo que resulta adecuado para usuarios que no quieren enviar preguntas religiosas a servicios en la nube.
- Prototipado de asistentes religiosos con llama.cpp u Ollama: el archivo Q4_K_M puede cargarse directamente en estas herramientas para experimentar con el system prompt y evaluar el comportamiento antes de integrarlo en una app.
- Filtro de verificación previa en flujos de atención a la comunidad: dado que el prompt instruye a reconocer incertidumbre y derivar a scholars, puede usarse como primera capa de orientación en una mezquita o centro islámico, siempre con revisión humana posterior.
- Base para ajuste fino adicional: el modelo puede servir como punto de partida para quienes quieran especializar aún más el comportamiento islámico, aunque la falta de licencia clara es un obstáculo para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para el archivo Q4_K_M, más overhead de contexto; con 8192 tokens de contexto se recomienda reservar entre 3,5 y 4,5 GB de memoria total.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); también cabe en iGPU y en CPU con suficiente RAM.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más; también en dispositivos Android de gama media-alta mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; no se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Al-Rasheed-AI (este) | no confirmado (posible 4B) | 8192 | GGUF Q4_K_M | no disponible | Enfoque islámico, offline Android |
| Llama 3.2 3B Instruct | 3B | 128K | safetensors, GGUF | Llama 3.2 Community License | Base generalista, multilingüe, con benchmarks publicados |
| Qwen2.5 3B Instruct | 3B | 32K | safetensors, GGUF | Apache 2.0 | Base generalista, buen rendimiento en código y matemáticas |
| Gemma 2 2B Instruct | 2B | 8K | safetensors, GGUF | Gemma Terms of Use | Base generalista, licencia con restricciones de uso |

La comparación es aproximada: no se dispone de parámetros confirmados ni de evaluaciones del modelo islámico, por lo que la comparativa se limita a características de despliegue y licencia.

## Limitaciones y advertencias

- No se publica licencia, lo que impide determinar si el uso comercial está permitido; en la práctica, esto bloquea su adopción en producción sin aclaración del autor.
- No se documentan los datos de entrenamiento ni el proceso de ajuste, por lo que no es posible auditar sesgos ni calidad del conocimiento islámico inyectado.
- Riesgo de alucinación en materia religiosa: aunque el system prompt prohíbe inventar versículos y hadices, un modelo de este tamaño y sin evaluación publicada puede generar referencias incorrectas; la propia model card recomienda verificar y consultar a scholars.
- El modelo no debe presentarse como muftí ni como autoridad religiosa; el propio prompt lo prohíbe, pero un despliegue mal configurado podría obviar esa restricción.
- Idiomas soportados no documentados: la model card está en inglés y no hay evidencia de calidad en árabe o urdu, idiomas clave para la audiencia objetivo.
- Contexto limitado a 8192 tokens, inferior al de modelos generalistas actuales de tamaño similar.
- Solo se distribuye en Q4_K_M, lo que limita la precisión para tareas sensibles y no permite elegir otras cuantizaciones sin reconvertir.
- El repositorio mezcla dos perfiles de system prompt (islámico y general) con temperaturas distintas, lo que puede generar inconsistencias si no se configura explícitamente.
- Sin "likes" ni evaluaciones de la comunidad, y con una model card que incluye llamadas a compartir el modelo y alcanzar objetivos de descargas; conviene tratar el material promocional con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/alpha-coder-great/Al-Rasheed-Ai_4b_ai_model
- Sitio web del proyecto: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Contacto indicado en la model card: mkaramrashid2012@gmail.com
