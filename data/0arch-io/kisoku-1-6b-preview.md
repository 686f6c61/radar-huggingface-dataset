# 0arch-io/kisoku-1.6b-preview

## Resumen

Kisoku 1.6B Preview es un modelo de lenguaje de 1.601 millones de parametros entrenado desde cero por 0ARCH, no un fine-tune de otro modelo. Los pesos se inicializaron de forma aleatoria y se preentrenaron en TPUs de Google, seguido de un ajuste conversacional. Esta version es una vista previa: el modelo base ha completado solo la etapa 1 de un plan de 3 etapas de preentrenamiento (unos 417B de los ~510B tokens previstos).

La arquitectura es un decoder denso al estilo Qwen3 que carga como `Qwen3ForCausalLM`, con QK-norm, grouped-query attention, SwiGLU y embeddings de entrada/salida atados. Tiene 22 capas, tamano oculto 2048, 16 cabezas de consulta y 4 de clave/valor con dimension de cabeza 128, MLP de 8192 y vocabulario de 128.256 tokens (tokenizer de Llama 3.2). El contexto es de 4096 tokens.

Es relevante por dos motivos: es un ejercicio de entrenamiento from-scratch completamente documentado (mezcla de datos, optimizador Muon, MaxText sobre TPU v4-32) y se distribuye sin ajuste de seguridad, orientado a respuestas directas. La version completa (base y chat) ya esta publicada y sustituye a esta preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder denso tipo Qwen3 (QK-norm, GQA, SwiGLU, embeddings atados) |
| Parametros totales | 1.600.749.056 (1.601B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio aparte (llama.cpp/Ollama); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles |
| Licencia | MIT (pesos); tokenizer bajo Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con 22 capas, hidden size 2048, 16 cabezas de consulta y 4 de clave/valor (GQA) con head dim 128, MLP de 8192 y vocabulario de 128.256 tokens. Usa QK-norm, SwiGLU, embeddings de entrada/salida atados y RoPE con theta 5.000.000. Carga directamente como `Qwen3ForCausalLM`.

El preentrenamiento (etapa 1 de 3) consistio en 199.000 pasos de 2,1M tokens, unos 417B tokens en total, sobre un TPU v4-32 con MaxText. La mezcla de datos fue: Nemotron-CC 35%, Ultra-FineWeb 35%, StarCoder 16%, FineMath 6%, OpenWebMath 4% y MegaMath-Web-Pro 4%. Se uso el optimizador Muon para matrices y AdamW para embeddings y normas, con learning rate pico de 3e-4 y weight decay 0,1. El ajuste conversacional uso 432.702 conversaciones (303M tokens) en dos pasadas, learning rate 5e-5 con decaimiento coseno y perdida solo sobre respuestas del asistente. Las fuentes fueron SmolTalk2 (323.226 conversaciones), Hermes-3 (99.541), no_robots (9.436) y 499 ejemplos de identidad de Kisoku. Antes del entrenamiento se filtraron las conversaciones eliminando turnos del asistente con rechazos, avisos de "as an AI language model" o que afirmaran ser otro modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Seguimiento de instrucciones y finalizacion limpia del turno.
- Generacion de codigo basico (el ejemplo de la model card implementa una funcion de primalidad correcta).
- Explicaciones factuales sencillas (por ejemplo, dispersion de Rayleigh).
- Plantilla de chat integrada via `apply_chat_template`.
- Sin modo de razonamiento explicito ni etiquetas think.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de vision ni audio.
- Sin ajuste de seguridad: responde de forma directa en lugar de rechazar o moralizar.

## Casos de uso

- Prototipado rapido de chatbots: el modelo mantiene conversaciones multi-turno y sigue instrucciones, adecuado para validar interfaces de chat antes de pasar a modelos mayores.
- Experimentacion educativa con entrenamiento from-scratch: sirve como referencia reproducible de un pipeline completo (MaxText, Muon, mezcla de datos) para quienes estudian el entrenamiento de LLM.
- Generacion de codigo en scripts auxiliares: puede producir funciones cortas y auto-contenidas (como el ejemplo de primalidad), util en herramientas internas de baja criticidad.
- Despliegue en hardware modesto: con 1,6B parametros y builds GGUF para llama.cpp y Ollama, cabe en equipos consumer para tareas de generacion local.
- Generacion de texto creativo sin restricciones: al no tener ajuste de seguridad, es apropiado para entornos controlados donde se requiere respuesta directa (ficcion, guiones, contenido de nicho), asumiendo la responsabilidad de uso.
- Base para fine-tuning propio: al ser un modelo pequeno y con licencia MIT, sirve como punto de partida para adaptar a dominios concretos con recursos limitados.
- Evaluacion comparativa de modelos pequenos: util como baseline de 1,6B en pruebas internas de calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el registro de entrenamiento y las graficas de benchmarks estan en 0arch.io/kisoku, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, unos 3,2 GB para los pesos; con overhead de activaciones y cache KV, aproximadamente 4-6 GB. En cuantizacion de 8 bits, alrededor de 1,7 GB; en 4 bits, alrededor de 1 GB (estimaciones segun tamano, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060/4060, RTX 4090, A100, H100). Para cuantizaciones de 4 bits, GPUs con 4-6 GB pueden ser suficientes.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6-8 GB o mas, especialmente usando GGUF.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), llama.cpp y Ollama mediante el repositorio GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kisoku 1.6B Preview | 1,601B | 4096 | MIT (tokenizer Llama 3.2) | Entrenado from-scratch, sin safety tuning, solo ingles |
| Qwen3 1.7B | ~1,7B | mayor (familia Qwen3) | Apache 2.0 (familia Qwen3) | Arquitectura de referencia; el contexto exacto de esta variante no esta confirmado en la informacion disponible |
| Llama 3.2 1B | ~1,2B | 128K | Llama 3.2 Community License | Multilingue, con safety tuning |
| SmolLM2 1.7B | ~1,7B | 8192 | Apache 2.0 | Entrenado con datos publicos, con alineamiento |

