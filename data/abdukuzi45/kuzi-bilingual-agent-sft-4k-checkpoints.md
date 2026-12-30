# abdukuzi45/Kuzi-Bilingual-Agent-SFT-4K-checkpoints

## Resumen

Kuzi-Bilingual-Agent-SFT-4K-checkpoints es un repositorio de adaptadores LoRA (PEFT) publicados por el usuario abdukuzi45 sobre el modelo base Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000. No es un modelo final: se trata de checkpoints intermedios de un proceso de ajuste supervisado (SFT) bilingue amharico-ingles orientado a agentes, con un estado de entrenamiento que en el momento de la publicacion se encontraba en el paso 100 de 8627.

El repositorio ocupa 1,2 GB e incluye el adaptador raiz, adaptadores candidatos en subcarpetas (`best/rank-1` y `best/rank-2`) y el estado del optimizador y del generador de numeros aleatorios en `resume/state.pt` para reanudar el entrenamiento. Las capas de vision y MTP (multi-token prediction) permanecen congeladas y los adaptadores se mantienen en FP32 sin fusion previa en BF16; los pesos completos solo se exportaran en la release final fusionada.

Su relevancia actual es limitada: se trata de un artefacto de investigacion en curso, sin descargas ni valoraciones, sin licencia declarada y con pesos base de 4.000 millones de parametros ajustados sobre Qwen3.5. Resulta util principalmente para quien quiera inspeccionar la metodologia de entrenamiento o reanudar el proceso, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (PEFT) sobre el modelo base Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 |
| Parametros totales | No disponible (el repo contiene adaptadores LoRA de 1,2 GB; el modelo base declara 4B en su nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en FP32; sin conversion BF16 previa a la fusion) |
| Idiomas soportados | Amharico (am) e ingles (en) |
| Licencia | No disponible (la model card indica que el alojamiento publico no otorga una licencia abierta sin restricciones y que se aplican los terminos del modelo y del dataset de origen, que incluye material no comercial) |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) mas `resume/state.pt` en PyTorch |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA de nivel 2 (etiqueta `level-2` en los tags) aplicados sobre el modelo base Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 en el commit `0c2d329d84029ac5a7cb618abd87d21098c97d3b`. El entrenamiento se realiza sobre el dataset `abdukuzi45/Kuzi-Bilingual-Agent-SFT-4K-20261229` (commit `ab46b29463828cba7b1d097c18a2f1db84c58c5a`), un dataset SFT de tarea de agentes en amharico e ingles. Las capas de vision y MTP estan congeladas durante el ajuste, y los adaptadores permanecen en FP32 sin fusion previa en BF16.

