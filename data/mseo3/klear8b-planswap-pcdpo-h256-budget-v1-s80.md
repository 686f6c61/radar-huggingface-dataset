# mseo3/klear8b-planswap-pcdpo-h256-budget-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-budget-v1-s80 es un ajuste fino por preferencias (DPO con contraste de planes, o "pcdpo") sobre el modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, a su vez derivado de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parametros en formato safetensors (bf16), lo que lo situa en la categoria de modelos densos de ~8B.

El objetivo del entrenamiento es alinear la generacion de un "cuerpo" de respuesta con el plan que lo precede: el par elegido (chosen) es el mismo cuerpo verificado por un juez bajo el plan al que efectivamente sigue, mientras que el par rechazado (rejected) es ese mismo cuerpo bajo un plan de contraste. Se entrena solo sobre los primeros 256 tokens del cuerpo tras la cabecera de plan, con 5.427 pares extraidos de un dataset privado del autor.

Es un modelo de investigacion muy especializado, con 23 descargas y ningun "like" en el momento de la consulta, pensado para experimentar con consistencia plan-respuesta y no como modelo generalista de produccion. No hay model card con especificaciones de contexto, idiomas ni benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun tags); detalles no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 exacto, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen3 con 8.19B parametros, heredada del modelo base klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800. El ajuste realizado es un DPO con contraste de planes (pcdpo v1) en el paso 80, brazo h256: la funcion de perdida se calcula unicamente sobre el span de los primeros 256 tokens del cuerpo de respuesta que siguen a la cabecera de plan (fichero train_pcdpo_h256.parquet).

Los pares de entrenamiento se construyen con el mismo cuerpo y verificado por un juez: la respuesta elegida es la que aparece bajo el plan al que realmente sigue, y la rechazada es ese mismo cuerpo bajo un plan de contraste. Se usan 5.427 pares del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, commit @19ca293d). La inicializacion y la referencia son el checkpoint A s800 (@aecf3caa). Hiperparametros: beta 2.0, learning rate 1e-6 constante, normalizacion plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 epoca (169 pasos). El entrenamiento se ejecuto con el codigo mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en el entorno "brewster", run pcdpo_h256_budget. Los pesos se fusionaron de FSDP a Hugging Face en CPU con verl.model_merger en bf16 exacto, y el repositorio incluye un MANIFEST.md5 con el md5 de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto y razonamiento en el marco de un formato de plan explicito seguido de un cuerpo de respuesta.
- Consistencia plan-respuesta: el ajuste busca que el cuerpo generado sea coherente con el plan declarado, no solo plausible de forma aislada.
- Herencia de las capacidades del modelo base Qwen3 de ~8B (generacion, codigo, matematicas), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un agente con replay de respuesta fija, pero no se documenta capacidad de agente en inferencia.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre consistencia plan-respuesta: utilizar el modelo para estudiar si el cuerpo generado se mantiene fiel al plan declarado, comparando con el checkpoint base sin ajuste pcdpo.
- Evaluacion de DPO con contraste de planes: reproducir el experimento con el codigo mopdRL y el dataset de pares para medir el efecto del span de 256 tokens en la perdida.
- Generacion de respuestas estructuradas con cabecera de plan: en pipelines internos donde se exige un plan explicito antes de la respuesta, el modelo esta ajustado para producir cuerpos coherentes con ese plan.
- Analisis de robustez frente a planes alternativos: usar los pares chosen/rejected para probar como cambia la probabilidad del cuerpo cuando se sustituye el plan.
- Baseline en experimentos de alineacion: servir como punto de comparacion frente a otros checkpoints de la misma familia klear8b (s800, variantes b36, etc.).
- Prototipado de evaluadores automaticos: emplear el modelo junto con un juez para validar la fidelidad plan-cuerpo en tareas de generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto corto.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100/H200 para servicio concurrente; una RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto moderado; en GPUs de 16 GB solo con cuantizacion a 8 bits o inferior, no publicada.
- Opciones de despliegue: vLLM, TGI o llama.cpp (este ultimo requiere conversion a GGUF); el autor uso FSDP y verl para el entrenamiento, no para inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-budget-v1-s80 | 8,19B | no disponible | Apache 2.0 | Hugging Face (23 descargas) | Ajuste DPO especifico de consistencia plan-respuesta |
| Qwen3 8B (familia base) | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista del que deriva la arquitectura |
| klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | 8,19B | no disponible | Apache 2.0 | Hugging Face | Checkpoint base e inicializacion de referencia de este ajuste |

## Limitaciones y advertencias

- Modelo de investigacion con muy poca adopcion (23 descargas, 0 likes) y sin documentacion de evaluacion; no se recomienda para produccion sin validacion propia.
- El ajuste DPO se limita a los primeros 256 tokens del cuerpo tras el plan; el comportamiento mas alla de ese span no esta alineado por este entrenamiento.
- El dataset de pares es privado y no verificable; la calidad del juez que genero los pares no se documenta.
- No se especifican idiomas soportados ni longitud de contexto; asumir los del modelo base Qwen3 sin confirmacion.
- Riesgo de alucinacion inherente a los modelos de ~8B; no hay evaluaciones de factualidad publicadas.
- Sesgos conocidos: no documentados; heredables del corpus de preentrenamiento y del dataset de preferencias del autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de model card detallada traslada al usuario toda la responsabilidad de validacion.
- El repositorio incluye MANIFEST.md5; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-budget-v1-s80
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de referencia (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1, commit @19ca293d
- Codigo de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- Checkpoint de inicializacion y referencia: A s800, commit @aecf3caa
- Papers, blogs y demos adicionales: no disponibles
