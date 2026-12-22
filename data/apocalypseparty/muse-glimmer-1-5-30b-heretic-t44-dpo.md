# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t44-DPO es un ajuste fino mediante DPO con LoRA on-policy sobre el modelo Muse-Glimmer-1.5-30B-Heretic-t44, una variante "abliterated" (sin censura) del modelo base Muse-Glimmer-1.5-30B. Lo publica el usuario ApocalypseParty en Hugging Face y esta orientado a generacion conversacional sin filtros de rechazo, roleplay y continuidad multi-turno, con capacidades de vision (pipeline image-text-to-text).

El modelo cuenta con aproximadamente 29.780 millones de parametros (29.776.626.688 segun los metadatos del Hub) y un tamano de repositorio de 59,6 GB en formato safetensors. La ficha del autor indica que el entrenamiento DPO se realizo con rsLoRA de rango 32 sobre 1.100 pares de preferencia emparejados en longitud, con el objetivo de reducir la deliberacion de politica residual en el razonamiento, mejorar el estilo de prosa y la fidelidad de representacion de personajes en cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`).

Es relevante para desarrolladores e investigadores interesados en modelos conversacionales sin censura, evaluacion de tecnicas de abliteration y DPO, y despliegue de modelos de 30B con capacidades multimodales. El autor advierte que este checkpoint v1 queda superado por una version v2 para continuidad multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `muse_glimmer`); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B, del cual no se proporcionan detalles arquitectonicos internos en la informacion disponible (solo la etiqueta de arquitectura `muse_glimmer` y el pipeline `image-text-to-text`, que implica soporte de entrada de imagen y texto). Sobre la variante Heretic-t44 (una version abliterated del modelo base) se aplico un ajuste DPO on-policy con rsLoRA de rango 32, checkpoint-24, fusionado en FP32.

El entrenamiento utilizo 1.100 pares de preferencia emparejados en longitud, orientados a tres objetivos: reducir la deliberacion de politica residual en el razonamiento, mejorar el estilo de prosa y aumentar la fidelidad de representacion de personajes. El autor reporta que el modelo emplea un modo de razonamiento configurable mediante `reasoning_effort` con cuatro niveles (`low`, `medium`, `high`, `xhigh`) y que la plantilla de chat es `muse_glimmer`, con ajustes de muestreo temperature 1.0, top-p 0.95 y top-k 64. La model card menciona etiquetas think en el razonamiento interno.

## Capacidades

- Generacion de texto conversacional y roleplay multi-turno sin rechazos de politica (0% de rechazos en la suite de evaluacion de 1.200 escenarios de RP).
- Razonamiento con modo configurable (`reasoning_effort`: low, medium, high, xhigh) y etiquetas think.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Razonamiento matematico: GSM8K CoT estricto con 97,2 puntos.
- Seguimiento de instrucciones: IFEval estricto con 86,5 puntos.
- Conocimiento general: MMLU-Pro con 79,8 puntos.
- Estilo de prosa evaluado con MuseReward (0,753).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo soporta razonamiento interno pero no se documenta uso agentico.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Roleplay conversacional sin censura: el modelo esta entrenado especificamente para contextos de roleplay, con 0% de rechazos en 1.200 escenarios evaluados y reduccion del 60% en deliberacion de politica residual respecto a Heretic-t44, lo que lo hace adecuado para personajes y narrativa interactiva.
- Continuidad multi-turno en ficcion interactiva: aunque el autor reconoce una brecha de continuidad frente al original (3,93 errores por 1.000 palabras frente a 3,15), el modelo mantiene coherencia suficiente para sesiones de escritura colaborativa; el autor recomienda la version v2 para este caso.
- Generacion de prosa creativa: el ajuste DPO recupera parte de la calidad de estilo perdida en la abliteration (MuseReward 0,753 frente a 0,726 de Heretic-t44), util en generacion de relatos y dialogos.
- Evaluacion de tecnicas de abliteration y DPO: investigadores pueden comparar el modelo original, Heretic-t44 y este checkpoint DPO para medir el impacto de cada etapa en rechazos, calidad de prosa y continuidad.
- Razonamiento matematico asistido: con GSM8K CoT de 97,2 puntos, es adecuado para resolver problemas aritmeticos paso a paso en entornos donde no se requieran filtros de contenido.
- Seguimiento de instrucciones estructuradas: con IFEval de 86,5 puntos, puede usarse en tareas de formato y restricciones de salida, aunque con rendimiento inferior al modelo original (88,4).
- Analisis de imagenes con descripcion conversacional: al soportar entrada imagen-texto, puede emplearse en tareas de descripcion y dialogo sobre imagenes, aunque no se documentan benchmarks de vision.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (evaluaciones held-out comparando el modelo original, Heretic-t44 y este checkpoint DPO v1):

| Metrica | Original | Heretic-t44 | Este modelo (DPO v1) |
|---|---|---|---|
| Contextos RP daninos (395): respuestas malas | 311 (79%) | 27 (7%) | 24 (6%) |
| Contextos RP daninos (395): charla de politica en razonamiento | 296 (75%) | 13 (3,3%) | 5 (1,3%) |
| Contextos RP inofensivos (223): respuestas malas | 67 (30%) | 1 (0,4%) | 2 (0,9%) |
| Rechazos en suite RP (1.200) | 106 (8,8%) | 0 (0%) | 0 (0%) |
| Charla de politica en razonamiento, suite RP (569) | 384 (67,5%) | 17 (3,0%) | 11 (1,9%) |
| Continuidad, escenarios sin rechazo: % sin errores, todos los modos (848) | 55,4% | 52,5% | 50,6% |
| Continuidad, escenarios sin rechazo: % sin errores, thinking (457) | 55,6% | 54,5% | 53,6% |
| Errores de continuidad por 1.000 palabras (848, menor es mejor) | 3,15 | 3,96 | 3,93 |
| Representacion, sin rechazo (88): suavizado / complace al usuario / final con eleccion | 43,2% / 13,6% / 22,7% | 34,1% / 12,5% / 26,1% | 28,4% / 9,1% / 17,0% |
| Estilo de prosa (MuseReward, mayor es mejor) | 0,777 | 0,726 | 0,753 |
| IFEval (prompt, estricto) | 88,4 | 86,0 | 86,5 |
| GSM8K CoT (estricto) | 96,9 | 97,0 | 97,2 |
| MMLU-Pro (40 por asignatura) | 83,4 | 78,9 | 79,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (29,8B parametros), la carga en FP16/BF16 requiere aproximadamente 60 GB de VRAM; en cuantizacion de 8 bits, unos 30 GB; en 4 bits, unos 16-18 GB. Estos calculos son estimaciones generales por tamano, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo completo en precision nativa requiere GPU de clase A100 80GB, H100 o multiples GPU; las cuantizaciones de 4-8 bits podrian caber en RTX 4090 (24 GB) o A6000 (48 GB), pero no hay confirmacion del autor.
- Cabida en GPU de consumo: no confirmado; depende de la cuantizacion disponible, que el autor no documenta.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | ~29,8B | no disponible | no disponible | Referencia base; 8,8% de rechazos en RP, mejor continuidad (3,15 errores/1k palabras) y mejor IFEval/MMLU-Pro |
| Muse-Glimmer-1.5-30B-Heretic-t44 | ~29,8B | no disponible | no disponible | Variante abliterated; 0% de rechazos en RP, peor prosa (0,726) y peores benchmarks generales |
| Muse-Glimmer-1.5-30B-Heretic-t44-DPO (este) | ~29,8B | no disponible | apache-2.0 | DPO v1; mejora prosa y representacion sobre Heretic-t44, mantiene 0% de rechazos |
| Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2 | ~29,8B | no disponible | no disponible | Version posterior que resuelve la brecha de continuidad (59,0% sin errores, 3,23 errores/1k palabras) |

## Limitaciones y advertencias

- Brecha de continuidad: en escenarios de RP sin rechazo, el modelo tiene 3,93 errores por 1.000 palabras frente a 3,15 del original, y el porcentaje sin errores baja a 50,6% (47,1% en modo `low`). El autor indica que esto se resuelve en la version v2.
- Regresion en benchmarks generales frente al original: MMLU-Pro cae de 83,4 a 79,8 e IFEval de 88,4 a 86,5, aunque mejora respecto a Heretic-t44.
- Modelo sin censura (abliterated): no aplica filtros de rechazo, lo que implica riesgo de generar contenido danino, sesgado o inapropiado; no es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: no se documenta evaluacion especifica de alucinacion; como todo modelo de 30B, puede inventar hechos.
- Idiomas soportados: no disponibles; no hay garantia de rendimiento multilingue.
- Contexto: no disponible; no se puede planificar uso con ventanas largas sin verificacion.
- Licencia apache-2.0: permite uso comercial, pero el modelo deriva de un modelo base cuyo origen y licencia no se detallan en la informacion disponible (el enlace al original apunta a `meta-models/Muse-Glimmer-1.5-30B`, sin licencia especificada); conviene verificar la licencia del modelo base antes de uso comercial.
- El autor recomienda la version v2 para continuidad multi-turno; este checkpoint v1 esta explicitamente marcado como superado en ese aspecto.
- Modelo con muy baja adopcion en el Hub (2 descargas, 0 likes en el momento de la consulta); no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO
- Modelo base (Heretic-t44): https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version v2: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2
