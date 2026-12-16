# 0smanturgut/Dem-Bilge-9B-Instruct-TR

## Resumen

Dem-Bilge-9B-Instruct-TR es un modelo de lenguaje de 9.031.693.312 parámetros (aproximadamente 9,03 mil millones) especializado en turco, desarrollado por Osman Turgut (usuario 0smanturgut) como un ajuste fino (fine-tuning) instructivo del modelo base Bilge-9B-Base de TÜBİTAK BİLGEM. El modelo está orientado a generación de texto, conversación multi-turno y asistencia general en turco, con una ventana de contexto de 40.960 tokens y una arquitectura basada en `Qwen3ForCausalLM` de 36 capas.

Su relevancia radica en ser una alternativa abierta y ejecutable localmente para tareas de conversación en turco, con pesos en bf16 safetensors (11 fragmentos, ~18 GB) y una versión GGUF cuantizada (Q4_K_M, ~5,5 GB) para equipos con menos memoria. El modelo emplea el formato de chat ChatML (`<|im_start|>` … `<|im_end|>`) e incluye una identidad propia ("Dem") definida mediante su plantilla de chat.

Es importante señalar que se trata de un trabajo independiente: no es una versión oficial de Bilge ni está probado o aprobado por TÜBİTAK, y no guarda relación con TÜBİTAK ni con TÜBİTAK BİLGEM. La licencia es `bilge-community-1.0`, una licencia comunitaria personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 36 capas |
| Parametros totales | 9.031.693.312 (~9,03 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | bf16 (safetensors); GGUF Q4_K_M en repo separado |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (licencia comunitaria personalizada) |
| Formato de pesos | safetensors (bf16, 11 fragmentos, ~18 GB); GGUF (Q4_K_M, ~5,5 GB) en repo aparte |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3ForCausalLM`, un transformer decoder-only con 36 capas y 9,03 mil millones de parámetros. Se parte del modelo base Bilge-9B-Base de TÜBİTAK BİLGEM y se realiza un ajuste fino supervisado con datos de instrucciones y conversación multi-turno en turco. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones destacables, el repositorio incluye una plantilla de chat ChatML que define la identidad "Dem", scripts de inferencia para transformers, vLLM y Gradio, y una versión GGUF para llama.cpp y Ollama. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno en turco.
- Razonamiento básico y resolución de problemas matemáticos sencillos (por ejemplo, cálculo de descuentos).
- Generación de código en Python con docstrings y ejemplos de uso.
- Redacción de textos formales (correos electrónicos, por ejemplo).
- Explicación de conceptos divulgativos (por ejemplo, fotosíntesis para un niño de 10 años).
- Identidad propia ("Dem") y conocimiento de su origen (ajuste fino de Bilge-9B-Base por Osman Turgut).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistencia conversacional en turco: el modelo gestiona diálogos multi-turno con hasta 40.960 tokens de contexto, adecuado para chatbots de atención al cliente o asistentes personales en turco.
- Generación de código en turco: puede escribir funciones y scripts en Python con comentarios y ejemplos, útil para prototipado rápido o asistencia a desarrolladores turcohablantes.
- Redacción de correos y documentos formales: transforma texto informal en comunicaciones formales en turco, como se muestra en los ejemplos de la model card.
- Explicación educativa: simplifica conceptos científicos o técnicos para audiencias infantiles o no expertas, con respuestas concisas y claras.
- Cálculo y resolución de problemas cotidianos: resuelve operaciones aritméticas sencillas (descuentos, porcentajes) con explicación paso a paso.
- Despliegue local en equipos con recursos limitados: la versión GGUF Q4_K_M (~5,5 GB) permite ejecutar el modelo en portátiles o equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Servicio de inferencia con vLLM: expone una API compatible con OpenAI (`/v1/chat/completions`) para integrar el modelo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 20 GB (según la model card).
- VRAM estimada para GGUF Q4_K_M: aproximadamente 5,5 GB de pesos, más overhead de contexto.
- GPU recomendadas: no se especifican modelos concretos; por memoria, una GPU con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100) puede ejecutar la versión bf16.
- Compatibilidad con GPU de consumo: la versión GGUF Q4_K_M cabe en GPUs de consumo con 8 GB o más, y también en CPU o Mac.
- Opciones de despliegue: transformers (>=5), vLLM (`vllm serve ... --max-model-len 32768`), llama.cpp y Ollama (mediante el repo GGUF), además de scripts de chat en terminal y Gradio incluidos en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dem-Bilge-9B-Instruct-TR | 9,03 B | 40.960 tokens | Turco | bilge-community-1.0 | Hugging Face (safetensors y GGUF) |
| Bilge-9B-Base (modelo base) | 9 B (según nombre) | No disponible | Turco | No disponible | Hugging Face (BILGEM-AI/Bilge-9B-base) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (9 B, especializados en turco) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al estar entrenado principalmente en turco, puede presentar sesgos culturales y lingüísticos propios de los datos de entrenamiento.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información incorrecta o inventada, especialmente en temas especializados.
- Limitaciones de contexto e idioma: el modelo está orientado exclusivamente al turco (etiqueta `tr`); su rendimiento en otros idiomas no está garantizado. La ventana de contexto es de 40.960 tokens, pero el ejemplo de vLLM limita a 32.768 tokens.
- Restricciones de licencia: la licencia `bilge-community-1.0` es una licencia comunitaria personalizada; es necesario revisar sus términos para uso comercial. El modelo deriva de Bilge-9B-Base, por lo que pueden aplicarse condiciones adicionales.
- Advertencia de independencia: el modelo no es una versión oficial de Bilge ni está probado o aprobado por TÜBİTAK o TÜBİTAK BİLGEM; no debe presentarse como tal.
- Caveat para producción: no se han publicado benchmarks ni evaluaciones de rendimiento; se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Hugging Face (versión GGUF): https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio GitHub: https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Demo en vivo: https://demasistan.com
- Licencia Bilge: https://bilge.gov.tr/license
