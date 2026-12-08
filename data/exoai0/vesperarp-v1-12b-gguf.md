# ExoAI0/VesperaRP-V1-12B-GGUF

## Resumen

VesperaRP-V1-12B es un ajuste fino (fine-tune) de tipo roleplay y escritura creativa desarrollado por Exo AI, construido sobre `TrevorJS/gemma-4-12B-it-uncensored`, una variante sin censura de Gemma 4 12B Unified. El modelo es denso (no MoE), con 11.907.350.576 parámetros totales, y su objetivo declarado es resolver un problema concreto: la mayoria de los merges de roleplay de ~12B funcionan bien en ingles pero degradan a fraseo rigido tipo traduccion automatica y respuestas muy cortas cuando se les pide escribir en indonesio. VesperaRP se entrena especificamente para producir prosa larga y natural en indonesio sin sacrificar la calidad en ingles.

El repositorio publicado es la version cuantizada en GGUF (Q4_K_M, Q6_K y Q8_0), pensada para llama.cpp, Ollama, LM Studio, KoboldCpp y SillyTavern. Existe tambien una release BF16 completa (~24 GB) para vLLM y Transformers, y un adaptador LoRA (r=16, ~280 MB). La ventana de contexto nativa de Gemma 4 es de 262.144 tokens, aunque el autor recomienda 32.768 por defecto. El modelo conserva las capas de vision y audio multimodales de Gemma 4 (congeladas durante el entrenamiento) y soporta un modo de razonamiento dual con etiquetas think.

