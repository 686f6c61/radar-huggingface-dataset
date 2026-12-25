# catalyst-cooperative/Qwen3.5-4B-oQ8e-mtp-text

## Resumen

Qwen3.5-4B-oQ8e-mtp-text es una build cuantizada a 8 bits del modelo Qwen/Qwen3.5-4B, publicada por Catalyst Cooperative en formato MLX para Apple Silicon. Se trata de una variante solo de texto: elimina el codificador de visión del modelo original, lo que ahorra 0,7 GB de pesos y deja el repositorio en 4,6 GB, con el objetivo declarado de caber en equipos Mac de 8 GB de memoria unificada. La cuantización empleada es oQ8e, generada con la herramienta oMLX 0.8.9 a partir de los pesos BF16 originales, y se conserva la cabeza de predicción multi-token (MTP) para que los servidores compatibles puedan acelerar la generación.

El modelo está pensado como candidato para ejecutar "agent skills" en local en máquinas de 8 GB. Según el autor, una build de 4 bits que probaron fallaba casi siempre al invocar skills, mientras que esta build de 8 bits y los pesos originales rara vez lo hacían, lo que motivó priorizar precisión sobre cobertura multimodal. Es relevante para desarrolladores que necesitan ejecutar agentes con tool calling en hardware de consumo Apple sin depender de APIs alojadas.

La licencia es Apache 2.0, la misma del modelo base, y el artefacto está etiquetado como text-generation con librería mlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5-4B (transformer; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (remite a la model card del modelo original) |
| Tipos de cuantizacion | oQ8e (8 bits) generada con oMLX 0.8.9 desde pesos BF16; se conserva la cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (librería mlx); tamaño del repo 4,6 GB |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos propios en la información proporcionada. El artefacto es una cuantización del modelo Qwen/Qwen3.5-4B: pesos BF16 convertidos a oQ8e de 8 bits mediante oMLX 0.8.9 con los datos de calibración que incluye dicha herramienta. Se elimina el codificador de visión del modelo base (ahorro de 0,7 GB) y se mantiene la cabeza de predicción multi-token (MTP), que permite a servidores compatibles generar varios tokens por paso.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO para esta variante. El autor indica que para ajustes de muestreo y límites del modelo se consulte la model card original de Qwen3.5-4B.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y tool calling / function calling, específicamente validado por el autor para invocar "agent skills".
- Ejecución de agentes en local con flujos de varios pasos, orientada a consultar y usar datos abiertos del sistema energético de EE. UU.
- Generación acelerada mediante la cabeza MTP en servidores que la soporten.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y vídeo: no soportadas en esta build (el codificador de visión fue eliminado).

## Casos de uso

- Agentes locales con agent skills: el modelo actúa como planificador que decide qué skill invocar y con qué parámetros; el autor lo valida precisamente en este escenario y reporta que la precisión de 8 bits reduce las llamadas incorrectas frente a una build de 4 bits.
- Consulta de datos abiertos energéticos: integrado en un pipeline que expone las APIs de Catalyst Cooperative como herramientas, el modelo traduce preguntas en lenguaje natural a llamadas estructuradas y resume los resultados.
- Asistente de escritorio en Mac de 8 GB: al ocupar 4,6 GB de pesos, deja margen para el sistema y para el contexto, lo que permite ejecutar un chatbot de texto sin conexión.
- Automatización de tareas de desarrollo en local: con function calling puede orquestar scripts y utilidades CLI en flujos de varios pasos sin enviar datos a servicios externos.
- Procesamiento por lotes de texto en Apple Silicon: la generación con MTP reduce el coste por token en servidores oMLX, útil para resúmenes y clasificación de documentos.
- Entorno de evaluación de agentes: sirve como línea base reproducible y de bajo coste para comparar el comportamiento de skills entre cuantizaciones (4 bits frente a 8 bits) y frente a los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato empírico aportado por el autor es cualitativo: una build de 4 bits "casi siempre" invocaba mal las skills, mientras que esta build de 8 bits y los pesos originales "rara vez" lo hacían. No se ofrecen tasas de acierto ni métricas numéricas.

## Requisitos de hardware

- VRAM/memoria unificada: 4,6 GB de pesos; el autor lo destina a Macs con 8 GB de memoria, dejando el resto para el sistema y la ventana de contexto.
- Plataforma: Apple Silicon (formato MLX); no es un artefacto utilizable directamente en CUDA.
- GPU recomendadas: no disponibles para esta build; el autor no lista modelos concretos de Apple (M1, M2, M3, M4).
- Cabe en GPU de consumo: sí, en equipos Apple con 8 GB o más de memoria unificada; en GPU NVIDIA no aplica sin conversión previa.
- Opciones de despliegue: servidores MLX compatibles, en particular oMLX (ruta de ejemplo `~/.omlx/models`); la cabeza MTP requiere un servidor que sepa aprovecharla. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo afirma que MTP permite generar más rápido en servidores compatibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-oQ8e-mtp-text (esta build) | No disponible | No disponible | MLX safetensors, 4,6 GB | Apache 2.0 | Solo texto, 8 bits, con MTP |
| Qwen/Qwen3.5-4B (original) | No disponible | No disponible | BF16 | Apache 2.0 | Incluye codificador de visión; mayor huella de memoria |
| Build de 4 bits de Qwen3.5-4B probada por el autor | No disponible | No disponible | No disponible | Apache 2.0 | Según el autor, fallaba casi siempre al invocar skills |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sin visión: esta build no puede procesar imágenes ni vídeo; cualquier caso de uso multimodal requiere el modelo original.
- Precisión de cuantización: aunque es de 8 bits, sigue siendo una cuantización; el autor no publica métricas de degradación frente a BF16 más allá de la observación cualitativa sobre skills.
- Alucinación: no hay evaluación publicada; en tareas de tool calling un error de invocación puede propagarse a pasos posteriores del agente.
- Idiomas y contexto: no disponibles en la información proporcionada; deben consultarse en la model card de Qwen3.5-4B.
- Dependencia de plataforma: formato MLX, orientado a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repositorio.
- Soporte de MTP limitado: la aceleración por predicción multi-token solo se aprovecha en servidores que la implementen.
- Adopción mínima: 0 descargas y 0 likes en el momento de la consulta, sin verificación del recuento de parámetros.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base enlazadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/catalyst-cooperative/Qwen3.5-4B-oQ8e-mtp-text
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Organización: https://huggingface.co/catalyst-cooperative
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
- Agent skills de Catalyst Cooperative: https://docs.catalyst.coop/agent-skills/
- Issue con el detalle del trabajo: https://github.com/catalyst-cooperative/agent-skills/issues/92
