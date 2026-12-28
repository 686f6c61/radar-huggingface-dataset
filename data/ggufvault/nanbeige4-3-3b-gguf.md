# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es una reinterpretación cuantizada en formato GGUF del modelo de lenguaje Nanbeige4.3-3B, publicado por el usuario ggufvault. El modelo base pertenece a la familia Nanbeige (procedente de Nanbeige/Nanbeige4.2-3B) y está orientado a generación de texto conversacional y uso con agentes. Con 4.169.800.704 parámetros y una arquitectura NanbeigeForCausalLM, el modelo ofrece una ventana de contexto de 524.288 tokens, lo que lo hace especialmente apto para conversaciones de muy largo alcance y procesamiento de documentos extensos.

Esta versión concreta del repositorio no es un modelo entrenado de nuevo, sino una conversión estática en cuantizaciones K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada con llama.cpp, pensada para despliegue local en Ollama, LM Studio, jan y Open WebUI. Al ser Apache-2.0 y admitir plantilla ChatML con soporte de tool calling, resulta relevante para desarrolladores que necesitan ejecutar un LLM de calidad media en hardware de consumo sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (NanbeigeForCausalLM) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); versiones IMatrix aparte |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura NanbeigeForCausalLM, un transformer causal con implementación custom (custom_code en los tags de Hub). No se dispone de información pública en la ficha sobre el número exacto de capas, cabezas de atención, tamaño de vocabulario ni detalles de la estrategia de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La ventana de 524.288 tokens sugiere mecanismos de extensión de contexto, pero la ficha no describe si se trata de RoPE escalado, atención lineal u otra técnica.

Este repositorio GGUF proviene de una cuantización estática mediante llama.cpp usando el corpus de calibración bartowski_v6 (GGUFVault v6 Hybrid), con una mezcla que combina Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python Code Instructions. El proceso se ejecutó con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibración) para preservar precisión en chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto conversacional en inglés y chino con plantilla ChatML (compatible con Qwen y "thinking-ready").
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` con formato de argumentos JSON.
- Diseño orientado a agentes: los tags incluyen "agent" y plantilla de herramientas incluidas en el system prompt.
- Razonamiento matemático y de cadena de pensamiento (CoT) según el corpus de calibración (GSM8K).
- Generación de código, con instrucciones de código Python en el mix de calibración.
- Contexto de 524.288 tokens que permite conversaciones o documentos de muy largo alcance.
- Compatibilidad con motor llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Endpoints compatibles (tag endpoints_compatible en Hub).

## Casos de uso

- Atención al cliente automatizada: con 512K tokens de contexto se pueden mantener conversaciones multi-turno extensas con historial y base de conocimiento embebida, sin truncar el historial.
- Agentes de automatización de tareas: la plantilla ChatML con soporte XML de tool calling permite conectar el modelo a funciones externas (APIs, bases de datos, navegador) en flujos multi-paso.
- Generación de código en pipelines CI/CD: puede utilizarse para completar funciones, generar tests o revisar código en un flujo local sin enviar datos fuera de la organización, gracias a que el archivo GGUF se ejecuta en CPU o GPU consumer.
- Análisis de documentos largos: la ventana de 512K permite resumir contratos, informes o repositorios enteros en una sola pasada con Q4_K_M o Q5_K_M.
- Chat local privado: despliegue con Ollama o LM Studio en un portátil con 8-16 GB de RAM, sin enviar prompts a servicios externos.
- Asistentes bilingües en/zh: útil para equipos que operan en mercados con documentación en inglés y chino, por ejemplo soporte técnico o localización de producto.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: gracias al contexto extenso y al formato ChatML con system prompt personalizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K u otras métricas comparativas; únicamente menciona que el corpus de calibración incluye GSM8K y código Python para orientar la cuantización, pero sin valores numéricos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, aproximada):
  - Q8_0: ~4,5-5 GB
  - Q6_K: ~3,5-4 GB
  - Q5_K_M: ~3-3,5 GB
  - Q4_K_M: ~2,5-3 GB
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) permite Q5_K_M o Q6_K; para Q8_0 se recomienda al menos 8 GB (RTX 3070, RTX 4070, RTX 4090, A100 o H100 en entornos de servidor).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también es viable en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; en servidor se puede servir con llama.cpp server o endpoints compatibles. No se indica compatibilidad con vLLM (no disponible).
- Latencia y throughput estimados: no disponibles (la ficha no incluye mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | 4,17B | 512K | Apache-2.0 | GGUF cuantizado en Hugging Face | Orientado a agentes y chat en en/zh |
| Nanbeige/Nanbeige4.3-3B (base) | 4,17B | 512K | Apache-2.0 | Pesos originales (safetensors) | Modelo base sin cuantizar |
| Nanbeige/Nanbeige4.2-3B (lineage) | no disponible | no disponible | no disponible | Hugging Face | Versión previa de la familia |
| Alternativas 3B de contexto largo (Qwen, Llama) | ~3-4B | variable | variable (Apache/MIT/Llama) | amplia | No disponibles datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinación habitual en modelos de ~4B; conviene usar RAG o verificación externa en producción.
- La cuantización Q4_K_M introduce pérdida de precisión adicional frente al modelo base en tareas de razonamiento y código.
- La model card no detalla sesgos específicos, pero un modelo entrenado mayoritariamente en en/zh tenderá a sesgos culturales y lingüísticos correspondientes.
- Licencia Apache-2.0: permite uso comercial sin restricciones de atribución más allá de las estándar del modelo base; conviene verificar la licencia del modelo base Nanbeige4.3-3B (Apache-2.0 según la ficha).
- No está documentada la compatibilidad con vLLM ni con cuantizaciones dinámicas; las IMatrix están en otro repositorio.
- Al tratarse de una conversión por un tercero (ggufvault), no existe validación oficial del mantenedor del modelo original sobre la pérdida de calidad por cuantización.
- El contexto de 512K puede degradar la atención en tramos muy largos si no se aplican técnicas de extensión adecuadas; la ficha no documenta cómo se gestiona.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Lineage anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Cuantizaciones IMatrix: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
