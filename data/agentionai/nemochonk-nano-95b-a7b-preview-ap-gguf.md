# agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview AP GGUF es una cuantización GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por AgentionAI. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) de Mistral AI con 95.192.439.439 parámetros totales y aproximadamente 6.700 millones de parámetros activos por token, junto con una ventana de contexto de 1 millón de tokens según la model card.

Esta variante concreta, denominada "AP" (fast checkpoint), está optimizada para velocidad de decodificación: mantiene los pesos de los expertos en el formato MXFP4 original de Mistral sin alterarlos y recodifica el resto de pesos con un codificador propio de AgentionAI en tipos estándar de llama.cpp (Q4_K, Q6_K, Q8_0). El resultado ocupa 51,4 GB frente a los 58,0 GB de la versión de calidad completa y alcanza aproximadamente el doble de velocidad de decodificación, con una divergencia KL media de 0,0051 a 0,0121 y coincidencia del token top entre el 93 % y el 98,3 % según el tipo de texto evaluado.

Su relevancia práctica radica en que permite ejecutar un MoE de ~95B parámetros con contexto de 1M tokens en hardware más modesto, a costa de requerir una compilación específica de llama.cpp (PR #35028) que aún no está integrada en la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según tags del repo (mistral, moe) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~6.700 millones (según la model card: "6.7B active") |
| Longitud de contexto | 1.000.000 tokens (según la model card) |
| Tipos de cuantizacion | Expertos en MXFP4 (copia bit a bit); resto en Q4_K, Q6_K y Q8_0; proyector de visión en F16; cabeza MTP en Q6_K con normas F32 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license_name: mistral-5-ecosystem-open-weight`) |
| Formato de pesos | GGUF (dos shards de 25,5 GB y 25,9 GB), más `mmproj` F16 (3,3 GB) y draft MTP Q6_K (1,8 GB) |
| Tamano del repo | 56,5 GB |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `9cd610c3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de Mistral AI: 95,2B parámetros totales con aproximadamente 6,7B activos por token. La model card indica una ventana de contexto de 1 millón de tokens y la existencia de una cabeza de multi-token prediction (MTP) que predice 3 tokens por adelantado, empaquetada como bloque `blk.40` con 27 tensores y publicada como GGUF independiente para usarse como borrador especulativo en runtimes que lo soporten.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO: la información proporcionada no cubre esos detalles. La innovación técnica destacable de esta publicación es la cuantización híbrida de AgentionAI: los pesos de los expertos se preservan en MXFP4 sin pérdida y el resto se recodifica con un codificador propio en tipos estándar de llama.cpp, lo que reduce el tamaño de 58,0 GB a 51,4 GB y duplica la velocidad de decodificación manteniendo alta fidelidad de distribución (KL media entre 0,0051 en código y 0,0121 en texto general).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo configurable mediante el parámetro `reasoning_effort` de la plantilla de chat (la model card menciona "etiquetas think" asociadas a este modo).
- Procesamiento de imágenes: incluye un proyector de visión opcional `mmproj-Nano-95B-A7B-F16.gguf` de 3,3 GB para entrada de imagen.
- Decodificación especulativa mediante la cabeza MTP publicada como archivo separado (`mtp-Nano-95B-A7B-Q6_K.gguf`), con predicción de 3 tokens hacia delante. No se ha medido la tasa de aceptación del borrador.
- Contexto largo de hasta 1M tokens según la model card.
- Plantilla de chat propia aplicable con `--jinja` en llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens según la model card), lo que permite mantener el historial completo de una sesión sin truncamiento. El tag `conversational` y la plantilla de chat con `--jinja` lo hacen adecuado para este escenario.
- Asistentes de código en local: la evaluación de la cuantización AP sobre texto de código muestra la menor divergencia KL (0,0051) y la mayor coincidencia de token top (98,3 %) frente a la versión de calidad completa, por lo que es el dominio donde la pérdida de cuantización es menos apreciable.
- Procesamiento de documentos con imágenes: el proyector de visión F16 permite añadir entrada de imagen a un modelo de 95B activando solo 6,7B parámetros por token, útil para extracción de información de capturas, formularios o diagramas.
- Inferencia en servidor con llama.cpp: el despliegue mediante `llama-server` con los dos shards GGUF permite servir el modelo con la plantilla de chat propia y el ajuste `reasoning_effort` para equilibrar profundidad de razonamiento y latencia.
- Aceleración mediante decodificación especulativa: en runtimes que soporten la cabeza MTP como borrador, se puede cargar `mtp-Nano-95B-A7B-Q6_K.gguf` (1,8 GB) para intentar reducir la latencia de decodificación; la model card advierte de que no hay mediciones de velocidad ni de aceptación.
- Evaluación comparativa de cuantizaciones: el par de repositorios (calidad completa y AP) permite medir en producción el compromiso entre tamaño (58,0 GB frente a 51,4 GB), velocidad (1× frente a ~2×) y fidelidad de distribución (KL media de 0,0051 a 0,0121).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de la cuantización frente al GGUF de calidad completa del mismo modelo, medidas en la misma máquina y build con contexto de 2.048 tokens:

| Texto de evaluación | Divergencia KL media | Mismo token top |
|---|---:|---:|
| Texto general (held out) | 0,0121 | 94,8 % |
| Código | 0,0051 | 98,3 % |
| Web | 0,0073 | 95,5 % |
| Fuera de dominio | 0,0090 | 96,2 % |

| Métrica | GGUF calidad completa | AP |
|---|---:|---:|
| Pesos | 58,0 GB | 51,4 GB |
| Velocidad de decodificación | 1× | ~2× |

La model card indica explícitamente que no se han ejecutado pruebas de agente de código sobre este modelo y que las cifras anteriores son solo de deriva y velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 51,4 GB en los dos shards GGUF; con caché KV y overhead de runtime hay que prever margen adicional. El proyector de visión añade 3,3 GB y el borrador MTP 1,8 GB si se usan.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño de pesos, el modelo no cabe en GPUs de consumo de 24 GB (RTX 4090) ni en 48 GB sin offload; requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU, o bien descarga parcial a CPU/RAM.
- Cabe en consumer GPU: no con los 51,4 GB de pesos; solo con offload parcial a memoria del sistema.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--jinja`, usando una compilación del PR #35028 (rama `nemochonk`), ya que la rama principal no carga aún esta arquitectura. Ejemplo de la model card: `./build/bin/llama-server -m NemoChonk-Nano-AP/NemoChonk-Nano-95B-A7B-AP-00001-of-00002.gguf --jinja`. Otros runtimes (vLLM, Ollama, TGI) no están mencionados en la información disponible.
- Latencia y throughput: la model card afirma aproximadamente 2× la velocidad de decodificación del GGUF de calidad completa, sin cifras absolutas de tokens por segundo. No hay mediciones de velocidad para la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview AP GGUF (este) | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en HF, requiere llama.cpp PR #35028 |
| agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF (calidad completa) | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF en HF, 58,0 GB, 1× velocidad |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / ~6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight | Pesos originales de Mistral AI |

No se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización AP introduce deriva respecto al modelo de calidad completa: divergencia KL media de hasta 0,0121 en texto general y coincidencia de token top del 94,8 % en ese dominio, inferior al 98,3 % en código.
- Requiere una compilación no integrada de llama.cpp (PR #35028); la rama principal no puede cargar el modelo todavía.
- No se han ejecutado pruebas de agente de código sobre esta variante; el rendimiento en tareas de agente no está verificado.
- La cabeza MTP no tiene mediciones de velocidad ni de tasa de aceptación del borrador; su uso especulativo no está validado.
- Licencia Mistral 5 Ecosystem Open-Weight: los operadores de Model-as-a-Service y las empresas con más de 1.000 millones de dólares de ingresos necesitan una licencia comercial separada de Mistral AI. El texto completo está en `LICENSE.md` del repo y debe acompañar a cualquier copia.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El tamaño de 51,4 GB de pesos impide su ejecución en GPUs de consumo sin offload a memoria del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de calidad completa: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- llama.cpp PR #35028: https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Web de AgentionAI: https://www.agention.ai/
- Perfil de AgentionAI en Hugging Face: https://huggingface.co/agentionai
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
