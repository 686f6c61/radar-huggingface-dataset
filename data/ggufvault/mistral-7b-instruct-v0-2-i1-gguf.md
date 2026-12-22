# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Mistral-7B-Instruct-v0.2, publicado por el usuario ggufvault. Se trata de una conversión a formato GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI) del modelo original de Mistral AI, orientada a despliegue local en hardware de consumo.

El modelo base es un transformer decoder-only de 7.241.732.096 parámetros (7,24B) con arquitectura MistralForCausalLM, ventana de contexto de 32.768 tokens y licencia Apache 2.0. Esta edición i1-GGUF emplea cuantizaciones no lineales compactas IQ4_NL e IQ4_XS generadas con llama.cpp, con protección de tensores de salida y embeddings en Q8_0 y una calibración iMatrix basada en el corpus bartowski_v6.

Su relevancia radica en que permite ejecutar un modelo instructivo de 7B con contexto de 32K en GPUs de consumo (8-16 GB de VRAM) manteniendo una calidad razonable gracias a la cuantización con iMatrix, que reduce el error de cuantización respecto a los K-quants estándar en esos niveles de bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS (esta edición i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-Instruct-v0.2 emplea una arquitectura transformer decoder-only con atención grouped-query y sliding window attention, con una ventana de contexto máxima de 32.768 tokens. La versión instructiva deriva del preentrenamiento de Mistral-7B-v0.1 seguido de ajuste fino supervisado y optimización de preferencias (DPO) por parte de Mistral AI; los detalles exactos del dataset de entrenamiento del modelo base no están disponibles en la información proporcionada.

Esta cuantización ha sido generada con llama.cpp mediante el método iMatrix (calibración con importance matrix) sobre el corpus bartowski_v6, una mezcla híbrida de chat multi-turno, tool calling, código y chain-of-thought. La composición declarada incluye el archivo de calibración de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibración). Se aplica protección de tensores de salida y de embedding en Q8_0 (perfil sota_protect) para preservar la calidad en las capas más sensibles.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Mistral (etiquetas INST y SYSTEM_PROMPT).
- Razonamiento y matemáticas, con calibración específica sobre GSM8K.
- Generación de código, con calibración sobre instrucciones de código Python.
- Tool calling / function calling, con formato de prompt documentado que incluye bloque AVAILABLE_TOOLS y TOOL_CALLS.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declara soporte de visión, audio ni modo de razonamiento extendido (thinking) en esta ficha.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en un equipo de escritorio con GPU de consumo.
- Generación de código en entornos locales: la calibración incluye instrucciones de código Python y la plantilla soporta tool calling, por lo que puede integrarse en editores o asistentes de IDE que ejecuten llama.cpp u Ollama sin conexión a la nube.
- Automatización de agentes con function calling: el formato de prompt documentado con AVAILABLE_TOOLS y TOOL_CALLS permite construir agentes que invocan herramientas externas en flujos multi-paso.
- Procesamiento de documentos largos: la ventana de 32K tokens admite resumen, extracción de información y preguntas y respuestas sobre contratos, informes o artículos extensos en local.
- Prototipado y evaluación de pipelines de IA: al ser un GGUF de 7,24B con licencia Apache 2.0, es adecuado para experimentar con cuantizaciones IQ4 en entornos de investigación sin coste de API.
- Despliegue en entornos con requisitos de privacidad: la ejecución local mediante Ollama o LM Studio evita el envío de datos a servicios externos, útil en escenarios con datos sensibles.
- Educación y formación: permite demostrar conceptos de cuantización, iMatrix y despliegue de LLM en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con cuantización IQ4_XS/IQ4_NL (los archivos de 4 bits de un modelo de 7,24B ocupan del orden de 4 GB, más overhead de contexto KV). El repositorio completo ocupa 8,3 GB, lo que sugiere la presencia de múltiples archivos de cuantización.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más para cuantizaciones de 4 bits con contexto moderado; con contexto completo de 32K la caché KV aumenta los requisitos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Hugging Face |
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32.768 | Apache 2.0 | PyTorch/safetensors | Hugging Face |

La diferencia principal entre las tres variantes es el formato y el método de cuantización: la edición i1-GGUF aplica cuantizaciones no lineales IQ con iMatrix, mientras que el repositorio estándar ofrece K-quants clásicos y el modelo original está en precisión completa para fine-tuning o conversión propia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo preentrenado en corpus web, es esperable la presencia de sesgos típicos, aunque no se documentan aquí.
- Riesgo de alucinación: inherente a los modelos de 7B; la cuantización a 4 bits puede incrementar ligeramente el error respecto al modelo en precisión completa.
- Limitaciones de contexto o idioma: el contexto máximo es de 32.768 tokens; los idiomas soportados no están declarados en la información disponible, aunque el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; conviene conservar el aviso de licencia.
- Caveats para producción: las cuantizaciones IQ4_NL e IQ4_XS requieren versiones recientes de llama.cpp para soporte completo; el rendimiento puede degradarse en tareas sensibles a precisión numérica; la plantilla de chat debe copiarse correctamente desde el GGUF (tokenizer.chat_template) para evitar errores de formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
