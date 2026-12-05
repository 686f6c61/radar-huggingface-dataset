# MubitLabs/Mubit-Qwen3-8B-Swarm-Base

## Resumen

Mubit-Qwen3-8B-Swarm-Base es un checkpoint de 8.190.735.360 parámetros derivado de Qwen/Qwen3-8B, publicado por MubitLabs bajo licencia Apache 2.0. Su propósito no es ser un modelo de propósito general, sino un sustrato ("Layer-0 swarm substrate") para despliegues multiagente de alta densidad: entre 100 y más de 1.000 agentes especialistas servidos simultáneamente sobre una única GPU. La idea central es editar únicamente 10 proyecciones lineales de la cola del modelo (capas 27 a 31), dejando intactas las capas 0 a 26, los embeddings y `lm_head.weight`, de modo que se pueda compartir la caché KV de prefijo entre todos los agentes.

El ajuste hornea en los pesos dos disciplinas concretas: un protocolo JSON estricto de comunicación entre agentes y rigor en auditoría de seguridad de código. Según la model card, esto reduce las system prompts de 1.377 a 78 tokens (-94,3 %), acelera el prefill con batch 64 en un factor de 69,2x, reduce la caché KV 13,1x y eleva la precisión colectiva en auditoría de seguridad de código de 84,4 % a 93,8 % (+9,4 pp) manteniendo 100 % de precisión y 99,97 % de JSON estricto.

La relevancia actual está en el coste: el autor reporta servir 1.000 agentes residentes en una H100 de 80 GB con 17,20 GB de HBM totales (modelo BF16 de 16,55 GB más 1.000 SkillBanks de 0,655 MB cada una) y un throughput de 5.469,4 tok/s con B=128 agentes distintos. Es un modelo pensado para orquestación multiagente, no para chat generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), con edición selectiva de pesos en 10 proyecciones lineales de las capas 27-31 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, compatible con `transformers`, vLLM y SGLang) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso de 8.190 millones de parámetros. La intervención de MubitLabs no reentrena el modelo completo: aplica edición de pesos ("weight editing") sobre 10 proyecciones lineales de la cola (capas 27 a 31), dejando bit-idénticos 121 de 121 tensores congelados, incluyendo embeddings, `lm_head.weight` y las 28 primeras capas de 36 (77,8 % de la profundidad). Esta asimetría es deliberada: al mantener idéntico el prefijo, todos los agentes comparten la misma caché KV de prefijo, lo que permite servir cientos o miles de agentes concurrentes sin duplicar memoria.

El ajuste persigue dos objetivos funcionales: internalizar el protocolo JSON canónico entre agentes y la disciplina de auditoría de seguridad de código, de forma que no haya que inyectarlos vía prompt. La model card reporta retención de dominio ("zero-forgetting") verificada en 6 de 6 dominios: MMLU/GPQA, coding, IFEval, CUAD, safety y KL fuera de dominio (0,00201 de mediana y 0,00323 en p95). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La carga es estándar con `trust_remote_code=False`, sin hooks en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B, con retención reportada del 100 % en MMLU/GPQA, coding, IFEval, CUAD y safety.
- Salida JSON estricta: 99,97 % de cumplimiento estricto en la evaluación Track A con 100 agentes, lo que la hace apta para pipelines que consumen respuestas estructuradas sin post-procesado.
- Auditoría de seguridad de código en modo colectivo: precisión del 100 % y F1 de 0,9565 sobre 32 fragmentos estrictamente held-out.
- Comportamiento multiagente: soporta 100 a 1.000+ agentes especialistas concurrentes sobre una sola GPU compartiendo prefijo KV.
- Soporte de despliegue en `transformers`, vLLM y SGLang, con carga estándar BF16.
- Diferenciación conductual entre agentes cuando se combina con Layer-1 SkillBanks por agente: divergencia JS de 0,04508 bits (118,6x superior a la base), evitando la homogeneización en conversaciones multi-turno.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito ni modo thinking más allá de lo heredado de Qwen3-8B.

## Casos de uso

- Enjambres de auditoría de seguridad de código: desplegar 100 agentes que revisan fragmentos de código en paralelo con protocolo JSON común y precisión colectiva del 93,8 %, reduciendo el tiempo de pared a 49,4 s frente a 260,3 s de un enjambre guiado por prompt.
- Orquestación multiagente de alta densidad: servir entre 100 y 1.000 especialistas sobre una H100 con 17,20 GB de HBM totales, aprovechando la caché KV de prefijo compartida para amortizar el coste por agente.
- Pipelines de agentes con salida estructurada: usar el JSON estricto horneado (99,97 %) para alimentar orquestadores, colas de tareas o sistemas de enrutamiento sin necesidad de validadores adicionales.
- Evaluación comparativa de enjambres: emplear el checkpoint como Layer-0 común y superponer SkillBanks por agente para medir diferenciación conductual y resistencia a la homogeneización en Turn-10.
- Debate adversarial multirrondo: en escenarios de presión de autoridad, el modelo retiene 62,5 % de resistencia a la adulación en Turn-10 solo con Layer-0, mejorable con instrucciones explícitas de refutación entre pares.
- Investigación en edición de pesos: servir como caso de estudio reproducible de cómo 10 proyecciones de cola modifican comportamiento colectivo sin degradar dominios lejanos (6/6 de retención).
- Servicio de inferencia por lotes con throughput alto: 5.469,4 tok/s con B=128 agentes distintos y solo +1,63 % de sobrecoste de batch frente a la base sin SkillBanks.

