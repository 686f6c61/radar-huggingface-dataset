# MurakumoKyo/Neuron-27B-GGUF-BF16

## Resumen

Neuron-27B-GGUF-BF16 es una conversión a formato GGUF del modelo Neuron-27B (apodado "Qrocodile"), desarrollado originalmente por Sethblocks y derivado a su vez de Arete-27B de NousResearch. El modelo se presenta como una alternativa menos censurada y con más personalidad que el Qwen3.8-27B original, orientada a conversación general, roleplay y uso como agente local. La conversión a GGUF la firma MurakumoKyo y sigue una actualización de fusión de tensores que combina `ssm_alpha` y `ssm_beta` en `ssm_beta_alpha`, y `attn_gate` y `attn_qkv` en `attn_qkv_gate`, resultando en 755 tensores sin MTP (multi-token prediction).

El modelo tiene 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) y un repositorio de 53,8 GB, lo que es coherente con pesos en BF16. El tag `qwen3_5_text` y la presencia de tensores SSM (`ssm_alpha`, `ssm_beta`) y de atención con compuerta (`attn_gate`, `attn_qkv`) sugieren una arquitectura híbrida que mezcla mecanismos de espacio de estados (SSM) con atención transformer, aunque el autor no detalla la arquitectura en la model card.

La relevancia actual del modelo radica en su orientación a despliegue local: al estar en GGUF y contar con una variante BF16, puede ejecutarse en entornos de inferencia como llama.cpp u Ollama, y el autor declara haberlo usado como agente con Hermes y Claude Code durante una semana. La información pública es escasa: no hay licencia declarada, no se listan idiomas soportados ni resultados de benchmarks, y la model card es deliberadamente breve ("sorta rushed").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención transformer (inferida de los tensores `ssm_*` y `attn_*`; no confirmada por el autor) |
| Parametros totales | 26.895.998.464 (≈26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF BF16 (esta conversión); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (BF16); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma explícita. Los nombres de los tensores fusionados en la conversión (`ssm_alpha`, `ssm_beta`, `attn_gate`, `attn_qkv`) apuntan a un diseño híbrido en el que conviven capas de espacio de estados (SSM) y capas de atención con compuerta. El tag `qwen3_5_text` sugiere que el modelo base hereda la familia Qwen 3.5, y el autor indica que Neuron-27B se basa en Arete-27B de NousResearch, a su vez derivado de Qwen3.8-27B. La conversión a GGUF fusiona pares de tensores para adaptarse al formato: `ssm_alpha` + `ssm_beta` → `ssm_beta_alpha` y `attn_gate` + `attn_qkv` → `attn_qkv_gate`, con un total de 755 tensores y sin tensor de predicción multi-token (MTP).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. El autor menciona que el modelo es "menos censurado" y "mejor en chat/roleplay" que el original, lo que implica algún tipo de ajuste de alineación o fine-tuning orientado a conversación, pero no se detalla el proceso. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal más allá de lo que sugieren los nombres de tensores.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y el autor lo describe como adecuado para chat general y roleplay.
- Roleplay y personalidad: el autor afirma que tiene "más personalidad" que el Qwen3.8-27B original y lo compara con Grok 4.3 en chat/roleplay.
- Uso como agente: el autor declara haberlo usado como agente con Hermes y Claude Code durante aproximadamente una semana, lo que indica soporte práctico para flujos de agente.
- Generación de código: la etiqueta `code` sugiere capacidades de programación, aunque no se aportan detalles ni benchmarks.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Razonamiento multi-paso: no confirmado explícitamente; el uso como agente sugiere cierta capacidad, pero sin datos.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Agente local de propósito general: el modelo puede integrarse en frameworks de agente como Hermes o Claude Code para tareas de automatización en local, aprovechando su formato GGUF y su tamaño de ~27B, que cabe en GPUs de consumo alto o en configuraciones multi-GPU. El autor lo ha validado en este escenario durante una semana.
- Asistente conversacional con personalidad: para aplicaciones de chat donde se busca un tono menos restrictivo y más expresivo que los modelos alineados estándar, el modelo puede servir como backend de conversación multi-turno.
- Roleplay y escritura creativa: la orientación explícita a roleplay y la menor censura lo hacen adecuado para generar narrativa interactiva, personajes y diálogos, siempre que el despliegue cumpla con las políticas del operador.
- Generación de código en entornos locales: la etiqueta `code` y el uso como agente sugieren que puede asistir en tareas de programación dentro de un IDE o pipeline local, aunque sin benchmarks que cuantifiquen su rendimiento en HumanEval o similares.
- Prototipado de pipelines de agente: al estar en GGUF BF16, permite experimentar con cuantizaciones posteriores y comparar calidad frente a versiones reducidas, útil para equipos que evalúan modelos antes de comprometerse con un despliegue en producción.
- Investigación sobre alineación y censura: al ser un modelo derivado con menor censura, puede usarse en estudios comparativos sobre el efecto del fine-tuning en la expresividad y en los sesgos, con las precauciones éticas correspondientes.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local mediante llama.cpp u Ollama, es apto para escenarios donde los datos no pueden salir de la infraestructura del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 (~53,8 GB), se necesitan al menos ~54 GB de VRAM solo para los pesos, más overhead de contexto y KV cache; en la práctica, se requieren 64 GB o más para una ejecución cómoda. Con cuantizaciones GGUF de 8 bits o 4 bits (no publicadas en este repo), el requisito bajaría aproximadamente a 27 GB y 14-16 GB respectivamente, aunque no se confirman esas variantes.
- GPU recomendadas: para BF16, GPU de datacenter como A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB no bastan para BF16 sin offloading). Para cuantizaciones de 4 bits, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB podrían ser suficientes, sujeto a verificación.
- ¿Cabe en GPU de consumo? En BF16 no cabe en ninguna GPU de consumo actual. En cuantizaciones de 4 bits podría caber en RTX 4090/3090, pero no se dispone de esas variantes en el repositorio.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, LM Studio). Para vLLM o TGI se necesitaría la versión en safetensors del modelo base, no esta conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Neuron-27B-GGUF-BF16 (este) | ≈26,9B | no disponible | no disponible | GGUF BF16 | Derivado de Arete-27B / Qwen3.8-27B, orientado a roleplay y agente |
| Qwen3.8-27B (base declarado) | ≈27B (no confirmado) | no disponible | no disponible | safetensors | Modelo original del que deriva; el autor lo considera más censurado |
| Arete-27B (NousResearch) | no disponible | no disponible | no disponible | no disponible | Base directa de Neuron-27B según el autor |
| Grok 4.3 (referencia del autor) | no disponible | no disponible | propietaria | API | Comparación cualitativa en chat/roleplay, sin datos |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa es únicamente cualitativa y basada en las declaraciones del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo "menos censurado", es probable que reproduzca sesgos y contenido que los modelos alineados estándar filtran; se recomienda evaluación propia antes de uso en producción.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de ~27B sin benchmarks publicados, el riesgo existe y debe mitigarse con verificación externa.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se listan; no se puede asumir un rendimiento multilingüe sin pruebas.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si el uso comercial está permitido. Es un bloqueo importante para producción.
- Caveat de conversión: la conversión GGUF fusiona tensores (`ssm_beta_alpha`, `attn_qkv_gate`) y omite MTP; cualquier discrepancia con el modelo base en safetensors debe validarse empíricamente.
- Madurez: la model card es explícitamente preliminar ("sorta rushed") y el autor anuncia "more to come soon", por lo que la documentación y el soporte pueden cambiar.
- Uso como agente: el autor lo valida en Hermes y Claude Code, pero no hay datos de fiabilidad en tareas multi-paso ni de tool calling, por lo que no se recomienda para agentes críticos sin evaluación previa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/MurakumoKyo/Neuron-27B-GGUF-BF16
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
- Perfil del autor de la conversión: https://huggingface.co/MurakumoKyo
- Perfil del autor original: https://huggingface.co/Sethblocks
- Arete-27B (NousResearch): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles
