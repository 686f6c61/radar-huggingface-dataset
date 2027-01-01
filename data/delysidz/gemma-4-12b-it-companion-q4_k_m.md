# Delysidz/gemma-4-12b-it-companion-Q4_K_M

## Resumen

`Delysidz/gemma-4-12b-it-companion-Q4_K_M` es un ajuste fino y cuantizacion en formato GGUF del modelo `google/gemma-4-12B-it`, publicado por el usuario Delysidz. El objetivo declarado por el autor es convertir un asistente de proposito general en un "companion" conversacional: un modelo con un tono mas calido, expresivo y humano, orientado a roleplay y a interacciones de larga duracion con memoria de contexto "pegajosa". El repositorio acumula 6.859 descargas y 4 likes desde su creacion el 21 de octubre de 2026.

Tecnicamente se trata de un modelo denso de 11,9 mil millones de parametros (11.907.350.576 segun los metadatos del Hub) con arquitectura Gemma 4, 48 capas y una ventana de contexto anunciada de 131,1K tokens en la ficha (256K en los metadatos de la model card). El autor indica que el ajuste se realizo mediante "steering semantico" y "vibe tuning" en las capas superiores de personalidad, junto con una "abliteracion" completa (todas las capas) para eliminar mecanismos de rechazo.

Su relevancia practica radica en que es una alternativa lista para usar en LM Studio, llama.cpp u otros motores GGUF para despliegue local de conversacion, pero con advertencias importantes: el modelo base `google/gemma-4-12B-it` tiene una licencia propia de Google que puede no ser compatible con el uso comercial declarado del autor, y la abliteracion introduce riesgo de respuestas daninas sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Gemma 4 |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K (model card); 131,1K (ficha de arquitectura) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles, aleman, frances, italiano, espanol, ucraniano y ruso |
| Licencia | Apache 2.0 (declarada por el autor; ver limitaciones) |
| Formato de pesos | GGUF v3 |

Datos arquitectonicos adicionales declarados por el autor: 48 capas, dimension de embedding 3.800, tamano de FFN 15.400, 16 cabezas de atencion, 8 cabezas KV, dimension de cabeza 240, vocabulario de 262,1K tokens y RoPE base de 1,0M. El tamano del archivo cuantizado Q4_K_M es de 7,38 GB.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de 11,9B parametros con atencion multi-cabeza de grupo (GQA) y una ventana de contexto muy amplia (131,1K en la arquitectura declarada, 256K segun la model card). Sobre esa base, el autor aplica un proceso que describe como "Deep Persona & Vibe Tuning": steering semantico dirigido a las capas superiores de personalidad para reducir las plantillas roboticas y los descargos de tipo "asistente de IA", e incrementar la capacidad de recoger tono emocional, humor y contexto sutil. Segun la model card, el razonamiento, las capacidades de codigo y analiticas del modelo base permanecen "intactos".

Adicionalmente, el modelo ha sido "abliterated" (abliterado) sobre todas las capas, una tecnica que elimina direcciones de activacion asociadas a rechazo, produciendo un modelo "uncensored". No se han publicado detalles sobre el dataset de ajuste, numero de tokens, uso de RLHF/DPO ni los parametros exactos del proceso de ablacion. El autor describe el resultado como un "hibrido" entre asistente y companero, con un perfil conversacional "extrovertido" y memoria de contexto "pegajosa".

## Capacidades

- Generacion de texto conversacional multi-turno con un tono calido y expresivo, orientado a roleplay y compania.
- Razonamiento y conocimiento general heredados del modelo base Gemma 4 12B.
- Generacion de codigo y tareas analiticas (el autor afirma que estas capacidades no se modifican).
- Multilinguismo en siete idiomas: ingles, aleman, frances, italiano, espanol, ucraniano y ruso.
- Memoria de contexto muy larga (256K segun la model card, 131,1K en la ficha de arquitectura) apropiada para conversaciones de larga duracion.
- Comportamiento "uncensored" por la ablacion completa de capas, sin mecanismos de rechazo.
- Compatibilidad con endpoints estandar de inferencia (tag `endpoints_compatible`) y con LM Studio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada (el autor no lo menciona).

## Casos de uso

