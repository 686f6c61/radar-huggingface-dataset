# naiss-se/hemma-gemma-4-12b-v0.7

## Resumen

hemma-gemma-4-12b-v0.7 es un modelo de lenguaje multimodal (image-text-to-text) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) como continuación directa de su versión v0.6. Se trata de un post-entrenamiento mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre Gemma-4-12B, con el objetivo de mejorar el rendimiento en tareas verificables en lengua sueca, incluyendo razonamiento, datos estadísticos oficiales y generación aumentada por recuperación (RAG) sobre documentos reales.

El modelo parte de la familia Gemma-4 de Google y aplica 600 pasos de Direct GRPO con un KL ultrabajo (0.00062) sobre más de 250 entornos de RL verificables en sueco, combinando el dataset `svenska-rl` con estadísticas oficiales en vivo de Kolada API v3 y SCB PxWebAPI 2.0. El resultado es un modelo de aproximadamente 12 mil millones de parámetros con licencia Apache 2.0, orientado a aplicaciones de administración pública, datos abiertos y razonamiento en sueco.

La relevancia de esta versión radica en su enfoque en datos verificables y actualizados del ecosistema institucional sueco, un nicho poco cubierto por los modelos generalistas. Con un rendimiento medio de 57.46 en el conjunto completo de 27 tareas de EuroEval Swedish, el modelo se posiciona como una alternativa especializada para desarrolladores que necesitan precisión en dominios como estadística oficial, normativa pública y comprensión lectora en sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma-4, `gemma4_unified`), con soporte image-text-to-text |
| Parametros totales | 11.959.730.224 (≈12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en bfloat16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma-4 de Google, un transformer multimodal con pipeline `image-text-to-text` y tipo `gemma4_unified`, con aproximadamente 12 mil millones de parámetros. El post-entrenamiento se realizó en dos fases encadenadas: primero un Delta SFT con 30% de replay (zero-regression) sobre v0.5, seguido de 300 pasos de GRPO; posteriormente, la v0.7 aplica 600 pasos adicionales de Direct GRPO con ratio `r=16`, learning rate `1.0e-6` y KL de 0.00062, ejecutados en 10 horas sobre GPUs H200 del clúster Berzelius.

La innovación principal reside en el uso de RLVR (Reinforcement Learning with Verifiable Rewards) sobre 7.573 tareas suecas distribuidas en más de 250 entornos, incluyendo entornos de agencias y oficinas suecas, RAG sobre documentos reales y estadísticas oficiales en vivo de Kolada v3 y SCB PxWebAPI 2.0. El dataset de entrenamiento excluye estrictamente EuroEval, COURTS y JO para evitar contaminación de las evaluaciones. Se emplea además un `CascadeRLJudge` calibrado (Ting) como juez de recompensas.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Razonamiento verificable sobre tareas de gramática sueca, lectura, NLI y rompecabezas lógicos (zebra puzzles).
- Comprensión y respuesta sobre datos estadísticos oficiales suecos (Kolada, SCB) con grounding documental.
- RAG (Retrieval-Augmented Generation) sobre documentos reales y tablas.
- Capacidades multimodales de entrada image-text-to-text (según tags y pipeline del modelo).
- Manejo de instrucciones multi-IFEval (formato y seguimiento de instrucciones).
- Conocimiento factual sobre sociedad y administración sueca (`swedish-facts`).
- Modo de razonamiento compatible con el parser `gemma4` en vLLM (etiquetas think).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no documentadas explícitamente.

## Casos de uso

- Consulta de estadísticas oficiales suecas: el modelo puede responder preguntas sobre indicadores de Kolada v3 y SCB PxWebAPI 2.0, aprovechando su entrenamiento con datos en vivo y su evaluación del 85% en el conjunto held-out de 60 tareas zero-leakage.
- Asistencia en administración pública: redacción y comprensión de textos normativos y de agencias suecas, gracias a los entornos RL específicos de agencias y oficinas y a su rendimiento del 100% en las pruebas de Public Sector & Law de `sv-eval quick`.
- RAG sobre documentación institucional: integración en pipelines de recuperación para responder con grounding sobre tablas y documentos reales, con una tasa de alucinación medida del 0.60% en `ragtruth-sv`.
- Atención al cliente en sueco: gestión de conversaciones multi-turno con 16.384 tokens de contexto, adecuado para historiales largos y consultas de soporte en lengua sueca.
- Evaluación y filtrado de contenido en sueco: uso del modelo para tareas de NLI, lectura comprensiva y clasificación, con buen rendimiento en `winogrande-sv` (40.26) y `multi-ifeval-sv` (87.23).
- Educación y tutorización en sueco: resolución de rompecabezas lógicos y tareas de gramática (100% en Swedish Grammar en `sv-eval quick`), útil para plataformas de aprendizaje.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer información de capturas, formularios o tablas escaneadas en contextos suecos.
- Investigación en NLP sueco: base para experimentos de RLVR y evaluación con EuroEval, dado su recetario documentado y su dashboard de ejecuciones.

## Benchmarks y rendimiento

EuroEval Swedish (conjunto completo de 27 tareas):

| Métrica / Tarea | v0.5 | v0.6 | v0.7 | Delta (v0.7 vs v0.6) |
|---|---:|---:|---:|---:|
| Media EuroEval SV (27 tareas) | 57.21 | 57.43 | 57.46 | +0.03 |
| valeu-sv (0-shot) | — | 28.98 | 33.59 | +4.61 |
| winogrande-sv (0-shot) | — | 38.62 | 40.26 | +1.64 |
| zebra-puzzles-easy-sv (0-shot) | — | 77.38 | 78.48 | +1.10 |
| swedish-facts (0-shot) | 25.82 | 26.67 | 27.01 | +0.34 |
| multi-ifeval-sv (0-shot) | 85.60 | 87.87 | 87.23 | -0.64 |
| ragtruth-sv (alucinación ↓) | 0.64% | 0.44% | 0.60% | +0.16% |

Evaluaciones adicionales en sueco:

| Evaluación | Resultado |
|---|---|
| sv-eval quick (30 sondas, 10 pilares) | 24/30 (80.0%) |
| sv-open-data-rl v2 test.jsonl (60 tareas held-out) | 51/60 (85.0%) en 102.3 s |

En `sv-eval quick` se alcanza el 100% en Swedish Grammar, Reading/NLI, Clinical & Medical, Public Sector & Law, Grounded Table-RAG y Swedish Safety.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para pesos (12B × 2 bytes), más overhead de caché KV; con contexto de 16.384 tokens se recomienda al menos 40-48 GB en total.
- GPU recomendadas: H200 (usada en el entrenamiento), A100 80 GB, H100 80 GB para bfloat16 con contexto completo.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090) en bfloat16 sin cuantización; se requeriría cuantización (no documentada) o GPUs de 48 GB (RTX A6000, L40S).
- Opciones de despliegue: vLLM con `--dtype bfloat16 --reasoning-parser gemma4 --max-model-len 16384`; compatible con endpoints. No se documentan opciones llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento reporta 10 h en H200 para 600 pasos GRPO, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EuroEval SV (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.7 | ≈12B | 16.384 | 57.46 | Apache 2.0 | Hugging Face |
| hemma-gemma-4-12b-v0.6 | ≈12B | no disponible | 57.43 | Apache 2.0 | Hugging Face |
| hemma-gemma-4-12b-v0.5 | ≈12B | no disponible | 57.21 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita a las versiones previas de la misma familia.

## Limitaciones y advertencias

- Especialización muy centrada en sueco: el rendimiento fuera de sv/en no está evaluado y probablemente sea limitado.
- La media de EuroEval SV apenas mejora (+0.03) respecto a v0.6; las ganancias se concentran en tareas concretas (valeu-sv +4.61) mientras `multi-ifeval-sv` retrocede (-0.64).
- La tasa de alucinación en `ragtruth-sv` empeora ligeramente respecto a v0.6 (0.60% frente a 0.44%), por lo que en producción con RAG conviene mantener verificación externa.
- El rendimiento en `swedish-facts` es bajo en términos absolutos (27.01), lo que sugiere conocimiento factual limitado y riesgo de respuestas incorrectas sobre hechos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4 puede arrastrar condiciones adicionales de Google; conviene revisar los términos del modelo base.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp/Ollama, lo que limita el despliegue en hardware de consumo.
- El modelo se entrenó excluyendo EuroEval, COURTS y JO, pero no se detalla el resto de la composición del dataset ni posibles sesgos en los entornos RL de agencias suecas.
- Contexto configurado en 16.384 tokens en el ejemplo de despliegue; no se confirma si admite ventanas mayores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Modelo base (v0.6): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Dataset de RL de datos abiertos suecos: https://huggingface.co/datasets/naiss-se/sv-open-data-rl
- Organización NAISS en Hugging Face: https://huggingface.co/naiss-se
- Dashboard de ejecuciones en vivo: https://learn.renaissancelabs.eu/runs/
