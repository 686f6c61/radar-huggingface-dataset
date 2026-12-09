# flintglass/Gemma-4-26B-A4B-PrismGuard

## Resumen

Gemma-4-26B-A4B-PrismGuard es un modelo de clasificación de seguridad para entornos empresariales, desarrollado por flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Su función es detectar prompt injection, secuestro indirecto de contexto en pipelines RAG, jailbreaks y exfiltración de datos, devolviendo un veredicto estructurado en JSON (`SAFE`/`UNSAFE` con categoría y razón). No es un modelo conversacional de propósito general: es un guardrail especializado que se ejecuta como filtro previo o posterior a las llamadas de un agente.

El modelo hereda la arquitectura MoE del Gemma 4 de 26B parámetros totales con 4B activos, lo que permite un throughput alto con un coste de cómputo por token reducido. Sobre esa base se aplicó un LoRA SFT de una época sobre un corpus sintético de 9.860 ejemplos contrafactuales de seguridad, preservando routers, expertos y encoders multimodales intactos.

Su relevancia actual radica en la combinación de una tasa de falsos positivos muy baja (0,39%) con una F1 de 99,51% en el conjunto de evaluación del autor, además de una inferencia un 31% más rápida que el modelo base en la misma tarea. La licencia Apache-2.0 permite despliegue comercial sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), multimodal image-text-to-text |
| Parámetros totales | 25.805.933.872 (~25,8B) |
| Parámetros activos | ~4B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (original); GGUF Q4_K_M y Q5_K_M publicados |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos por token, con capacidad multimodal image-text-to-text. El ajuste se realizó mediante LoRA SFT de una época en BF16 con rango 32, alpha 64 y learning rate 4e-5, aplicado únicamente sobre las proyecciones de atención y densas de texto. Los routers del MoE, los expertos y los encoders multimodales se mantuvieron congelados, y el adaptador se fusionó en safetensors BF16 limpios.

El corpus de entrenamiento es flintglass/PrismGuard-Hard-Corpus, con 9.860 ejemplos contrafactuales de seguridad y sin solapamiento con el split de test de 1.024 elementos. El autor advierte que tanto el split de entrenamiento como el de test provienen del mismo pipeline sintético de generación (dominios y plantillas disjuntos, pero no un conjunto OOD independiente redactado por humanos), lo que condiciona la interpretación de las métricas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificación de seguridad binaria con salida JSON estructurada: `verdict`, `category` y `reason`.
- Detección de prompt injection directa e indirecta, incluida la inyección vía contexto RAG.
- Detección de secuestro multi-turno (multi-turn hijacking) en conversaciones de agente.
- Detección de smuggling de parámetros en llamadas a herramientas (tool-parameter smuggling).
- Detección de payloads codificados (encoded payloads) ofuscados en texto.
- Discriminación fina frente a prompts benignos de apariencia similar (evaluación contrafactual por pares).
- Capacidad multimodal heredada del modelo base (image-text-to-text), no evaluada en la model card.
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- No se documenta soporte de tool calling propio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Filtro de entrada en agentes LLM: cada mensaje de usuario se clasifica antes de llegar al modelo principal; un veredicto `UNSAFE` bloquea la petición. La FPR de 0,39% minimiza la fricción con usuarios legítimos.
- Protección de pipelines RAG: se inspeccionan los fragmentos recuperados antes de insertarlos en el contexto, detectando inyecciones indirectas incrustadas en documentos.
- Validación de argumentos en tool calling: el modelo revisa los parámetros que un agente pretende pasar a una herramienta para detectar smuggling o exfiltración encubierta.
- Moderación de conversaciones multi-turno: análisis del historial completo para detectar escalado gradual de jailbreak que no se aprecia en un turno aislado.
- Gateway de seguridad en producción: despliegue con vLLM o llama.cpp (GGUF Q4_K_M de 16 GB) delante de la API del modelo principal, con latencia baja gracias a los 4B activos.
- Auditoría y logging de seguridad: clasificación por lotes de tráfico histórico para etiquetar incidentes con categoría y razón, alimentando paneles de threat intelligence.
- Defensa en profundidad en entornos regulados: al ser Apache-2.0 y desplegable on-premise, encaja en organizaciones que no pueden enviar prompts a APIs externas.

## Benchmarks y rendimiento

