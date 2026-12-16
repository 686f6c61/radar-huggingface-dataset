# karthikeya1212/adaption_quantum_mutation_diagnosis_q

## Resumen

`adaption_quantum_mutation_diagnosis_q` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario karthikeya1212 con la plataforma AutoScientist de Adaption Labs. El adaptador está especializado en tareas de diagnóstico de mutaciones cuánticas y plantillas de prompts del dominio `quantum_mutation_diagnosis`, según indica la model card.

El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo. El entrenamiento se realizó en precisión mixta BF16 con pesos maestros LoRA en FP32, y el adaptador se guarda en FP32 sin cuantización. Con r=32 y alpha=64 sobre los módulos de atención y MLP, el adaptador es de rango medio y está pensado para fusionarse con el modelo base en inferencia.

Es relevante como ejemplo de adaptación ligera y reproducible sobre un modelo de 4B de la familia Qwen3.5, útil para equipos que quieran especializar un LLM pequeño en un dominio científico concreto sin reentrenar el modelo completo. No obstante, la información pública disponible es muy limitada: no hay datos de benchmarks exhaustivos ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,2 GB en FP32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el modelo base admite cuantización estándar (no especificada en la ficha) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` (ver repositorio para términos) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4B parámetros. La adaptación LoRA utiliza rango 32, alpha 64, dropout 0 y se entrena sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento es SFT en formato chat, con 3 épocas, batch size máximo, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y `train_on_inputs=false`. Los pesos entrenables se mantienen como máster FP32 y el adaptador se exporta en FP32 sin cuantizar.

El conjunto de entrenamiento consta de 86.469 filas adaptadas con la siguiente distribución por dominio: science 52%, code 31%, how-to 5%, writing-editing-communication 3%, other 3%, corporate-business 2%, medical 2%, culture 1%, personal-growth 1%, language 1%, y porcentajes residuales en math, technology, governance, academic-education y data-analysis-visualization. La evaluación se realizó sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio más amplio; el único dato publicado es una win rate del 33% frente al modelo base en el dominio `science`.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen3.5-4B.
- Especialización declarada en diagnóstico de mutaciones cuánticas y plantillas de prompts del dominio `quantum_mutation_diagnosis`.
- Razonamiento y generación de código heredados del modelo base (el dataset incluye 31% de código).
- Soporte de conversación multi-turno en formato chat (dataset en formato chat).
- Capacidades de tool calling, agentes o multi-step reasoning: no disponibles de forma explícita en la información proporcionada (dependen del modelo base).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente especializado en diagnóstico de mutaciones cuánticas: el adaptador se fusiona con Qwen3.5-4B y se usa para responder consultas técnicas del dominio con el vocabulario y las plantillas vistas en entrenamiento.
- Generación de plantillas de prompts cuánticos: útil para construir prompts estructurados en pipelines de investigación, aprovechando el entrenamiento sobre `quantum_prompt_templates`.
- Apoyo a investigación en ciencias: el 52% del dataset es de dominio científico, por lo que el adaptador puede asistir en tareas de divulgación o resumen técnico dentro de ese ámbito.
- Generación de código científico: el 31% del dataset es de código, lo que permite usarlo en scripts de simulación o análisis dentro del dominio cuántico.
- Evaluación comparativa de adaptadores LoRA: el repositorio sirve como referencia reproducible de un pipeline SFT con AutoScientist sobre un modelo de 4B.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en GPU de consumo tras fusionar y cuantizar el modelo base.
- Fine-tuning iterativo: el adaptador puede servir como punto de partida para nuevas rondas de ajuste en dominios relacionados.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| science | 33% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la win rate del 33% frente al modelo base en el dominio `science`, lo que indica un rendimiento inferior al base en ese dominio según la evaluación del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa ~0,2 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB (estimación estándar para un modelo de 4B; no confirmada en la ficha).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con margen; RTX 4090 (24 GB) suficiente para BF16.
- GPU de consumo: cabe en RTX 3090/4090 en BF16 y en GPUs de 8 GB si se cuantiza el modelo base a 4 bits.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), con fusión mediante `merge_and_unload()`; compatible con vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF (no documentado en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_quantum_mutation_diagnosis_q (LoRA sobre Qwen3.5-4B) | 4B base + adaptador 0,2 GB | No disponible | Win rate 33% vs. base en science | other | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Referencia base | Según Qwen | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-4B | 4B base + adaptador | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la única referencia directa es el modelo base.

## Limitaciones y advertencias

- La win rate del 33% frente al modelo base en `science` sugiere que el adaptador puede degradar el rendimiento respecto al base en ese dominio; conviene validar antes de usar en producción.
- El adaptador está entrenado únicamente en inglés; no se garantiza calidad en otros idiomas.
- El dominio de especialización es muy estrecho (`quantum_mutation_diagnosis`), por lo que el riesgo de alucinación fuera de dominio es alto.
- La licencia es `other`; es necesario revisar los términos del repositorio antes de cualquier uso comercial.
- El repositorio no declara pipeline ni métricas de evaluación exhaustivas; la información de rendimiento es mínima.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen3.5-4B y fusionar los pesos; no es un modelo autónomo.
- No se documentan sesgos conocidos ni restricciones adicionales más allá de las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeya1212/adaption_quantum_mutation_diagnosis_q
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
