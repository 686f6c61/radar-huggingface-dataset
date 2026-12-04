# mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-endp3b-v1-s40 es un ajuste fino por preferencias (DPO con variante "plan-contrast", denominada pcdpo) sobre el modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parte de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face con licencia Apache 2.0 y un total de 8.190.735.360 parametros almacenados en safetensors bf16 (16,4 GB de repositorio).

El objetivo del entrenamiento no es mejorar capacidades generales, sino alinear el cuerpo de respuesta del modelo con el plan que lo precede: se construyen pares donde un mismo cuerpo de respuesta verificado por un juez se empareja con el plan que realmente lo sigue (elegido) frente a un plan de contraste (rechazado). Esto entrena al modelo para que el contenido generado sea coherente con el plan declarado, un problema relevante en pipelines de razonamiento planificado y agentes multi-paso.

Se trata de un checkpoint de investigacion muy especifico (step 40 de un entrenamiento pcdpo, brazo h256), con 26 descargas y sin model card extendida ni resultados de evaluacion publicados. Su relevancia es acotada: interesa a quien investigue alineamiento plan-respuesta, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3, segun tag del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base, un transformer decoder-only de la familia Qwen3 con aproximadamente 8,2 mil millones de parametros. El checkpoint se obtiene mediante DPO con una variante propia ("plan-contrast DPO", pcdpo): la perdida se calcula sobre el span de los primeros 256 tokens del cuerpo de respuesta que siguen a la cabecera del plan. Los pares de preferencia se generan a partir de un conjunto privado (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1), con 5.427 pares en los que el cuerpo elegido es el mismo en ambas ramas y lo que varia es el plan asociado.

Hiperparametros declarados: beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca equivalente a 169 pasos; este checkpoint corresponde al paso 40. El inicializador y la referencia son el mismo modelo base (s800). El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en la configuracion brewster, run pcdpo_h256_endp3b. Los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger en bf16 exacto, y el repositorio incluye un MANIFEST.md5 con el md5 de cada fichero.

## Capacidades

- Generacion de texto y razonamiento por planes: el ajuste refuerza la coherencia entre el plan declarado y el cuerpo de respuesta, no la ampliacion de capacidades base.
- Razonamiento multi-paso y agentes: el formato de plan-cabecera mas cuerpo encaja con pipelines de agente con replay de respuesta fija.
- Codigo y matematicas: capacidades heredadas del base Qwen3; no se documentan evaluaciones especificas tras el ajuste.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara lista de idiomas.
- Modo thinking: no disponible; no se menciona en la model card.
- Vision o audio: no disponible; el repositorio solo contiene pesos de lenguaje.

## Casos de uso

- Investigacion en alineamiento plan-respuesta: util como checkpoint intermedio (paso 40) para estudiar como evoluciona la coherencia plan-cuerpo durante el entrenamiento pcdpo, comparandolo con el base s800.
- Reproduccion de experimentos DPO: el repositorio documenta hiperparametros, pares y commits, lo que permite replicar la configuracion h256 con el codigo mopdRL.
- Generacion de respuestas condicionadas por un plan explicito: en pipelines donde un planificador externo emite la cabecera y el modelo debe producir un cuerpo consistente con ella.
- Agentes con replay de respuesta fija: escenarios de evaluacion donde se fija la respuesta y se mide la fidelidad al plan, tal como se uso en el entrenamiento.
- Baseline para ablaciones de DPO: comparar pcdpo frente a DPO estandar sobre el mismo base en tareas de formato planificado.
- Analisis de formato estructurado: estudio de como el modelo mantiene cabeceras de plan y spans de respuesta en generaciones largas, dado el foco en los primeros 256 tokens del cuerpo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto largo se recomienda al menos 24-32 GB.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: H200 (configuracion usada en entrenamiento), A100 80 GB o H100 para inferencia en bf16 con contexto amplio; RTX 4090 (24 GB) viable en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion, en GPUs de 12-16 GB, siempre que se genere el formato de cuantizacion a partir de los safetensors.
- Despliegue: vLLM o TGI para safetensors bf16; llama.cpp u Ollama requeririan conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-endp3b-v1-s40 | 8,19 B | no disponible | Apache 2.0 | Checkpoint DPO de investigacion, sin benchmarks |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 (base) | 8,19 B | no disponible | Apache 2.0 | Modelo de partida y referencia del DPO |
| Qwen3 8B (familia original) | ~8 B | no disponible en esta ficha | Apache 2.0 | Base arquitectonica; referencia de capacidades generales |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 40 de 169): no es un modelo final ni validado para produccion.
- Ausencia total de evaluacion: no hay benchmarks, ni evaluacion de regresiones frente al base.
- Sesgos: no documentados; al heredar el base Qwen3, arrastra los sesgos de sus datos de pretraining y ajuste.
- Riesgo de alucinacion: no cuantificado; el foco en coherencia plan-cuerpo no garantiza veracidad factual.
- Idiomas y contexto: no declarados por el autor; no asumir soporte multilingue ni ventanas largas sin verificación.
- Tool calling y modo thinking: no documentados tras el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion desaconseja su despliegue en produccion sin validacion propia.
- Repositorio con muy poca traccion (26 descargas, 0 likes) y datos de entrenamiento privados, lo que limita la auditabilidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh); no se proporciona URL en la informacion disponible.