La relevancia actual del modelo es acotada pero clara: cubre un nicho poco atendido (roleplay bilingue ingles-indonesio de calidad) y lo hace con licencia Apache 2.0, lo que permite uso comercial. No obstante, es un modelo recien publicado (diciembre de 2026) con cero descargas y cero likes, sin benchmarks en leaderboards publicos, por lo que su validacion externa es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 12B Unified, multimodal con capas de vision y audio) |
| Parametros totales | 11.907.350.576 (11,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos (RoPE `max_position_embeddings` sin modificar); 32.768 recomendados por defecto |
| Tipos de cuantizacion | GGUF Q4_K_M (6,87 GB), Q6_K (9,11 GB), Q8_0 (11,80 GB); BF16 completo (~24 GB); LoRA r=16 (~280 MB) |
| Idiomas soportados | Ingles (principal), indonesio (objetivo secundario fuerte), multilingue parcial |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors BF16, adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 12B Unified, un transformer denso multimodal de 11,95B parametros con capas nativas de vision y audio. Durante el ajuste fino se congelaron todas las capas multimodales y de embedding, de modo que las capacidades de vision y audio del modelo base permanecen intactas. El entrenamiento se realizo con QLoRA de 4 bits (r=16, alpha=32, learning rate 8e-5 con scheduler coseno, warmup 0,06, batch efectivo 16, NEFTune=5,0, `max_seq_length` de 6.656) durante 1 epoca (728 pasos, unas 3 h 43 min) en una unica A100 de 40 GB en Colab, con un pico de VRAM de entrenamiento de 36,43 GB. El adaptador se fusiono de vuelta a BF16 exacto.

El dataset final consta de 12.000 muestras limpias (11.640 de entrenamiento y 360 de evaluacion estratificada), con una composicion del 80,0% en ingles (9.598), 12,5% en indonesio (1.499) y 7,5% en otras lenguas (903); el 12,3% (1.477) son muestras de razonamiento. La mezcla proviene de doce datasets publicos de roleplay, escritura creativa y razonamiento (Sonnet3.5-Charcard-Roleplay, Stheno-Data-Filtered, kalo-opus-instruct-22k-no-refusal, Novelist-CoT, novel-rp, LimaRP-augmented, multi-character-dialogue, R1-RP-filtered-sharegpt, unslop-good, indonesia-roleplay-nsfw, tiny-aya-l2-thinker-multilingual-reasoning y FineTome-100k). El filtrado fue agresivo: se descartaron 32.829 respuestas cortas en indonesio (menos de 215 tokens reales), se excluyeron datasets de traduccion automatica rigida (`jojo-ai-mst`, OASST MarianNMT, `evol-instruct-indonesian`), se aplico un filtro estricto de seguridad de menores que elimino 8.329 filas, se retiro la plantilla de rechazo de la IA y se ventanearon conversaciones largas en hasta dos fragmentos alineados por turnos (414 conversaciones). La perdida de evaluacion evoluciono de 1,5481 (paso 100) a 1,4025 (paso 700, seleccionado como mejor) y se mantuvo en 1,4025 en el paso 728. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto creativo: roleplay, narrativa y escritura de ficcion con prosa larga y control de estilo.
- Modo de razonamiento dual (dual-mode thinking) mediante etiquetas think en la plantilla de chat de Gemma 4.
- Capacidades multimodales heredadas de Gemma 4: vision y audio (capas congeladas, presumiblemente funcionales).
- Multilingue con foco en ingles e indonesio; soporte parcial de otras lenguas.
- Conversacion multi-turno con continuidad de detalles y consistencia de personajes.
- Roleplay multi-personaje (hasta tres voces simultaneas, segun la autoevaluacion).
- Recuperacion de informacion en contexto largo (hasta 16K tokens verificados en BF16).
- Sin censura declarada (abliterated/uncensored) y sin plantillas de rechazo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado mas alla del modo thinking.

## Casos de uso

- Roleplay conversacional en ingles e indonesio: el modelo mantiene coherencia de personaje y continuidad de detalles a lo largo de turnos, con un modo thinking que permite planificar respuestas complejas. Es su caso de uso principal y el unico con evaluacion interna publicada.
- Escritura creativa y narrativa larga: con 32K de contexto por defecto y hasta 256K nativos, puede generar capitulos, tramas ramificadas o ficcion serializada manteniendo el hilo argumental.
- Personajes virtuales y compania conversacional: la combinacion de roleplay multi-personaje y ausencia de plantillas de rechazo lo hace adecuado para asistentes de personaje en aplicaciones de entretenimiento.
- Localizacion creativa ingles-indonesio: para estudios que necesiten adaptar dialogos o ficcion al indonesio con registro natural, evitando el fraseo de traduccion automatica.
- Despliegue local en hardware de consumo: la cuantizacion Q4_K_M (6,87 GB) cabe en GPUs de 8-12 GB, lo que permite ejecutar el modelo en un portatil o una RTX 3060/4060 con llama.cpp u Ollama.
- Prototipado de agentes narrativos y juegos de rol de mesa digitales: con plantilla de chat Gemma 4 y tokens de parada definidos (`<turn|>`, `<eos>`), se integra en pipelines de generacion por turnos.
- Investigacion sobre fine-tuning bilingue de bajo coste: el autor documenta el proceso completo (QLoRA, mezcla de datos, filtrado, curva de perdida), lo que lo convierte en una referencia reproducible para ajustes en lenguas de bajos recursos.

## Benchmarks y rendimiento

Los unicos datos disponibles son de autoevaluacion interna del autor, ejecutados en BF16 sobre una A100 de 40 GB con una suite de 16 escenarios SFW (8 en indonesio, 7 en ingles, 1 bilingue). No se han ejecutado leaderboards publicos como EQ-Bench o UGI.

| Metrica | VesperaRP-V1-12B (BF16) |
|---|---:|
| Recuperacion de memoria (4K-16K) | 16/16 (100%) |
| Recuperacion de memoria (32K) | OOM en A100 40 GB BF16 (sin probar) |
| Continuidad de detalles a 4 turnos (EN + ID) | 8/8 (100%) |
| Multi-personaje (3 voces, EN + ID) | 6/6 (100%) |
| Conocimiento general y logica rapida | 6/6 (100%) |
| Impactos de cliches (listas EN + ID) | 0 impactos |
| Diversidad lexica (`distinct-2` / `distinct-3`) | 0,9956 / 1,0000 |
| Anti-suplantacion / anti-salto temporal | 100% / 100% |
| Tokens especiales filtrados | 0% |

Recall de aguja en contexto largo (needle-in-RP):

| Longitud de contexto | Posicion | Resultado |
|---:|---:|---:|
| 4.093 tok (ID) | 20% | 4/4 |
| 8.113 tok (EN) | 30% | 4/4 |
| 12.123 tok (ID, lost-in-middle) | 45% | 4/4 |
| 16.071 tok (EN) | 35% | 4/4 |
| 31.000 tok (bilingue) | 18% | OOM en A100 40 GB BF16 |

Evaluacion LLM-as-a-Judge (escala 1-10, 9 escenarios de roleplay/continuidad/multi-personaje): puntuacion global de 8,7/10 (ingles 9,15/10; indonesio 8,28/10). Throughput medido de aproximadamente 23,7-29,5 tokens por segundo. No hay comparacion con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: Q4_K_M ~6,87 GB (8-12 GB de VRAM; 16 GB para contexto de 16K-32K); Q6_K ~9,11 GB (recomendado para 12-16 GB); Q8_0 ~11,80 GB (16-24 GB); BF16 ~24 GB (A100 40 GB o superior).
- GPU recomendadas: A100 40 GB para BF16 y contexto largo; RTX 4090 (24 GB) para Q8_0 y Q6_K con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K; RTX 3060/4060 (8-12 GB) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en Q4_K_M y Q6_K en tarjetas de 8-16 GB; Q8_0 requiere 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, SillyTavern (GGUF); vLLM y Transformers (BF16); PEFT para el adaptador LoRA.
- Latencia y throughput: aproximadamente 23,7-29,5 tokens por segundo en BF16 sobre A100 40 GB, segun la autoevaluacion. No hay datos de latencia publicados para las cuantizaciones GGUF.
- Ajustes de muestreo recomendados: preset equilibrado con temperatura 0,85, min-P 0,05, top-P 0,92, top-K 50 y penalizacion de repeticion 1,06; `max_new_tokens` por defecto de 5.120.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros modelos en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|
| VesperaRP-V1-12B | 11,95B denso | 256K nativo (32K recomendado) | Apache 2.0 | Roleplay bilingue EN/ID, sin censura, multimodal | GGUF, BF16, LoRA |
| Gemma 4 12B Unified (base) | ~12B denso | 256K | Gemma license (no disponible el detalle) | Modelo generalista multimodal | Pesos oficiales |
| TrevorJS/gemma-4-12B-it-uncensored | ~12B denso | 256K | No disponible | Gemma 4 sin censura | Pesos oficiales |
| Merges de roleplay de ~12B (genericos) | ~12B denso | Variable | Variable | Roleplay mayoritariamente en ingles | Variable |

## Limitaciones y advertencias

- Modelo sin censura (abliterated/uncensored): puede generar contenido explicito, ofensivo o inapropiado sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion: es un fine-tune de roleplay, no un modelo de conocimiento factual; no debe usarse como fuente de informacion verificada.
- Sesgos: la mezcla de datos incluye datasets de roleplay y ficcion con posible sesgo de genero, cultural y de estilo; no se documenta ninguna evaluacion de sesgos.
- Cobertura limitada fuera de ingles e indonesio: el 7,5% de los datos son de otras lenguas, por lo que el rendimiento multilingue general es debil.
- Contexto: aunque el RoPE nativo es de 256K, el autor solo valida hasta 16K en BF16; a 32K se produce OOM en A100 40 GB y no hay pruebas de calidad mas alla de 16K.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene revisar antes de explotacion comercial.
- Validacion externa nula: cero descargas, cero likes, sin benchmarks publicos ni evaluacion independiente; todos los resultados son autoevaluacion del autor.
- Fecha de publicacion futura (diciembre de 2026) y ecosistema incipiente: la integracion con herramientas de terceros puede no estar consolidada.
- El filtro de seguridad de menores aplicado en entrenamiento no garantiza que el modelo no genere contenido inapropiado en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-GGUF
- Repositorio BF16 completo: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Adaptador LoRA: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-LoRA
- Modelo base del fine-tune: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
- Dataset Gryphe/Sonnet3.5-Charcard-Roleplay: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Dataset anthracite-org/Stheno-Data-Filtered: https://huggingface.co/datasets/anthracite-org/Stheno-Data-Filtered
- Dataset anthracite-org/kalo-opus-instruct-22k-no-refusal: https://huggingface.co/datasets/anthracite-org/kalo-opus-instruct-22k-no-refusal
- Dataset Dxniz/Novelist-CoT: https://huggingface.co/datasets/Dxniz/Novelist-CoT
- Dataset taozi555/novel-rp: https://huggingface.co/datasets/taozi555/novel-rp
- Dataset grimulkan/LimaRP-augmented: https://huggingface.co/datasets/grimulkan/LimaRP-augmented
- Dataset agentlans/multi-character-dialogue: https://huggingface.co/datasets/agentlans/multi-character-dialogue
- Dataset Disya/R1-RP-filtered-sharegpt: https://huggingface.co/datasets/Disya/R1-RP-filtered-sharegpt
- Dataset N8Programs/unslop-good: https://huggingface.co/datasets/N8Programs/unslop-good
- Dataset xyraori/indonesia-roleplay-nsfw: https://huggingface.co/datasets/xyraori/indonesia-roleplay-nsfw
- Dataset CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning: https://huggingface.co/datasets/CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning
- Dataset mlabonne/FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