Los datos de contexto y licencia de los modelos comparables se basan en conocimiento general y pueden variar; no se dispone de comparaciones de rendimiento publicadas para Kisoku.

## Limitaciones y advertencias

- Matematicas y razonamiento multi-paso debiles: en el ejemplo de la model card ("3 manzanas, compra 5 mas, come 2") respondio 11 en lugar de 6. Las etapas 2 y 3 de preentrenamiento abordan esto.
- Conocimiento especializado escaso y tendencia a inventar datos con seguridad, como es habitual en modelos de 1,6B. Verificar hechos relevantes.
- Solo ingles y contexto limitado a 4096 tokens.
- Sin ajuste de seguridad: puede generar contenido inapropiado o danino; el usuario es responsable del uso.
- Licencia: los pesos son MIT, pero el tokenizer esta bajo Llama 3.2 Community License. Los datos de ajuste incluyen no_robots (CC BY-NC 4.0), lo que puede condicionar el uso comercial; revisar las licencias de los datasets.
- Es una preview sustituida por la version completa; no recomendada para produccion nueva.
- Riesgo de alucinacion elevado por tamano y etapa de entrenamiento.

## Enlaces

- Hugging Face (preview): https://huggingface.co/0arch-io/kisoku-1.6b-preview
- GGUF (llama.cpp/Ollama): https://huggingface.co/0arch-io/kisoku-1.6b-preview-GGUF
- Version completa base: https://huggingface.co/0arch-io/kisoku-1.6b
- Version completa chat: https://huggingface.co/0arch-io/kisoku-1.6b-chat
- Registro de entrenamiento y benchmarks: https://0arch.io/kisoku
- Web del autor: https://0arch.io
- MaxText: https://github.com/AI-Hypercomputer/maxtext
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