- Roleplay y ficcion interactiva: el ajuste de "Deep Persona" y la abliteracion hacen que el modelo mantenga personajes coherentes sin descargos de tipo asistente, adecuado para proyectos de narracion conversacional o simulacion de personajes.
- Companion local para uso personal: con 7,38 GB en Q4_K_M puede ejecutarse en un portatil con GPU de 8 GB; el contexto de 131K permite mantener conversaciones largas sin perder el hilo.
- Desarrollo de asistentes con personalidad de marca: el autor indica que el model card sirve incluso sin system prompt pesado, lo que reduce el coste de ingenieria de prompts para crear un tono concreto.
- Investigacion sobre ablacion y steering: el repositorio documenta el "ablation scope: all layer", lo que lo convierte en un objeto de estudio para comparar comportamiento censurado frente a abliterado sobre el mismo modelo base.
- Traduccion y conversacion multilingue en entornos europeos: cubre espanol, frances, italiano, aleman, ingles, ucraniano y ruso, lo que lo hace util para atencion al cliente en idiomas del este de Europa o simplemente Europa occidental.
- Evaluacion de cuantizacion: al ser un Q4_K_M de un modelo de 12B, sirve como referencia practica para medir la perdida de calidad frente al modelo base en FP16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 7,38 GB; con overhead de contexto KV (a 131K tokens, considerable) se recomienda entre 10 y 14 GB de VRAM para inferencia completa.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para contexto largo; RTX 3060 de 12 GB o RTX 4060 Ti 16 GB para contexto medio; A100/H100 solo si se necesita batch grande o servicio multi-cliente.
- Cabe en GPU de consumo: si, en cualquier GPU con 8-12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) reduciendo la longitud de contexto; en 8 GB solo con contexto corto.
- Opciones de despliegue: llama.cpp, LM Studio (mencionado explicitamente en las etiquetas), Ollama, Jan, cualquier motor compatible con GGUF v3. El tag `endpoints_compatible` sugiere compatibilidad con endpoints OpenAI-like.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delysidz/gemma-4-12b-it-companion-Q4_K_M | 11,9B (denso) | 131,1K-256K | GGUF Q4_K_M, 7,38 GB | Apache 2.0 (declarada) | Hugging Face, 6.859 descargas |
| google/gemma-4-12B-it (base) | 11,9B (denso) | 131,1K-256K | safetensors / GGUF | Gemma terms (Google) | Hugging Face oficial |
| Mistral 12B / Mistral Nemo 12B | ~12B (denso) | 128K | safetensors / GGUF | Apache 2.0 (Nemo) | Hugging Face |
| Qwen 2.5 14B Instruct | 14,8B (denso) | 128K | safetensors / GGUF | Apache 2.0 | Hugging Face |

Notas: la comparativa se fundamenta solo en el tamano y la categoria; no se han publicado benchmarks comparativos en la informacion disponible, por lo que no es posible afirmar cual rinde mejor.

## Limitaciones y advertencias

- Licencia potencialmente incompatible: el autor declara Apache 2.0, pero el modelo base `google/gemma-4-12B-it` esta sujeto a los terminos de uso de Google para Gemma. El uso comercial derivado debe verificarse contra la licencia del modelo base, no solo contra la del repositorio.
- Efectos de la abliteracion: al eliminar los mecanismos de rechazo sobre todas las capas, el modelo puede producir contenido sensible, danino o ilegal sin filtros. No recomendado para despliegues abiertos a usuarios no supervisados.
- Riesgo de alucinacion: como cualquier LLM de 12B, no hay garantia de veracidad; el tuning de personalidad puede aumentar la confianza aparente de las respuestas.
- Sesgos: no se ha documentado evaluacion de sesgos; hereda los sesgos del modelo base mas cualquier efecto del proceso de steering.
- Degradacion por cuantizacion: el Q4_K_M reduce precision respecto al modelo base; no se han publicado evaluaciones comparativas.
- Inconsistencia en la longitud de contexto: la model card declara 256K y la ficha del autor 131,1K; debe verificarse en el tokenizer y la configuracion GGUF antes de planificar despliegues con contexto largo.
- Idioma: siete idiomas declarados, pero la calidad por idioma no esta evaluada ni documentada.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de rendimiento en tareas de codigo o matematicas.
- Documentacion escasa: no se describe el dataset de fine-tuning, el metodo exacto de ablacion, la temperatura o los parametros de generacion recomendados.
- Fecha de creacion 2026-10-21 y ultima actualizacion 2027-01-01; cualquier cambio futuro del base model podria no reflejarse en este repositorio.
- El repositorio ocupa 127,3 GB por incluir posiblemente otros archivos o versiones no documentadas en la ficha publica; el archivo Q4_K_M concreto ocupa 7,38 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Delysidz/gemma-4-12b-it-companion-Q4_K_M
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Imagen de portada citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6accf10eea7d4e851d395883/ikEf6LQDq4ykb_me19OK7.jpeg
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