El criterio de seleccion del mejor adaptador es la media de las perdidas de validacion assistant-only ponderadas por tokens de forma separada para amharico e ingles, con validacion completa habilitada. El seguimiento del entrenamiento esta publicado en Weights & Biases (run `kuzi-l2-bed2099f749ac2ef`). No hay informacion publicada sobre el numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional en amharico e ingles (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste orientado a agentes según el nombre del dataset (Agent-SFT), aunque no se documentan capacidades concretas de tool calling ni de razonamiento multi-paso.
- Capacidad de reanudacion del entrenamiento mediante el adaptador raiz y `resume/state.pt`.
- Seleccion entre adaptadores candidatos (`best/rank-1`, `best/rank-2`) para evaluacion comparativa.
- Capacidades de vision y de multi-token prediction presentes en el modelo base, congeladas durante el ajuste.
- No se documenta soporte de function calling, agentes, thinking mode, audio ni capacidades multilingues adicionales al par am/en.

## Casos de uso

- Investigacion de metodologia SFT: el adaptador raiz y el estado de reanudacion permiten reproducir o continuar un entrenamiento LoRA en dos idiomas con validacion separada por idioma; util para estudiar tecnicas de ponderacion de perdidas asistente por idioma.
- Fine-tuning continuado sobre Qwen3.5-4B: el repositorio sirve como punto de partida para otros experimentos de ajuste bilingue amharico/ingles sin partir de cero, cargando el adaptador con PEFT.
- Evaluacion comparativa de checkpoints: las subcarpetas `best/rank-1` y `best/rank-2` permiten medir el efecto del ranking por perdida ponderada de tokens en lugar del criterio habitual de perdida media.
- Experimentacion academica con idiomas de bajos recursos: el ajuste en amharico con datos SFT propios puede aportar evidencia sobre transferencia desde el ingles de Qwen3.5-4B.
- Desarrollo de asistentes conversacionales en amharico en fase experimental: un equipo que necesite una base de 4B parametros para pruebas de dialogo en amharico puede evaluar estos adaptadores antes de la release final.
- Auditoria de reproducibilidad: la publicacion del estado del optimizador y la referencia al run de W&B permite verificar exactamente el paso 100/8627, la configuracion y la metrica de seleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el criterio de ranking (media de perdidas de validacion assistant-only ponderadas por tokens para amharico e ingles) y el estado del entrenamiento (paso 100 de 8627), sin cifras comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en el repositorio; con un modelo base de 4B parametros en BF16 se requeririan aproximadamente 8-9 GB solo para pesos, a lo que habria que sumar la cache KV y las activaciones del adaptador LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: inferencia del modelo base de 4B en BF16 es viable en GPUs de 12-16 GB como la RTX 4070 Ti Super o la RTX 4080; con cuantizacion GGUF de 4 bits ~2,5-3 GB de pesos, cabe en GPUs de 6-8 GB. El repositorio solo contiene adaptadores, que anaden una sobrecarga pequeña.
- Opciones de despliegue: el repositorio se carga con PEFT sobre el modelo base; para inferencia en produccion habria que fusionar los adaptadores y exportar a safetensors o GGUF (vLLM, llama.cpp, Ollama, TGI no estan documentados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuzi-Bilingual-Agent-SFT-4K-checkpoints | Adaptadores sobre base 4B | No disponible | am, en | No disponible (restricciones de origen) | Publico en HF, checkpoint intermedio |
| Qwen3.5-4B (modelo base subyacente) | 4B | No disponible en la informacion | Ingles y multilenguaje (no detallado) | No disponible en la informacion | Si (upstream) |
| Adaptador base Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000 | Adaptadores sobre 4B | No disponible | am, en | No disponible | Si (HF, mismo autor) |
| Modelos 4B abiertos tipo Llama 3.2 3B o Gemma 2 2B/9B | 3B-9B | No disponible en esta ficha | Multilingue | Licencias abiertas de sus autores | Si |

La comparativa detallada con modelos equivalentes de 4B no esta disponible en la informacion proporcionada. El unico comparable claro es el propio modelo base y el adaptador hermano del mismo autor.

## Limitaciones y advertencias

- Checkpoint intermedio: la model card indica explicitamente que NO es la release final de nivel 2; el paso actual es 100/8627, por lo que el rendimiento no refleja el entrenamiento completo.
- Licencia no declarada: el hosting publico no concede licencia abierta sin restricciones y se aplican los terminos del modelo y del dataset de origen, que incluye material no comercial.
- Pesos completos no disponibles: solo se exportan en la release final fusionada; estos checkpoints son adaptadores que requieren el modelo base.
- Idoneidad para produccion no demostrada: no hay benchmarks, ni valores de contexto, ni evaluación de calidad publicados.
- Riesgo de alucinacion: no evaluado; los modelos de 4B tienden a generar contenido plausible no verificado, especialmente en idiomas de baja representacion como el amharico.
- Cobertura linguistica limitada a amharico e ingles; sesgos no evaluados en la informacion disponible.
- Cargador restringido: la model card menciona el uso de un cargador restringido de solo pesos para el estado publico del optimizador y RNG; no se documenta que ocurre si se carga sin el.
- Uso comercial: no permitido de forma clara a la luz de las restricciones de licencia y del dataset con material no comercial.

## Enlaces

- Hugging Face: https://huggingface.co/abdukuzi45/Kuzi-Bilingual-Agent-SFT-4K-checkpoints
- Modelo base: https://huggingface.co/abdukuzi45/Kuzi-Qwen3.5-4B-Amharic-SFT-16K-Step6000
- Dataset: https://huggingface.co/datasets/abdukuzi45/Kuzi-Bilingual-Agent-SFT-4K-20261229
- Run de Weights & Biases: https://wandb.ai/abdukuzi701-organization-for-transformative-works/Kuzi-Bilingual-Agent-SFT-4K-Level2/runs/kuzi-l2-bed2099f749ac2ef
