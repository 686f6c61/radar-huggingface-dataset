# mradermacher/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF es una cuantizacion estatica en formato GGUF del modelo Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO, publicada por el usuario mradermacher. El modelo base es un ajuste fino orientado al triaje pediatrico, derivado de la familia Qwen3.5 en su variante de 0,8 mil millones de parametros y entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. Esta publicacion no introduce un modelo nuevo, sino que empaqueta los pesos originales en multiples niveles de cuantizacion para facilitar su ejecucion en hardware modesto.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card del repositorio es practicamente vacia y se limita a los metadatos generados automaticamente por la herramienta de cuantizacion de mradermacher, sin informacion sobre datos de entrenamiento, licencia, idiomas o evaluacion. El interes practico reside en el caso de uso (triaje pediatrico asistido) y en el tamano reducido del modelo, que permite desplegarlo en entornos con recursos muy limitados, aunque la ausencia de documentacion impide validar su calidad clinica.

Se trata, por tanto, de un artefacto de distribucion (GGUF cuantizado) mas que de un modelo documentado de forma independiente. Cualquier evaluacion seria requeriria consultar el repositorio del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, inferida del nombre); detalles no disponibles |
| Parametros totales | 0,8 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en formato Hugging Face (convert_type: hf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre se infiere que deriva de la familia Qwen3.5 en su variante de 0,8B, lo que corresponderia a un transformer decoder-only de aproximadamente 800 millones de parametros. El sufijo GRPO indica que el ajuste fino se realizo mediante Group Relative Policy Optimization, un algoritmo de aprendizaje por refuerzo con preferencias que no requiere un modelo critico separado y que se ha popularizado para tareas de razonamiento y alineamiento. El prefijo "Llama-pediatrie-triage" sugiere un ajuste orientado a tareas de triaje en pediatria, presumiblemente sobre datos clinicos o simulados, aunque no se especifica la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de SFT previas.

La publicacion de mradermacher es una conversión estatica a GGUF (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) que genera doce variantes de cuantizacion desde x-f16 hasta Q2_K, pasando por IQ4_XS. No se documenta ninguna innovacion arquitectonica adicional (atencion lineal, decodificacion especulativa, modos de pensamiento) ni detalles sobre el proceso de cuantizacion mas alla de los metadatos tecnicos del script.

## Capacidades

- Generacion de texto en el dominio del triaje pediatrico, presumiblemente orientada a clasificar sintomas, priorizar urgencias o estructurar preguntas clinicas.
- Razonamiento guiado por RL (GRPO), que en modelos pequenos suele mejorar la consistencia en tareas de clasificacion y respuesta estructurada.
- No hay evidencia documentada de soporte de tool calling, function calling ni capacidades de agente.
- No hay evidencia documentada de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues: no disponibles; el nombre sugiere uso en castellano o frances ("pediatrie"), pero no se confirma.
- Al ser un modelo de 0,8B, su capacidad general de conocimiento es limitada y esta especializada en el dominio de entrenamiento.

## Casos de uso

- Triaje inicial de sintomas pediatricos en entornos de baja resources: el modelo podria clasificar consultas en niveles de urgencia y sugerir derivacion, aprovechando su ajuste especifico y su bajo coste de inferencia en CPU.
- Prototipado de asistentes clinicos en atencion primaria: al caber en cualquier portatil con llama.cpp u Ollama, permite validar flujos de conversacion antes de invertir en modelos mayores.
- Educacion y simulacion medica: uso como generador de casos o respuestas de referencia en entornos formativos, siempre con supervision humana.
- Filtrado y preclasificacion de mensajes en un sistema de salud: el modelo puede etiquetar consultas entrantes por especialidad o gravedad antes de pasarlas a un modelo mayor o a un profesional.
- Despliegue en dispositivos con recursos limitados (edge, raspberry pi, moviles de gama alta): las cuantizaciones Q4_K_M y Q5_K_M permiten ejecucion en CPU con pocos cientos de MB de RAM.
- Investigacion sobre RL aplicado a dominios medicos: sirve como punto de partida reproducible para estudiar el efecto de GRPO en modelos pequenos y especializados.
- Generacion de resumenes de historiales pediatricos breves en entornos con restricciones de privacidad, al poder ejecutarse de forma local sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,6-0,7 GB en Q4_K_M, 0,9-1,0 GB en Q8_0 y 1,6 GB en x-f16 (estimaciones a partir de 0,8B parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas integradas con suficiente RAM compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles; en un modelo de este tamano se espera una generacion de decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de triaje pediatrico ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de categoria, podria compararse con otros modelos de ~0,8B cuantizados (por ejemplo, variantes de Qwen3 0,6B u 0,8B, o Llama 3.2 1B), pero no se dispone de sus resultados en esta tarea concreta.

## Limitaciones y advertencias

- Modelo de uso clinico sin validacion documentada: no hay evidencia de evaluacion con profesionales sanitarios ni de metricas de seguridad, por lo que no debe usarse como sustituto del juicio medico.
- Riesgo elevado de alucinacion: un modelo de 0,8B tiene capacidad limitada para razonamiento clinico complejo y puede generar recomendaciones incorrectas con aparente seguridad.
- Sesgos desconocidos: se desconoce la composicion del dataset de entrenamiento, lo que impide evaluar sesgos demograficos, geograficos o de idioma.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio del modelo base (Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO).
- Idiomas no confirmados: aunque el nombre sugiere frances o castellano, no se especifica el soporte linguistico real.
- Model card practicamente vacia: la ficha del repositorio solo contiene metadatos de cuantizacion, sin informacion sobre entrenamiento, evaluacion o limitaciones declaradas por el autor original.
- Sin soporte documentado de herramientas ni agentes: no debe asumirse capacidad de function calling en produccion.
- Fecha de creacion futura (2026-12-12): el repositorio parece reciente o con metadatos anomalos; conviene verificar su estado antes de depender de el.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-GGUF
- Modelo base original: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub del autor: https://github.com/mradermacher
- Pagina de solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
