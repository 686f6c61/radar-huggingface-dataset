# mradermacher/banju-pal-GGUF

## Resumen

banju-pal es un modelo de lenguaje especializado en domótica (smart-home) y asistencia a personas mayores (elderly-care), desarrollado originalmente por el usuario hongyue0721 y distribuido en formato GGUF por mradermacher. El modelo base parte de la familia Qwen 3.5 y ha sido ajustado mediante LoRA y DPO (Direct Preference Optimization) sobre un dataset de trayectorias de agente (hongyue0721/banju-pal-trajectories), lo que lo orienta específicamente a tareas de tool calling y razonamiento multi-paso en entornos de hogar inteligente.

Con 8.953.803.264 parámetros totales (aproximadamente 8,95 mil millones), el modelo se sitúa en la categoría de modelos compactos aptos para despliegue en hardware de consumo. Su enfoque en agentes y llamadas a herramientas lo hace relevante para integraciones domóticas donde el modelo debe orquestar dispositivos, sensores y servicios mediante APIs estructuradas.

Esta ficha documenta la versión cuantizada GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones desde Q2_K (4,0 GB) hasta f16 (18,0 GB), facilitando su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen 3.5), ajustado con LoRA y DPO |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura transformer de la familia Qwen 3.5, con aproximadamente 8,95 mil millones de parámetros. El proceso de entrenamiento parte del modelo base hongyue0721/banju-pal, que a su vez se ha ajustado mediante LoRA y posteriormente refinado con DPO (Direct Preference Optimization) para alinear las respuestas con preferencias de comportamiento en tareas de agente domótico. El dataset de entrenamiento es hongyue0721/banju-pal-trajectories, compuesto por trayectorias de interacción con herramientas y entornos de hogar inteligente.

Las etiquetas del modelo indican un enfoque explícito en tool calling, agentes y asistencia a personas mayores. La cuantización ha sido realizada por mradermacher con versiones estáticas e imatrix (disponibles en el repo banju-pal-i1-GGUF), lo que sugiere que se ha empleado información de importancia de pesos para mejorar la calidad de las cuantizaciones de baja precisión. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su nombre y temática.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Tool calling y function calling, orientado a la invocación de APIs y servicios domóticos.
- Razonamiento multi-paso y comportamiento de agente para orquestar tareas encadenadas.
- Aplicaciones de hogar inteligente: control de dispositivos, automatizaciones y rutinas.
- Asistencia a personas mayores: interacción conversacional orientada a cuidado y acompañamiento.
- Capacidad de seguir instrucciones estructuradas para integración en pipelines de agente.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Control por voz de dispositivos del hogar: el modelo puede interpretar órdenes en lenguaje natural y traducirlas en llamadas a herramientas que actúen sobre luces, termostatos o persianas, gracias a su entrenamiento específico en tool calling domótico.
- Automatizaciones personalizadas: integrado en un orquestador de agente, puede encadenar varias acciones (por ejemplo, ajustar la calefacción y cerrar persianas al detectar ausencia) mediante razonamiento multi-paso.
- Asistente conversacional para personas mayores: el ajuste DPO sobre trayectorias de cuidado permite mantener diálogos de acompañamiento y recordatorios de medicación con un tono adecuado.
- Integración en asistentes de voz locales: al estar disponible en GGUF, puede desplegarse en un dispositivo doméstico con llama.cpp para procesar comandos sin depender de la nube.
- Enrutamiento de intenciones en sistemas de domótica: el modelo puede clasificar la intención del usuario y decidir qué herramienta o API invocar en un sistema de gestión del hogar.
- Prototipado de agentes de atención a mayores en residencias: permite simular y validar flujos de conversación y escalado a cuidadores antes de desplegar en producción.
- Generación de rutinas y planes de cuidado: puede redactar rutinas diarias personalizadas a partir de parámetros aportados por el sistema, apoyándose en su conocimiento del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,0 GB; Q4_K_M ~5,8 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB (tamaños de archivo, la VRAM necesaria es similar más overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando cuantizaciones Q4_K_M o inferiores; Q2_K y Q3 permiten incluso 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| banju-pal (este) | ~8,95 B | no disponible | Apache 2.0 | GGUF y safetensors | Domótica y cuidado de mayores, tool calling |
| Qwen 3.5 base (familia) | ~8-9 B (variantes) | no disponible | Apache 2.0 (según variante) | safetensors, GGUF | Propósito general |
| Llama 3.1 8B | 8 B | 128K | Llama 3.1 Community | safetensors, GGUF | Propósito general |
| Mistral 7B Instruct | 7,3 B | 32K | Apache 2.0 | safetensors, GGUF | Propósito general |

La comparativa con modelos de propósito general debe interpretarse con cautela: banju-pal está especializado en un dominio concreto y probablemente rinda peor en tareas generales que sus equivalentes no ajustados, mientras que debería superarles en tool calling domótico y conversación de cuidado.

## Limitaciones y advertencias

- Modelo especializado: su ajuste en domótica y cuidado de mayores puede degradar el rendimiento en tareas generales de conocimiento, código o matemáticas frente al modelo base Qwen 3.5.
- Idiomas limitados a chino e inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación en la invocación de herramientas: en producción debe validarse y restringirse la ejecución de acciones sobre dispositivos reales.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar conversaciones multi-turno largas.
- Ámbito sensible: el uso en cuidado de personas mayores requiere supervisión humana y no debe sustituir la atención profesional.
- Aunque la licencia es Apache 2.0 y permite uso comercial, deben revisarse las condiciones del modelo base y del dataset de trayectorias.
- El repositorio GGUF tiene 0 likes y descargas moderadas (642), lo que sugiere poca validación comunitaria; conviene evaluar exhaustivamente antes de desplegar.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la fiabilidad del tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/banju-pal-GGUF
- Modelo base: https://huggingface.co/hongyue0721/banju-pal
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/banju-pal-i1-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/hongyue0721/banju-pal-trajectories
- Página de descargas del cuantizador: https://hf.tst.eu/model#banju-pal-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
