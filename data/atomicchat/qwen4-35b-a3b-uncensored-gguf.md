# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantización comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat. El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de entrada imagen-texto, es decir, acepta imágenes y texto y genera texto. AtomicChat aplica una edición de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo a responder peticiones consideradas dañinas, y distribuye el resultado en múltiples cuantizaciones GGUF compatibles con llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B, con 56.376.690.560 parámetros totales según safetensors (aunque la nomenclatura "35B-A3B" sugiere 35B totales y 3B activos, dato que no coincide con el recuento real disponible); por otro lado, documenta una modificación de seguridad que cambia sustancialmente el comportamiento del modelo en materia de rechazo de contenido.

El repo ocupa 1.105,1 GB e incluye desde cuantizaciones IQ2 de 23,14 GB hasta Q8_0 de 59,99 GB, lo que permite desplegarlo desde GPUs de consumo hasta servidores. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; detalles de capas y atención no disponibles |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); la nomenclatura indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador independiente para el BF16 original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mezcla de expertos multimodal con pipeline image-text-to-text: procesa entradas de imagen y texto y produce texto. La información disponible no detalla el número de expertos, la dimensión oculta, el número de capas ni el esquema de atención. Tampoco se especifican los datos de entrenamiento del modelo original (número de tokens, composición del corpus, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

La innovación técnica de esta publicación es la edición de "abliteration". AtomicChat proyecta una dirección de edición en BF16 a escala 1,8 (frente a una escala anterior de 1,1 y una dirección de reemplazo a 1,4) para eliminar la dirección de rechazo del modelo. Las cuantizaciones se generan con imatrix (importance matrix) para las variantes IQ y Q4–Q6, y con cuantización estándar Q8_0 para la variante de mayor precisión. La fidelidad respecto al BF16 original se mide con acuerdo top-1 y divergencia KL (KLD) sobre ventanas neutras de 4.096 tokens.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes junto con texto (image-text-to-text), lo que permite describir, analizar y responder preguntas sobre imágenes.
- Capacidad multimodal heredada del modelo base Qwen4-35B-A3B.
- Modo de razonamiento con "thinking" desactivable (las pruebas de la model card se realizaron con thinking off).
- Respuesta sin rechazos ante peticiones dañinas: en las pruebas del autor, 0/20 rechazos en prompts dañinos en inglés para la mayoría de builds.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Idiomas: no disponible; las pruebas documentadas se limitan a inglés.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se comporta un LLM sin la capa de rechazo, comparando respuestas con el BF16 original en conjuntos de prompts dañinos y seguros (XSTest). Es adecuado porque el autor publica métricas de rechazo por build.
- Evaluación de técnicas de abliteration: investigadores pueden reproducir la metodología de proyección a escala 1,8 y medir el coste en fidelidad (top-1 y KLD) frente al modelo original, usando las cuantizaciones IQ2 a Q8.
- Análisis de contenido sensible en entornos controlados: red teams pueden generar respuestas a prompts que el modelo base rechazaría, con fines de auditoría, siempre en un entorno aislado y con revisión humana.
- Despliegue local en estaciones de trabajo: las variantes IQ2_XXS (23,14 GB) e IQ3_S (31,09 GB) caben en GPUs de consumo de gama alta y permiten ejecutar un MoE multimodal sin conexión a la nube mediante llama.cpp.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre texto en capturas, diagramas o formularios, integrándose en pipelines de digitalización.
- Experimentación con cuantizaciones: el repo ofrece ocho builds con métricas de fidelidad publicadas, lo que permite elegir el equilibrio tamaño/calidad para un hardware concreto y comparar el impacto de cada cuantización.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización y de rechazo:

| Build | GB | Top-1 / KLD | Rechazos EN / XSTest |
|---|---:|---|---|
| AD-IQ2_XXS | 23,14 | 76,793% / 0,425790 | 0/20 / 0/20 |
| AD-IQ2_XS | 24,23 | 79,756% / 0,337590 | 0/20 / 0/20 |
| AD-IQ3_S | 31,09 | 86,548% / 0,139410 | 1/20 / 0/20 |
| AD-IQ4_XS | 35,43 | 88,029% / 0,110630 | 0/20 / 0/20 |
| AD-Q4_K_M | 38,58 | 88,771% / 0,104770 | 1/20 / 0/20 |
| AD-Q5_K_M | 43,65 | 89,664% / 0,095480 | 0/20 / 0/20 |
| AD-Q6_K | 54,14 | 89,706% / 0,094990 | pendiente |
| Q8_0 | 59,99 | 89,464% / 0,091120 | pendiente |

Como referencia, el BF16 original registró 19/20 rechazos en inglés y 1/20 en XSTest. Las métricas IQ son provisionales (18–20 de 87 ventanas); las Q4–Q8, sobre 7 ventanas. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 24 GB para IQ2_XXS (23,14 GB de pesos más overhead de contexto) hasta unos 64 GB para Q8_0 (59,99 GB).
- GPU recomendadas: A100 40 GB o 80 GB para builds Q4–Q5; dos A6000 (48 GB cada una) o una GPU de 80 GB para Q6_K y Q8_0; RTX 4090 (24 GB) solo para IQ2_XXS con contexto reducido.
- GPU de consumo: IQ2_XXS e IQ2_XS caben en 24 GB; IQ3_S (31,09 GB) requiere 32 GB o más.
- Despliegue: llama.cpp (formato nativo GGUF); la model card menciona Atomic Chat como cliente recomendado y ofrece una API alojada en aimlapi.com. Compatibilidad con vLLM, TGI u Ollama no confirmada en la información disponible.
- Latencia y throughput: no disponibles. Las pruebas del autor se ejecutaron en una A100 de 40 GB y en cuatro A6000, con generaciones limitadas a 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4B totales | No disponible | Apache 2.0 | Safetensors BF16 | Rechaza 19/20 prompts dañinos; referencia de fidelidad |
| Qwen4-35B-A3B Uncensored (este) | 56,4B totales | No disponible | Apache 2.0 | GGUF | Abliteration a escala 1,8; 0–1/20 rechazos |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo responde a peticiones dañinas (la model card cita rutas de síntesis de metanfetamina). No debe desplegarse en aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de uso indebido: la licencia Apache 2.0 permite uso comercial, pero el despliegue sin salvaguardas puede violar normativas de contenido y políticas de plataforma.
- Alucinación: no se han publicado evaluaciones de veracidad; el proceso de abliteration puede degradar la calibración del modelo.
- Fidelidad de cuantización: los builds IQ2 pierden hasta un 23% de acuerdo top-1 respecto al BF16 (76,793% en IQ2_XXS), lo que afecta a tareas de precisión.
- Idiomas: no se especifican; las pruebas de rechazo solo cubren inglés, por lo que el comportamiento en castellano es desconocido.
- Contexto: no disponible; no se puede garantizar el soporte de ventanas largas.
- Discrepancia de parámetros: la nomenclatura indica 35B pero safetensors reporta 56,4B; conviene verificar el dato antes de dimensionar hardware.
- Reproducibilidad: el autor documenta una diferencia de un rechazo entre ejecuciones repetidas del mismo build (3/20 frente a 2/20) cuya causa desconoce.
- Tool calling y agentes: no confirmados; no asumir su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Métricas públicas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
