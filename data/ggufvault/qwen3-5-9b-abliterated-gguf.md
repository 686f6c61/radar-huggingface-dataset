# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen
Qwen3.5-9B-abliterated-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas por ggufvault a partir del modelo ajustado lukey03/Qwen3.5-9B-abliterated, derivado a su vez de Qwen/Qwen3.5-9B. Con 8,95 mil millones de parámetros y una arquitectura Qwen3_5ForCausalLM (qwen3_5_text), está pensado para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin depender de servidores externos.
La variante "abliterated" elimina la dirección de rechazo aprendida en el fine-tuning de seguridad del modelo original, de modo que las respuestas no incorporan las negativas prefijadas del modelo base. Los pesos convertidos mantienen la plantilla conversacional ChatML de Qwen, con soporte para think y tool calling, y una ventana de contexto máxima de 262.144 tokens.
Su relevancia actual es doble: cubre el hueco entre modelos de 9B de alta calidad y despliegue de bajo coste en hardware de consumo, y lo hace con licencia Apache 2.0 (heredada del upstream), lo que permite uso comercial. La cuantización permite reducir el pie de memoria por debajo de los 6 GB en Q4_K_M, algo determinante para servidores domésticos y portátiles con GPUs de 8-12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForCausalLM, tipo qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | GGUF estático K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M; iQuant (IQ) en repo separado |
| Idiomas soportados | ingles (language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tags adicionales: transformers, llama.cpp, ollama, lmstudio |

## Arquitectura y entrenamiento
El modelo base sigue la familia arquitectónica Qwen3.5 (clase Qwen3_5ForCausalLM, marcada como qwen3_5_text), un transformer decoder-only diseñado para conversación y tool calling. Los pesos originales de Qwen3.5-9B se ajustaron posteriormente por lukey03 aplicando una técnica de abliteration, que elimina la dirección de activación asociada al rechazo (refusal) aprendida durante el RLHF/alineamiento. El resultado conserva el rendimiento de Qwen3.5-9B en tareas genéricas pero sin las negativas configuradas en el modelo original.
Sobre la base abliterated, ggufvault aplica una cuantización estática K-Quant con llama.cpp. La calibración (corpus bartowski_v6, GGUFVault v6 Hybrid) mezcla Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, tool/function calling, razonamiento matemático y snippets de código. Se ejecutó con --chunks 40 y --chunk 512, es decir, ~20.480 tokens de calibración. La plantilla ChatML con soporte de think y tool calling se copia del modelo base y está embebida en la cabecera tokenizer.chat_template del GGUF.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, con etiquetas think para modo de razonamiento.
- Soporte de tool calling / function calling mediante el bloque `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y la sección `# Tools <tools>...</tools>` en el prompt de sistema.
- Razonamiento en cadena (chain-of-thought) y matemáticas, con datos de calibración que incluyen GSM8K.
- Generación y finalización de código (Python y otros lenguajes), con datos de calibración que incluyen python_code_instructions_18k_alpaca.
- Ventana de contexto de 256K tokens, apta para conversaciones largas, resúmenes de documentos y rastreo multi-paso.
- Formato de prompt ChatML (Qwen / thinking-ready) con tokens EOS `<|im_end|>` y `<|im_start|>`.
- Capacidad "uncensored" (abliterated): el modelo no aplica las negativas de seguridad del upstream.
- Compatibilidad out-of-the-box con llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card).
- Capacidades de visión/audio: no disponibles en este paquete (la plantilla jinja menciona placeholders de visión pero no se empaquetan proyectores multimodales).

## Casos de uso
- **Asistente personal local sin censura**: para prototipado de aplicaciones donde el desarrollador necesita libertad narrativa o creativa (ficción, escritura de guiones, worldbuilding) y quiere control total sobre los filtros aplicados en su propia capa, desplegando el Q4_K_M en un portátil con GPU de 8 GB.
- **Atención al cliente privada**: conversaciones multi-turno con contexto largo (256K tokens) que permiten arrastrar historiales completos de tickets y manuals sin RAG obligatorio, manteniendo los datos en local para cumplir requisitos de privacidad (RGPD) en entornos sanitarios, legales o financieros.
- **Automatización de agentes con tool calling**: el modelo sigue el protocolo ChatML de tool calling con `<tool_call>`, por lo que se puede integrar en flujos LangChain/LlamaIndex o en un runner propio de agentes para orquestar APIs internas (consulta de inventarios, calendarios, bases de datos) con un modelo de 9B que cabe en una sola GPU de 12 GB.
- **Asistencia de código en local**: autocompletado, generación de tests y refactorizaciones asistidas ejecutadas desde VS Code o similar mediante el endpoint compatible con OpenAI de llama.cpp server u Ollama, con datos de calibración que incluyen código Python real (python_code_instructions_18k_alpaca).
- **Investigación en seguridad y alineamiento**: el modelo sirve para estudiar los efectos de abliteriration sobre capacidades y riesgos, comparándolo con Qwen3.5-9B estándar en benchmarks de refusal y utilidad. Es un caso típico de línea de investigación en evaluación de modelos open source.
- **Prototipado de chat en LM Studio / Jan**: descarga directa del Q8_0 o Q6_K para pruebas de UX y prompt engineering sin necesidad de infraestructura; ideal para evaluar un agente conversacional antes de moverlo a producción.
- **Procesamiento de documentos largos (256K tokens)**: resumen, extracción estructurada y análisis de contratos, logfiles o transcripciones extensas con un único prompt, sin chunking ni indexing externo, siempre que el hardware admita el contexto completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia** (pesos + overhead aproximado, sin contar KV cache de 256K):
  - Q8_0: ~10-11 GB.
  - Q6_K: ~8-9 GB.
  - Q5_K_M: ~6,5-7,5 GB.
  - Q4_K_M: ~5,5-6,5 GB.
