# ExoAI0/VesperaRP-V1-12B-LoRA

## Resumen
VesperaRP-V1-12B es un adaptador LoRA de tipo PEFT desarrollado por Exo AI para ajuste fino de rol (roleplay) y escritura creativa, construido sobre el modelo base `TrevorJS/gemma-4-12B-it-uncensored`, una variante densa de 11,95B parametros de la familia Gemma 4 12B Unified. El adaptador tiene un rango `r=16` y un tamano aproximado de 280 MB, y se distribuye bajo licencia Apache 2.0. Su proposito principal es corregir la degradacion de calidad en indonesio que sufren la mayoria de merges de rol de 12B, manteniendo al mismo tiempo la prosa en ingles y las capacidades generales del modelo base.

El modelo se presenta como bilingue (ingles e indonesio, con algo de multilingue) y conserva las capas multimodales nativas de Gemma 4 (vision y audio), que quedaron congeladas durante el entrenamiento junto con las capas de embedding. Incorpora un modo de pensamiento dual (dual-mode-thinking) y se distribuye en tres formatos: BF16 completo, GGUF con cuantizaciones Q4_K_M, Q6_K y Q8_0, y el adaptador LoRA que nos ocupa.

La relevancia actual del modelo radica en su enfoque especifico hacia el indonesio en tareas de rol, un nicho poco cubierto por los merges anglocentricos, y en su estrategia de entrenamiento con QLoRA de 4 bits sobre un unico A100 de 40 GB, lo que lo hace reproducible y ligero de desplegar mediante PEFT sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 4 12B Unified |
| Parametros totales | 11,95B (modelo base); adaptador LoRA de ~280 MB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens por defecto; `max_position_embeddings` nativo de 262.144 tokens |
| Tipos de cuantizacion | Adaptador en safetensors; el modelo completo se ofrece en BF16 y GGUF (Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | Ingles, indonesio y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF y BF16 en repos separados |

## Arquitectura y entrenamiento
El adaptador se aplica sobre un transformer denso de Gemma 4 12B Unified, con 11,95B parametros. El entrenamiento se realizo mediante QLoRA de 4 bits con `r=16`, `alpha=32`, tasa de aprendizaje `8e-5` con decaimiento coseno, `warmup=0.06`, batch efectivo de 16, `NEFTune=5.0` y `max_seq_length=6656`, durante 1 epoch (728 pasos, aproximadamente 3 h 43 min) en un unico A100 de 40 GB con un pico de VRAM de 36,43 GB. Los pesos resultantes se fusionaron de nuevo a BF16 exacto.

El conjunto de datos consta de 12.000 muestras limpias (11.640 de entrenamiento y 360 de evaluacion estratificada), con una composicion de 80,0% ingles (9.598), 12,5% indonesio (1.499) y 7,5% otros idiomas (903); las muestras de pensamiento representan el 12,3% (1.477). El filtrado incluyo la eliminacion de respuestas cortas en indonesio (menos de 215 tokens reales, 32.829 descartadas), la exclusion de datasets de indonesio con traduccion automatica rigida, un filtro estricto de seguridad de menores (8.329 filas eliminadas), la retirada de plantillas de rechazo generadas por IA y la ventana de registros largos en hasta 2 fragmentos alineados por turno (414 conversaciones). La perdida de evaluacion evoluciono de 1,5481 en el paso 100 hasta 1,4025 en el paso 700, seleccionado como mejor checkpoint.

## Capacidades
- Generacion de texto para rol, narracion y escritura creativa en ingles e indonesio.
- Modo de pensamiento dual (dual-mode-thinking) con etiquetas think para razonamiento interno.
- Conservacion de las capas multimodales nativas de Gemma 4: vision y audio (congeladas durante el entrenamiento).
- Conversacion multi-turno con continuidad de detalles y memoria de contexto largo.
- Soporte de multiples personajes en una misma escena (hasta 3 voces verificadas en la evaluacion).
- Capacidades multilingues limitadas, con foco principal en ingles e indonesio.
- Capacidad de mantener conocimiento general y logica basica segun la evaluacion interna.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso
- Rol conversacional en ingles e indonesio: el adaptador mantiene respuestas largas y naturales en indonesio, evitando el estilo rigido de traduccion automatica, gracias a su entrenamiento especifico con 1.499 muestras en ese idioma.
- Escritura creativa y narrativa: con los presets Vivid (temperatura 0,95) y Balanced (0,85) el modelo produce prosa dramatica y consistente, adecuada para relatos y novelas por entregas.
- Simulacion de personajes multiples: la evaluacion interna reporta 6/6 en escenas con 3 voces en ingles e indonesio, lo que lo hace util para juegos de rol de mesa o narrativa interactiva.
- Continuidad de detalles en conversaciones largas: con memoria verificada al 100% entre 4K y 16K tokens, es adecuado para sesiones de rol prolongadas con historial extenso.
- Despliegue ligero mediante PEFT: al ser un adaptador de 280 MB, permite experimentar con distintos estilos sobre el mismo modelo base sin duplicar los 24 GB del BF16.
- Integracion en frontends de rol (SillyTavern, KoboldCpp, LM Studio): la version GGUF del modelo completo facilita su uso en entornos de escritorio con cuantizacion Q4_K_M.
- Prototipado de asistentes creativos bilingues: el soporte de vision y audio heredado del modelo base permite escenarios multimodales sin reentrenar esas capas.

## Benchmarks y rendimiento
Los resultados proceden de una evaluacion interna del autor sobre 16 escenarios SFW (8 en indonesio, 7 en ingles y 1 bilingue) en BF16 sobre un A100 de 40 GB. No se han ejecutado leaderboards publicos como EQ-Bench o UGI.

| Metrica | VesperaRP-V1-12B (BF16) |
|---|---:|
| Memoria (4K–16K) | 16/16 (100%) |
| Memoria (32K) | OOM en A100 40 GB BF16 (no probado) |
| Continuidad de detalles a 4 turnos (EN + ID) | 8/8 (100%) |
| Multi-personaje (3 voces, EN + ID) | 6/6 (100%) |
| Conocimiento general y logica rapida | 6/6 (100%) |
| Clichés de slop (EN + ID) | 0 impactos |
| Diversidad lexica (`distinct-2` / `distinct-3`) | 0,9956 / 1,0000 |
| Anti-suplantacion / anti-salto temporal | 100% / 100% |
| Tokens especiales filtrados | 0% |

| Contexto | Posicion | Resultado |
|---:|---:|---:|
| 4.093 tok (ID) | 20% | 4/4 |
| 8.113 tok (EN) | 30% | 4/4 |
| 12.123 tok (ID, lost-in-middle) | 45% | 4/4 |
| 16.071 tok (EN) | 35% | 4/4 |
| 31.000 tok (bilingue) | 18% | OOM en A100 40 GB BF16 |

Evaluacion LLM-as-a-Judge (escala 1–10, 9 escenarios de rol, continuidad y multi-personaje): 8,7/10 global (ingles 9,15/10; indonesio 8,28/10). Throughput medido de aproximadamente 23,7–29,5 tok/s en 4 bits sobre A100 (10,4 tok/s en BF16 con offload parcial a CPU).

## Requisitos de hardware
- Adaptador LoRA: ~280 MB en disco; requiere cargar el modelo base completo para inferencia.
- Modelo base en BF16: ~24 GB de pesos; inferencia comoda en A100 40 GB, H100 o GPUs con 48 GB o mas.
- Cuantizacion GGUF Q4_K_M: ~7,5 GB; cabe en GPUs de consumo como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB).
- Cuantizacion GGUF Q6_K y Q8_0: ~10–13 GB; aptas para RTX 4090, RTX 3090 y GPUs de 16 GB o mas.
- Despliegue: vLLM y Transformers para BF16; llama.cpp, Ollama, LM Studio, KoboldCpp y SillyTavern para GGUF; PEFT para el adaptador.
- Entrenamiento del adaptador: un unico A100 de 40 GB con QLoRA de 4 bits (pico de 36,43 GB).
- Contexto de 32K en BF16: OOM en A100 40 GB; se recomienda cuantizacion o GPUs con mayor VRAM para contextos largos.
- Throughput estimado: 23,7–29,5 tok/s en 4 bits sobre A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VesperaRP-V1-12B (LoRA) | 11,95B (base) + adaptador | 32K por defecto (256K nativo) | Rol bilingue EN/ID con vision y audio | Apache 2.0 | HF (adaptador, GGUF y BF16) |
| TrevorJS/gemma-4-12B-it-uncensored | 11,95B | 256K nativo | Base sin censura de Gemma 4 12B | no disponible | HF |
| Merges de rol de 12B tipicos (familia Gemma/Llama) | 12B aprox. | variable | Rol principalmente en ingles | variable | HF |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el autor solo indica que la mayoria de merges de rol de 12B rinden bien en ingles pero degradan el indonesio hacia traduccion rigida o respuestas de dos lineas.

## Limitaciones y advertencias
- Modelo sin censura (abliterated/uncensored): puede generar contenido sensible; requiere moderacion en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la evaluacion interna de conocimiento general es limitada (6 escenarios).
- El contexto de 32K en BF16 provoca OOM en A100 40 GB; los contextos de 31K no se probaron en BF16.
- El rendimiento en indonesio (8,28/10) es inferior al de ingles (9,15/10) segun la evaluacion del autor.
- No se han ejecutado benchmarks publicos estandar (EQ-Bench, UGI), por lo que las cifras son autoevaluadas.
- El adaptador requiere el modelo base `TrevorJS/gemma-4-12B-it-uncensored`; no es autonomo.
- La licencia Apache 2.0 se declara para el adaptador, pero las condiciones del modelo base deben verificarse por separado.
- El filtro de seguridad de menores aplicado en entrenamiento no garantiza un comportamiento seguro en todos los casos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces
- Adaptador LoRA: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-LoRA
- Modelo completo BF16: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Version GGUF: https://huggingface.co/ExoAI0/VesperaRP-V1-12B-GGUF
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-12B-it-uncensored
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
