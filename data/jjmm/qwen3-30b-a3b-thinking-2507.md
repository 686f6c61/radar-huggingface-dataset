# jjmm/Qwen3-30B-A3B-Thinking-2507

## Resumen

Qwen3-30B-A3B-Thinking-2507 es una actualizacion del modelo MoE Qwen3-30B-A3B centrada en potenciar la capacidad de razonamiento. Lo desarrolla el equipo Qwen de Alibaba, y esta ficha corresponde a la replica publicada por el usuario `jjmm` en Hugging Face, que redistribuye los pesos originales bajo licencia Apache-2.0.

El modelo activa 3.300 millones de parametros de un total de 30.500 millones, repartidos en 128 expertos con 8 activados por token, con una longitud de contexto nativa de 262.144 tokens. Resuelve el problema de obtener razonamiento de alta calidad en matematicas, ciencia, codigo y tareas de agente con un coste de inferencia propio de un modelo de 3B activos, lo que lo hace desplegable en hardware modesto.

Es relevante ahora porque la version 2507 mejora de forma sustancial las metricas de razonamiento y agente frente a la version original: AIME25 pasa de 70,9 a 85,0 y LiveCodeBench v6 de 57,4 a 66,0, acercandose a modelos mucho mayores como Qwen3-235B-A22B Thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM MoE (Qwen3-MoE), 48 capas, GQA con 32 cabezas Q y 4 KV, 128 expertos y 8 activados |
| Parametros totales | 30,5B (29,9B sin embeddings; metadatos Hub: 30.532.122.624) |
| Parametros activos | 3,3B |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | No indicados en la model card; compatibles via pesos safetensors y via ecosistema GGUF/AWQ de la familia Qwen3 (no confirmados en esta ficha) |
| Idiomas soportados | No disponibles en metadatos; evaluado en benchmarks multilingues (MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 61,1 GB), libreria transformers |

## Arquitectura y entrenamiento

Modelo causal autoregresivo de mezcla de expertos (MoE) con 48 capas, atencion GQA (32 cabezas de consulta y 4 de clave-valor) y 128 expertos de los que se activan 8 por token. Esta configuracion reduce el coste por token al nivel de un modelo de 3,3B parametros activos manteniendo la capacidad de representacion de un 30,5B total.

Se entreno en dos fases, preentrenamiento y postentrenamiento, segun la model card. La version 2507 se obtiene tras tres meses adicionales de escalado de la capacidad de razonamiento respecto al Qwen3-30B-A3B original. El modelo soporta unicamente modo thinking: la plantilla de chat inyecta la etiqueta think automaticamente, de modo que en la salida puede aparecer solo la etiqueta de cierre. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Razonamiento logico, matematico y cientifico de alta profundidad, con cadenas de pensamiento largas (recomendado para tareas especialmente complejas).
- Generacion de codigo competitivo y resolucion de problemas de programacion (LiveCodeBench, CFEval, OJBench).
- Comprension de contexto largo de 262.144 tokens.
- Seguimiento de instrucciones (IFEval 88,9) y alineacion con preferencias humanas.
- Uso de herramientas y function calling (BFCL-v3 72,4).
- Capacidad de agente multi-paso evaluada en TAU1 y TAU2 (retail, airline, telecom).
- Escritura creativa y generativa de calidad (WritingBench 85,0).
- Capacidades multilingues evaluadas en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Modo thinking obligatorio, sin opcion no-thinking.

## Casos de uso

- Resolucion de problemas matematicos avanzados: para cadenas de derivacion larga y concursos, aprovechando AIME25 de 85,0 y cadenas de pensamiento extensas.
- Programacion competitiva y generacion de codigo en produccion: soporta contextos de 262K y tool calling, integrable en pipelines que requieren razonamiento sobre repositorios completos.
- Agentes autonomos con tool calling: con BFCL-v3 de 72,4 y TAU2-Airline de 58,0, adecuado para agentes de reservas y flujos multi-paso.
- Atencion al cliente automatizada: contexto de 262K para conversaciones multi-turno con historial extenso y politicas de empresa integradas.
- Analisis de documentos extensos: contratos, informes tecnicos o expedientes que superen los 200.000 tokens en una sola pasada.
- Asistente cientifico e investigacion: GPQA de 73,4 permite apoyar tareas de quimica, fisica y biologia de nivel experto.
- Traduccion y tareas multilingues de razonamiento: MultiIF de 76,4 y PolyMATH de 52,6 para problemas matematicos en varios idiomas.

## Benchmarks y rendimiento

