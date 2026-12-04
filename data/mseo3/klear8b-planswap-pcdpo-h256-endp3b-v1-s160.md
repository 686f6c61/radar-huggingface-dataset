# mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s160

## Resumen

klear8b-planswap-pcdpo-h256-endp3b-v1-s160 es un ajuste fino por preferencias (DPO con contraste de planes, o "plan-contrast DPO") sobre un modelo base de la familia Qwen3 con 8.190.735.360 parametros, publicado por el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo parte de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, un checkpoint previamente entrenado con SFT y formato de plan, y aplica en esta version un entrenamiento DPO con pares construidos por contraste de planes: para un mismo cuerpo de respuesta verificado por un juez, se considera elegido (chosen) el cuerpo bajo el plan que efectivamente lo precede y rechazado (rejected) el mismo cuerpo bajo un plan de contraste.

El objetivo tecnico es alinear la generacion del "plan" (la cabecera de razonamiento o estructura previa a la respuesta) con la calidad del cuerpo final, de modo que el modelo aprenda a producir planes que conduzcan a respuestas mejores, no solo respuestas plausibles. El entrenamiento se realizo durante 169 pasos (una epoca), con 5.427 pares, beta 2.0, learning rate constante de 1e-6 y 32 pares por paso, sobre 4 GPU H200, con pesos exportados en bf16 exacto mediante verl.model_merger.

Es relevante ahora porque ejemplifica una linea de trabajo poco comun: usar DPO no sobre respuestas completas sino sobre la relacion plan-respuesta, un enfoque que puede interesar a quienes investigan razonamiento estructurado, formatos de planificacion y alineacion de modelos de 8B. No obstante, se trata de un checkpoint de investigacion con muy poca difusion (22 descargas, 0 likes) y sin model card extendida ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3, segun los tags del repositorio, con 8.190.735.360 parametros totales y pesos en safetensors de 16,4 GB (compatible con bf16 para ese numero de parametros). No se especifica si emplea attention lineal, decodificacion especulativa ni ninguna innovacion arquitectonica adicional; el tag base_model indica que es un fine-tune de un checkpoint propio del mismo autor, no un modelo entrenado desde cero.

El entrenamiento de esta version es un DPO con contraste de planes (pcdpo). Los pares se construyen a partir de un cuerpo de respuesta y verificado por un juez: el par elegido es ese cuerpo bajo el plan que lo precede, y el rechazado es el mismo cuerpo bajo un plan de contraste. Se usaron 5.427 pares procedentes de un dataset privado (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1), con beta 2.0, learning rate constante de 1e-6, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso y una epoca (169 pasos). El span de loss cubre los primeros 256 tokens del cuerpo tras la cabecera de plan. El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato HF en CPU con verl.model_merger, en bf16 exacto. El repositorio incluye un MANIFEST.md5 con el md5 de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto y razonamiento estructurado en formato de plan seguido de cuerpo de respuesta, herencia del entrenamiento previo de formato de plan (planfmt).
- Alineacion plan-respuesta: el DPO con contraste de planes busca que la cabecera de plan sea coherente con la calidad del cuerpo generado.
- Generacion de codigo y matematicas: capacidades esperables por la base Qwen3, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa replay de agente de respuesta fija, lo que sugiere orientacion a flujos con planificacion, pero no se documenta una capacidad de agente verificada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en alineacion de razonamiento estructurado: util como checkpoint de referencia para estudiar como el DPO sobre planes afecta a la calidad del cuerpo generado, comparandolo con el modelo base s800.
- Experimentos de planificacion antes de responder: el modelo esta entrenado para emitir una cabecera de plan y un cuerpo; sirve para probar pipelines que separan planificacion y ejecucion en tareas de codigo o matematicas.
- Evaluacion de formatos de plan en produccion interna: se puede integrar en un banco de pruebas que mida si el plan predice la calidad de la respuesta, aprovechando el formato plan-cuerpo aprendido.
- Generacion de codigo con preambulo de plan: en un pipeline de CI/CD, el modelo puede producir un plan de cambios y luego el parche, aunque requiere validacion humana por la falta de benchmarks.
- Reproduccion de experimentos DPO con contraste de planes: el repositorio y el script mopdRL permiten replicar el entrenamiento sobre 4 GPU H200 para estudiar la receta (beta 2.0, lr 1e-6, 169 pasos).
- Fine-tuning posterior sobre dominio especifico: al ser Apache 2.0 y safetensors bf16, se puede usar como inicializacion para SFT o DPO adicional en dominios concretos.
- Analisis de robustez frente a planes de contraste: util para estudiar como el modelo reacciona cuando el plan no concuerda con el cuerpo, un escenario relevante en evaluacion de alucinacion estructural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, alrededor de 18-22 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB de pesos; en 4 bits, unos 4,5-5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: H200 (usadas en entrenamiento), A100 80 GB y H100 para despliegue en bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado o en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB solo con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles en principio con safetensors de Qwen3, aunque no se documenta soporte verificado para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256 (este) | 8,19B | no disponible | Apache 2.0 | DPO con contraste de planes, checkpoint de investigacion |
| Qwen3-8B (base de la familia) | ~8B | no disponible | Apache 2.0 | Modelo generalista de referencia de la misma familia |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19B | no disponible | Apache 2.0 | Checkpoint base de este fine-tune, sin DPO de contraste de planes |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo de investigacion con difusion minima (22 descargas, 0 likes) y sin model card extendida; no hay garantias de calidad ni de comportamiento en produccion.
- Ausencia total de benchmarks publicados: no se puede afirmar que supere al modelo base ni a Qwen3-8B en ninguna tarea.
- Riesgo de alucinacion no evaluado; el entrenamiento DPO con contraste de planes podria reforzar formatos de plan plausibles sin garantizar su correccion.
- Idiomas soportados no documentados; no se recomienda asumir multilingusmo sin evaluacion previa.
- Longitud de contexto no disponible; no se debe planificar su uso en escenarios de contexto largo sin verificacion empirica.
- El dataset de entrenamiento es privado, lo que limita la reproducibilidad completa y la auditoria de sesgos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de evaluacion hace desaconsejable su despliegue directo en produccion sin una bateria de pruebas propia.
- El checkpoint depende de una receta muy especifica (beta 2.0, lr 1e-6, 169 pasos, 4x H200); desviaciones pueden degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s160
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh); no se proporciona URL publica en la informacion disponible.
