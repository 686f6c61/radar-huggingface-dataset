# mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-sft-v1-s40 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez deriva de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. Se trata de un experimento de alineacion mediante DPO con contraste de planes (plan-contrast DPO, abreviado pcdpo), en el que se entrena al modelo para que, dado un plan, genere el cuerpo de respuesta coherente con ese plan y no con un plan alternativo de contraste.

El modelo tiene 8.190.735.360 parametros en formato safetensors (bf16), lo que lo situa en la categoria de 8B. El repositorio ocupa 16,4 GB. La model card describe un entrenamiento de un solo epoch (169 pasos) con 5.427 pares de preferencia generados a partir de datos privados de mseo3, usando beta 2.0, learning rate constante de 1e-6 y 32 pares por paso, con KL desactivado.

Es relevante como pieza de investigacion sobre alineacion condicionada a planes y sobre el formato de "plan head" seguido de cuerpo de respuesta. No es un modelo de proposito general con benchmarks publicados: la informacion disponible se limita a la receta de entrenamiento y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, un fine-tune de Qwen3 de 8B orientado al formato de plan. Sobre esa base se aplica un DPO con contraste de planes (pcdpo): para cada par, el cuerpo de respuesta y verificado por un juez se empareja con el plan al que sigue (elegido) frente a un plan de contraste (rechazado). La perdida se calcula sobre el primer span de 256 tokens del cuerpo tras la cabeza de plan (train_pcdpo_h256.parquet), con normalizacion media (plan_dpo_norm=mean), tokens de respuesta (plan_dpo_tokens=response) y beta 2.0.

El entrenamiento usa 5.427 pares procedentes del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d), con inicializacion y referencia en el checkpoint s800 (commit aecf3caa). Se ejecuta con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) en 4 GPU H200, learning rate constante de 1e-6, KL desactivado, 32 pares por paso y un epoch (169 pasos). Los pesos se fusionan de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y se publica un MANIFEST.md5 con el md5 de cada fichero subido en ultimo lugar.

## Capacidades

- Generacion de texto condicionada a un plan explicito: el entrenamiento refuerza que el cuerpo de respuesta sea consistente con el plan dado y no con un plan de contraste.
- Razonamiento multi-paso en formato plan-cuerpo, heredado del modelo base de formato de plan.
- Generacion de codigo y matematicas: capacidad presumible por su base Qwen3, aunque no hay evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: el pipeline de entrenamiento usa replay de agente de respuesta fija, lo que sugiere uso en entornos de agente, pero no se documentan capacidades concretas.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Investigacion en alineacion condicionada a planes: util para reproducir o extender el esquema pcdpo comparando el comportamiento del modelo con y sin el plan de contraste en tareas de generacion estructurada.
- Generacion de respuestas verificables por juez: el modelo esta entrenado con pares validados por un juez, por lo que encaja en pipelines donde un evaluador automatico comprueba la coherencia entre plan y cuerpo.
- Experimentos de DPO con span reducido: sirve para estudiar el efecto de calcular la perdida solo sobre los primeros 256 tokens del cuerpo, comparandolo con DPO sobre la respuesta completa.
- Evaluacion de robustez ante planes alternativos: permite medir si el modelo sigue el plan solicitado cuando se le presentan planes de contraste plausibles.
- Base para fine-tunes posteriores de formato de plan: al ser un checkpoint intermedio de una cadena de SFT y DPO, puede servir como punto de partida para nuevas iteraciones.
- Analisis de recetas de entrenamiento: la publicacion incluye detalles de hiperparametros, commits de codigo y manifiesto md5, lo que facilita la auditoria y la reproduccion del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB como minimo.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; seria necesario generarlos a partir del checkpoint bf16.
- GPU recomendadas: H200 (usadas en el entrenamiento), A100 80 GB o H100 para inferencia comoda en bf16; RTX 4090 (24 GB) podria alojar los pesos en bf16 con contexto corto, aunque con margen ajustado.
- GPU de consumo: posible en RTX 4090 o RTX 3090 (24 GB) en bf16 con contexto limitado; en GPUs de 16 GB requeriria cuantizacion a 8 bits o inferior, no publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras convertir a GGUF; el formato safetensors bf16 es compatible con los runners de Hugging Face Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-sft-v1-s40 | 8,19B | no disponible | Apache 2.0 | Fine-tune DPO con contraste de planes sobre base Qwen3 de 8B |
| Qwen3-8B (familia base) | ~8B | no disponible en esta ficha | Apache 2.0 (segun familia Qwen3) | Modelo generalista del que deriva la cadena; sin ajuste de plan |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8B | no disponible | Apache 2.0 | Checkpoint base directo de este modelo, sin la etapa pcdpo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas: el rendimiento real frente a la base s800 o frente a Qwen3-8B es desconocido.
- El entrenamiento usa un dataset privado (mseo3/klear8b-planfmt-revmask-sft), por lo que la composicion y los sesgos de los datos no son auditables.
- El DPO se aplica solo sobre los primeros 256 tokens del cuerpo tras la cabeza de plan, lo que puede dejar sin alinear el resto de la respuesta.
- KL desactivado: no hay penalizacion explicita contra el alejamiento del modelo de referencia, lo que aumenta el riesgo de degradacion o de deriva respecto a la base.
- Un solo epoch y 169 pasos con 5.427 pares: volumen de alineacion limitado, con posible sobreajuste a los planes de contraste concretos del dataset.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingue adecuado.
- Riesgo de alucinacion no evaluado; al ser un fine-tune de alineacion sin benchmarks, no hay evidencia de mitigacion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas en la model card.
- El checkpoint es un artefacto de investigacion (nombre con paso 40 y brazo h256); no se presenta como modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