| Benchmark | Qwen3-30B-A3B-Thinking-2507 | Qwen3-30B-A3B Thinking | Qwen3-235B-A22B Thinking | Gemini2.5-Flash-Thinking |
|---|---|---|---|---|
| MMLU-Pro | 80,9 | 78,5 | 82,8 | 81,9 |
| MMLU-Redux | 91,4 | 89,5 | 92,7 | 92,1 |
| GPQA | 73,4 | 65,8 | 71,1 | 82,8 |
| SuperGPQA | 56,8 | 51,8 | 60,7 | 57,8 |
| AIME25 | 85,0 | 70,9 | 81,5 | 72,0 |
| HMMT25 | 71,4 | 49,8 | 62,5 | 64,2 |
| LiveBench 20241125 | 76,8 | 74,3 | 77,1 | 74,3 |
| LiveCodeBench v6 | 66,0 | 57,4 | 55,7 | 61,2 |
| CFEval | 2044 | 1940 | 2056 | 1995 |
| OJBench | 25,1 | 20,7 | 25,6 | 23,5 |
| IFEval | 88,9 | 86,5 | 83,4 | 89,8 |
| Arena-Hard v2 | 56,0 | 36,3 | 61,5 | 56,7 |
| Creative Writing v3 | 84,4 | 79,1 | 84,6 | 85,0 |
| WritingBench | 85,0 | 77,0 | 80,3 | 83,9 |
| BFCL-v3 | 72,4 | 69,1 | 70,8 | 68,6 |
| TAU1-Retail | 67,8 | 61,7 | 54,8 | 65,2 |
| TAU1-Airline | 48,0 | 32,0 | 26,0 | 54,0 |
| TAU2-Retail | 58,8 | 34,2 | 40,4 | 66,7 |
| TAU2-Airline | 58,0 | 36,0 | 30,0 | 52,0 |
| TAU2-Telecom | 26,3 | 22,8 | 21,9 | 31,6 |
| MultiIF | 76,4 | 72,2 | 71,9 | 74,4 |
| MMLU-ProX | 76,4 | 73,1 | 80,0 | 80,2 |
| INCLUDE | 74,4 | 71,9 | 78,7 | 83,9 |
| PolyMATH | 52,6 | 46,1 | 54,7 | 49,8 |

Notas de la tabla original: para tareas muy exigentes (PolyMATH y todas las de razonamiento y codigo) se uso una longitud de salida de 81.920 tokens; en el resto, 32.768. Arena-Hard v2 se reporta como win rate evaluado por GPT-4.1.

## Requisitos de hardware

- VRAM estimada: pesos en BF16 de 30,5B requieren aproximadamente 61 GB solo para el modelo, mas cache KV; cuantizaciones de 8 bits la situan en torno a 31-35 GB y de 4 bits en 17-20 GB, aunque los metadatos de la ficha no confirman cuantizaciones publicadas de esta revision.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; L40S 48 GB o dos RTX 4090 24 GB para cuantizacion intensa.
- Consumidor: en BF16 no cabe en una GPU de consumo; con cuantizacion de 4 bits puede ejecutarse en RTX 4090 24 GB o en configuraciones de VRAM equivalente.
- Despliegue: transformers >= 4.51 (una version anterior lanza `KeyError: 'qwen3_moe'`), SGLang >= 0.4.6.post1 y vLLM >= 0.8.5, ambos con endpoint compatible con la API de OpenAI.
- Latencia y throughput: no proporcionados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-30B-A3B-Thinking-2507 | 30,5B / 3,3B | 262.144 | Apache-2.0 | Version evaluada; AIME25 85,0, LiveCodeBench 66,0 |
| Qwen3-30B-A3B Thinking (original) | 30,5B / 3,3B | 262.144 (familia Qwen3) | Apache-2.0 | Version previa; AIME25 70,9, LiveCodeBench 57,4 |
| Qwen3-235B-A22B Thinking | 235B / 22B | no disponible en la ficha | Apache-2.0 | Mejor en conocimiento general (MMLU-Pro 82,8), peor en AIME25 (81,5) |
| Gemini2.5-Flash-Thinking | no disponible | no disponible | Propietaria | Mejor en GPQA (82,8) e INCLUDE (83,9), peor en PolyMATH (49,8) |

## Limitaciones y advertencias

- Modo thinking obligatorio: no permite desactivar el razonamiento; la plantilla de chat inyecta la etiqueta de apertura automaticamente, lo que complica usos que requieran respuestas directas y cortas.
- Longitud de pensamiento aumentada respecto a la version previa, lo que incrementa el coste de tokens de salida en tareas simples.
- La model card no detalla datos de entrenamiento ni composicion del dataset, lo que limita la auditoria del modelo.
- Riesgo de alucinacion especialmente en tareas de conocimiento factual, amplificado por las cadenas de razonamiento largas.
- La licencia Apache-2.0 permite uso comercial, pero esta ficha documenta una replica subida por un tercero (`jjmm`, 0 descargas, creada el 2026-12-28) cuyo origen y trazabilidad de pesos no se verifican en la informacion disponible; para produccion conviene usar el repositorio oficial `Qwen/Qwen3-30B-A3B-Thinking-2507`.
- Requiere `transformers >= 4.51`; versiones anteriores fallan al cargar la arquitectura MoE.
- Sesgos conocidos no documentados en la informacion proporcionada.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/jjmm/Qwen3-30B-A3B-Thinking-2507
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Licencia original: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507/blob/main/LICENSE
- Blog Qwen: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Papers citados en los tags: arxiv:2402.17463, arxiv:2407.02490, arxiv:2501.15383, arxiv:2404.06654, arxiv:2505.09388
