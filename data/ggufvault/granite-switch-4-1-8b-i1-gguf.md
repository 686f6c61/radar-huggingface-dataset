# ggufvault/granite-switch-4.1-8b-i1-GGUF

## Resumen

`ggufvault/granite-switch-4.1-8b-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato IQ4_NL e IQ4_XS generadas con llama.cpp a partir del modelo base `ibm-granite/granite-switch-4.1-8b` de IBM, publicado por el usuario ggufvault. El modelo subyacente pertenece a la familia Granite 4.1 y está etiquetado como "decision-model": una arquitectura `GraniteSwitchForCausalLM` de 9.770 millones de parámetros con una ventana de contexto de 131.072 tokens, pensada para tareas conversacionales y de toma de decisiones con adaptadores especializados.

La relevancia de esta publicación radica en que traduce un modelo de ~10B parámetros con contexto de 128K a formatos compactos no lineales (IQ*) con protección de tensores de salida y embeddings en Q8_0, lo que permite ejecutarlo en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El modelo base expone mediante su plantilla Jinja2 una serie de adaptadores seleccionables (guardian-core, answerability, citations, hallucination_detection, query_clarification, query_rewrite y decision) que se activan con tokens especiales concretos, una característica poco habitual en modelos abiertos de este tamaño.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la model card no documenta de forma detallada el proceso de entrenamiento del modelo base ni publica resultados de benchmarks para esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteSwitchForCausalLM (`granite_switch`), transformer de decodificación con adaptadores (LoRA/aLoRA) |
| Parametros totales | 9,77B (metadatos del Hub: 9.963.933.696 pesos) |
| Parametros activos | No es MoE; no disponible/sin datos de parámetros activos mapados |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / i1-GGUF), con protección de tensores de salida y embeddings en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-switch-4.1-8b`, un transformer causal con cabeza `GraniteSwitchForCausalLM` de 9,77B parámetros. Se trata de un modelo etiquetado como "decision-model" que incorpora adaptadores modulares invocados mediante tokens especiales en la plantilla de chat: `guardian-core`, `answerability`, `citations`, `hallucination_detection`, `query_clarification`, `query_rewrite` y `decision`. Algunos de estos adaptadores son de tipo LoRA y otros aLoRA, con sitios de invocación específicos en la cabecera de rol. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se aplicó RLHF o DPO sobre el modelo base; esos datos no están disponibles en la información proporcionada.

La cuantización ha sido realizada por ggufvault con llama.cpp y perfil iMatrix (`sota_protect`, corpus de referencia `bartowski_v6`), un corpus de calibración híbrido descrito como "Chat + Tool + Code + CoT" compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El propósito declarado es equilibrar la calibración entre chat multi-turno, llamadas a función/herramientas, razonamiento matemático y código. Los cuantizados IQ* son no lineales y compactos, manteniendo en Q8_0 los tensores de embeddings y salida para minimizar degradación en la capa final.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 131.072 tokens.
- Llamada a herramientas y funciones mediante etiquetas XML `<tools>` y `<tool_call>` con argumentos en JSON.
- Cambio entre adaptadores especializados dentro de una misma inferencia: detección de alucinaciones, declaración de citas, reescritura y clarificación de consultas, evaluación de answerability y toma de decisiones.
- Razonamiento multi-paso y cadenas de pensamiento (el corpus de calibración incluye CoT).
- Capacidad de código (el corpus de calibración incluye Python de `python_code_instructions_18k_alpaca`).
- Razonamiento matemático (el corpus de calibración incluye GSM8K).
- Capacidades multilingües: no disponibles; la model card no documenta idiomas.
- Modo "decision" para clasificación o elección de acciones invocado con el token `<|decision|>`.

## Casos de uso

