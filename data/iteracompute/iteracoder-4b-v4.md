# IteraCompute/IteraCoder-4B-v4

## Resumen

IteraCoder-4B-v4 es un ajuste fino (fine-tune) multimodal y orientado a codigo y agentes SWE desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es reducir la sobrecarga de razonamiento en tareas sencillas —los tokens dentro de las etiquetas think se recortan un 18,3 % en terminos globales y hasta un 40,2 % en tareas de la categoria fast— manteniendo el razonamiento estructurado en correcciones SWE con multiples restricciones y en problemas algoritmicos.

El modelo conserva intactos el codificador de vision nativo (297 tensores `model.visual.*`) y la cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores `mtp.*`), un detalle infrecuente porque los flujos habituales de `merge_and_unload().save_pretrained()` eliminan silenciosamente los pesos no instanciados de MTP. El entrenamiento combina SFT con LoRA (r=16, alpha=16), un ajuste ORPO ligero con pares contrastivos de eficiencia de longitud y RLVR online con KL.

Es relevante ahora porque ofrece una distribucion de un modelo multimodal de 4B con licencia Apache 2.0 en BF16, FP8 y GGUF, lista para despliegue con tool calling y function calling, con latencia reducida gracias a la disciplina adaptativa de razonamiento y a la preservacion de la decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (backbone de lenguaje + codificador de vision `model.visual.*` + cabeza MTP de decodificacion especulativa); ajuste fino con LoRA |
| Parametros totales | 4B (nominal, segun el nombre del modelo; el recuento del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 `[128x128]`, GGUF (`Q4_K_M`, `Q6_K`, `Q8_0`) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (738 tensores, 8,68 GiB en BF16) |

## Arquitectura y entrenamiento

IteraCoder-4B-v4 es un fine-tune del commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` de Qwen/Qwen3.5-4B. La arquitectura es la del modelo base: un backbone de lenguaje Qwen3.5 acoplado a un codificador de vision (`model.visual.*`, 297 tensores) para la entrada image-text-to-text y a una cabeza de Multi-Token Prediction (`mtp.*`, 15 tensores) que habilita decodificacion especulativa. El adaptador LoRA (r=16, alpha=16) se aplico exclusivamente a las 200 proyecciones del backbone de lenguaje y los deltas se fusionaron directamente sobre los shards `safetensors` originales, en lugar de exportar con `merge_and_unload()`. Esto preserva bit a bit tanto la vision como la cabeza MTP: el repo resultante tiene 738 tensores y 8,68 GiB.

El post-entrenamiento tiene tres fases: LoRA SFT, un ajuste ORPO ligero con pares contrastivos de eficiencia de longitud y RLVR online con KL. El dataset empleado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, con 1445 ventanas de SFT y 505 pares ORPO. El objetivo declarado es reducir los tokens consumidos en las etiquetas think sin eliminar el razonamiento en tareas dificiles.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento adaptativo: cierra las etiquetas think antes en invocaciones de herramientas de un solo paso y mantiene el razonamiento estructurado en tareas algoritmicas y SWE.
- Generacion de codigo y resolucion de tareas de ingenieria de software (familia SWE-agent).
- Tool calling y function calling estructurado, evaluado con BFCL v3 (AST).
- Entrada multimodal image-text-to-text mediante el codificador de vision nativo.
- Decodificacion especulativa mediante la cabeza Multi-Token Prediction (`mtp.*`), conservada intacta.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con plantillas de chat de Qwen con `enable_thinking=True`.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Agentes de ingenieria de software: correccion de bugs y parches sobre repositorios con multiples restricciones, apoyandose en el modo de razonamiento adaptativo que consume menos tokens en los pasos triviales y razona en los complejos.
- Asistentes de programacion con tool calling: integracion en pipelines de CI/CD para autocompletar funciones, invocar herramientas externas (linters, tests, interpretes) y cerrar el bucle con function calling estructurado.
- Generacion de codigo acelerada: la preservacion de la cabeza MTP permite decodificacion especulativa, util cuando la latencia de complemento de codigo es critica.
- Analisis de capturas y diagramas: gracias al codificador de vision nativo, el modelo puede recibir una imagen (un mockup, un error en una IDE, un diagrama de arquitectura) junto con instrucciones tecnicas y devolver codigo o explicaciones.
- Atencion tecnica automatizada bilingual: conversaciones multi-turno en ingles o chino con llamada a funciones para consultar documentacion o tickets.
- Evaluacion interna de pipeline de agentes: uso como modelo barato de control frente a modelos mayores en pruebas de scorers y generacion de candidatos en pluralidad de ensayos.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones con decodificacion greedy determinista (`do_sample=False`, `max_new_tokens=4096`, `vllm_half` sobre Tesla T4, plantilla de chat por defecto con `enable_thinking=True`).

| Benchmark (dataset upstream) | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v4 | Delta | Avg think (base -> cand) | Cierre de etiquetas think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66 % | 83,54 % | +29,88 pp | 2185,8 -> 832,1 tokens (-61,9 %) | 62,8 % -> 95,1 % |
| EvalPlus HumanEval | 164 | 57,30 % | 89,00 % | +31,70 pp | no disponible | no disponible |
| BFCL v3 (tool-use AST) | 1240 | 86,45 % | 84,60 % | -1,85 pp | 160,0 -> 142,6 tokens (-10,9 %) | 99,8 % -> 99,8 % |

No hay datos publicados de MMLU, GSM8K ni otros benchmarks en la informacion disponible. El autor tambien menciona un diagnostico interno de eficiencia con presupuesto acotado (IteraCoder-3.6 deterministic eval v1) sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 8,68 GiB de pesos (mas el overhead de activaciones y KV cache); en FP8 `[128x128]`, sensiblemente menos (no se publica el tamano exacto); en GGUF `Q4_K_M`, `Q6_K` y `Q8_0` se reduce progresivamente segun la cuantizacion, pero no se publican cifras exactas en la informacion disponible.
- GPU recomendadas: los benchmarks se ejecutaron en una Tesla T4 (`vllm_half`), lo que indica que el modelo funciona en GPU de 16 GB. Se recomienda A100/H100 para produccion y GPUs con al menos 16 GB para inferencia segura en BF16.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 (24 GB) en BF16 y en GPUs de 12-16 GB en cuantizaciones FP8 o GGUF (no disponible la cifra oficial).
- Opciones de despliegue: `transformers`, vLLM (usado en la evaluacion oficial), llama.cpp/Ollama mediante los GGUF publicados y pipelines image-text-to-text. TGI no se menciona explicitamente.
- Latencia y throughput: no disponible. La decodificacion especulativa con MTP puede reducir latencia, pero no hay cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-4B-v4 | 4B | no disponible | 83,54 % | 84,60 % | Apache-2.0 | Hugging Face (BF16), FP8 y GGUF |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 53,66 % | 86,45 % | Apache-2.0 | Hugging Face |
| Alternativas de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B hereda los sesgos del modelo base no documentados en la model card.
- Riesgo de alucinacion: no cuantificado en la informacion publicada.
- Limitaciones de idioma: solo ingles y chino; no hay evaluacion en castellano.
- Limitacion de contexto: la longitud de contexto no se especifica en la model card; ademas las evaluaciones usan `max_new_tokens=4096`.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos originales.
- Caveat de despliegue: los exportes genericos de `transformers` que usen `merge_and_unload().save_pretrained()` pueden eliminar los pesos `mtp.*` y perder la decodificacion especulativa; exportar desde los pesos del repo para conservar el comportamiento.
- El BFCL v3 retrocede 1,85 pp frente al base: en tool calling puro el base es ligeramente superior.
- El recuento de parametros del Hub no esta verificado; no inferir del mismo el tamano en disco ni la VRAM.
- La cifra de HumanEval (89,00 % frente a 57,30 %) solo aparece parcialmente en la model card, sin detalle del protocolo.

## Enlaces

- Modelo: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Version FP8: https://huggingface.co/IteraCompute/IteraCoder-4B-v4-FP8
- Version GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v4-GGUF
- Dataset: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- EvalPlus: https://github.com/evalplus/evalplus
- BFCL v3: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