- **GPU recomendadas**:
  - Q4_K_M y Q5_K_M: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Super, RTX 4090 24 GB asequible con contexto grande.
  - Q6_K y Q8_0: RTX 4080/4090 24 GB, A5000 24 GB, A6000 48 GB.
  - Entornos de servidor: A100 40 GB / 80 GB, H100 80 GB (para lotes grandes o contexto largo real).
- **Cabe en GPU de consumo**: sí, la cuantización Q4_K_M entra con holgura en tarjetas de 8 GB si se limita el contexto; Q5_K_M y Q6_K requieren 12 GB o más para contextos medios; Q8_0 pide 12-16 GB.
- **Opciones de despliegue**: llama.cpp (ejecutables y llama-cpp-python), Ollama (modelo importable vía Modelfile), LM Studio, Jan, Open WebUI (configurado contra llama.cpp/Ollama), y servidores compatibles con OpenAI (llama.cpp server). No hay soporte oficial vLLM/TGI documentado para este paquete GGUF; vLLM requeriría los pesos safetensors originales del modelo base.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. A modo orientativo, un 9B en Q4_K_M suele ir a 30-80 tokens/s en GPUs de 12-24 GB con llama.cpp, pero son cifras estimadas no publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95B | 256K | Apache 2.0 | GGUF estático (Q8_0 a Q4_K_M) | This model: abliterated, local-first |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 256K | Apache 2.0 (heredada) | Safetensors/PyTorch | Modelo fuente sin cuantizar; requiere GPU y transformers |
| Qwen/Qwen3.5-9B | 9B aprox. | 256K | Apache 2.0 (según badge) | Safetensors/PyTorch | Upstream oficial con filtros de seguridad intactos |
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | 8,95B (mismos) | 256K | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M...) | Variante iQuant con calibración ponderada, mejor compresión que K-Quant clásico |

Alternativas en la misma categoría (aprox. 8-10B, uso local): modelos abliterated de la familia Llama 3.1 8B y Mistral Nemo 12B, con GGUF disponibles en Hub; no se dispone de datos comparativos de benchmarks específicos para Qwen3.5-9B abliterated frente a ellos en la información proporcionada.

## Limitaciones y advertencias
- **Abliteration y seguridad**: al eliminar las direcciones de rechazo, el modelo puede generar contenido sensible, legalmente problemático o potencialmente dañino que el Qwen3.5-9B original rechazaría. En producción hay que envolverlo con filtros y políticas adicionales.
- **Alucinaciones**: sin datos de benchmarks publicados no hay evidencia cuantitativa del impacto de la cuantización ni de abliteration en la fidelidad factual; cabe esperar tasas de alucinación estándar de un 9B, potencialmente superiores en Q4_K_M.
- **Contexto**: aunque la ventana es de 256K tokens, el KV cache de un contexto completo excede ampliamente la VRAM de GPUs de consumo; en práctica se trabajará con 8K-32K según hardware.
- **Idioma**: el repo está etiquetado como `en`. No hay garantía oficial de calidad en castellano ni en otros idiomas, aunque la familia Qwen suele rendir en multilingüe, cosa que aquí no está verificada.
- **Licencia**: Apache 2.0 permite uso comercial y modificación, pero la abliteration puede chocar con los términos de uso aceptable de Qwen y con normativa de responsabilidad sobre contenido generado; conviene revisar los términos originales del modelo upstream.
- **Compatibilidad de plantilla**: la plantilla ChatML se distribuye con placeholders de visión/audio (bloques `<|vision_start|>`, etc.). Sin los proyectores multimodales, inyectar mensajes con imágenes en la plantilla provocará errores o respuestas incoherentes.
- **Cuantización**: los archivos Q4_K_M y Q5_K_M son cuantizaciones estáticas K-Quant sobre un corpus de calibración mixto; la degradación en uso prolongado de contexto o en tareas de código muy específicas no está medida en el repo.
- **Ecosistema**: no hay soporte documentado para vLLM o TGI en este paquete. Para servir en producción a escala grande habría que usar llama.cpp server, Ollama o recurrir a los safetensors del modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Versión iQuant (IQ) separada: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Modelo fuente (abliterated): https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream original: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUFVault (organización de cuantizadores): https://huggingface.co/ggufvault
- Dataset de calibración bartowski_v6 (referenciado en la model card): no disponible como enlace directo en la información proporcionada
