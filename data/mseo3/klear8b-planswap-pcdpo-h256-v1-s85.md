# mseo3/klear8b-planswap-pcdpo-h256-v1-s85

## Resumen

klear8b-planswap-pcdpo-h256-v1-s85 es un ajuste fino por DPO de contraste de planes (plan-contrast DPO, abreviado pcdpo) sobre el modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez es un ajuste de un modelo de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parametros en formato safetensors (bf16) y un repositorio de 16,4 GB.

La innovacion del entrenamiento no esta en la arquitectura, sino en el objetivo de preferencia: se construyen pares en los que el mismo cuerpo de respuesta (verificado por un juez) aparece bajo el plan que lo precede (elegido) y bajo un plan de contraste (rechazado). La perdida se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera de plan, de modo que el modelo aprende a condicionar la generacion al plan correcto y a penalizar respuestas coherentes con un plan erroneo.

Es relevante para quien investiga alineacion condicionada a estructura y planificacion explicita: el modelo esta pensado para tareas donde primero se emite un plan y despues se desarrolla el contenido, y donde la consistencia entre ambos es un criterio de calidad medible. El checkpoint corresponde al paso 85 de una unica epoca (169 pasos) y se distribuye con manifiesto MD5 de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (según tags del repositorio); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionado con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base, que los tags identifican como Qwen3; no se documentan en la informacion disponible variaciones estructurales (atencion, numero de capas, dimension oculta, cabezas, contexto nativo). El checkpoint se obtiene por DPO de contraste de planes a partir de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actua simultaneamente como inicializacion y como modelo de referencia (init = ref).

El entrenamiento usa 5.427 pares procedentes del dataset privado mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d), y el fichero train_pcdpo_h256.parquet. Cada par enfrenta el mismo cuerpo y verificado por un juez bajo el plan que lo precede (chosen) frente al mismo cuerpo bajo un plan de contraste (rejected). La perdida se limita al span de los primeros 256 tokens del cuerpo posteriores a la cabecera de plan. Hiperparametros: beta 2.0, learning rate 1e-6 constante, plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca = 169 pasos; el checkpoint publicado es el paso 85. El codigo es mopdRL en el commit 8d0c8da5 (train_plan_format_grpo.sh, replay fijo de agente de respuesta) y el entrenamiento se ejecuto en brewster con 4x H200 (run pcdpo_h256_v1). Los pesos se fusionaron de FSDP a formato HF en CPU y se exportaron en bf16 exacto; MANIFEST.md5 lista el md5 de cada fichero y se sube en ultimo lugar.

## Capacidades

- Generacion de texto autoregresiva condicionada a un plan explicito previo (cabecera de plan seguida de cuerpo).
- Alineacion plan-cuerpo: el ajuste pcdpo refuerza respuestas cuyo contenido es coherente con el plan emitido.
- Razonamiento multi-paso estructurado, al heredar el formato de planificacion del modelo base (planfmt).
- Capacidades de codigo y matematicas heredadas de la familia Qwen3; no se cuantifican en la informacion disponible.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente y replay de respuesta fija: el pipeline de entrenamiento menciona un agente de respuesta con replay fijo, pero no se documenta el comportamiento agentico del checkpoint final.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de respuestas con planificacion explicita en asistentes tecnicos: el modelo emite primero un plan y despues el cuerpo; el ajuste pcdpo garantiza que el cuerpo se mantenga fiel al plan, lo que reduce derivas en respuestas largas.
- Verificacion de consistencia plan-respuesta en pipelines de evaluacion: puede usarse como generador de referencia para comprobar si un cuerpo dado es coherente con un plan, aprovechando que el entrenamiento separa explicitamente ambas condiciones.
- Investigacion en alineacion con DPO de contraste: sirve como checkpoint reproducible (paso 85, hiperparametros documentados) para estudiar el efecto de la perdida limitada a los primeros 256 tokens del cuerpo.
- Destilacion de formato de planificacion: al estar entrenado sobre datos planfmt, puede emplearse para generar ejemplos de pares plan-cuerpo en la construccion de datasets de preferencia.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0 y 8,2 mil millones de parametros, encaja en servicios internos que necesitan un modelo de tamano medio con pesos abiertos y trazabilidad (MANIFEST.md5).
- Reproduccion de experimentos de RL/DPO: el repositorio documenta el codigo (mopdRL 8d0c8da5) y el hardware (4x H200), lo que facilita replicar el ajuste sobre el mismo dataset privado si se dispone de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors bf16.
- GPU recomendadas: H200 (usadas en entrenamiento con 4 unidades), H100, A100 80 GB para servicio en bf16 con contexto amplio; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado o en cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion o contexto reducido; no se garantiza en GPUs de 16 GB sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; el formato publicado es safetensors compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-v1-s85 | 8,19 B | no disponible | Apache 2.0 | DPO de contraste de planes sobre base Qwen3; checkpoint paso 85 |
| Qwen3 8B (familia base) | ~8 B | no disponible en esta ficha | Apache 2.0 (segun familia) | Modelo generalista sin ajuste de plan; referencia natural por herencia |
| Modelos DPO de proposito general de ~8 B | ~8 B | variable | variable | No disponible una comparacion concreta con benchmarks en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa anterior es estructural.

## Limitaciones y advertencias

- Modelo de investigacion con 33 descargas y 0 likes: no hay validacion externa ni evaluacion publicada.
- Entrenado solo sobre los primeros 256 tokens del cuerpo tras el plan; la alineacion plan-cuerpo puede degradarse en respuestas mas largas.
- Depende de un dataset privado (mseo3/klear8b-planfmt-revmask-sft), lo que limita la reproducibilidad completa del ajuste.
- No se documentan idiomas soportados ni evaluacion multilingue; el comportamiento fuera del dominio de entrenamiento es incierto.
- Riesgo de alucinacion inherente a los modelos generativos de 8 B; el ajuste DPO no elimina este riesgo.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- El checkpoint es un paso intermedio (85 de 169) de una unica epoca; puede no representar el punto optimo del entrenamiento.
- No se publican pesos cuantizados ni plantillas de chat; es necesario definir el formato de prompt (cabecera de plan y cuerpo) a partir del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-v1-s85
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento (mopdRL, commit 8d0c8da5): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo: no disponibles
