# AhoosAI/solen-1-agent

## Resumen

Solen 1 Agent es un modelo de lenguaje multimodal desarrollado por AhoosAI, construido sobre Mistral Small 3.2 24B Instruct (mistralai/Mistral-Small-3.2-24B-Instruct-2506). El modelo añade dos bloques decodificadores nuevos (1.100 millones de parámetros adicionales) entrenados mediante el método QuBE, manteniendo intactos todos los pesos del modelo base. El resultado es un modelo de 24.700 millones de parámetros y 42 capas que procesa texto e imágenes en inglés y persa.

La especialización del modelo se centra en cuatro áreas: trabajo con agentes y tool calling, seguimiento de instrucciones, razonamiento bajo demanda (modo thinking) y persa cuidado (edición, medios espacios y conversión de números a palabras). Está disponible principalmente en formato GGUF Q4_K_M para llama.cpp, LM Studio y Ollama, con un contexto nativo de 128.000 tokens (servido online a 32.000). Su licencia Apache 2.0 y su compatibilidad con la API de OpenAI facilitan la integración en producción.

La relevancia actual del modelo radica en su enfoque de bajo coste de entrenamiento: en lugar de un ajuste fino completo, añade bloques entrenados por separado que se acoplan al modelo base mediante la herramienta QuBE, lo que permite reproducir y auditar el proceso. Además, cubre un nicho poco atendido como es el persa de alta calidad en tareas de edición y agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral Small 3.2) con 2 bloques decodificadores adicionales entrenados por QuBE |
| Parámetros totales | 24.700 millones (23.600 millones del base + 1.100 millones en los dos bloques nuevos) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo; 32.000 tokens en el servicio online |
| Tipos de cuantización | Q4_K_M (GGUF principal), Q8_0 (bloques de Solen dentro del GGUF), F16 (proyector multimodal), bf16 (bloques safetensors) |
| Idiomas soportados | Inglés y persa (se conservan los demás idiomas del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (bloques QuBE en bf16) |
| Capas | 42 (40 del base + 2 nuevas) |
| Anchura / cabezas de atención (KV) | 5.120 / 32 (8) |
| Vocabulario | 131.000 tokens (Tekken de Mistral) |
| Entrada / salida | texto e imágenes / texto |
| Modelo base | mistralai/Mistral-Small-3.2-24B-Instruct-2506 |

## Arquitectura y entrenamiento

Solen 1 Agent parte de la arquitectura Mistral Small 3.2, un transformer multimodal con codificador visual y proyector propios, que se mantienen sin cambios. Sobre el modelo base se insertan dos bloques decodificadores adicionales (1.100 millones de parámetros en total) después de las capas 19 y 29, según la configuración de qube/qube.json. Todos los pesos originales del base quedan intactos; el entrenamiento se concentra exclusivamente en estos dos bloques mediante el método QuBE, cuyo código está disponible en el repositorio github.com/AhoosAI/qube.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo fue entrenado para trabajo con agentes y tool calling, seguimiento de instrucciones, razonamiento bajo demanda, persa cuidado e identidad propia, lo que sugiere un dataset de instrucciones orientado a estas capacidades. El modo thinking se activa mediante una instrucción en el mensaje de sistema que solicita razonar paso a paso entre etiquetas think antes de responder.

## Capacidades

- Generación de texto y razonamiento: responde directamente por defecto y puede activar un modo de razonamiento paso a paso bajo demanda.
- Tool calling y function calling: compatible con el formato nativo de Mistral y con la interfaz de herramientas estilo OpenAI mediante la plantilla de chat del modelo (--jinja).
- Agentes y razonamiento multi-paso: entrenado específicamente para trabajo con agentes.
- Visión: procesa imágenes junto con texto mediante el codificador visual y el proyector del modelo base (image-text-to-text).
- Multilingüe: inglés y persa, con conservación de los demás idiomas del base.
- Persa especializado: edición de texto, medios espacios (half-spaces), letras persas, puntuación y conversión de números a palabras (cheques, riales y tomanes).
- Identidad propia: mantiene su identidad incluso sin mensaje de sistema.
- Seguimiento de instrucciones: capacidad reforzada durante el entrenamiento.
- Modo thinking: razonamiento explícito entre etiquetas think, con respuesta posterior.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.000 tokens en el servicio online, lo que permite mantener historiales largos y referencias a mensajes anteriores sin perder coherencia.
- Edición y corrección de textos persas: adecuado para herramientas de revisión ortográfica y de estilo que corrigen medios espacios, letras persas y puntuación, con una mejora medida de +25,7 puntos frente al base en la tarea de editor persa.
- Conversión de números a palabras en documentos financieros: útil en la generación de cheques, facturas y contratos en persa, donde la tarea de números a palabras obtiene un 88,0 frente al 59,3 del base.
- Agentes automatizados con herramientas: integrable en pipelines que requieren function calling (consultas meteorológicas, reservas, APIs internas) gracias a su soporte de tool calling en formato OpenAI y a su entrenamiento específico para agentes.
- Asistentes multimodales: análisis de gráficos, capturas de pantalla o documentos escaneados en inglés o persa, combinando el codificador visual del base con las capacidades de texto añadidas.
- Razonamiento matemático asistido: con el modo thinking activado, el modelo mejora en GSM8K (93,3 frente a 92,0 del base), lo que lo hace útil para tutores o asistentes educativos que necesitan mostrar el razonamiento.
- Despliegue local en estación de trabajo: al caber en una GPU de 24 GB con contexto de 32.000 tokens, es viable para entornos de desarrollo sin infraestructura en la nube.
- Integración vía API compatible con OpenAI: permite sustituir el endpoint de OpenAI por el servidor local o el servicio de AhoosAI sin reescribir el código cliente.

## Benchmarks y rendimiento

Los datos proceden de evaluaciones propias de AhoosAI con la misma cuantización Q4_K_M para Solen y su base, llama.cpp y puntuación basada en reglas (sin juez de IA). Los números entre paréntesis indican el número de preguntas.

| Benchmark | Mistral Small 3.2 | Solen 1 Agent | Diferencia |
|---|---|---|---|
| AhoosNTLB — habilidades en persa y thinking (640) | 59,6 | 75,5 | +15,9 |
| — Editor persa: medios espacios, letras persas, puntuación (120) | 47,2 | 72,9 | +25,7 |
| — Números a palabras: cheques, riales y tomanes | 59,3 | 88,0 | +28,7 |
| — Identidad, sin mensaje de sistema | 0,0 | 36,7 | +36,7 |
| — Thinking en GSM8K | 92,0 | 93,3 | +1,3 |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) ni comparaciones con otros modelos fuera del base.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 15,5 GB y el proyector multimodal F16 añade 0,88 GB; en total, aproximadamente 16,4 GB de pesos, más el espacio para la caché KV.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, RTX 3090, A10G, L4 de 24 GB) es suficiente para el modelo completo con contexto de 32.000 tokens, según la model card.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_M y contexto de 32.000 tokens. En tarjetas de 16 GB o menos requeriría cuantizaciones más agresivas o descarga parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, API compatible con OpenAI, y Transformers con la librería qube para cargar los bloques sobre el base en bf16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Solen 1 Agent | 24,7B | 128K (32K en servicio) | Apache 2.0 | Inglés, persa | GGUF, safetensors, API |
| Mistral Small 3.2 24B Instruct | 24B | 128K | Apache 2.0 | Multilingüe | GGUF, safetensors, API |
| Qwen2.5-VL 7B | 7B | 128K | Apache 2.0 | Multilingüe | GGUF, safetensors |
| Gemma 3 27B | 27B | 128K | Gemma license | Multilingüe | GGUF, safetensors |

