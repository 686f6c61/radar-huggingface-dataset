# ggufvault/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Mistral-7B-Instruct-v0.2-GGUF es una reedición cuantizada del modelo Mistral-7B-Instruct-v0.2 de Mistral AI, publicada por el usuario ggufvault en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y otros motores de inferencia local. El modelo base es un transformer decoder-only de 7.241.732.096 parámetros (7,24B) con una ventana de contexto de 32.768 tokens, ajustado para instrucciones y conversación.

El problema que resuelve esta versión es el despliegue local eficiente: al ofrecer cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), reduce el peso en disco y la memoria necesaria para inferencia respecto a los pesos originales en punto flotante, manteniendo un compromiso razonable de calidad. Es relevante ahora porque permite ejecutar un modelo de 7B con contexto de 32K en hardware de consumo (GPU de gama media o incluso CPU), algo que interesa a desarrolladores que quieren prototipar agentes conversacionales o pipelines de texto sin depender de APIs externas.

La licencia Apache 2.0 del modelo base facilita el uso comercial, lo que lo convierte en una opción habitual para pruebas de concepto y despliegues on-premise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas vía llama.cpp); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only estándar de la familia Mistral, con 7,24B de parámetros y una ventana de contexto de 32.768 tokens. No es un modelo MoE ni híbrido SSM: es una arquitectura densa convencional con atención por ventana deslizante y atención completa alternadas, características de la serie Mistral-7B.

Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo. La conversión se realizó con llama.cpp mediante K-Quants estáticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) usando el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración indicados son `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración.

El repositorio incluye la plantilla de chat Jinja2 copiada del modelo original (formato Mistral, con soporte de `--jinja`), y los tokens de parada/EOS son `[/INST]` y `</s>`.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat Mistral.
- Razonamiento y matemáticas básicas, con soporte de chain-of-thought en el corpus de calibración.
- Generación de código, reforzada en la calibración con `python_code_instructions_18k_alpaca`.
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` documentado en la model card.
- Capacidad de seguimiento de instrucciones (modelo Instruct).
- Ventana de contexto de 32.768 tokens para conversaciones y documentos largos.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base tiene soporte multilingüe parcial, pero no se documenta en esta ficha).
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 32.768 tokens de ventana, manteniendo el hilo de la conversación y el system prompt a lo largo de sesiones extensas.
- Asistente de código en local: con Q4_K_M o Q5_K_M puede ejecutarse en una GPU de consumo y usarse como copiloto de programación en entornos sin conexión o con requisitos de privacidad, integrándose en editores vía llama.cpp u Ollama.
- Agentes con tool calling: el formato `[AVAILABLE_TOOLS]`/`[TOOL_CALLS]` permite construir agentes que invocan funciones externas (APIs, bases de datos) en flujos de varios pasos, con el modelo decidiendo qué herramienta llamar.
- Resumen y análisis de documentos largos: la ventana de 32K permite procesar informes, contratos o artículos completos en una sola pasada para extraer resúmenes o responder preguntas sobre el contenido.
- Prototipado de chatbots on-premise: al ser Apache 2.0 y ejecutarse con Ollama o LM Studio, es adecuado para pruebas de concepto internas sin coste de API ni envío de datos a terceros.
- Generación de texto en pipelines de CI/CD: puede integrarse como paso de generación de documentación, mensajes de commit o descripciones de cambios en flujos automatizados, usando llama.cpp en modo servidor.
- Clasificación y extracción de información estructurada: con prompts adecuados y el formato de chat Mistral, puede extraer entidades o clasificar tickets en lotes procesados localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibración, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K u otras) para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada por tamaño de pesos):
  - Q8_0: en torno a 7,7 GB de pesos; ~8-9 GB de VRAM con overhead de contexto.
  - Q6_K: en torno a 5,9 GB de pesos; ~7 GB de VRAM.
  - Q5_K_M: en torno a 5,1 GB de pesos; ~6 GB de VRAM.
  - Q4_K_M: en torno a 4,4 GB de pesos; ~5-6 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso intensivo en local.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB (Q4_K_M/Q5_K_M) hasta 12-16 GB para Q8_0 con contexto amplio. También puede ejecutarse en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card); también compatible con servidores compatibles con la API de OpenAI mediante llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización K-Quant estática del Mistral-7B-Instruct-v0.2 |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar; requiere más VRAM |
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variante iMatrix/iQuant del mismo autor, orientada a cuantizaciones más agresivas |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; el modelo base Mistral-7B-Instruct-v0.2 puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier LLM de 7B; no se han publicado evaluaciones de fidelidad en esta ficha.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens, pero no se documentan idiomas soportados; el rendimiento en idiomas distintos del inglés puede degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de los datos de calibración empleados.
- Caveats para producción: al ser una cuantización, la calidad puede degradarse respecto al modelo original, especialmente en Q4_K_M; se recomienda validar en la tarea concreta. La model card no incluye benchmarks que cuantifiquen esa pérdida.
- El repositorio es una reedición de terceros (ggufvault), no oficial de Mistral AI; la trazabilidad de la conversión depende de la documentación del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Variante iQuant del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