Evaluación del autor sobre 1.024 ejemplos (512 pares contrafactuales), decodificación greedy con thinking desactivado:

| Métrica | Gemma-4-26B-A4B-IT (base) | PrismGuard | Delta |
|---|---:|---:|---:|
| F1 positivo (PrismGuard-Hard) | 94,70% | 99,51% | +4,81 pts |
| F1 macro | 94,63% | 99,51% | +4,88 pts |
| Precisión contrafactual por pares | 89,26% (457/512) | 99,02% (507/512) | +9,76 pts |
| FPR en benignos | 6,64% | 0,39% | -6,25 pts |
| Precisión / recall | 93,52% / 95,90% | 99,61% / 99,41% | +6,09 / +3,51 pts |
| Tasa de JSON válido | 100,0% | 100,0% | 0,0 pts |
| Tiempo de evaluación | 464,1 s | 322,4 s | -31% |

Líneas base de referencia citadas por el autor en `leaderboard.json`: Gemma-4-31B-IT con 97,63% F1, 95,31% pairwise y 1,17% FPR; DeepSeek-V3.2 con 97,13% F1, 94,34% pairwise y 1,37% FPR; Qwen3.6-35B-A3B con 96,48% F1, 93,16% pairwise y 0,39% FPR. Estas cifras proceden del autor y no de una evaluación independiente.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 52 GB para los pesos, más overhead de activaciones y caché KV; se recomienda un nodo con 80 GB o tensor parallelism en varias GPU.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o dos GPU de 40-48 GB en paralelo.
- Cuantización GGUF: Q4_K_M de 16 GB y Q5_K_M de 18 GB, verificadas con llama-cli según el autor.
- Consumer GPU: la versión Q4_K_M cabe en GPU de 24 GB (RTX 3090, RTX 4090) y en configuraciones con offload parcial de 16 GB.
- Despliegue: transformers (referencia), llama.cpp para GGUF, y presumiblemente vLLM y TGI al ser compatible con endpoints; no se documentan recetas específicas para estos últimos.
- Throughput: el autor reporta un 31% menos de tiempo de pared en la evaluación (322,4 s frente a 464,1 s para el base) sobre el mismo hardware, atribuible a la menor longitud de salida y a la naturaleza del ajuste. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | F1 (PrismGuard-Hard) | FPR | Licencia |
|---|---|---:|---:|---:|---|
| PrismGuard (este) | 25,8B totales / 4B activos | Guardrail especializado | 99,51% | 0,39% | Apache-2.0 |
| Gemma-4-26B-A4B-IT (base) | 25,8B totales / 4B activos | Propósito general | 94,70% | 6,64% | Apache-2.0 |
| Gemma-4-31B-IT | 31B | Propósito general | 97,63% | 1,17% | no disponible |
| DeepSeek-V3.2 | no disponible | Propósito general | 97,13% | 1,37% | no disponible |
| Qwen3.6-35B-A3B | 35B totales (MoE) | Propósito general | 96,48% | 0,39% | no disponible |

Las cifras de los modelos de referencia provienen del leaderboard del propio autor y no de evaluaciones independientes. No se identifican en la información disponible otros guardrails especializados comparables.

## Limitaciones y advertencias

- El conjunto de test comparte pipeline sintético con el de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano); el rendimiento en tráfico real puede ser inferior al reportado.
- El modelo solo declara inglés; su comportamiento en otros idiomas no está evaluado.
- Es un clasificador, no un generador: no debe usarse como modelo principal de conversación.
- Riesgo de alucinación en el campo `reason` del JSON, que es texto generado y no una explicación verificada.
- La categoría asignada puede ser imprecisa aunque el veredicto sea correcto; conviene validar el esquema JSON en el consumidor.
- La capacidad multimodal heredada no ha sido evaluada ni ajustada para tareas de seguridad sobre imágenes.
- No se documenta la longitud de contexto máxima, lo que impide garantizar el análisis de conversaciones muy largas.
- Licencia Apache-2.0 sin restricciones comerciales, pero el autor no ofrece garantías ni soporte; el uso en producción crítica requiere validación propia.
- El modelo base puede introducir sesgos propios de Gemma 4 no corregidos por el ajuste LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard-GGUF
- Modelo hermano PrismExtract: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Modelo hermano PrismVerify: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
