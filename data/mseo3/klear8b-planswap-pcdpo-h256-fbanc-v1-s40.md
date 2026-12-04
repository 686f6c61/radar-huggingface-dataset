# mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-fbanc-v1-s40 es un ajuste fino del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. Se trata de un modelo de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) construido sobre la familia Qwen3, según indican las etiquetas del repositorio. El entrenamiento aplica una variante de DPO (Direct Preference Optimization) denominada "plan-contrast DPO" o pcdpo, orientada a alinear la generacion del cuerpo de respuesta con el plan que lo precede.

La innovacion principal reside en la construccion de los pares de preferencia: para un mismo cuerpo de respuesta verificado por un juez, se empareja la version que sigue a su plan original (elegida) frente a la version bajo un plan de contraste (rechazada). Se generaron 5.427 pares a partir de datos privados del autor. El objetivo es reforzar la coherencia entre el razonamiento planificado y la respuesta final, un problema relevante en modelos que emplean modos de razonamiento estructurado.

Es un modelo de nicho, con solo 18 descargas y sin likes, publicado bajo licencia Apache 2.0. Su interes es fundamentalmente experimental: documenta una receta concreta de DPO sobre formato de plan, con hiperparametros detallados (beta 2.0, learning rate 1e-6 constante, 32 pares por paso, 169 pasos por epoch) que permiten reproducir o adaptar el metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; el repo no lista GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint intermedio del propio autor (klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800), que a su vez deriva de la familia Qwen3 según las etiquetas. La arquitectura subyacente es un transformer decoder-only de unos 8,2 mil millones de parametros, aunque la model card no detalla numero de capas, dimensiones ocultas ni longitud de contexto.

El entrenamiento consiste en una fase de DPO con una formulacion especifica llamada plan-contrast DPO (pcdpo). Los pares se construyen emparejando el mismo cuerpo de respuesta y (verificado por un juez) bajo el plan al que sigue (respuesta elegida) frente al mismo cuerpo bajo un plan de contraste (respuesta rechazada). Se usan 5.427 pares extraidos del dataset privado plan_swap_points_v1/pcdpo_v1. La funcion de perdida se calcula sobre el span de los primeros 256 tokens del cuerpo tras la cabecera del plan. Hiperparametros: beta 2.0, learning rate 1e-6 constante, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoch equivalente a 169 pasos. El entrenamiento se ejecuto en 4 GPU H200 con el framework mopdRL (commit 8d0c8da5) y el script train_plan_format_grpo.sh en modo replay con agente de respuesta fija. Los pesos se fusionaron de FSDP a formato HF en CPU con bf16 exacto, y se publica un MANIFEST.md5 con la suma de verificacion de cada fichero.

## Capacidades

- Generacion de texto y razonamiento estructurado en formato de plan seguido de cuerpo de respuesta.
- Alineacion especifica entre plan y respuesta, reforzada mediante el entrenamiento pcdpo.
- Capacidades heredadas de Qwen3 (generacion, codigo, matematicas), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: el formato de plan sugiere uso en flujos agenticos, pero no se documenta formalmente.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre alineacion plan-respuesta: el modelo sirve como referencia reproducible para estudiar como el DPO contrastivo sobre planes afecta a la coherencia entre razonamiento y salida final.
- Generacion de respuestas con plan explicito: en tareas donde se requiere que el modelo exponga primero un plan y luego lo ejecute, el ajuste refuerza esa consistencia, util en asistentes que muestran su razonamiento.
- Evaluacion de recetas de DPO: los hiperparametros y la construccion de pares estan documentados con detalle, lo que permite replicar el experimento y comparar variantes (por ejemplo, cambiando el span de perdida de 256 tokens).
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de punto de partida para fine-tuning adicional en dominios concretos.
- Analisis de robustez ante planes de contraste: util para estudiar como el modelo reacciona cuando el plan no coincide con el cuerpo esperado, escenario relevante en deteccion de incoherencias.
- Prototipado de pipelines de razonamiento en dos fases: integrable en sistemas que separan planificacion y ejecucion, aunque requiere validacion previa por la falta de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se publican variantes GGUF ni cuantizadas; seria necesario generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100/H200 para entrenamiento o serving de alta concurrencia; RTX 4090 (24 GB) podria alojar el modelo en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 o similar con 24 GB, siempre que se gestione el contexto; en GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp tras conversion a GGUF; el formato safetensors bf16 es compatible con los servidores estandar de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-fbanc-v1-s40 | 8,19 B | no disponible | Apache 2.0 | Ajuste DPO experimental sobre Qwen3 |
| Qwen3 8B (referencia de familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo base de la familia; capacidades generales documentadas por el autor original |
| Modelo base del autor (klear8b-planfmt-sftg-...-s800) | ~8 B | no disponible | Apache 2.0 | Checkpoint previo al DPO; sirve como referencia de ablacion |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No se publican benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- El entrenamiento usa datos privados del autor, lo que dificulta la auditoria del dataset y de los sesgos introducidos.
- El ajuste DPO se centra en un span muy concreto (256 tokens tras el plan), por lo que la alineacion fuera de ese formato puede no estar cubierta.
- Riesgo de alucinacion inherente a los modelos de 8 B; no hay evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- Aunque la licencia es Apache 2.0, la procedencia de los datos de preferencia es privada, lo que puede afectar a la trazabilidad en entornos regulados.
- Modelo de nicho con muy baja adopcion (18 descargas), sin comunidad ni soporte; no recomendado para produccion sin validacion exhaustiva.
- El checkpoint es un paso intermedio (step 40) de una receta experimental, no un modelo final pulido.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-fbanc-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit @19ca293d)
- Codigo: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
