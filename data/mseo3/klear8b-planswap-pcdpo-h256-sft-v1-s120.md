# mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s120

## Resumen

klear8b-planswap-pcdpo-h256-sft-v1-s120 es un ajuste fino (fine-tune) de 8.190.735.360 parámetros publicado por el usuario mseo3 en Hugging Face, derivado del modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez pertenece a la familia Qwen3 según las etiquetas del repositorio. No se trata de un modelo de propósito general entrenado desde cero, sino de un checkpoint experimental orientado a alinear la generación de "planes" (estructuras de razonamiento previas a la respuesta) mediante una variante de DPO denominada por el autor "plan-contrast DPO" (pcdpo).

El entrenamiento parte de pares construidos con un juez automático: para un mismo cuerpo de respuesta verificado (cuerpo "y"), se empareja el plan que realmente lo precede (elegido) frente a un plan de contraste (rechazado). Se usan 5.427 pares extraídos de un dataset privado, con beta 2,0, learning rate constante de 1e-6, normalización por media y pérdida calculada sobre los primeros 256 tokens del cuerpo tras la cabecera del plan. El resultado es un checkpoint en el paso 120 de una única época (169 pasos), pensado para experimentación en formato de planificación más que para uso comercial directo.

Por su naturaleza (fine-tune de investigación con 25 descargas y sin model card orientada a usuarios finales), su relevancia es acotada: interesa a quienes investigan alineación de estructuras de razonamiento intermedias, DPO sobre segmentos específicos de la secuencia y formatos de plan explícitos. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en bf16 exacto, con un repositorio de 16,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (según etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger desde FSDP) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base, un transformer decoder-only de 8,19 mil millones de parámetros etiquetado como Qwen3. Sobre esa base se aplica un ajuste con "plan-contrast DPO": en lugar de emparejar respuestas completas, se empareja el mismo cuerpo de respuesta bajo dos planes distintos. El plan que precede realmente al cuerpo verificado por el juez actúa como elegido, y un plan de contraste actúa como rechazado. La pérdida se restringe a los primeros 256 tokens del cuerpo posteriores a la cabecera del plan (span h256), de modo que el gradiente se concentra en cómo el modelo condiciona su respuesta al plan elegido.

Los detalles de entrenamiento documentados son: 5.427 pares procedentes de un dataset privado (data/plan_swap_points_v1/pcdpo_v1), inicialización idéntica al modelo de referencia (el checkpoint s800), beta 2,0, learning rate 1e-6 constante, normalización de la DPO de plan por media (plan_dpo_norm=mean), tokens de plan contabilizados como respuesta (plan_dpo_tokens=response), KL desactivada, 32 pares por paso y una época equivalente a 169 pasos; este checkpoint corresponde al paso 120. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 (nodo brewster). Los pesos se fusionaron de FSDP a formato Hugging Face en CPU y se publican en bf16 exacto, con un MANIFEST.md5 que lista el md5 de cada fichero.

## Capacidades

- Generación de texto condicionada por un plan explícito previo a la respuesta, que es el objeto central del ajuste.
- Razonamiento estructurado en formato de plan (cabecera de plan seguida de cuerpo de respuesta), heredado del modelo base de la familia planfmt.
- Capacidades generales de un modelo Qwen3 de 8B (generación, razonamiento y código) en la medida en que se conserven tras el ajuste; no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un "fixed_response_agent replay", lo que sugiere un contexto de agentes, pero no se documenta una capacidad de agente lista para uso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en alineación de razonamiento intermedio: permite estudiar cómo un DPO restringido a los 256 tokens posteriores al plan modifica el condicionamiento de la respuesta, comparándolo con el checkpoint de referencia s800.
- Experimentos de plan-swap: sirve para reproducir la hipótesis de que el modelo debe seguir el plan que se le da (elegido) y no un plan de contraste (rechazado), evaluando la fidelidad plan-cuerpo en tareas de generación estructurada.
- Base para pipelines de generación con planificación explícita: en entornos donde se separa una fase de plan y otra de redacción, el modelo puede emplearse para generar el cuerpo condicionado a un plan dado.
- Evaluación de metodologías DPO sobre spans: útil como caso de estudio de DPO con pérdida limitada a un tramo de la secuencia y normalización por media, frente a DPO estándar sobre respuesta completa.
- Reproducción de entrenamiento: el repositorio documenta script, commit, hardware y dataset de pares, lo que facilita replicar el ajuste en clústeres con 4 GPU H200.
- Fine-tuning posterior sobre dominio propio: al ser Apache 2.0 y estar en safetensors bf16, puede servir de inicialización para ajustes específicos que requieran formato de plan, siempre que se valide antes su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se publican variantes GGUF/AWQ oficiales.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB para inferencia en bf16 con contexto amplio; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090/3090 (24 GB) en bf16 con contexto limitado, o en GPUs de 16 GB si se cuantiza a 8 bits; en 12 GB requeriría cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama son compatibles en principio con un transformer Qwen3 en safetensors, pero no hay configuración ni plantilla de chat documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-sft-v1-s120 | 8,19 B | no disponible | Apache 2.0 | Fine-tune experimental de plan-contrast DPO; sin benchmarks publicados |
| Qwen3-8B (modelo de referencia de la familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo base de propósito general; capacidades y benchmarks públicos, no comparables directamente con este checkpoint |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19 B | no disponible | Apache 2.0 | Checkpoint de referencia (s800) del que parte este ajuste; mismo tamaño y licencia |
| Fine-tunes DPO de 7-8B de la comunidad | 7-8 B | variable | variable | Alternativas genéricas de alineación; no hay datos públicos que permitan comparación numérica con este checkpoint |

## Limitaciones y advertencias

- No se han publicado benchmarks, evaluaciones ni comparaciones numéricas; no hay evidencia pública de que el ajuste mejore al modelo base en tareas generales.
- El entrenamiento usa un dataset privado y un juez automático para construir los pares; los sesgos del juez pueden propagarse al modelo.
- Riesgo de alucinación inherente a un modelo de 8B sin evaluación de fidelidad documentada; el ajuste sobre planes puede reforzar la coherencia plan-cuerpo sin garantizar veracidad factual.
- El ajuste se limita a los primeros 256 tokens del cuerpo tras el plan; el comportamiento más allá de ese span no está supervisado por esta pérdida.
- No se documentan idiomas soportados ni longitud de contexto; no debe asumirse un contexto largo sin verificación.
- La model card no incluye plantilla de chat, formato de prompt ni instrucciones de uso; la integración en producción requiere ingeniería adicional.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación con 25 descargas y sin validación externa, no se recomienda desplegarlo en producción sin evaluación propia.
- El repositorio incluye un MANIFEST.md5 subido en último lugar; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s120
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Código de entrenamiento (mopdRL, commit 8d0c8da5): no disponible como enlace en la información proporcionada
- Dataset de pares (privado, data/plan_swap_points_v1/pcdpo_v1): no disponible públicamente
- Paper, blog o demo: no disponibles
