# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-i1-GGUF es una cuantizacion en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, publicado por el usuario ggufvault. El modelo base es una version "abliterated" (sin censura, con las direcciones de rechazo suprimidas mediante la tecnica de abliteration) del Qwen3-8B de Alibaba, con 8.190.735.360 parametros (8,19B) y una arquitectura Qwen3ForCausalLM con una ventana de contexto de 40.960 tokens.

Esta publicacion concreta ofrece cuantizaciones no lineales compactas de tipo IQ (IQ4_NL e IQ4_XS) generadas con llama.cpp mediante calibracion con iMatrix y corpus bartowski_v6, con proteccion Q8_0 para tensores de salida y embeddings. El objetivo es facilitar el despliegue local en entornos con recursos limitados (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) manteniendo la fidelidad del modelo original.

Su relevancia actual radica en que permite ejecutar un modelo conversacional de 8B con contexto de 40K y soporte de tool calling en hardware de consumo, sin necesidad de infraestructura en la nube, y con la particularidad de ser una variante sin censura orientada a investigacion sobre alineacion y comportamiento de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edicion i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 10,4 GB |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.200 caracteres, compatible con `--jinja` |
| Tokens de parada | `<\|im_end\|>`, `<\|im_start\|>` |
| Defaults de muestreo | temperature=0.6, top_p=0.95, top_k=20 |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 (lineage: Qwen/Qwen3-8B) |
| Perfil de cuantizacion | Tensor-protected (sota_protect, corpus bartowski_v6) |

## Arquitectura y entrenamiento

El modelo subyacente emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 8,19B parametros con ventana de contexto de 40.960 tokens. La variante "abliterated" de huihui-ai modifica el modelo Qwen3-8B original mediante abliteration, una tecnica que identifica y suprime las direcciones de activacion asociadas al rechazo de peticiones, produciendo un modelo que responde a un rango mas amplio de solicitudes sin las negativas tipicas del modelo alineado. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO en el modelo base Qwen3-8B.

La cuantizacion de esta ficha se realizo con llama.cpp usando calibracion iMatrix sobre un corpus hibrido denominado bartowski_v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que corresponde a aproximadamente 20.480 tokens de calibracion. El perfil de cuantizacion aplica proteccion Q8_0 a los tensores de salida y embeddings (sota_protect), con el objetivo de preservar la calidad en las capas mas sensibles mientras se comprime el resto del modelo con cuantizaciones no lineales IQ.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo thinking (la plantilla de chat esta preparada para contenido de razonamiento separado del contenido final).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` con argumentos en JSON.
- Capacidad de agentes y razonamiento multi-paso: la plantilla Jinja2 gestiona cadenas de llamadas a herramientas con respuestas `<tool_response>`.
- Generacion de codigo e instrucciones de programacion (el corpus de calibracion incluye python_code_instructions_18k_alpaca).
- Matematicas y razonamiento aritmetico (calibracion incluye gsm8k).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Variante sin censura (abliterated/uncensored): responde a solicitudes que el modelo original rechazaria.

## Casos de uso

- **Asistente conversacional local en escritorio**: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, ejecutandose en Ollama o LM Studio sobre un equipo de consumo con cuantizacion IQ4, sin depender de APIs externas ni enviar datos a terceros.
- **Agentes con tool calling en pipelines internos**: la plantilla ChatML incluye soporte nativo de `<tool_call>` y `<tool_response>`, lo que permite integrar el modelo en flujos de agentes que invocan APIs, bases de datos o funciones locales mediante llama.cpp o vLLM.
- **Generacion de codigo en entornos aislados**: gracias a la calibracion con instrucciones de Python y su capacidad de razonamiento, es adecuado para autocompletado y generacion de scripts en entornos sin conexion o con requisitos de confidencialidad.
- **Investigacion sobre alineacion y seguridad**: al ser una variante abliterated, sirve para estudiar como la supresion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con el Qwen3-8B original en tareas sensibles.
- **Prototipado de chatbots sin restricciones de contenido**: para proyectos de investigacion o entornos controlados donde se necesita un modelo que no aplique filtros de rechazo, con la advertencia de que requiere supervision humana en produccion.
- **Evaluacion de cuantizaciones IQ frente a K-quants**: el repo ofrece IQ4_NL e IQ4_XS con iMatrix, lo que permite comparar calidad y tamano frente a las versiones Q4_K_M, Q5_K_M, Q6_K y Q8_0 del repo hermano en tareas de chat, codigo y matematicas.
- **Razonamiento matematico asistido**: el modo thinking y la calibracion con gsm8k lo hacen util para resolver problemas aritmeticos paso a paso en entornos educativos o de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (bartowski_v6, con OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca) y los parametros de calibracion, pero no incluye metricas de evaluacion como MMLU, HumanEval o GSM8K para esta cuantizacion concreta.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con cuantizacion IQ4 (IQ4_NL o IQ4_XS) el modelo ocupa aproximadamente 4,5-5 GB de pesos; sumando overhead de contexto (40K tokens) y KV cache, se recomienda entre 6 y 8 GB de VRAM para contexto completo, o 5-6 GB con contexto reducido.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. El modelo cabe holgadamente en cualquier GPU con 8 GB o mas.
- **Consumer GPU**: si, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 8 GB (con contexto reducido) o incluso en Apple Silicon con 16 GB de memoria unificada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con endpoints compatibles con la API de OpenAI segun los tags del repo.
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-i1-GGUF (este) | 8,19B | 40.960 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Variante abliterated, cuantizacion iMatrix |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, cuantizaciones K-quant estandar |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | Apache 2.0 | Safetensors (pesos completos) | Modelo base sin cuantizar |
| Qwen/Qwen3-8B | 8,19B | 40.960 | Apache 2.0 | Safetensors | Modelo original alineado, con filtros de rechazo |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento frente a otros modelos de 8B como Llama 3.1 8B o Mistral 7B.

## Limitaciones y advertencias

- **Sesgos y contenido sin filtrar**: al ser una variante abliterated, el modelo puede generar contenido que el Qwen3-8B original rechazaria; no se han publicado evaluaciones de seguridad especificas para esta version.
- **Riesgo de alucinacion**: como cualquier modelo de 8B sin datos de benchmarks publicados, la tasa de alucinacion no esta cuantificada; se recomienda validacion en tareas factuales.
- **Idiomas**: no se especifican los idiomas soportados en la informacion disponible; el modelo base Qwen3-8B es multilingue, pero la cobertura concreta de esta cuantizacion no esta documentada.
- **Restricciones de licencia**: licencia Apache 2.0, permisiva para uso comercial, pero la naturaleza abliterated puede implicar responsabilidades adicionales en aplicaciones orientadas al usuario final.
- **Caveat de cuantizacion**: las cuantizaciones IQ4_NL e IQ4_XS son de 4 bits no lineales; pueden degradar ligeramente el rendimiento en tareas de razonamiento complejo frente a Q5_K_M o Q6_K, por lo que para produccion con requisitos de precision se recomienda evaluar el repo hermano con K-quants.
- **Contexto de 40K**: aunque la ventana es amplia, el uso de contexto completo incrementa el consumo de KV cache y puede afectar la latencia en GPUs de gama media.
- **Modelo base modificado**: la abliteration puede alterar el comportamiento en tareas de instruccion segura; se recomienda auditar las respuestas en dominios sensibles antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo upstream original: https://huggingface.co/Qwen/Qwen3-8B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
