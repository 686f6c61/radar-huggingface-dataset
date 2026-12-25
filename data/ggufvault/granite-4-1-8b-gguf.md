# ggufvault/granite-4.1-8b-GGUF

## Resumen

`ggufvault/granite-4.1-8b-GGUF` es una reedición cuantizada en formato GGUF del modelo base `ibm-granite/granite-4.1-8b` de IBM, preparada por el usuario ggufvault mediante la herramienta llama.cpp. El modelo original es un transformer causal de 8,79 mil millones de parámetros (arquitectura `GraniteForCausalLM`) con una ventana de contexto de 131.072 tokens, orientado a generación de texto conversacional, uso de herramientas y razonamiento.

La relevancia de esta ficha reside en que ofrece versiones estáticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) listas para ejecutarse en entornos locales con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de datacenter. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones significativas.

El repositorio tiene un tamaño de 29,1 GB e incluye la plantilla de chat Jinja2 verbatim del modelo base, con soporte explícito para llamadas a herramientas mediante etiquetas XML `<tools>` y `<tool_call>`, así como para inyección de documentos con etiquetas `<documents>`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parámetros totales | 8.791.592.960 (8,79B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también disponible el base en safetensors vía `ibm-granite/granite-4.1-8b`) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `GraniteForCausalLM`, un transformer causal decoder-only de 8,79B parámetros con ventana de contexto de 131.072 tokens. La model card de esta reedición no documenta el número de tokens de entrenamiento, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La contribución específica de esta reedición es la cuantización estática K-Quant mediante llama.cpp, calibrada con el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid", que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es una mezcla estratificada multidominio que cubre chat multi-turno, llamadas a funciones, razonamiento matemático con cadena de pensamiento y fragmentos de código. La plantilla de chat Jinja2 se incrusta en cada archivo `.gguf` y es compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Soporte de tool calling / function calling mediante un esquema XML explícito: el sistema inyecta las firmas de herramientas dentro de `<tools></tools>` y el modelo responde con objetos JSON dentro de `<tool_call></tool_call>`.
- Soporte de documentos externos: el sistema inyecta documentos en `<documents></documents>` y la plantilla instruye al modelo a responder alineándose estrictamente con los hechos proporcionados.
- Razonamiento matemático y de cadena de pensamiento (el corpus de calibración incluye `gsm8k`).
- Generación de código (el corpus de calibración incluye instrucciones de Python).
- Capacidades multilingües: no disponible (los metadatos del Hub no listan idiomas).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 131.072 tokens de ventana, manteniendo el historial completo de la interacción sin truncar.
- Asistentes con acceso a herramientas en local: gracias al soporte de tool calling con etiquetas `<tools>` y `<tool_call>`, se puede integrar en un orquestador que exponga funciones (búsqueda, cálculo, consultas a bases de datos) y dejar que el modelo decida cuándo invocar cada una.
- Generación de código en pipelines de CI/CD: el modelo puede revisar diffs, generar pruebas unitarias o proponer parches, ejecutándose en un contenedor con llama.cpp u Ollama sin depender de APIs externas.
- Asistente de documentación con RAG: la plantilla admite inyección de documentos en `<documents>`, lo que permite construir un asistente que responda estrictamente sobre los documentos recuperados y avise cuando la respuesta no está en ellos.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU con llama.cpp o en GPUs de consumo, habilitando prototipos y demos offline.
- Automatización de tareas matemáticas y de razonamiento: el corpus de calibración incluye `gsm8k`, por lo que el modelo es adecuado para resolver problemas aritméticos de varios pasos en flujos internos de análisis.
- Evaluación comparativa de cuantizaciones: al ofrecer cuatro niveles K-Quant del mismo modelo base, el repositorio sirve para medir el compromiso entre calidad y tamaño en un caso de uso concreto antes de fijar una versión en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada según tamaño de pesos; los archivos exactos por cuantización no están listados en la información proporcionada):
  - Q8_0: en torno a 9-10 GB de pesos, más overhead de contexto.
  - Q6_K: en torno a 7-8 GB.
  - Q5_K_M: en torno a 6-7 GB.
  - Q4_K_M: en torno a 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con contexto completo de 128K; RTX 4090 o RTX A6000 para uso individual con contexto moderado.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) siempre que se limite la longitud de contexto efectiva; las cuantizaciones Q6_K y Q8_0 requieren 12-16 GB para contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con la API de OpenAI mediante llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Reedición cuantizada del base de IBM |
| ibm-granite/granite-4.1-8b | 8,79B | 131.072 | Apache 2.0 | safetensors | Modelo base oficial |
| ggufvault/granite-4.1-8b-i1-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Variante iMatrix iQuants del mismo autor |

No se dispone en la información proporcionada de datos de rendimiento comparativo frente a otros modelos de la misma categoría (por ejemplo, Llama 3.1 8B o Qwen 2.5 7B), por lo que no se incluye comparación de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; deben asumirse los sesgos del modelo base `ibm-granite/granite-4.1-8b`.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual en esta reedición; la plantilla de documentos instruye a ceñirse a las fuentes, pero no garantiza que el modelo lo cumpla.
- Limitaciones de idioma: los metadatos del Hub no listan idiomas soportados, por lo que no se puede confirmar cobertura multilingüe más allá del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican cláusulas adicionales en la información proporcionada.
- Caveats para producción: el repositorio tiene 29,1 GB y las cuantizaciones K-Quant estáticas pueden degradar la calidad en tareas de razonamiento largo respecto al modelo base en bf16; conviene validar la cuantización elegida con una evaluación propia antes de fijarla. La plantilla de chat incrustada requiere `--jinja` en llama.cpp para funcionar correctamente.
- El modelo se distribuye como reedición de terceros (ggufvault), no como release oficial de IBM; para auditorías de procedencia conviene contrastar con el repositorio base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.1-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/granite-4.1-8b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
