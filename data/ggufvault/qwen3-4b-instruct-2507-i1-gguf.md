# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

Esta ficha cubre la cuantización GGUF `ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF`, publicada por ggufvault el 13 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. No es un modelo entrenado desde cero, sino una conversión a formatos de cuantización no lineal de la familia IQ del modelo instructivo `Qwen/Qwen3-4B-Instruct-2507` de Qwen, realizada con llama.cpp y pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 4.022.468.096 parámetros (4,02B), arquitectura `Qwen3ForCausalLM` y una ventana de contexto máxima declarada de 262.144 tokens. Al ser una cuantización de un modelo instructivo de 4B, resuelve el problema de desplegar un asistente conversacional y de razonamiento general en hardware modesto: portátiles, estaciones de trabajo con GPU de consumo y servidores sin aceleradores de datacenter.

Su relevancia ahora es la combinación de contexto de 256K con pesos comprimidos de perfil IQ y protección de tensores de embeddings y salida en Q8_0, lo que permite conservar calidad de salida a fracciones del tamaño original. El repositorio ocupa 6,9 GB en el Hub, acumula 3.261 descargas y no registra likes, dato coherente con un repositorio de cuantización reciente y especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (transformer causal, `transformers`, pipeline `text-generation`) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales compactas, perfil i1 / iMatrix, con protección Q8_0 de tensores de salida y embeddings) |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también metadatos `transformers`; los archivos Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repositorio separado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal estándar de la familia Qwen3, implementado en la librería `transformers` como `Qwen3ForCausalLM`. El nombre en el Hub mantiene `4B` y el número exacto de parámetros es 4.022.468.096; la model card no desglosa número de capas, dimensión oculta ni cabezas de atención, y no menciona componentes MoE, SSM ni híbridos. El contexto máximo declarado es de 262.144 tokens, si bien el autor no documenta la configuración de atención (tipo de RoPE, escalado o mecanismo de atención lineal) empleada para alcanzar esa longitud.

En lo relativo a entrenamiento, esta ficha corresponde a una cuantización, no a un entrenamiento completo: no hay información sobre datos de preentrenamiento, refinamiento supervisado ni métodos de alineación (RLHF o DPO) del modelo base. Lo que sí está documentado es el proceso de cuantización: corpus de calibración `bartowski_v6`, descrito como "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de paso son `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración, y se emplea el perfil de protección de tensores `sota_protect` con referencia `bartowski_v6`.

El formato de chat es ChatML, copiado literalmente de `Qwen/Qwen3-4B-Instruct-2507` (plantilla Jinja2 de 2.630 caracteres, lista para `--jinja`), con tokens de parada/EOS `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son `temperature=0.7`, `top_p=0.8` y `top_k=20`.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla ChatML.
- Soporte de tool calling y function calling: la plantilla incluye un bloque `# Tools` con firmas en JSON dentro de etiquetas `tools`, y la respuesta del asistente se emite como objeto JSON en etiquetas `tool_call`.
- Soporte de mensajes de rol `tool` con respuestas dentro de etiquetas `tool_response`, lo que permite flujos de agente en varios pasos.
- Razonamiento y matemáticas: el corpus de calibración incluye GSM8K y cadena de pensamiento, lo que indica (sin garantizar por sí solo el rendimiento) soporte de razonamiento aritmético elemental.
- Generación de código: el corpus de calibración incluye instrucciones de Python (`python_code_instructions_18k_alpaca`).
- Ventana de contexto declarada de 262.144 tokens, apta para documentos largos, aunque no se documenta configuración de atención ni comportamiento efectivo a esa longitud.
- Multilingüismo: no disponible; la información proporcionada no enumera idiomas soportados.
- No se declaran capacidades de visión, audio ni modo de reflexión explícito en la información disponible.

## Casos de uso

