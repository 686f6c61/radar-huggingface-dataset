# mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s80

## Resumen

klear8b-planswap-pcdpo-h256-endp3b-v1-s80 es un ajuste fino del modelo de 8.190 millones de parametros klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. El entrenamiento aplica DPO (Direct Preference Optimization) sobre pares de planes contrastados, una variante que el autor denomina "plan-contrast DPO" (pcdpo). El objetivo no es mejorar la calidad general del modelo, sino alinear la generacion del cuerpo de la respuesta con el plan que la precede: para un mismo cuerpo verificado por un juez, se prefiere la version que sigue al plan correcto y se rechaza la que sigue a un plan de contraste.

El modelo parte de la familia Qwen3 (tag `qwen3` en Hugging Face) y conserva la licencia Apache 2.0. Se trata de un checkpoint de investigacion en un paso temprano del entrenamiento (step 80 de un total de 169 por epoch), con hiperparametros muy concretos: beta 2.0, learning rate constante de 1e-6, 32 pares por paso, normalizacion por media y KL desactivada. El dataset de preferencias consta de 5.427 pares derivados de un dataset privado del autor.

Su relevancia es acotada: es un artefacto de investigacion reproducible sobre alineacion plan-cuerpo, no un modelo listo para produccion. No hay model card con capacidades declaradas, idiomas soportados ni benchmarks publicados, y el pipeline no esta definido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag); detalles no disponibles |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB, bf16 exacto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de su base, un transformer de la familia Qwen3 con 8.190 millones de parametros. El autor no documenta en la model card la configuracion de capas, cabezas de atencion ni ventana de contexto; solo se sabe que el checkpoint se genero a partir de un modelo base ya ajustado con SFT y entrenamiento con recompensa (GRPO), segun se deduce de los nombres de los artefactos intermedios (`planfmt-sftg`, `revm2v2`, `train_plan_format_grpo.sh`).

El entrenamiento de este checkpoint es un DPO de contraste de planes. Para cada par se toma un cuerpo de respuesta verificado por un juez y se construyen dos variantes: la elegida, en la que el cuerpo sigue al plan correcto, y la rechazada, en la que el mismo cuerpo sigue a un plan de contraste. La perdida se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera del plan (`loss span = first 256 body tokens after the plan head`), con `plan_dpo_norm=mean` y `plan_dpo_tokens=response`. Se usan 5.427 pares, beta 2.0, learning rate constante de 1e-6, 32 pares por paso, sin termino KL, y una epoch equivale a 169 pasos. El entrenamiento se ejecuto en 4 GPU H200 con FSDP y la fusion a formato Hugging Face se hizo en CPU con `verl.model_merger` en bf16 exacto. El repositorio incluye un `MANIFEST.md5` con la suma MD5 de cada fichero, subido en ultimo lugar.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3 de 8 B; no hay evaluacion especifica publicada para este checkpoint.
- Formato de plan: el ajuste esta disenado para que el cuerpo de la respuesta sea coherente con un plan previo, lo que sugiere soporte para respuestas estructuradas en dos fases (plan y cuerpo).
- tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: el pipeline de entrenamiento menciona `fixed_response_agent replay`, lo que indica uso en entornos de agente, pero no se documentan capacidades de agente en la model card.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en alineacion plan-cuerpo: el checkpoint sirve para estudiar si un DPO de contraste de planes reduce la incoherencia entre el plan declarado y el cuerpo generado, comparando el step 80 con el modelo base.
- Reproduccion de experimentos: los hiperparametros, el dataset de pares y el codigo (`mopdRL 8d0c8da5`) estan documentados, lo que permite replicar el entrenamiento y verificar el efecto de la perdida restringida a 256 tokens.
- Generacion de respuestas con plan explicito: en tareas donde se requiere primero un plan y luego su desarrollo, el ajuste busca que el segundo sea fiel al primero; util en documentacion tecnica o tutoriales paso a paso.
- Evaluacion de robustez ante planes de contraste: permite medir cuanto se desvia el cuerpo generado cuando se le fuerza un plan incorrecto, como prueba de sensibilidad al contexto de planificacion.
- Base para posteriores ajustes: al estar en un paso temprano (80 de 169), puede servir como punto de partida para experimentos de DPO con otras ventanas de perdida o betas.
- Analisis de artefactos de entrenamiento: el `MANIFEST.md5` y la fusion FSDP a HF permiten auditar la integridad de los pesos y el proceso de conversion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 8,19 B de parametros ocupan aproximadamente 16,4 GB, por lo que se necesitan al menos 17-18 GB de VRAM para cargar los pesos, mas memoria para el KV cache.
- GPU recomendadas: H200 o A100 de 80 GB para inferencia comoda con contexto largo; tambien cabe en una RTX 4090 de 24 GB en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en GPUs de 16 GB requeriria cuantizacion, que no esta publicada.
- Opciones de despliegue: no documentadas en la model card; al ser un transformer de la familia Qwen3 en safetensors, es compatible con vLLM, TGI y llama.cpp previa conversion a GGUF, aunque no hay artefactos ni instrucciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-endp3b-v1-s80 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (26 descargas) | Checkpoint de investigacion, step 80 |
| Qwen3 8B (base de la familia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo generalista con benchmarks publicados |
| Modelo base del autor (klear8b-planfmt-sftg-...) | 8,19 B | no disponible | Apache 2.0 | Hugging Face | Punto de partida del DPO, mismo pipeline |

La comparacion con alternativas de la misma categoria no puede completarse con datos de rendimiento porque no hay benchmarks publicados para este checkpoint ni se dispone de las cifras del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3, puede heredar los sesgos del modelo base, pero no hay evaluacion especifica.
- Riesgo de alucinacion: no evaluado; el ajuste DPO sobre planes no garantiza veracidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara y no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset de preferencias es privado y el checkpoint es un artefacto de investigacion sin garantias.
- Caveat para produccion: es un paso intermedio (80 de 169) de un entrenamiento experimental; no hay model card con capacidades, pipeline definido ni benchmarks, por lo que no se recomienda su uso en produccion sin evaluacion previa.
- El ajuste esta restringido a los primeros 256 tokens del cuerpo tras el plan; la coherencia plan-cuerpo mas alla de esa ventana no esta garantizada por el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-endp3b-v1-s80
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de preferencias (privado, referenciado en la model card): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (@19ca293d)
- Codigo de entrenamiento: mopdRL 8d0c8da5 (train_plan_format_grpo.sh)
