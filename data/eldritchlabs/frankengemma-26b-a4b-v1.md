# EldritchLabs/FrankenGemma-26B-A4B-v1

## Resumen

FrankenGemma-26B-A4B-v1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por EldritchLabs mediante la fusión de once modelos derivados de la familia Gemma 4 de Google. El modelo parte de `google/gemma-4-26B-A4B-it` y combina pesos de variantes especializadas en escritura creativa, roleplay, ficción oscura y contenido sin censura, todo ello con una arquitectura MoE que activa aproximadamente 4.000 millones de parámetros por token sobre un total de 26.000 millones.

El modelo está orientado a la generación de narrativa y conversación de rol: ficción de todos los géneros (terror, romance, ciencia ficción, suspense), generación de tramas y subtramas, continuación de escenas y escritura vívida. Emplea la plantilla de chat de Gemma 4 y una pipeline `image-text-to-text`, lo que indica soporte de entrada multimodal de imagen y texto, aunque la model card no detalla el alcance de dicha capacidad.

Es relevante por su enfoque explícitamente sin censura y su especialización en escritura creativa de tono adulto, un nicho poco cubierto por los modelos fundacionales. La fusión se realizó con mergekit y técnicas experimentales (etiquetas `mergekit-exp`, `moe_della`), y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial pese a su contenido sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4, transformer denso por experto |
| Parametros totales | 25.999.063.326 (26B) |
| Parametros activos | Aproximadamente 4B por token (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 52.0 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es una fusión (merge) de once modelos base, todos ellos derivados de `google/gemma-4-26B-A4B-it`, que a su vez es un modelo MoE de Gemma 4 con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. Los modelos fusionados incluyen variantes especializadas como `26B-Suite/Gemory-26B-A4B-SOMPOA`, `26B-Suite/Literotica-Writer-26B-A4B-SOMPOA`, `Naphula/Erebus-RP-Engine-26B-A4B`, `Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B`, `ReadyArt/Vesper-26B-A4B-Nocturne`, `RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B`, `Sorihon/Radiant-Dawn-26B-A4B`, `limloop/waifu-heretic-26b-a4b`, `lithinnon/Merousis-26B-A4B` y `rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored`. La técnica de fusión empleada es mergekit, con variantes experimentales (`mergekit-exp`) y una estrategia denominada `moe_della` según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre la fusión. La model card menciona que, aunque el modelo es sin censura, se recomienda aplicar Supervised Reward Preferencing (SRP) para mejorar la calidad de las respuestas. La arquitectura subyacente es MoE con atención estándar de transformer; no se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto narrativo y creativo en inglés, con especial énfasis en ficción de todos los géneros: terror, romance, ciencia ficción, suspense y escritura oscura.
- Roleplay y conversación multi-turno con personajes, incluyendo contenido adulto y lenguaje explícito (swearing, contenido erótico y violento).
- Generación de tramas y subtramas, continuación de escenas y escritura vívida (vivid prosing).
- Entrada multimodal imagen-texto según la pipeline declarada (`image-text-to-text`), aunque el alcance concreto no está detallado en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Escritura de ficción profesional: el modelo puede generar relatos completos, capítulos y escenas con prosa vívida en géneros como terror o romance, aprovechando su especialización en escritura creativa y su ventana de contexto (no documentada, pero heredada de Gemma 4).
- Roleplay conversacional para plataformas de entretenimiento: adecuado para personajes con personalidad marcada y conversaciones multi-turno, gracias a su entrenamiento específico en RP y su tolerancia a contenido adulto.
- Generación de tramas y subtramas para guionistas y autores: puede proponer arcos narrativos, giros argumentales y subtramas secundarias en inglés, útil en fases de ideación.
- Continuación de escenas en herramientas de escritura asistida: el modelo puede retomar un texto previo y continuarlo manteniendo tono y estilo, lo que encaja en editores con integración vía API.
- Creación de contenido de ficción interactiva (videojuegos narrativos, novelas visuales): su naturaleza sin censura y su enfoque en diálogo y escenas permite generar ramificaciones narrativas adultas.
- Prototipado de asistentes de escritura especializados: al estar bajo Apache 2.0, puede integrarse en productos comerciales de generación literaria, con la advertencia de aplicar filtros o system prompts para controlar el contenido explícito.
- Investigación sobre alineación y censura: sirve como caso de estudio de fusión de modelos sin censura y de las técnicas de merge (mergekit, `moe_della`) para estudiar cómo se comportan los pesos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 52 GB solo para pesos, por lo que se requiere al menos una GPU de 80 GB (A100, H100) o varias GPU.
- Cuantización a 8 bits: en torno a 26-30 GB de VRAM, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o en configuraciones multi-GPU.
- Cuantización a 4 bits: aproximadamente 13-16 GB de VRAM, lo que permite su ejecución en GPU de consumo como RTX 4090, RTX 3090 o RTX 4080.
- GPU recomendadas: A100 80 GB o H100 para FP16; RTX 4090/3090 para cuantización 4 bits; configuraciones multi-GPU para 8 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir en producción (siempre que soporten la arquitectura MoE de Gemma 4), llama.cpp/Ollama para cuantizaciones GGUF (no se proporcionan archivos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1 | 26B totales, ~4B activos (MoE) | no disponible | Apache 2.0 | Fusión sin censura para ficción y roleplay |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos (MoE) | no disponible | Gemma license (no Apache) | Modelo base instructivo multimodal |
| 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA | 26B totales, ~4B activos (MoE) | no disponible | no disponible | Escritura creativa adulta |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B totales, ~4B activos (MoE) | no disponible | no disponible | Motor de roleplay |

La comparativa se limita a los modelos de los que se dispone de información en la búsqueda; no se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Contenido explícito: el modelo puede generar narrativa violenta y erótica gráfica; es necesario ajustar el system prompt y aplicar filtros en entornos de producción orientados al público general.
- Idioma: solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Alucinaciones: al ser una fusión de modelos sin datos de evaluación publicados, el riesgo de alucinación y de inconsistencias narrativas no está cuantificado.
- Sesgos: no se documentan evaluaciones de sesgo; los modelos base de ficción y roleplay pueden amplificar estereotipos de género o violencia.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas sobre material adulto según la jurisdicción; la responsabilidad recae en el desplegador.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar cargas de trabajo con textos largos.
- Madurez: el repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Técnica de fusión experimental: el uso de `mergekit-exp` y `moe_della` implica que el comportamiento del modelo puede ser menos predecible que el de un modelo entrenado de forma convencional.

## Enlaces

- Hugging Face: https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de referencia (arXiv:2406.11617): https://arxiv.org/abs/2406.11617
- Discusión sobre Supervised Reward Preferencing (SRP): https://huggingface.co/MuXodious/gpt-oss-20b-RichardErkhov-heresy/discussions/23
- Modelos fusionados (ejemplos): https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA, https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B, https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B, https://huggingface.co/ReadyArt/Vesper-26B-A4B-Nocturne
