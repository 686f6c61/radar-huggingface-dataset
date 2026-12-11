# AI-ku-official/AI-ku_V4X_Thinker_Max_35B

## Resumen

AI-ku V4X Thinker Max 35B es un modelo de lenguaje presentado por AI-ku-official (desarrollado por Gl1tch3r, del grupo AI-ku) como un sistema agéntico multimodal de arquitectura MoE con 35B parámetros. Según su model card, el modelo se ha diseñado específicamente para tareas de razonamiento profundo y ejecución de tareas de larga duración, con una ventana de contexto declarada de 1M tokens y soporte nativo de tool calling.

La innovación central que declara el autor es ACS (AI-ku Context Saver), un mecanismo que poda en el backend los pasos de razonamiento históricos para evitar la saturación de contexto y el agotamiento de memoria en tareas agénticas prolongadas. A esto se suma ToD (Thinking on Demand), una política de razonamiento dinámico que decide cuándo merece la pena un esfuerzo cognitivo adicional.

El modelo se distribuye con licencia "other" y etiquetas que indican soporte para español, japonés e inglés, además de verticales de código, música y agentes. La información pública es escasa: no hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la propia model card indica que los benchmarks están pendientes de publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según la model card |
| Parámetros totales | 35B |
| Parámetros activos | 35B (la model card indica "35B active parameters") |
| Longitud de contexto | 1M tokens (declarado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | es, ja, en (según etiquetas y frontmatter) |
| Licencia | other (propietaria, "All Rights reserved") |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card describe una arquitectura MoE de 35B parámetros con 35B parámetros activos, lo que en la práctica equivale a un modelo denso en coste de cómputo por token. El autor no detalla el número de expertos, el enrutador, la composición del dataset de entrenamiento ni el número de tokens vistos. Tampoco se especifica si hubo fases de RLHF, DPO o aprendizaje por preferencias.

Las innovaciones declaradas son dos. Por un lado, ACS (AI-ku Context Saver), que trunca los pasos de razonamiento internos de turnos anteriores conservando las salidas visibles y el contexto de 1M tokens, con el objetivo de sostener tareas agénticas de más de 10 horas. Por otro, ToD (Thinking on Demand), una política de razonamiento dinámico que decide cuándo activar esfuerzo cognitivo adicional. La model card menciona además integración multimodal con visión (imagen y vídeo) y audio (interfaz con Mert y Whisper), aunque no se aportan detalles de la torre visual ni del adaptador.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" nativo, gestionado por el motor ToD.
- Generación y asistencia de código, con temperatura recomendada de 0.3 a 0.5 para consistencia lógica.
- Tool calling nativo: invocación estructurada de APIs externas, scripts locales y herramientas de sistema.
- Razonamiento agéntico multi-paso con contexto efectivo prolongado gracias a ACS.
- Capacidades multimodales declaradas: análisis de imagen y vídeo, y reconocimiento de audio/habla mediante herramientas externas (Mert, Whisper).
- Soporte multilingüe en español, japonés e inglés.
- Integración con ecosistema "Plug & Work": scripts Python listos, despliegue en Telegram y hooks para generación de medios.

## Casos de uso

- Agentes autónomos de larga duración: la combinación de 1M de contexto y ACS permite mantener sesiones de trabajo de varias horas sin colapsar la ventana por acumulación de tokens de razonamiento, adecuado para pipelines de investigación o automatización de tareas repetitivas.
- Asistente de programación en producción: con tool calling nativo y temperatura baja recomendada, puede integrarse en flujos de CI/CD para generar parches, ejecutar tests y consultar documentación vía API.
- Atención al cliente multi-turno: el contexto de 1M tokens permite arrastrar historial extenso de conversaciones y documentación de producto, manteniendo coherencia en interacciones largas.
- Análisis multimodal de contenido: al declarar soporte de visión y audio (vía Mert y Whisper), encaja en tareas de resumen de vídeo, transcripción enriquecida o moderación de contenido audiovisual.
- Despliegue de bots en Telegram: el ecosistema Plug & Work incluye integración directa con Telegram, lo que facilita lanzar un agente conversacional sin infraestructura propia adicional.
- Generación de contenido musical y creativo: la etiqueta "music" sugiere uso en composición asistida, letras o generación de medios disparada por contexto conversacional a través de los hooks de generación de medios.
- Automatización de tareas de sistema: la invocación estructurada de scripts locales permite usarlo como orquestador de operaciones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas están "being compiled" y deja un marcador de posición para los resultados del equipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 35B parámetros en FP16 se necesitan aproximadamente 70 GB de VRAM; en cuantizaciones de 8 bits rondaría los 35-40 GB, y en 4 bits los 18-22 GB, aunque el autor no confirma formatos de cuantización soportados.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en A100 80 GB, H100 80 GB y, con cuantización agresiva, en RTX 4090 (24 GB) o RTX 3090 (24 GB).
- El autor recomienda explícitamente AirLLM para entornos con VRAM limitada, con inferencia por capas para evitar OOM.
- Opciones de despliegue: AirLLM (recomendado), Ollama e "inferencia estándar". No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos que permitan establecer una comparativa fiable en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos comparables.
- Licencia "other" con copyright reservado por AI-ku Group: el uso comercial requiere revisión legal explícita, ya que no se concede permiso claro en la model card.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- La model card no detalla composición del dataset ni proceso de alineación, lo que impide evaluar sesgos conocidos.
- El soporte multimodal (visión, audio) se declara pero no se documenta técnicamente; conviene verificarlo empíricamente antes de producción.
- El mecanismo ACS poda razonamiento histórico: si el caso de uso depende de recuperar cadenas de pensamiento anteriores, el comportamiento puede diferir del esperado.
- La recomendación de no inyectar etiquetas de razonamiento manualmente implica que prompts con etiquetas think personalizadas pueden degradar el enrutado de ToD.
- El contexto de 1M tokens es una cifra declarada, sin verificación pública de rendimiento en tareas de recuperación a esa longitud.
- Idiomas: solo se declaran es, ja y en; otros idiomas no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/AI-ku-official/AI-ku_V4X_Thinker_Max_35B
- GitHub del autor (Tito-Gl1tch3r): enlace pendiente de definir según la model card ("Links TBD")
- Logo del modelo: https://cdn-uploads.huggingface.co/production/uploads/69308506332716618d490d8b/60CfTjEEQ9TBZQ5dIy9F7.png
- Imagen del grupo AI-ku: https://cdn-uploads.huggingface.co/production/uploads/69308506332716618d490d8b/kc4hpAQNny-EDPHK6vM-w.png
