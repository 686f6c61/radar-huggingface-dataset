# mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-final

## Resumen

klear8b-planswap-pcdpo-h256-dpop-v1-final es un ajuste fino por preferencias (DPO) del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, a su vez derivado de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face y su proposito concreto es alinear la generacion del cuerpo de la respuesta con el plan que la precede: se entrena al modelo para que, dado un plan, produzca el cuerpo que mejor se corresponde con ese plan, penalizando cuerpos que encajan con un plan de contraste.

El modelo tiene 8.190.735.360 parametros (aproximadamente 8,19 mil millones) en precision bf16, con un repositorio de 16,4 GB en formato safetensors. La variante pcdpo (plan-contrast DPO) se entreno durante 169 pasos con 5.427 pares elegidos/rechazados, beta 2.0, learning rate constante de 1e-6 y sin termino KL, sobre un span de 256 tokens del cuerpo posterior a la cabeza de plan.

Es relevante para quienes trabajan en pipelines de planificacion y generacion estructurada, ya que aborda un fallo tipico de los modelos con formato de plan: que el texto generado deje de ser coherente con el plan declarado. La licencia es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP via verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint SFT de la familia Qwen3 (tag qwen3) con 8,19 B de parametros y se afina mediante DPO con una variante denominada plan-contrast DPO (pcdpo). El objetivo de entrenamiento compara, para un mismo cuerpo de respuesta y verificado por un juez, la probabilidad bajo el plan correcto (par elegido) frente a la probabilidad bajo un plan de contraste (par rechazado). La perdida se calcula solo sobre los primeros 256 tokens del cuerpo que sigue a la cabeza de plan, definidos en train_pcdpo_h256.parquet.

Los datos de entrenamiento son 5.427 pares procedentes del dataset privado mseo3/klear8b-planfmt-revmask-sft, en la ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d). La configuracion es beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso y una epoca equivalente a 169 pasos. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a Hugging Face en CPU con verl.model_merger, preservando bf16 exacto. El repositorio incluye un MANIFEST.md5 con el md5 de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto autoregresiva condicionada por un plan previo, con alineacion explicita entre plan y cuerpo de respuesta.
- Razonamiento estructurado en formato de plan seguido de respuesta (herencia del pipeline planfmt del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento usa replay de agente de respuesta fija, lo que sugiere uso en pipelines de agente, aunque no se documentan capacidades adicionales.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de respuestas alineadas con un plan en asistentes tecnicos: el modelo recibe un plan explicito y produce el cuerpo de respuesta coherente con el, reduciendo la deriva entre lo planificado y lo redactado gracias al entrenamiento pcdpo sobre los primeros 256 tokens del cuerpo.
- Pipelines de agentes con planificacion separada: se puede usar como etapa de ejecucion que consume el plan generado por otro modulo y lo desarrolla, lo que encaja con el replay de agente con el que se entreno.
- Evaluacion de consistencia plan-respuesta: sirve como modelo de referencia para medir si una respuesta respeta su plan, comparando la probabilidad bajo el plan correcto frente a planes de contraste.
- Investigacion en alineacion por preferencias: el checkpoint documenta una receta DPO reproducible (beta, lr, pasos, dataset) util para estudiar el efecto del entrenamiento contrastivo sobre la coherencia estructural.
- Generacion de documentacion tecnica estructurada: util para producir secciones que sigan un esquema o indice predefinido, donde la coherencia entre encabezado y contenido es critica.
- Prototipado en entornos con licencia permisiva: al ser Apache 2.0 y tener 8,19 B de parametros, se puede desplegar en infraestructura propia para experimentos internos sin restricciones de uso comercial.
- Fine-tuning posterior sobre dominios especificos: el checkpoint sirve como punto de partida para nuevos ajustes DPO o SFT manteniendo el formato de plan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB.
- Cuantizacion: no se documentan tipos de cuantizacion en la model card; para reducir VRAM habria que convertir los pesos a GGUF u otros formatos por cuenta propia.
- GPU recomendadas: H200 (usadas en el entrenamiento), A100 80 GB o H100 para despliegue en bf16 con contexto amplio; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen limitado para contexto largo.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto moderado; en 16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; la model card no especifica integraciones probadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-dpop-v1-final | 8,19 B | no disponible | Apache 2.0 | DPO contrastivo plan-cuerpo sobre base Qwen3 |
| Qwen3 8B (base de la familia) | ~8 B | no disponible | Apache 2.0 | Modelo generalista del que deriva; sin ajuste de plan |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | no disponible | no disponible | no disponible | Checkpoint SFT previo usado como inicializacion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste DPO se limita a los primeros 256 tokens del cuerpo posterior al plan; la alineacion plan-respuesta mas alla de ese span no esta garantizada.
- El dataset de entrenamiento es privado y no verificable externamente; la calidad depende del juez que genero los pares elegidos/rechazados.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual; al ser un ajuste de preferencias sobre formato, la veracidad del contenido no esta validada.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con planes largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset privado pueden imponer condiciones adicionales no reflejadas en la model card.
- El modelo tiene solo 26 descargas y 0 likes, sin validacion comunitaria ni benchmarks publicados; no se recomienda para produccion sin evaluacion propia.
- No se documentan sesgos conocidos; al derivar de Qwen3, hereda los sesgos del modelo base, no evaluados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-final
- Modelo base (SFT): https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d)
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
