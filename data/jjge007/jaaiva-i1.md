# jjge007/jaaiva-i1

## Resumen

Jaaiva i1 es un modelo de lenguaje de 503 millones de parámetros (~503M) construido y entrenado desde cero (from-scratch) en PyTorch por el desarrollador jjge008, sin partir de ningún checkpoint preentrenado. Se distribuye a través del repositorio `jjge007/jaaiva-i1` en Hugging Face, que actúa como espejo personal de la copia oficial de la organización Jaaiva. La versión publicada es la v2.0.0, empaquetada en formato GGUF f16 para su uso con llama.cpp.

El modelo es un GPT clásico con 25 capas, 20 cabezas de atención, anchura de 1280 y un vocabulario byte-level BPE de solo 8192 tokens. Fue preentrenado con 700.022.784 tokens en una única AMD RX 9070 XT bajo ROCm, alcanzando una pérdida de validación de 1,4176 (perplejidad 4,13), y posteriormente ajustado con cinco etapas de SFT que incluyen identidad, instrucciones, propósito general y una etapa específica de matemáticas muy simples.

Su relevancia es fundamentalmente educativa y de investigación: demuestra el ciclo completo de entrenamiento de un modelo pequeño desde inicialización aleatoria hasta un chatbot funcional con formato de prompt propio y despliegue en llama.cpp/Ollama. El propio autor lo etiqueta como "unstable" y advierte de que es más débil que prácticamente cualquier chatbot público, por lo que no debe considerarse una alternativa de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (Pre-LN, QKV fusionado, MLP con GELU, embeddings atados, posiciones absolutas aprendidas estilo GPT-2) |
| Parámetros totales | 503.377.664 (~503M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | f16 (único GGUF publicado); el repositorio incluye pesos convertidos a f16, no se publican otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | other (pesos y código liberados por jjge008; los datasets de entrenamiento tienen licencias propias que deben revisarse) |
| Formato de pesos | GGUF f16 (`jaaiva-i1-503m-f16.gguf`, 0,94 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con 25 capas, 20 cabezas de atención, dimensión de modelo 1280, normalización Pre-LN, proyección QKV fusionada, MLP con activación GELU y embeddings de entrada/salida atados. Las posiciones son absolutas aprendidas al estilo GPT-2, y el vocabulario es un BPE a nivel de byte de 8192 tokens. El entrenamiento se realizó en bf16 sobre una AMD RX 9070 XT con ROCm.

El preentrenamiento consumió 700.022.784 tokens en 7.121 pasos con batches de 98.304 tokens, usando AdamW con decaimiento coseno. Sobre esa base se aplicaron cinco etapas de SFT con la pérdida enmascarada únicamente a los tokens del asistente: (1) identidad y multi-turno, 400 pasos; (2) instrucciones, 2.500 pasos sobre UltraChat y Dolly; (3) pulido de identidad, 300 pasos; (4) propósito general dirigido, 700 pasos sobre 2.643 pares; y (5) matemáticas simples más renombrado, 1.200 pasos sobre 4.525 pares generados. No hay RLHF, DPO ni ajuste de seguridad. La conversión a GGUF se realizó con el script propio `convert_gguf.py`, manteniendo todos los pesos en f16.

## Capacidades

- Generación de texto conversacional multi-turno con un formato de prompt propio basado en los tokens especiales `<|bos|>`, `<|user|>`, `<|assistant|>`, `<|eos|>` y `<|pad|>`.
- Aritmética muy simple: sumas y restas de uno y dos dígitos, tablas de multiplicar, divisiones exactas, porcentajes sencillos, conteo de letras, comparaciones y secuencias.
- Identidad propia: responde con el nombre "jaaiva i1" y atribuye su creación a "jjge008".
- Respuestas de conocimiento general básico e instrucciones simples, fruto del SFT sobre UltraChat y Dolly.
- Capacidad limitada de "honestidad": en la batería de evaluación acierta 4 de 7 prompts de esta categoría.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión, audio ni ninguna capacidad multimodal.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Investigación educativa sobre entrenamiento from-scratch: sirve para estudiar el impacto del preentrenamiento, las etapas de SFT y el enmascarado de pérdida en un modelo pequeño, reproduciendo el pipeline completo con llama.cpp.
- Despliegue en hardware muy limitado: con 0,94 GiB en f16 y 503M de parámetros, cabe en CPU y en GPUs de gama baja, lo que permite probar servidores OpenAI-compatibles con `llama-server` en entornos sin acelerador dedicado.
- Demostraciones de formato de prompt y tokens especiales: útil como ejemplo didáctico de diseño de plantillas de conversación y decodificación con llama.cpp.
- Pruebas de aritmética elemental controlada: la etapa 5 de SFT hace que el modelo resuelva operaciones de un dígito y sumas de dos dígitos dentro de plantillas, útil para comparar con modelos mayores en tareas triviales.
- Banco de pruebas de evaluación por keyword matching: el script `eval_general.py` y la batería fija de 52 prompts permiten reproducir la metodología de evaluación y comparar versiones del propio modelo (v0.2.0 frente a v2.0.0).
- Experimentos de alineación de identidad: la repetición de etapas de identidad y el "identity replay" durante la etapa de matemáticas ofrecen un caso práctico para estudiar cómo se preserva o se pierde la identidad tras un SFT intensivo.
- Base para fine-tuning posterior: al ser un modelo pequeño y con licencia permisiva en los pesos (sujeta a las licencias de los datos), puede servir como punto de partida para experimentos de ajuste en tareas muy acotadas.

## Benchmarks y rendimiento

El autor publica una batería fija de 52 prompts (`eval_general.py`) con decodificación greedy y coincidencia por palabras clave. Los prompts se solapan deliberadamente con los datos de las etapas 4 y 5, por lo que miden capacidad y no generalización en datos no vistos.

| Categoría | v2.0.0 | v0.2.0 | Base preentrenada |
|---|---|---|---|
| Matemáticas | 9/10 | 1/10 | 1/10 |
| Conocimiento | 8/16 | 7/16 | 2/16 |
| Razonamiento | 1/6 | 1/6 | 1/6 |
| Instrucciones | 4/8 | 4/8 | 1/8 |
| Código | 2/5 | 1/5 | 0/5 |
| Honestidad | 4/7 | 3/7 | 0/7 |
| **Total** | **28/52 (54%)** | 17/52 (33%) | 5/52 (10%) |

Respuestas repetitivas (repetición de trigramas superior al 20%): 0%. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB en f16 (0,94 GiB de pesos más overhead de contexto de 1024 tokens). No se publican cuantizaciones de menor precisión, pero al ser un GGUF podría generarse una versión Q8 o Q4 a partir del f16.
- GPU recomendadas: cualquier GPU con al menos 2 GiB de VRAM; también funciona en CPU. El entrenamiento se realizó en una AMD RX 9070 XT con ROCm, lo que confirma compatibilidad con GPUs AMD.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. El repositorio incluye endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no se publican cifras concretas. Por el tamaño del modelo y el contexto de 1024 tokens, la latencia esperada es muy baja en GPU y aceptable en CPU, pero no hay datos medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Jaaiva i1 v2.0.0 | ~503M | 1024 | Inglés | other | GGUF f16 | From-scratch, sin RLHF, inestable |
| TinyLlama 1.1B | ~1,1B | 2048 | Inglés | Apache 2.0 | safetensors, GGUF | Entrenado sobre 3T tokens, con benchmarks públicos |
| SmolLM-135M / 360M | 135M / 360M | 2048 | Inglés | Apache 2.0 | safetensors, GGUF | Familia pequeña de Hugging Face con evaluación publicada |
| GPT-2 small | 124M | 1024 | Inglés | MIT | safetensors | Referencia histórica de modelo pequeño |

No se dispone de datos de benchmarks comparables entre Jaaiva i1 y estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo está inacabado e inestable, alucina y responde con seguridad a preguntas cuya respuesta es incorrecta.
- La aritmética fuera de las plantillas simples falla; los problemas de palabras largos o novedosos no se resuelven.
- La etapa de matemáticas se generó por plantillas y se solapa con la batería de evaluación, por lo que las puntuaciones reales en preguntas nuevas son inferiores a las reportadas.
- La inferencia en GGUF es greedy y en f16, por lo que una respuesta aritmética casi empatada puede diferir en una unidad respecto al checkpoint en PyTorch.
- No tiene system prompt, herramientas, recuperación, ajuste de seguridad ni RLHF.
- Solo inglés, contexto de 1024 tokens y vocabulario de 8192 tokens, lo que limita la cobertura léxica.
- Licencia "other": los pesos y el código los libera jjge008, pero los datos de entrenamiento (UltraChat, Dolly, DailyDialog, PersonaChat, EmpatheticDialogues, BlendedSkillTalk, SODA, WikiText-103, TinyStories, Wikipedia CC BY-SA y FineWeb-Edu ODC-By) tienen licencias propias que deben revisarse antes de cualquier uso comercial.
- No apto para producción: no hay garantía de corrección y el modelo es un artefacto de investigación.

## Enlaces

- Repositorio Hugging Face (espejo personal): https://huggingface.co/jjge007/jaaiva-i1
- Copia de la organización Jaaiva: https://huggingface.co/Jaaiva/jaaiva-i1
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
