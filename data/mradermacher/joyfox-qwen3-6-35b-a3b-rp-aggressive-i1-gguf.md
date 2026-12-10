# mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF

## Resumen

JoyFox-Qwen3.6-35B-A3B-RP-Aggressive es un modelo de lenguaje de tipo mixture-of-experts (MoE) afinado para roleplay y conversacion, derivado de la familia Qwen3.6 y distribuido en formato GGUF por el cuantizador mradermacher. El modelo base (joyfox/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive) incorpora tecnicas de abliteration, es decir, la eliminacion de las direcciones de rechazo del espacio de activaciones, lo que reduce los filtros de seguridad del modelo original y lo orienta hacia respuestas mas directas en contextos de ficcion y juego de rol.

Con 35.505.251.456 parametros totales (35,5 mil millones) y una nomenclatura A3B que sugiere aproximadamente 3 mil millones de parametros activos por token, el modelo combina la capacidad de un MoE grande con un coste de inferencia relativamente bajo. La model card lo etiqueta como multimodal y menciona soporte de MTP (multi-token prediction), ademas de estar disponible en un amplio espectro de cuantizaciones que van desde IQ1_S (8,5 GB) hasta Q6_K.

Este repositorio concreto contiene las cuantizaciones i1 con imatrix generadas por mradermacher, pensadas para ejecucion local en llama.cpp y derivados. Es relevante para desarrolladores que necesitan desplegar un modelo conversacional de gran tamano en hardware de consumo o en servidores modestos, manteniendo un sesgo claro hacia roleplay y contenido sin filtros. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) basada en Qwen3.6, con soporte de MTP y capacidades multimodales segun la model card |
| Parametros totales | 35.505.251.456 (35,5 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S y superiores (lista truncada en la informacion disponible); imatrix incluida |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 385,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo mixture-of-experts heredado de Qwen3.6, con 35,5 mil millones de parametros totales y una activacion estimada de unos 3 mil millones por token segun la nomenclatura A3B. La model card menciona soporte de MTP (multi-token prediction), una tecnica que permite predecir varios tokens por paso y que suele emplearse para acelerar la decodificacion, y clasifica el modelo como multimodal, aunque los ficheros mmproj (proyector de vision) se alojan en el repositorio de cuantizaciones estaticas y no en este.

El modelo base ha sido sometido a abliteration, un proceso de post-entrenamiento que identifica y elimina la direccion de activacion asociada al rechazo, reduciendo la tendencia del modelo a negarse a responder. Sobre esa base se aplico un afinado especifico para roleplay con un sesgo "agresivo" declarado en el nombre. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones de este repositorio se generaron con imatrix (matriz de importancia) para mejorar la calidad de los formatos de baja precision.

## Capacidades

- Generacion de texto conversacional y narrativo orientado a roleplay, con un estilo declarado como agresivo y sin filtros de rechazo.
- Razonamiento multi-turno y mantenimiento de personajes en conversaciones largas (la longitud de contexto no esta confirmada en la informacion disponible).
- Capacidades multimodales segun la model card, con ficheros de proyector de vision en el repositorio de cuantizaciones estaticas.
- Soporte multilingue con enfasis en ingles y chino.
- Prediccion multi-token (MTP) para acelerar la generacion.
- No se confirma soporte de tool calling ni de function calling en la informacion disponible.
- No se confirma soporte de modo thinking ni de etiquetas think en la informacion disponible.

## Casos de uso

- Roleplay y ficcion interactiva: el afinado especifico y la abliteration permiten mantener personajes con dialogos directos y sin rechazos, adecuado para plataformas de entretenimiento conversacional y novelas interactivas.
- Generacion creativa de narrativa: el modelo puede producir escenas, dialogos y descripciones extensas en ingles y chino, aprovechando el sesgo agresivo para tonos dramaticos o de conflicto.
- Simulacion de personajes en videojuegos: con cuantizaciones Q4_K_M (21,8 GB) o IQ4_XS (19,3 GB) se puede desplegar en servidores de juego para NPC conversacionales con contexto multi-turno.
- Prototipado local de asistentes sin filtros: investigadores que estudian el comportamiento de modelos abliterated pueden ejecutar las variantes IQ3 o Q4 en GPU de consumo para analizar respuestas y sesgos.
- Traduccion y generacion bilingue ingles-chino: el soporte declarado de ambos idiomas permite tareas de parafraseo y adaptacion de guiones entre esas lenguas.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye la imatrix y un espectro completo de cuantizaciones i1, util para comparar calidad frente a tamano en pipelines de evaluacion.
- Despliegue en entornos con VRAM limitada: las variantes IQ2 (10,5-12,7 GB) permiten ejecutar un MoE de 35,5 mil millones en GPUs de 12-16 GB, algo inviable con el modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S 8,5 GB; IQ2_M 12,7 GB; IQ3_M 15,9 GB; IQ4_XS 19,3 GB; Q4_K_M 21,8 GB; Q5_K_S 24,7 GB; Q6_K y superiores por encima de 25 GB (tamano del fichero, la VRAM real requiere margen adicional para contexto y cache KV).
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M o IQ4_XS con contexto moderado; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores, y en GPUs de 12-16 GB con variantes IQ2 o IQ3 pequenas.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-server), dado el formato GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque no se confirma compatibilidad de las cuantizaciones i1 con esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada; el caracter MoE con aproximadamente 3 mil millones de parametros activos deberia reducir el coste por token frente a un modelo denso del mismo tamano total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JoyFox-Qwen3.6-35B-A3B-RP-Aggressive (este) | 35,5 mil millones (MoE, ~3B activos) | No disponible | Apache 2.0 | GGUF i1 / safetensors | Afinado para roleplay, abliterated, multimodal |
| Qwen3.6-35B-A3B base | 35,5 mil millones (MoE) | No disponible | No disponible | safetensors / GGUF | Modelo original sin abliteration ni afinado de roleplay |
| JoyFox-Qwen3.6-35B-A3B-RP-Aggressive (cuantizaciones estaticas) | 35,5 mil millones (MoE) | No disponible | Apache 2.0 | GGUF estaticas + mmproj | Misma base, cuantizaciones sin imatrix y proyectores de vision |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido inapropiado, ofensivo o danino; no es adecuado para aplicaciones orientadas al publico general sin moderacion externa.
- Riesgo elevado de alucinacion en tareas factuales, agravado por el enfoque en roleplay y ficcion.
- El sesgo "agresivo" del afinado puede producir respuestas hostiles o poco cooperativas fuera de contextos de ficcion.
- La longitud de contexto no esta confirmada; conviene verificar el limite real antes de disenar aplicaciones con ventanas largas.
- El soporte multilingue declarado se centra en ingles y chino; el rendimiento en castellano no esta documentado.
- Las cuantizaciones por debajo de Q3 pierden calidad de forma notable segun las propias notas del cuantizador ("very low quality", "for the desperate").
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el contexto de despliegue.
- El repositorio ocupa 385,6 GB, lo que exige planificar la descarga selectiva de las cuantizaciones necesarias.
- No se confirma soporte de tool calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF
- Modelo base: https://huggingface.co/joyfox/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#JoyFox-Qwen3.6-35B-A3B-RP-Aggressive-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
