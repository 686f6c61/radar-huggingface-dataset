# ITLL/Kybalion-RPG.System-3.2-1B

## Resumen

Kybalion-RPG.System-3.2-1B es un modelo de lenguaje de 1.000 millones de parámetros publicado por ITLL, resultado de la fusión mediante mergekit (merge esférico) de dos modelos base: theprint/Llama3.2-1B-RolePlaying-Full y NovaCorp/Ultimate-RPG.System-3.2-1B. Está orientado a generación de texto narrativo para juegos de rol (RPG), con énfasis en contenido sin filtros, roleplay adulto y coherencia lógica en matemáticas y código.

El modelo parte de la arquitectura Llama 3.2 de 1B, con una ventana de contexto heredada de la familia Llama 3.2 (128.000 tokens según la especificación oficial de Meta, aunque la model card no lo detalla explícitamente). Su propuesta es compacta: un modelo pequeño que quepa en hardware de gama baja (Low-Specs) y que combine capacidades de razonamiento estructurado con improvisación narrativa oscura, sin alineación RLHF que limite las respuestas.

Es relevante porque ejemplifica una tendencia creciente en la comunidad open source: modelos fusionados de pequeño tamaño, especializados en nichos (roleplay, contenido sin censura), entrenados sobre decenas de datasets heterogéneos y desplegables en local con llama.cpp u Ollama. La licencia Llama 3.2 condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.2 (decoder-only), fusionado con mergekit |
| Parámetros totales | 1B (según nombre y model card; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (arquitectura Llama 3.2: hasta 128.000 tokens) |
| Tipos de cuantización | BF16 (torch), GGUF q4_k_m mencionado en la model card |
| Idiomas soportados | Inglés (en), español (es) según metadatos; la model card advierte que los datasets son en inglés |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (transformers), GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo es una fusión de dos modelos de 1B parámetros mediante mergekit con método de merge esférico. Los modelos base son theprint/Llama3.2-1B-RolePlaying-Full (especializado en roleplay) y NovaCorp/Ultimate-RPG.System-3.2-1B (orientado a mecánicas de RPG y razonamiento hermético). Según la model card, la fusión busca preservar simultáneamente la intensidad narrativa del primero y la capacidad de razonamiento lógico-matemático del segundo.

El entrenamiento de los modelos base incluye continued pretraining, SFT y LoRA sobre una mezcla muy amplia de datasets: fineweb-edu, open-web-math, starcoderdata, cosmopedia, OpenHermes-2.5, MetaMathQA, CodeAlpaca-20k, RolePlaying, smoltalk, dolphin-coder, FineTome-100k, orca-math-word-problems-200k, xlam-function-calling-60k, kalo-opus-instruct-22k-no-refusal, stheno-filtered-v1.1, nopm_claude_writing_fixed, roleplay-instructions-dataset, Iris/Moshpit/Mushed/Muncher (N-Bot-Int, sin censura), SCPWiki-Archive, QWQ-LONGCOT-500K, LONGCOT-Refine-500K, Synthstruct/SynthRP, AlpacaToxicQA, Active_RP, RP_Alignment, sonnet35-charcard-roleplay, sharegpt_cot, Gryphe_Opus-WritingPrompts, pippa_sharegpt, sharegpt_gpt4_uncensored_cleaned, opc-sft-stage1/2, orca-agentinstruct-1M, hermes-function-calling, NuminaMath-CoT/TIR, tulu-3-sft-mixture, samantha-data, CodeFeedback, Code-Feedback y medical-o1-reasoning-SFT. No se especifica el número total de tokens de entrenamiento ni detalles del proceso de fusión (pesos por capa, método exacto).

## Capacidades

- Generación de texto narrativo para juegos de rol, con memoria persistente de personajes, alianzas, deudas y maquinaciones políticas según la model card.
- Razonamiento multi-paso con lógica estructurada, orientado a matemáticas y conocimiento formal.
- Generación de código y matemáticas (heredado de los datasets de starcoderdata, MetaMathQA, NuminaMath, CodeAlpaca, dolphin-coder, etc.).
- Soporte de tool calling / function calling: la model card incluye datasets como xlam-function-calling-60k, hermes-function-calling-v1 y orca-agentinstruct-1M, lo que sugiere capacidad de llamada a funciones, aunque no se documenta explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: los datasets de agentinstruct y LONGCOT apuntan a esta capacidad, sin documentación explícita.
- Capacidades multilingües: los metadatos declaran inglés y español, pero la model card advierte que los datasets son en inglés y que el contexto cultural puede variar.
- Modo de pensamiento (thinking): los datasets QWQ-LONGCOT-500K y LONGCOT-Refine-500K sugieren entrenamiento con cadenas de razonamiento largas, aunque la model card no describe un modo thinking explícito.
- Contenido sin censura (uncensored, low-refusals): el modelo está diseñado para no rechazar peticiones, incluyendo material NSFW y temáticas oscuras.

## Casos de uso

- Campañas de rol narrativo en local: el modelo puede gestionar conversaciones multi-turno con memoria de eventos, facciones y consecuencias, adecuado para mesas de rol asistidas por IA en grimdark, cyberpunk o survival horror.
- Generación de contenido para juegos de rol de mesa: creación de trasfondos de personajes, descripciones de escenarios, tramas ramificadas y diálogos de PNJ con personalidad consistente, aprovechando la ventana de contexto de la familia Llama 3.2.
- Asistentes de escritura creativa sin filtros: el modelo puede generar ficción oscura, diálogos crueles o tramas moralmente ambiguas sin rechazos, útil para autores que necesitan material crudo en fase de borrador.
- Simulación de combate y gestión de estadísticas: la model card menciona integración de inventario, salud y reputación de facciones, por lo que puede usarse como motor de reglas narrativo en prototipos de videojuegos de rol.
- Razonamiento matemático y resolución de problemas estructurados: los datasets de MetaMathQA, NuminaMath y orca-math permiten usar el modelo para problemas de matemáticas de nivel escolar y universitario básico, aunque con las limitaciones de un modelo de 1B.
- Generación de código en entornos con recursos limitados: al ser un modelo de 1B parámetros cuantizable a q4_k_m, puede ejecutarse en CPU o GPU de gama baja para autocompletado, generación de scripts y asistencia de programación en local.
- Despliegue en aplicaciones de escritorio o móviles con Ollama o llama.cpp: el modelo cabe en hardware modesto y puede integrarse en frontends tipo SillyTavern o KoboldAI para experiencias de chat con personajes.
- Educación y tutoría básica: los datasets de fineweb-edu, cosmopedia, smoltalk y tulu-3-sft-mixture permiten usar el modelo como asistente educativo en inglés para explicaciones y ejercicios, con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas. El único campo de métricas en los metadatos es "meteor", sin valores asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en BF16 (1B parámetros × 2 bytes) más overhead de activaciones y KV cache; en q4_k_m, alrededor de 0,7-1 GB de pesos.
- GPU recomendadas: la model card sugiere A100 para BF16 en GPU, aunque por tamaño cualquier GPU con 4 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs integradas con suficiente memoria compartida; también en Apple Silicon (M1/M2/M3) con llama.cpp.
- Opciones de despliegue: transformers (torch/BF16), llama.cpp, Ollama, Text-Generation-Inference (TGI), KoboldAI, SillyTavern como frontend.
- Latencia y throughput estimados: no disponibles. La model card no proporciona cifras de tokens por segundo ni latencia.
- Parámetros de inferencia recomendados por el autor: max_new_tokens=512, temperature=0.8, top_p=0.92, do_sample=True.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kybalion-RPG.System-3.2-1B | 1B | No disponible (Llama 3.2: hasta 128k) | Roleplay RPG sin censura + matemáticas/código | llama3.2 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| theprint/Llama3.2-1B-RolePlaying-Full | 1B | Llama 3.2 | Roleplay | llama3.2 | Hugging Face (modelo base) |
| NovaCorp/Ultimate-RPG.System-3.2-1B | 1B | Llama 3.2 | RPG y razonamiento | llama3.2 | Hugging Face (modelo base) |
| Llama 3.2 1B Instruct (Meta) | 1B | 128k | Asistente general alineado | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B Instruct | 1,5B | 32k | Asistente general multilingüe | Apache 2.0 | Hugging Face |

La comparativa se basa en datos públicos de los modelos base y alternativas conocidas; no hay benchmarks del modelo fusionado que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Modelo pequeño (1B parámetros): puede fallar en razonamiento matemático o lógico de múltiples pasos complejos, tal como advierte la model card.
- Sesgos conocidos: los datasets de entrenamiento son mayoritariamente en inglés, por lo que el contexto cultural y lingüístico en español puede ser inconsistente. La model card lo señala explícitamente.
- Riesgo de alucinación: inherente a modelos de 1B parámetros y a la mezcla de datasets diversos; no hay evaluación publicada de fidelidad factual.
- Sin alineación RLHF: la model card indica que el modelo no está alineado con RLHF y que su alineación moral es impredecible, "a veces cruel". Puede generar contenido ofensivo, NSFW o perturbador sin aviso.
- Contenido no apto para todo público: etiquetado como "not-for-all-audiences", "NSFW", "Uncensored" y "Low-Refusals". No es adecuado para aplicaciones comerciales orientadas al público general sin filtros adicionales.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial (política de uso aceptable de Meta, atribución, límite de 700 millones de usuarios mensuales para licenciatarios). Es responsabilidad del usuario revisar los términos.
- Escalada narrativa: la model card advierte que las tramas pueden escalar a escenarios extremos sin aviso.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar las capacidades declaradas frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.
- Tamaño del repo de 3,0 GB: coherente con pesos safetensors en BF16 y posibles cuantizaciones GGUF incluidas, aunque no se detalla el contenido exacto.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Kybalion-RPG.System-3.2-1B
- Modelo base 1: https://huggingface.co/theprint/Llama3.2-1B-RolePlaying-Full
- Modelo base 2: https://huggingface.co/NovaCorp/Ultimate-RPG.System-3.2-1B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
