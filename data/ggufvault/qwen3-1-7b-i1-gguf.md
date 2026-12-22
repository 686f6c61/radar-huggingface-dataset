# ggufvault/Qwen3-1.7B-i1-GGUF

## Resumen

Qwen3-1.7B-i1-GGUF es una cuantización en formato GGUF del modelo Qwen3-1.7B, un transformer causal de 2,03 mil millones de parámetros desarrollado originalmente por Alibaba Qwen y redistribuido por el usuario ggufvault. El paquete ofrece pesos cuantizados con el método IQ4_XS (cuantización no lineal compacta con protección de tensores de salida y embeddings en Q8_0) calibrados mediante un corpus híbrido de chat, tool calling, código y razonamiento matemático.

El modelo base Qwen3-1.7B está diseñado para generación de texto conversacional con una ventana de contexto de 40.960 tokens y plantilla ChatML con soporte de modo thinking (etiquetas think) y function calling. Esta versión cuantizada está orientada a despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite ejecutar un modelo de 2B con contexto de 40K en hardware de consumo (incluso CPU o GPUs con poca VRAM), manteniendo la licencia Apache 2.0 del modelo original y una plantilla de chat compatible con flujos de agentes y herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 2.031.739.904 (2,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (con tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3 (clase `Qwen3ForCausalLM`), con 2,03B de parámetros y una ventana de contexto máxima de 40.960 tokens. La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think) y de tool calling mediante bloques `<tool_call>` en XML/JSON, compatible con la opción `--jinja` de llama.cpp.

La cuantización ha sido realizada por ggufvault con llama.cpp usando el esquema IQ4_XS, que aplica cuantización no lineal compacta y protege los tensores de salida y de embedding en Q8_0 para reducir la pérdida de calidad. La calibración emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, buscando una mezcla estratificada de conversación multi-turno, function calling, razonamiento matemático y código. Los parámetros de muestreo por defecto del modelo base son temperature=0,6, top_p=0,95 y top_k=20. No se dispone de información sobre el número de tokens de entrenamiento del modelo original ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (etiquetas think) para razonamiento explícito antes de responder.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con nombre y argumentos en JSON.
- Soporte de flujos de agentes con múltiples pasos de herramienta (la plantilla gestiona `tool_response` y `multi_step_tool`).
- Razonamiento matemático y resolución de problemas de cadena de pensamiento (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus de calibración incluye instrucciones de Python).
- Contexto largo de hasta 40.960 tokens.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Agente con herramientas en local: gracias al soporte nativo de `<tool_call>` y a la gestión de `tool_response` en la plantilla, puede integrarse en flujos de agentes que consultan APIs, bases de datos o funciones internas en entornos sin conexión.
- Generación de código asistida en el editor: con 2,03B de parámetros y cuantización IQ4_XS, puede ejecutarse en portátiles con GPU de consumo para autocompletado, explicación de funciones y generación de tests en Python.
- Atención al cliente automatizada en entornos con privacidad estricta: al ejecutarse localmente vía Ollama o llama.cpp, los datos no salen del servidor, lo que encaja en sectores regulados con requisitos de residencia de datos.
- Procesamiento de documentos largos: la ventana de 40K tokens permite resumir, extraer información o responder preguntas sobre informes extensos en una sola pasada sin técnicas de chunking complejas.
- Prototipado de razonamiento matemático: el modo thinking y la calibración con GSM8K lo hacen adecuado para experimentos de resolución de problemas paso a paso en entornos educativos o de investigación con recursos limitados.
- Despliegue en edge o Raspberry Pi: el tamaño cuantizado (repo de 1,4 GB) permite inferencia en CPU con llama.cpp para aplicaciones embebidas de generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,6 GB con IQ4_XS, dado el tamaño del repositorio de 1,4 GB y los 2,03B de parámetros; el overhead de contexto KV para 40.960 tokens añade varios cientos de MB adicionales según la configuración.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; modelos como RTX 3050, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 2-4 GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-i1-GGUF | 2,03B | 40.960 | Apache 2.0 | GGUF (IQ4_XS) | Cuantización iMatrix con Q8_0 en salida/embeddings |
| Qwen/Qwen3-1.7B | 2,03B | 40.960 | Apache 2.0 | safetensors | Modelo base original en precisión completa |
| ggufvault/Qwen3-1.7B-GGUF | 2,03B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de 2B, es esperable una capacidad de razonamiento inferior a modelos de mayor tamaño, aunque no se documenta explícitamente.
- Riesgo de alucinación: no cuantificado en la model card; los modelos de 2B tienden a alucinar más en tareas de conocimiento factual, pero no hay datos concretos.
- Limitaciones de contexto o idioma: el contexto máximo es de 40.960 tokens; los idiomas soportados no están declarados en los metadatos, por lo que no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la cuantización IQ4_XS introduce pérdida de precisión frente al modelo original en safetensors; el autor recomienda los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en el repo `ggufvault/Qwen3-1.7B-GGUF` si se necesita mayor fidelidad. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación. La fecha de creación (2026-12-22) es posterior a la fecha actual, lo que sugiere metadatos atípicos que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
