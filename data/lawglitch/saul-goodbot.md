# LawGlitch/Saul-Goodbot

## Resumen

Saul-Goodbot (también referido como Saul-Goodbot OMNI) es un ajuste fino (fine-tune) del modelo Qwen3-1.7B de Alibaba, desarrollado por LawGlitch y orientado a tareas legales. El modelo está especializado en generar respuestas estructuradas: primero emite un bloque de razonamiento delimitado por etiquetas think y a continuación un único objeto JSON conforme a un esquema (`schema.json`), lo que lo hace adecuado para integraciones programáticas que requieren salidas parseables.

Con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) y una arquitectura transformer derivada de Qwen3, el modelo se distribuye en formatos safetensors y GGUF, con cuantizaciones como Q4_K_M para ejecución local. Soporta cinco idiomas declarados (inglés, alemán, francés, español e hindi) y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia radica en ser un asistente legal ligero y desplegable en hardware consumer, con salida JSON verificable y soporte para múltiples motores de inferencia (Ollama, llama.cpp, vLLM, SGLang y MLX). El propio autor advierte de que el modelo puede equivocarse y recomienda verificar las citas en la aplicación y consultar a un abogado en los puntos importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M documentado); safetensors en precisión completa |
| Idiomas soportados | Inglés, alemán, francés, español, hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de aproximadamente 1,7 mil millones de parámetros. El ajuste fino está orientado a la generación de texto conversacional en el dominio legal, con un patrón de salida específico: un bloque de razonamiento con etiquetas think seguido de un único objeto JSON que cumple el esquema `schema.json` proporcionado por el autor.

Los datos de entrenamiento proceden de fuentes legales y de resumen documental con atribución explícita: OpenGloss (CC BY 4.0), Manor & Li legal summarization (Apache-2.0; TL;DRLegal, ToS;DR), BillSum (CC0), EUR-Lex-Sum (CC BY 4.0), MultiEURLEX (CC BY-SA 4.0, copyright Unión Europea), CUAD (CC BY 4.0, The Atticus Project) y LEDGAR vía LexGLUE (CC BY 4.0), además de ejemplos sintéticos generados con DeepSeek. El autor indica que los datos fueron filtrados, enmascarados y reformateados. No se especifica el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el dominio legal.
- Razonamiento estructurado mediante etiquetas think antes de la respuesta final.
- Salida en formato JSON conforme a `schema.json`, apta para parseo programático.
- Soporte multilingüe en inglés, alemán, francés, español e hindi.
- Compatible con endpoints estándar de Hugging Face (`endpoints_compatible`).
- Ejecución en múltiples motores de inferencia (Ollama, llama.cpp, vLLM, SGLang, MLX).
- Soporte de tool calling / function calling: no disponible (no declarado en la información proporcionada).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia legal automatizada en atención al ciudadano: el modelo puede gestionar consultas legales recurrentes y devolver respuestas estructuradas en JSON que la aplicación valida contra un esquema antes de mostrarlas al usuario.
- Clasificación y extracción de cláusulas contractuales: gracias a su ajuste sobre CUAD y LEDGAR, puede extraer campos concretos de contratos y devolverlos como JSON consumible por un pipeline de gestión documental.
- Resumen de documentos legales y normativos: entrenado sobre BillSum, EUR-Lex-Sum y MultiEURLEX, es adecuado para resumir legislación y textos jurídicos en varios idiomas europeos.
- Integración en asistentes de despacho con verificación de citas: el patrón de razonamiento think más JSON permite separar el razonamiento interno de la respuesta final y auditar las referencias antes de entregarlas.
- Despliegue local en portátil o estación de trabajo: con cuantización Q4_K_M puede ejecutarse mediante Ollama o llama.cpp en hardware consumer, útil para entornos con requisitos de privacidad de datos legales.
- Prototipado de agentes legales multi-paso: la salida JSON estructurada facilita encadenar el modelo con herramientas externas de búsqueda normativa o de bases de jurisprudencia.
- Servicio de API interna con vLLM o SGLang: el tamaño de 1,7 B permite servir múltiples instancias concurrentes con baja latencia en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización Q4_K_M, aproximadamente 1,2-1,5 GB de pesos, por lo que cabe holgadamente en GPUs consumer de 4-8 GB; en precisión completa (fp16/bf16), alrededor de 3,5 GB de pesos más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/LawGlitch/Saul-Goodbot:Q4_K_M`), llama.cpp (`llama-server -hf LawGlitch/Saul-Goodbot:Q4_K_M --jinja`), vLLM (`vllm serve LawGlitch/Saul-Goodbot`), SGLang (`python -m sglang.launch_server --model-path LawGlitch/Saul-Goodbot`) y MLX en Mac (`mlx_lm.server --model LawGlitch/Saul-Goodbot`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| LawGlitch/Saul-Goodbot | ~1,7 B | No disponible | Apache 2.0 | Legal, salida JSON |
| Qwen/Qwen3-1.7B (base) | ~1,7 B | No disponible | Apache 2.0 | Propósito general |
| Modelos legales de 1-3 B | No disponible | No disponible | Variable | Legal |

El modelo base Qwen3-1.7B es la referencia directa: Saul-Goodbot añade especialización legal, salida JSON estructurada y patrón de razonamiento con etiquetas think, a costa de perder generalidad fuera del dominio legal. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede equivocarse; las citas deben verificarse en la aplicación y los puntos importantes deben contrastarse con un abogado.
- Riesgo de alucinación en referencias legales, jurisprudencia y normativa: no debe usarse como fuente de verdad sin verificación humana.
- Longitud de contexto no documentada en la información disponible; conviene validar el comportamiento con documentos largos antes de producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero las fuentes de datos de entrenamiento incluyen MultiEURLEX (CC BY-SA 4.0) y otros conjuntos con atribución; conviene revisar las obligaciones de atribución si se redistribuye el modelo o sus derivados.
- El modelo está ajustado para devolver JSON conforme a `schema.json`; fuera de ese contrato de salida su comportamiento puede degradarse.
- La model card menciona etiquetas think en la salida; si se integra en producción, hay que parsear y separar correctamente el razonamiento de la respuesta final.
- El repositorio ocupa 7,8 GB, mayor que el peso del modelo, por incluir múltiples formatos y cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/LawGlitch/Saul-Goodbot
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Fuentes de datos citadas: OpenGloss, Manor & Li legal summarization (TL;DRLegal, ToS;DR), BillSum, EUR-Lex-Sum, MultiEURLEX, CUAD (The Atticus Project), LEDGAR vía LexGLUE.