La comparación directa más relevante es con su propio modelo base: Solen 1 Agent mejora de forma significativa en tareas de persa y agencia, pero no se dispone de datos de benchmarks frente a Qwen2.5-VL o Gemma 3 en la información proporcionada. La ventaja principal de Solen frente al base es la especialización en persa y agentes; su desventaja es el mayor tamaño de pesos (24,7B frente a 24B) y la dependencia de la herramienta QuBE para reproducir el entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el base, puede arrastrar sesgos de Mistral Small 3.2.
- Riesgo de alucinación: no se cuantifica; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios no cubiertos por su entrenamiento.
- Limitaciones de contexto: el modelo soporta 128.000 tokens, pero el servicio online lo limita a 32.000; en local, la memoria disponible condiciona el contexto efectivo.
- Limitaciones de idioma: el entrenamiento se centra en inglés y persa; el rendimiento en otros idiomas del base puede degradarse respecto al original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los componentes de terceros.
- Dependencia de QuBE: para cargar los bloques en Transformers es necesario instalar la librería qube desde GitHub, lo que añade una dependencia externa.
- Formato GGUF principal: el archivo Q4_K_M mezcla cuantización Q4_K_M para el base y Q8_0 para los bloques de Solen, lo que puede afectar a la reproducibilidad exacta de los resultados.
- Sin datos de benchmarks estándar: no hay resultados publicados de MMLU, HumanEval u otros benchmarks de referencia, lo que dificulta la comparación objetiva con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhoosAI/solen-1-agent
- Chat online: https://huggingface.co/spaces/AhoosAI-Research/solen-1-agent-chat
- Introducción y mediciones: https://ahoos-ai.site/news/int-pages/solen-1-agent-benchmarks.html
- Método QuBE: https://ahoos-ai.site/news/int-pages/qube.html
- Código de QuBE: https://github.com/AhoosAI/qube
- Studio online: https://ahoos-ai.site/services/studio/
- Documentación de la API: https://ahoos-ai.site/docs/api.html
- Claves de API: https://ahoos-ai.site/services/platforme/
- Sitio de AhoosAI: https://ahoos-ai.site
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