## Benchmarks y rendimiento

Evaluación live sobre 1x NVIDIA H100 80GB con 100 agentes y `trust_remote_code=False`, según la model card:

| Arm (Qwen/Qwen3-8B) | Track A acc. col. (n=32) | F1 / precisión | JSON estricto | Tiempo de pared Track A | Prefill (B=64) | Retención 6/6 (KL p95) |
|---|---:|---:|---:|---:|---:|:---:|
| Base majority vote (100 muestras) | 84,4 % (27/32) | 0,8936 / 91,3 % | 87,91 % | 50,7 s | 31,0 ms | 6/6 (0,00000) |
| Prompt-steered swarm (prompts de 1.377 tok) | 100,0 % (32/32) | 1,0000 / 100,0 % | 100,00 % | 260,3 s | 2.146,4 ms | 6/6 (0,00000) |
| Mubit-Qwen3-8B-Swarm-Base (solo Layer 0) | 93,8 % (30/32) | 0,9565 / 100,0 % | 99,97 % | 49,4 s | 31,0 ms (69,2x) | 6/6 (0,00323) |
| Layer 0 + 100 Layer-1 SkillBanks | 93,8 % (30/32) | 0,9565 / 100,0 % | 95,53 % | 72,2 s | 31,0 ms (69,2x) | 6/6 (0,00478) |

Métricas adicionales reportadas: divergencia JS entre pares de agentes de 0,00038 a 0,04508 bits (118,6x) con SkillBanks; coste de 0,29 USD por ejecución de 10.000 llamadas; throughput de 5.469,4 tok/s con B=128; reducción de system prompt de 1.377 a 78 tokens (-94,3 %); caché KV 13,1x menor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) con cifras absolutas en la información disponible.

## Requisitos de hardware

- VRAM en BF16: 16,55 GB para los pesos del modelo; el repo ocupa 16,4 GB en safetensors.
- Despliegue de 1.000 agentes: 17,20 GB totales de HBM en una H100 80 GB (16,55 GB de modelo más 0,655 GB de SkillBanks), con 67,81 GB libres.
- GPU recomendadas: NVIDIA H100 80 GB para el escenario de 1.000 agentes; A100 80 GB como alternativa viable por memoria.
- GPU de consumo: con 16,55 GB en BF16 no cabe en GPUs de 8-12 GB; en GPUs de 16 GB (RTX 4080/4090, 16 GB) quedaría al límite y requeriría cuantización, de la que no hay información publicada.
- Opciones de despliegue: `transformers` (con `trust_remote_code=False`), vLLM y SGLang, todos soportados de forma nativa.
- Throughput y latencia: 5.469,4 tok/s con B=128 agentes distintos; prefill de 31,0 ms con B=64; +1,63 % de sobrecoste de batch frente a la base sin SkillBanks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3-8B-Swarm-Base | 8,19 B | No disponible | Sustrato multiagente con JSON estricto y auditoría de código horneados | Apache 2.0 | Hugging Face (MubitLabs) |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en la información | Modelo generalista de Qwen | Apache 2.0 | Hugging Face (Qwen) |
| Prompt-steered swarm sobre Qwen3-8B | 8,19 B | No disponible | Mismo modelo con prompts largos de 1.377 tokens | Apache 2.0 | Configuración, no checkpoint |

La comparación relevante es contra el propio Qwen3-8B y su variante guiada por prompt: Mubit iguala o supera la precisión colectiva de la variante con prompt (93,8 % frente a 100 % en Track A, pero con 5,27x menos tiempo de pared) y supera a la mayoría de votos base en +9,4 pp. No se dispone de comparación con otros sustratos multiagente publicados en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint solo incluye el Layer-0; la decorrelación conductual completa (118,6x de JSD) requiere emparejarlo con SkillBanks Layer-1 por agente, que no forman parte de este repo.
- Bajo presión adversarial de autoridad en 3 rondas (Track B), el modelo solo alcanza 62,5 % de resistencia a la adulación en Turn-10 (50,0 % con dos capas), por debajo del 93,8 % que logran instrucciones explícitas de refutación entre pares en prompts largos.
- El JSON estricto cae del 99,97 % al 95,53 % al añadir SkillBanks Layer-1, un caveat relevante para pipelines que exijan cumplimiento casi perfecto.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación específicas; hereda las consideraciones de la model card de Qwen3-8B.
- La retención de dominio se mide con KL fuera de dominio (0,00201 mediana / 0,00323 p95), no con evaluaciones absolutas publicadas de MMLU, HumanEval o GSM8K.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de Qwen3-8B y las consideraciones de la model card original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de las cifras reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-8B-Swarm-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
