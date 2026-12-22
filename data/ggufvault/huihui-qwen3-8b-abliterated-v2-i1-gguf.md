# ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" (sin las capas de rechazo habituales) del Qwen3-8B de Alibaba, publicada por el usuario huihui-ai y cuantizada por ggufvault. El modelo base tiene 8.190.735.360 parámetros (8,19B) y una ventana de contexto máxima de 40.960 tokens, con arquitectura Qwen3ForCausalLM.

La particularidad de este repositorio es el método de cuantización: cuantizaciones no lineales compactas de la familia IQ (`IQ4_NL`, `IQ4_XS`) generadas con llama.cpp, con protección de tensores de salida y embeddings en Q8_0, y calibración mediante un corpus híbrido (chat, tool calling, código y chain-of-thought). Está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia radica en ofrecer una versión sin censura de un modelo de 8B con contexto de 40K y soporte de tool calling, empaquetada en GGUF de baja huella de memoria, lo que permite ejecutarla en GPUs de consumo. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo también etiquetado como transformers |
| Modelo base | huihui-ai/Huihui-Qwen3-8B-abliterated-v2 (linaje: Qwen/Qwen3-8B) |
| Plantilla de chat | ChatML (Qwen / thinking-ready), stop tokens `<\|im_end\|>` y `<\|im_start\|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamaño del repositorio | 10,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer causal decoder-only de 8,19B parámetros con ventana de contexto de 40.960 tokens. La variante "abliterated" de huihui-ai se obtiene mediante técnicas de abliteration (modificación de direcciones de activación para eliminar el comportamiento de rechazo), lo que produce un modelo sin las restricciones de seguridad típicas del Qwen3 original. No se dispone de detalles sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en la información proporcionada.

La cuantización de este repositorio se realizó con llama.cpp usando cuantizaciones no lineales IQ con protección de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). El corpus de calibración es el "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). La plantilla de chat incluye lógica para tool calling en formato XML (`<tools>`, `<tool_call>`) y soporte de razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento con modo thinking (etiquetas think en la plantilla de chat).
- Soporte de tool calling / function calling mediante formato XML `<tools>` y `<tool_call>`.
- Razonamiento multi-paso con detección de `tool_response` en la plantilla Jinja2.
- Generación de código (el corpus de calibración incluye instrucciones de código Python).
- Razonamiento matemático (calibración con GSM8K).
- Comportamiento sin censura (abliterated): menor probabilidad de rechazo de peticiones.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional local sin censura: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, adecuado para usuarios que necesitan respuestas sin filtros de contenido en un entorno local.
- Agentes con tool calling: la plantilla de chat incluye soporte nativo para `<tools>` y `<tool_call>`, permitiendo integrar el modelo en pipelines de agentes que invocan funciones externas (APIs, bases de datos, calculadoras).
- Generación de código en local: el corpus de calibración incluye instrucciones de código Python, y el modelo puede usarse en editores con integración llama.cpp/Ollama para autocompletado y generación de funciones.
- Razonamiento matemático asistido: la calibración con GSM8K y el modo thinking permiten resolver problemas aritméticos paso a paso en aplicaciones educativas o de análisis.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_NL e IQ4_XS reducen la huella de memoria a ~4-5 GB, permitiendo ejecutar el modelo en GPUs de 8 GB VRAM mediante llama.cpp, Ollama o LM Studio.
- Investigación sobre alineación y seguridad: la variante abliterated sirve como referencia para estudiar el efecto de eliminar capas de rechazo en modelos de 8B con contexto largo.
- Procesamiento de documentos largos: con 40K tokens de contexto, el modelo puede resumir o analizar documentos extensos en local sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con cuantizaciones IQ4_NL o IQ4_XS (8,19B parámetros a ~4-4,5 bits por peso), más overhead de contexto KV.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090, A100, H100 para máximo rendimiento; GPUs de 8 GB VRAM (RTX 3060, RTX 4060) suficientes para IQ4.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM usando cuantizaciones IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también declara compatibilidad con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2 (i1-GGUF) | 8,19B | 40.960 | apache-2.0 | GGUF en este repo; K-quants en repo separado |
| Qwen/Qwen3-8B | 8,19B | 40.960 | apache-2.0 | Hugging Face (oficial) |
| Llama 3.1 8B | 8,03B | 131.072 | Llama 3.1 Community | Hugging Face (Meta) |
| Mistral 7B v0.3 | 7,24B | 32.768 | Apache 2.0 | Hugging Face (Mistral) |

La diferencia clave frente a Qwen3-8B oficial es la abliteration (sin rechazo) y la cuantización IQ con iMatrix. Frente a Llama 3.1 8B, el contexto es menor (40K vs 131K) pero la licencia Apache 2.0 es más permisiva. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos de 8B; no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede tener implicaciones legales o éticas en despliegues de producción.
- Las cuantizaciones IQ4_NL e IQ4_XS introducen pérdida de precisión respecto al modelo en fp16; el impacto en calidad no está cuantificado.
- El repositorio tiene 0 likes y 1404 descargas, con creación en diciembre de 2026; es un artefacto reciente sin validación comunitaria extensa.
- No se dispone de información sobre sesgos conocidos específicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-8B
- K-quants estándar: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