- Asistente local de escritorio: empaquetado con Ollama o LM Studio, el modelo puede gestionar conversaciones multi-turno en un portátil sin depender de la nube, gracias a un tamaño de 4,02B parámetros que cabe en memorias compartidas de 8 a 16 GB.
- Agente con uso de herramientas: la plantilla ChatML con bloques `# Tools` y etiquetas `tool_call`/`tool_response` permite construir agentes que invocan APIs de consulta, búsqueda o ejecución de código en varios pasos y reinyectan el resultado como mensaje de rol `tool`.
- Análisis de documentos extensos: con una ventana declarada de 262.144 tokens, es posible cargar contratos, informes o transcripciones largas y hacer preguntas sobre su contenido, aunque conviene validar el comportamiento efectivo más allá de unos pocos miles de tokens.
- Asistencia de programación en pipelines locales: el modelo puede generar fragmentos de Python y explicaciones, integrándose en editores o scripts de automatización; al cuantizarse con corpus que incluye código, es coherente con tareas de autocompletado y refactorización asistida.
- Generación de borradores y resumen en procesos por lotes: desplegado con llama.cpp o vLLM en un único acelerador, puede procesar volúmenes grandes de tickets, incidencias o reseñas para clasificación y resumen, con coste marginal cero de API.
- Endpoint compatible con API de chat: el repositorio está etiquetado como `endpoints_compatible`, de modo que puede servirse detrás de un endpoint HTTP compatible con OpenAI y consumirse desde aplicaciones existentes sin cambiar el cliente.
- Privacidad y cumplimiento en entornos regulados: al ser Apache 2.0 y ejecutarse íntegramente en infraestructura propia, es adecuado para documentos sensibles que no pueden salir de la red corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye la etiqueta `eval-results`, pero no presenta cifras concretas de MMLU, HumanEval, GSM8K ni de perplejidad comparativa para las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M. No se deben extrapolar resultados del modelo base sin datos de validación publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del archivo elegido. Con IQ4_NL e IQ4_XS se espera un peso en torno a 2,2-2,5 GB para 4,02B parámetros, más overhead de contexto KV (que crece de forma lineal con la longitud de contexto elegida). Con IQ3_M, el peso baja previsiblemente de los 2 GB. Estas cifras son estimaciones por regla general, no valores publicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM dedicada puede con IQ4_NL o IQ4_XS si se limita la longitud de contexto. Con 262.144 tokens de contexto activos, se necesitarán decenas de GB adicionales de KV cache, por lo que solo sería viable en A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, asumiendo longitud de contexto moderada (4K-32K); con 8 GB se puede usar IQ4_XS o IQ3_M y contexto corto; con GPUs de 6 GB o menos conviene IQ3_M y `--no-kv-offload` selectivo.
- Opciones de despliegue: llama.cpp (`--jinja` para la plantilla embebida), Ollama, LM Studio, Jan, Open WebUI; también vLLM y TGI si se importa el modelo base en safetensors, ya que el repositorio GGUF no es el formato nativo de esos servidores. El repositorio está etiquetado `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas en la información proporcionada; para un modelo de 4B con cuantización de 3-4 bits en una GPU de consumo, son esperables decenas de tokens por segundo, pero no hay cifra verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF (este) | 4,02B | 262.144 | IQ4_NL, IQ4_XS, IQ3_M (GGUF) | Apache 2.0 | Hub, 3.261 descargas |
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) | Apache 2.0 | Repositorio separado citado en la model card |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,02B | 262.144 | safetensors (sin cuantizar) | Apache 2.0 | Modelo base referenciado |

Las tres alternativas comparten arquitectura, parámetros, contexto y licencia; la diferencia está en el formato y el nivel de compresión. No hay modelos de terceros comparables documentados en la información proporcionada, ni datos de rendimiento que permitan ordenarlos por calidad. Para otras alternativas de la misma categoría (modelos instructivos de ~4B con contexto largo) no hay datos disponibles en esta búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La información proporcionada no documenta evaluación de sesgos del modelo base.
- Riesgo de alucinación: el modelo es un transformer causal de 4B cuantizado a 3-4 bits; no hay evaluación publicada de fidelidad factual ni de tasas de alucinación. Debe verificarse la salida en usos con consecuencias.
- Pérdida de calidad por cuantización: IQ4_NL, IQ4_XS e IQ3_M son cuantizaciones agresivas. La model card no publica perplejidad ni benchmarks comparativos, por lo que no es posible cuantificar la degradación frente al modelo base en safetensors.
- Longitud de contexto: los 262.144 tokens son el máximo declarado por el modelo; mantener contextos muy largos exige cantidades de KV cache muy elevadas, y no se documenta la precisión efectiva a longitudes extremas. La cuantización de la KV cache no se especifica.
- Idiomas: no disponibles; no se enumeran idiomas soportados en la información proporcionada, por lo que no es posible garantizar el rendimiento en castellano u otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. Conviene verificar las condiciones del modelo base `Qwen/Qwen3-4B-Instruct-2507` por si añadiese términos adicionales.
- Compatibilidad de plantilla: la plantilla ChatML es de 2.630 caracteres y requiere `--jinja` en llama.cpp o un runtime que la analice; si el runtime no la soporta, el tool calling y el formato de conversación no funcionarán correctamente.
- Tool calling: el formato usa etiquetas `tools`, `tool_call` y `tool_response`; puede requerir `--jinja` y parseo del objeto JSON, y no está documentado si el modelo base fue entrenado específicamente para este formato XML o solo lo hereda de la plantilla.
- Datos de calibración: el perfil IQ depende del corpus de calibración `bartowski_v6`; su composición (chat, tools, código, CoT) no garantiza calidad en dominios no representados, como textos jurídicos o técnicos especializados.
- Repositorio reciente: creado el 13 de diciembre de 2026 y con 0 likes; la comunidad de validación es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio GGUF estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
