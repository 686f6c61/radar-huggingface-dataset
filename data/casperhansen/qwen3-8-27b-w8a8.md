# casperhansen/Qwen3.8-27B-W8A8

## Resumen

Qwen3.8-27B-W8A8 es una cuantizacion INT8 con esquema W8A8 (pesos y activaciones en 8 bits) del modelo base Qwen/Qwen3.8-27B, publicada por el usuario casperhansen. El checkpoint conserva la licencia Apache 2.0 del modelo original y se distribuye en formato `compressed-tensors` (`int-quantized`), sin escalas por grupo y sin necesidad de aplicar rotaciones Hadamard en tiempo de inferencia. El objetivo es reducir el coste de memoria y el ancho de banda de pesos respecto al BF16 manteniendo una fidelidad de distribucion muy alta frente a la referencia.

La publicacion es relevante para equipos que despliegan Qwen3.8-27B en produccion con vLLM u otros motores que soportan `compressed-tensors`: permite servir el modelo en INT8 con kernels W8A8, lo que reduce aproximadamente a la mitad el peso de los pesos del decodificador frente a BF16. El autor reporta una tasa de aceptacion esperada (EAR) del 97,85 % y una conservacion de verosimilitud del 99,54 % frente al BF16, ligeramente por encima del checkpoint FP8 oficial de Qwen.

El modelo base pertenece a la familia Qwen3.8 (arquitectura etiquetada como `qwen3_5` en los tags), con 27.781.427.952 parametros reales segun los safetensors y un repositorio de 31,3 GB. No hay informacion publicada en la model card sobre longitud de contexto, idiomas o datos de entrenamiento del modelo base, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8, tag `qwen3_5`); incluye atencion lineal (`linear_attn`) y modulo MTP (`mtp.*`) segun los componentes citados en la model card |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos INT8 simetricos por canal de salida, estaticos; activaciones INT8 simetricas por token, dinamicas); componentes en BF16: `lm_head`, `embed_tokens`, `linear_attn.in_proj_{a,b}`, `conv1d`, normas, `visual.*`, `mtp.*` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`int-quantized`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.8, con presencia de capas de atencion lineal (`linear_attn.in_proj_a` y `in_proj_b`), convoluciones `conv1d`, un modulo de prediccion multi-token (`mtp.*`) y, por los componentes `visual.*` no cuantizados, un torre de vision en BF16. La model card no detalla el numero de capas, dimension oculta, cabezas de atencion ni la composicion del dataset de entrenamiento del modelo base.

El proceso de cuantizacion combina tres tecnicas. Primero, rotaciones Walsh-Hadamard offline por bloques de 512, plegadas en `embed_tokens`, en las rutas residuales del decodificador y en `lm_head` (incluyendo la ganancia de la RMSNorm final), de modo que no se requiere ninguna transformacion Hadamard online en inferencia. Segundo, calibracion secuencial capa por capa con GPTQ en orden de columnas en FP64, descenso por coordenadas con reajuste de escalas por canal en forma cerrada y cuantizacion Gumbel-Softmax a nivel de bloque (GSQ). Tercero, activaciones INT8 dinamicas por token durante el forward. Los 400 pesos lineales del decodificador se cuantizan; el resto de componentes permanece en BF16.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-27B, aunque la model card no las enumera.
- Procesamiento de vision: la presencia de tensores `visual.*` en BF16 sugiere un encoder visual multimodal, pero no se detalla en la model card.
- Prediccion multi-token: el modulo `mtp.*` (en BF16) apunta a decodificacion especulativa o entrenamiento con prediccion multi-token, sin detalle adicional.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de Qwen3.8-27B en produccion con vLLM: la model card incluye un ejemplo directo (`LLM("casperhansen/Qwen3.8-27B-W8A8")`), lo que lo hace adecuado para servir el modelo con kernels W8A8 y reducir el coste de memoria frente a BF16.
- Sustitucion del checkpoint FP8 oficial: el autor reporta mejor EAR (97,85 % frente a 97,53 %) y mejor conservacion de verosimilitud (99,54 % frente a 99,43 %) que `Qwen/Qwen3.8-27B-FP8`, por lo que puede emplearse como alternativa en infraestructuras que solo soportan INT8.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar GPTQ+GSQ con rotaciones Hadamard frente a RTN ingenuo (EAR 95,55 %) o FP8 block-128 en tareas de investigacion sobre cuantizacion.
- Pipelines de generacion de texto a gran escala: al reducir el peso de los pesos del decodificador a la mitad, permite aumentar el batch o reducir el numero de GPUs necesarias para un mismo throughput.
- Fine-tuning ligero o adaptacion con LoRA sobre la base cuantizada: posible en la medida en que el ecosistema `compressed-tensors` lo permita, aunque no se documenta en la model card.
- Servicio de inferencia con contexto multimodal: si el encoder `visual.*` funciona como se espera, puede emplearse en tareas que combinen imagen y texto, aunque esta capacidad no esta confirmada en la informacion disponible.

