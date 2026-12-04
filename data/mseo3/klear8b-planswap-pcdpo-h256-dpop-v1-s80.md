# mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-dpop-v1-s80 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parte de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parámetros en formato safetensors (bf16, 16,4 GB de repositorio) y su propósito es experimental: aplicar DPO con contraste de planes (plan-contrast DPO, abreviado pcdpo) para que el modelo aprenda a generar el cuerpo de una respuesta condicionado al plan que lo precede.

La innovación central no está en la arquitectura base, sino en el procedimiento de alineación. Se construyen pares en los que el mismo cuerpo de respuesta verificado por un juez aparece como elegido bajo el plan que realmente lo sigue y como rechazado bajo un plan de contraste. El entrenamiento se limita a los primeros 256 tokens del cuerpo tras la cabecera del plan, con beta 2.0, learning rate constante de 1e-6 y una época (169 pasos, 32 pares por paso). El resultado es un checkpoint de investigación (step 80, brazo h256) pensado para estudiar cómo el condicionamiento por plan afecta a la generación posterior.

Es relevante para quienes investigan alineación condicionada por estructura, DPO sobre formatos de planificación y reproducibilidad de pipelines RL/DPO con FSDP y verl. No es un modelo de producción: su model card es puramente técnica, sin datos de benchmarks, idiomas ni pipeline declarado, y su ecosistema de uso es reducido (25 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags); detalles internos no disponibles |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en bf16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, conversión FSDP a HF mediante verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura de base corresponde a la familia Qwen3 (tag `qwen3`), un transformer decoder-only de 8,19 mil millones de parámetros. El autor no detalla capas, cabezas de atención, dimensión oculta ni longitud de contexto en la model card, por lo que esos datos figuran como no disponibles. El checkpoint se obtiene por ajuste fino supervisado previo (el modelo base es klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800) y después por DPO con contraste de planes.

El entrenamiento pcdpo usa 5.427 pares extraídos del dataset privado mseo3/klear8b-planfmt-revmask-sft, en la ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d). Cada par comparte el mismo cuerpo y verificado por un juez: como elegido aparece bajo el plan que efectivamente lo sigue, y como rechazado bajo un plan de contraste. La pérdida se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera del plan (train_pcdpo_h256.parquet). Hiperparámetros: beta 2.0, learning rate 1e-6 constante, normalización plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 época = 169 pasos; el checkpoint publicado es el paso 80. La inicialización y la referencia son el mismo modelo A s800 (@aecf3caa). El código es mopdRL 8d0c8da5 (train_plan_format_grpo.sh, replay fijo del agente de respuesta) sobre 4x H200 con el run pcdpo_h256_dpop. Los pesos se convierten de FSDP a HF en CPU con verl.model_merger en bf16 exacto, y MANIFEST.md5 lista el md5 de cada archivo y se sube al final.

## Capacidades

- Generación de texto condicionada por un plan previo: el modelo está entrenado para producir el cuerpo de la respuesta en función de la cabecera de plan que lo precede.
- Formato de planificación: hereda del modelo base la capacidad de emitir planes estructurados antes de la respuesta.
- Razonamiento multi-paso: el esquema plan-cuerpo sugiere descomposición de tareas, aunque no hay evaluación publicada que lo cuantifique.
- Tool calling / function calling: no disponible (no se documenta en la model card).
- Capacidades de agente: el pipeline de entrenamiento usa replay de agente de respuesta, pero no se documentan capacidades de agente en inferencia.
- Multilingüismo: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponibles; no se mencionan en la información proporcionada.

## Casos de uso

- Investigación en alineación condicionada por estructura: reproducir el pipeline pcdpo para estudiar cómo el plan elegido modifica la distribución del cuerpo generado, usando el checkpoint como referencia del paso 80.
- Experimentos de DPO con pares contrastivos de plan: comparar el efecto de beta, la longitud de span (256 tokens) y la normalización sobre la coherencia plan-cuerpo en modelos de 8B.
- Evaluación de robustez al cambio de plan: medir si el modelo mantiene la calidad del cuerpo cuando se le impone un plan de contraste, un escenario útil para detectar atajos en el condicionamiento.
- Generación de respuestas largas con estructura explícita: en entornos controlados, usar la cabecera de plan para guiar respuestas de varios párrafos y comprobar la fidelidad al plan.
- Reproducibilidad de pipelines RL/DPO: servir de artefacto de referencia para validar la conversión FSDP a HF con verl.model_merger y la verificación por MANIFEST.md5.
- Estudio de formatos de planificación en modelos Qwen3 de 8B: analizar cómo el preentrenamiento y el SFT previo interactúan con el DPO de contraste de planes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, aproximadamente 4-5 GB, aunque no se han publicado versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: H200 (entorno de entrenamiento original, 4x H200), H100, A100 80 GB para servicio en bf16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB; en 16 GB requeriría cuantización, no publicada por el autor.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama si se generan cuantizaciones propias a partir de los safetensors; el autor no documenta ninguna integración.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-dpop-v1-s80 | 8,19 B | no disponible | no publicados | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen3 8B (modelo base de la familia) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8 B | no disponible | no publicados | Apache 2.0 (según herencia) | Hugging Face |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay benchmarks publicados para este checkpoint ni datos de contexto e idiomas. La única diferencia documentada frente al modelo base es el procedimiento pcdpo y el paso 80 del entrenamiento.

## Limitaciones y advertencias

- No hay evaluación publicada: no se puede afirmar que mejore al modelo base en ninguna tarea; el checkpoint es un artefacto de investigación.
- Sesgos conocidos: no documentados; al derivar de Qwen3 y de datos privados de SFT, puede heredar sesgos del preentrenamiento y del corpus de planes.
- Riesgo de alucinación: no cuantificado; el condicionamiento por plan puede producir cuerpos coherentes con planes incorrectos.
- Idiomas y contexto: no disponibles; no se garantiza soporte multilingüe ni una ventana de contexto concreta.
- Licencia: Apache 2.0 permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su procedencia, lo que limita la auditoría.
- Reproducibilidad: depende del código mopdRL 8d0c8da5, del dataset privado y de los commits citados; sin acceso a ellos, la réplica exacta no es posible.
- Producción: sin pipeline declarado, sin cuantizaciones oficiales y con 25 descargas, no es recomendable como modelo de servicio sin validación propia.
- Etiquetas think: la model card no menciona etiquetas de razonamiento; no se documenta un modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s80
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset privado referenciado: mseo3/klear8b-planfmt-revmask-sft (no accesible públicamente)
- Código mopdRL (commit 8d0c8da5): no disponible como URL en la información proporcionada
- Repositorio de verl (model_merger): no disponible como URL en la información proporcionada
