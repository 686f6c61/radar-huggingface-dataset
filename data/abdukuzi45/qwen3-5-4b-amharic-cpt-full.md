# abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full

## Resumen
Qwen3.5-4B-Amharic-CPT-Full es un modelo base de la familia Qwen3.5, desarrollado por el usuario abdukuzi45 sobre `Qwen/Qwen3.5-4B-Base` mediante preentrenamiento continuado (CPT) para adaptarlo al amharico. Cuenta con 4.741.785.088 parametros y deriva del checkpoint intermedio `abdukuzi45/Qwen3.5-4B-Amharic-32k-StageA-Merged` (step-0027792). No es un asistente instruido: esta pensado como base para investigacion en amharico y para fine-tuning supervisado (SFT) posterior.

Su relevancia radica en la mejora cuantificada sobre el modelo original: reduce el BPB en amharico un 31,4 % en FP16, disminuye los tokens por palabra en amharico un 48,43 % (de 6,938 a 3,578) y mejora belebele_amh_Ethi en zero-shot en 17,33 puntos (de 46,78 % a 64,11 %), manteniendo MMLU practicamente intacto (−0,22 %, dentro del error estandar de ±0,36). El coste es una perdida de rendimiento en ingles: belebele_eng_Latn cae 6,33 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), pipeline image-text-to-text en metadatos del Hub |
| Parametros totales | 4.741.785.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el entrenamiento usa paquetes de 8.192 tokens |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; evaluaciones realizadas en FP16 y BF16 |
| Idiomas soportados | Amharico (am) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B-Base` y aplica un preentrenamiento continuado en dos etapas: primero la fusion `Qwen3.5-4B-Amharic-32k-StageA-Merged` (step-0027792) y despues una continuacion final hasta el step-0027792 final exportado, con 426 tensores modificados segun el informe de exportacion. El entrenamiento final se realizo en BF16 con AdamW y pesos maestros en FP32, secuencias empaquetadas de 8.192 tokens, microbatch 2 con acumulacion 4 (65.536 posiciones de token por paso), LR pico de 3e-6 con decaimiento hasta 5e-7, warmup de 500 pasos, z-loss de 0,0001, flash_attention_2 y semilla 42.

El dataset de entrenamiento es `abdukuzi45/amharic-english-cpt-clean-aligned-packed8192-20261109-v2`, con validacion en `abdukuzi45/amharic-english-cpt-70-30-subword`. El seguimiento de entrenamiento muestra descensos de CE-NLL de 1,518073 a 1,430554 en amharico (−5,77 %), de 2,351055 a 2,333506 en ingles (−0,75 %) y de 1,677875 a 1,602970 en mezcla (−4,46 %). No se aplico SFT, ni RLHF, ni DPO; tampoco se entrenaron las capacidades de vision ni MTP pese a la etiqueta image-text-to-text del Hub. La tokenizacion en ingles no cambio, mientras que el numero de tokens en amharico cayo un 48,07 % (de 18.230.406 a 9.467.284).

## Capacidades
- Generacion de texto y modelado de lenguaje en amharico e ingles (modelo base, sin alineacion conversacional).
- Mejora sustancial de comprension lectora en amharico: belebele_amh_Ethi 0-shot pasa de 46,78 % a 64,11 %.
- Mejora de razonamiento de sentido comun en `arc_challenge` 0-shot: de 55,38 % a 57,17 %.
- Tokenizacion eficiente en amharico: 3,578 tokens por palabra frente a 6,938 del modelo original.
- Base para tool calling, agentes y razonamiento multi-paso tras SFT, no de forma nativa por estar sin instruir.
- Capacidades multilingues limitadas a amharico e ingles.
- Capacidades de vision: no instruidas y no verificadas; no asumir uso image-to-text.

## Casos de uso
- Investigacion en modelos en amharico: evaluar BPB y perplexidad frente a `Qwen/Qwen3.5-4B-Base` usando los scripts y protocolos de evaluacion publicados en el repositorio para reproducir los numeros de la model card.
- Punto de partida para SFT en amharico: requiere menos datos para obtener un asistente conversacional en amharico que partir del Qwen3.5 base, gracias a la mejor tokenizacion y aprendizaje del idioma.
- Clasificacion y analisis de texto en amharico: dada su mejora en belebele, puede usarse como encoder-decodificador base para tareas de preguntas y respuestas y comprension lectora.
- Traduccion amharico-ingles: el modelo conserva el rendimiento en ingles (PPL de 13,1844 tras ajuste) y reduce drasticamente el coste en tokens en amharico, adecuado para pipelines de traduccion en entornos de recursos limitados.
- Tokenizacion y preprocesado para sistemas multilingues: el ahorro del 48 % en tokens amharico reduce la longitud de las secuencias en produccion y el coste de inferencia.
- Ajuste fino de dominio en amharico (noticias, texto legal, dialogos): al ser base, se puede afinar para un dominio concreto con datasets propios sin partir de cero.
- Evaluacion comparativa de tecnicas de CPT: sirve como referencia para estudios de adaptacion linguistica (benchmarks BPB, tok/word, BPB held-out) con estadisticas y checkpoints publicados.

## Benchmarks y rendimiento

| Metrica | Qwen/Qwen3.5-4B-Base | CPT-Full-Base | Delta |
|---|---:|---:|---:|
| amh_Ethi BPB (held-out belebele, 488 pasajes) | 0,99230 | 0,68031 | −31,4 % |
| amh_Ethi tokens/palabra | 6,938 | 3,578 | −48,43 % |
| eng_Latn BPB (held-out belebele) | 0,77334 | 0,79371 | +2,6 % |
| eng_Latn tokens/palabra | 1,254 | 1,254 | 0,00 % |
| belebele_amh_Ethi 0-shot | 46,78 % ±1,66 | 64,11 % ±1,60 | +17,33 |
| belebele_eng_Latn 0-shot | 87,33 % ±1,11 | 81,00 % ±1,31 | −6,33 |
| arc_challenge 0-shot | 55,38 % ±1,45 | 57,17 % ±1,45 | +1,79 |
| hellaswag 0-shot | 75,30 % ±0,43 | 73,60 % ±0,44 | −1,70 |
| MMLU 5-shot | 73,33 % ±0,36 | 73,11 % ±0,36 | −0,22 |

Evaluacion adicional en validacion BF16 (7.891 documentos en amharico y 1.778 en ingles, segmentos de 2.048 caracteres):

| Modelo | Amharico BPB | Ingles BPB |
|---|---:|---:|
| Qwen/Qwen3.5-4B-Base | 1,099285 | 0,867678 |
| StageA-Merged | 1,028634 | 0,867724 |
| Final CPT | 0,560943 | 0,836241 |

Perplexidad (StageA → Final): amharico de 13,2451 a 4,0915 (−69,11 %); ingles de 14,5287 a 13,1844 (−9,25 %). Bootstrap con 10.000 remuestreos: amharico −0,467692 [−0,472243, −0,463074], ingles −0,031483 [−0,033623, −0,029444]. La model card advierte que estos documentos de validacion se usaron tambien para seleccion de checkpoints, por lo que no son un test ciego nuevo.

## Requisitos de hardware
- VRAM para inferencia: el repo ocupa 9,5 GB, lo que corresponde aproximadamente a un checkpointer FP16/BF16 de los 4.741.785.088 parametros (~9,48 GB en pesos).
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas (por ejemplo RTX 4090 24 GB) en FP16/BF16 con margen para activaciones; con cuantizacion a 8 bits serian unos 5 GB y a 4 bits unos 2,5-3 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: `2x T4` fue el setup usado en los benchmarks FP16 de la model card; las evaluaciones BF16 se realizaron en RTX PRO 6000. Para entrenamiento SFT o CPT se necesitan GPUs de datacenter (A100 40/80 GB, H100) o multiples T4/RTX PRO 6000 segun el empaquetado.
- Opciones de despliegue: transformers con safetensors es el formato publicado; no se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer Qwen3.5 los formatos GGUF o pesos cuantizados podrian generarse, no verificados.
- Latencia y throughput: no disponibles en la documentacion publicada; el entrenamiento uso `flash_attention_2` y `batch_size=1` en evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Amharico | Ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Amharic-CPT-Full | 4,74 B | no disponible (entrenado en paquetes de 8.192) | BPB 0,68031; belebele 64,11 % | BPB 0,79371; belebele 81,00 % | Apache-2.0 | Hugging Face publico |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | BPB 0,99230; belebele 46,78 % | BPB 0,77334; belebele 87,33 % | Apache-2.0 | Hugging Face publico |
| abdukuzi45/Qwen3.5-4B-Amharic-32k-StageA-Merged | ~4 B | no disponible | BPB 1,028634 (BF16 val) | BPB 0,867724 (BF16 val) | Apache-2.0 | Hugging Face publico |
| Alternativas no amharico de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No es un asistente instruido: no se aplico SFT, RLHF ni DPO; no se debe usar directamente para hablar con un usuario sin fine-tuning conversacional.
- Dependencia de validacion no ciega: los documentos de validacion usados para medir BPB se usaron tambien para seleccionar checkpoints; los numeros no equivalen a un test ciego.
- Regresion en ingles: belebele_eng_Latn empeora 6,33 puntos y hellaswag 1,70; el BPB de ingles en el conjunto belebele empeora un 2,6 %. Para tareas en ingles aisladas es mejor el modelo base original.
- Sesgos y alucinacion: al ser un modelo base, no tiene barreras de seguridad ni alineacion; puede generar texto con sesgos, alucinaciones y contenido inapropiado sin filtros.
- Capacidades de vision: la etiqueta `image-text-to-text` del Hub no esta respaldada por entrenamiento de vision; las capacidades multimodales no estan verificadas.
- Repeticion: en 2 ejemplos cortos de amharico se observo `repeated_4gram_fraction` de 0,1828 y 0,2043; posible tendencia a repetir n-gramas en generacion libre.
- Aislamiento de datos no verificado: `strict_document_isolation_verified: false`, con riesgo de fuga de datos entre entrenamiento y validacion.
- Contexto: la longitud de contexto entrenada no se documenta explicitamente; no asumir ventanas superiores a 8.192 tokens.
- MTP no entrenado: la prediccion multi-token potenciada por Qwen3.5 no ha sido entrenada en este checkpoint.
- Licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo upstream; el repo incluye `LICENSE` con Apache-2.0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full
- Modelo base intermedio: https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-32k-StageA-Merged
- Checkpoint intermedio: https://huggingface.co/abdukuzi45/Qwen3.5-4B-Amharic-CPT-Full-20261116-checkpoints
- Dataset de entrenamiento CPT: https://huggingface.co/datasets/abdukuzi45/amharic-english-cpt-clean-aligned-packed8192-20261109-v2
- Dataset de validacion: https://huggingface.co/datasets/abdukuzi45/amharic-english-cpt-70-30-subword
- Run de entrenamiento (W&B): https://forge.coreweave.com/wandb/abdukuzi193-abdu-kuzi/qwen3.5-4b-amharic-cpt/runs/zskxuyh1