- Enrutado de decisiones en agentes: emplear el adaptador `decision` para clasificar intenciones o seleccionar herramientas en pipelines con múltiples acciones posibles, aprovechando la invocación mediante token especial.
- Detección de alucinaciones en respuestas generadas: activar el adaptador `hallucination_detection` sobre la respuesta de otro modelo o de sí mismo para filtrar salidas antes de mostrarlas al usuario.
- Atención al cliente con contexto largo: gestionar conversaciones multi-turno de hasta 131.072 tokens con historial completo, reescritura de consultas (`query_rewrite`) y clarificación cuando la pregunta es ambigua.
- Asistentes con citas verificables: activar `citations` para que el modelo marque fuentes de las afirmaciones en informes o respuestas sobre documentos, útil en RAG corporativo.
- Ejecución local en portátiles o equipos de consumo: desplegar la cuantización IQ4_XS en LM Studio o Ollama para prototipar chatbots y asistentes de programación sin necesidad de GPU de datacenter.
- Evaluación de answerability en sistemas de QA sobre documentación: usar `answerability` para decidir si el contexto recuperado contiene suficiente información antes de generar una respuesta, evitando respuestas inventadas.
- Asistente de programación con tool calling: integrar en flujos donde el modelo emite llamadas a herramientas en formato XML/JSON para consultar APIs o ejecutar tests en un bucle de agente.
- Filtrado de contenido y moderación auxiliar: usar `guardian-core` como capa de control previa a la generación en sistemas con políticas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodología de cuantización (perfil iMatrix, corpus bartowski_v6 y protección Q8_0 de embeddings/salida), pero no incluye tablas de MMLU, HumanEval, GSM8K u otras evaluaciones para esta cuantización concreta ni para el modelo base.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 5-6 GB para IQ4_XS, 5,5-6,5 GB para IQ4_NL (el repo completo ocupa 16,3 GB porque contiene ambos formatos y varios ficheros; cada fichero individual ronda los 5-6 GB). Con los embeddings/salida en Q8_0 añade algo de sobrecarga.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 4080/4070 Ti (16 GB) para contexto largo con KV cache; A100 40/80 GB o H100 para producción con batched inference en vLLM o TGI. La cuantización permite también RTX 3060 12 GB o RTX 4060 Ti 16 GB a 4K-8K de contexto.
- En GPU de consumo: sí cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, y en Apple Silicon M2/M3 con 16-32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos listados en la model card). Para servidores con throughput alto, llama.cpp server con batching o un despliegue de los pesos originales en vLLM/TGI.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens/s en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| granite-switch-4.1-8b (esta cuantizacion) | 9,77B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) en ggufvault; Q8_0/Q6_K/Q5_K_M/Q4_K_M en ggufvault/granite-switch-4.1-8b-GGUF | Adaptadores LoRA/aLoRA integrados, modelo "decision" |
| ibm-granite/granite-switch-4.1-8b (original) | 9,77B | 131.072 | Apache 2.0 | Pesos originales en Hugging Face | Mismo modelo sin cuantizar |
| Otros modelos ~8B de la familia Granite 4.1 | No disponible para esta ficha | No disponible | Apache 2.0 (habitual en la familia) | Hugging Face | No hay detalles verificables en la información proporcionada |

No hay datos de benchmarks comparativos en la información disponible que permitan compara rendimiento con alternativas como Llama 3.1 8B, Qwen 2.5 7B o Gemma 2 9B; por tanto, la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados para esta cuantización, por lo que no se puede garantizar la pérdida de precisión respecto al modelo original.
- La cuantización IQ4_NL/IQ4_XS tiene pérdida inherente frente a BF16; para aplicaciones sensibles a precisión (código, matemáticas, citas) conviene validar contra el modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada. Al ser cuantizado a partir de un modelo base de IBM, heredará los sesgos del modelo original, que no están documentados aquí.
- Riesgo de alucinación: aunque el modelo incorpora un adaptador `hallucination_detection`, no hay métricas publicadas de su efectividad ni de la tasa de alucinación.
- Idiomas soportados: no documentados; no se garantiza buen rendimiento fuera del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que las obligaciones de atribución del modelo base IBM se cumplen.
- Advertencias para producción: la plantilla de chat requiere `--jinja` en llama.cpp/Ollama; los adaptadores se activan mediante tokens especiales, por lo que un cliente que no respete la plantilla puede obtener comportamiento incorrecto. El tamaño del repo (16,3 GB) puede confundir al descargar: no cargar todos los ficheros a la vez.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/ggufvault/granite-switch-4.1-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Cuantizaciones K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/granite-switch-4.1-8b-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de marca del autor (referenciada en la model card): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Paper, blog o demo oficial: no disponible