## Benchmarks y rendimiento

La model card reporta metricas de recuperacion de calidad frente al BF16 de referencia, evaluadas con teacher forcing sobre 448 prompts multidominio y 566.669 tokens de respuesta generados. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Modelo | EAR [IC 95 %] | Verosimilitud conservada [IC 95 %] |
|---|---|---|
| Qwen3.8-27B-W8A8 (este checkpoint) | 97,85 % [97,67 %, 98,03 %] | 99,54 % [99,49 %, 99,59 %] |
| Qwen/Qwen3.8-27B-FP8 (FP8 block-128 oficial) | 97,53 % [97,36 %, 97,71 %] | 99,43 % [99,38 %, 99,48 %] |
| RTN W8A8 ingenuo (per-channel minmax, sin rotacion) | 95,55 % [95,27 %, 95,82 %] | 97,95 % [97,82 %, 98,08 %] |

Definiciones segun el autor: EAR (Expected Acceptance Rate, arXiv:2605.02404) es el solapamiento medio por token entre las distribuciones top-64 del modelo cuantizado y el BF16; la verosimilitud conservada es PPL(referencia) / PPL(cuantizado) sobre los tokens generados por la referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del repositorio ocupan 31,3 GB; en INT8 W8A8 el decodificador se sirve en 8 bits, pero `lm_head`, `embed_tokens`, `visual.*`, `mtp.*` y las normas permanecen en BF16, por lo que el peso total efectivo ronda los 30 GB. A ello hay que sumar KV cache y buffers de activacion.
- GPU recomendadas: una sola GPU con 40-48 GB (A100 40GB, A6000, L40S) puede alojar los pesos, aunque con margen limitado para KV cache; para produccion con concurrencia se recomienda A100 80GB, H100 80GB o multiples GPUs.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) sin tecnicas adicionales de offload o particionado, dado el tamano de pesos en INT8.
- Opciones de despliegue: vLLM es el motor documentado en la model card; el formato `compressed-tensors` tambien es compatible con TGI y otros motores que soporten ese esquema. llama.cpp y Ollama no estan documentados para este formato INT8 W8A8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad reportada | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-27B-W8A8 (este) | 27,78 B | no disponible | INT8 W8A8 | EAR 97,85 % | Apache 2.0 |
| Qwen/Qwen3.8-27B-FP8 | 27,78 B (base) | no disponible | FP8 block-128 | EAR 97,53 % | Apache 2.0 |
| Qwen/Qwen3.8-27B (BF16) | 27,78 B | no disponible | ninguna | referencia | Apache 2.0 |
| RTN W8A8 ingenuo | 27,78 B (base) | no disponible | INT8 W8A8 sin rotacion | EAR 95,55 % | depende del checkpoint |

No se dispone de informacion sobre otros modelos de la misma categoria con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben asumirse los habituales de modelos entrenados con datos web a gran escala.
- Riesgo de alucinacion: no cuantificado en la model card; la cuantizacion introduce una perdida de fidelidad de aproximadamente el 2,15 % en EAR respecto al BF16, lo que puede afectar a tareas de alta precision.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; no hay validacion externa de la calidad reportada.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el checkpoint; conviene verificar la procedencia y reproducibilidad del proceso.
- El modelo base Qwen/Qwen3.8-27B no esta documentado en la informacion proporcionada en cuanto a contexto, idiomas o datos de entrenamiento, lo que limita la evaluacion de riesgos especificos.
- El soporte de `compressed-tensors` INT8 W8A8 es mas limitado que el de FP8 o GGUF en el ecosistema; conviene verificar la compatibilidad con la version de vLLM o TGI utilizada.
- No se documentan limitaciones de contexto o idioma por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/casperhansen/Qwen3.8-27B-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Paper de la metrica EAR: https://arxiv.org/abs/2605.02404
