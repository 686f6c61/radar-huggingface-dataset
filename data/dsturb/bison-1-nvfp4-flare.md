# Dsturb/bison-1-NVFP4-FLARE

## Resumen

bison-1-NVFP4-FLARE es un paquete de ejecución compilado para el runtime Hyperflare (`flare`) que sirve los pesos de `Dsturb/bison-1-NVFP4`, una cuantización offline en NVFP4 de `baselabs/bison-1`, a su vez derivado de `google/gemma-4-31B-it`. El modelo base es un LLM de 31B orientado a la toma de decisiones estructurada (decision-model con arquitectura slot-LM), y esta variante FLARE no modifica los tensores: solo los empaqueta junto con kernels PrefixLM/NVFP4 y grafos CUDA precompilados para NVIDIA Blackwell (`gb202`, `sm_120`, TP1).

La relevancia de esta ficha no está en un nuevo modelo, sino en el runtime: FLARE expone `POST /v1/decisions` con hasta 131.072 tokens de contexto por petición y 16 peticiones concurrentes en una sola GPU de 96 GB, frente a los 65.536 tokens de vLLM con caché KV en FP8 sobre el mismo peso y la misma tarjeta. El autor reporta un prefill en frío de 64k de 24,49 s (2.613 tok/s) frente a 48,40 s de vLLM, y una asignación fija de 33,46 GiB de dispositivo.

Sus limitaciones de adopción son severas: no se carga con Transformers, vLLM, SGLang ni llama.cpp, depende de un binario `flare` construido desde PRs aún no fusionados, y el repositorio ocupa 31,6 GB en 66 ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-31B-it, con atención block-bidirectional PrefixLM y cabeza de lectura de logprobs por slot (slot-LM / decision-model) |
| Parametros totales | No especificado en la model card (repo de 31,6 GB; el recuento de parámetros del ID de Hugging Face está sin verificar) |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | 131.072 tokens por peticion (prefill PrefixLM atomico; peticiones > 131.072 devuelven HTTP 400) |
| Tipos de cuantizacion | NVFP4 en MLP; atención, embeddings y lectura en BF16; checkpoint base cuantizado en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT (modificaciones de Baseten) y Apache 2.0 (base Gemma 4 31B IT); etiqueta `license: other`, `mit-and-apache-2.0` |
| Formato de pesos | Directorio FLARE con `model.safetensors`, `weights/` y `deployments/` (66 ficheros, 31.592.698.148 bytes; no es GGUF ni safetensors cargable por Transformers) |

## Arquitectura y entrenamiento

El paquete reutiliza sin cambios los tensores de `Dsturb/bison-1-NVFP4@f88b389d`: MLP en NVFP4 y atención, embeddings y lectura en BF16. A eso FLARE añade kernels SM120 precompilados, 72 grafos CUDA y un esquema de prefill PrefixLM con dos caminos: hasta 8.192 tokens en modo sin bloques y entre 8.193 y 131.072 tokens en modo bloqueado, con semántica matemática idéntica. El objetivo de este diseño es reducir el coste de prefill en contextos largos frente a la alternativa de vLLM con caché KV FP8 sobre el mismo peso.

No hay información sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base. El único dato de datos es el dataset declarado en la model card, `avbiswas/bev-decision`, sin más detalle sobre su papel en el entrenamiento. La innovación técnica documentada es de despliegue (prefill en bloques tipo PrefixLM, servidor de decisiones con lectura de logprob exacta por slot) y no de arquitectura del modelo en sí.

## Capacidades

- Generación de texto (`pipeline_tag: text-generation`).
- Toma de decisiones estructurada mediante endpoint `POST /v1/decisions`, con lectura de logprobs por slot.
- Contexto largo de 131.072 tokens con prefill en bloques y atención bidireccional por bloques.
- Concurrencia de 16 peticiones por GPU con 72 grafos CUDA compilados.
- No se documentan capacidades de visión, audio, tool calling, reasoning multi-paso ni modo thinking ni etiquetas think en la información disponible.
- Idiomas: no disponibles en la model card.

## Casos de uso

- Clasificación y enrutado de peticiones en un gateway: el modelo puede emitir la decisión como slot con su logprob asociado, lo que permite umbrales de confianza explícitos en lugar de parsear texto libre.
- Procesado de documentos largos en una sola pasada: 131.072 tokens y prefill en bloques permiten analizar contratos o informes completos sin trocear y sin truncar contexto.
- Pipelines de decisión por lotes: el autor reporta 48.450 tok/s de throughput global en frío (C1) frente a 44.016 tok/s de vLLM con los mismos pesos, lo que sirve para lotes offline de decisiones.
- Servicio multiusuario sobre una única GPU: 16 peticiones concurrentes en una RTX PRO 6000 Blackwell de 96 GB con 33,46 GiB de asignación fija deja margen de memoria para el resto del sistema.
- Replicación de entornos de laboratorio o borde con Blackwell `gb202`/`gb202` SM120, donde no se dispone de clústeres multi-GPU y se necesita contexto de 128k en una tarjeta.
- Evaluación comparativa de runtimes: el paquete incluye tabla head-to-head con vLLM (FP8 KV) y comandos reproducibles, útil para defender elecciones de stack de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo hay mediciones de rendimiento del runtime, no de tareas estándar como MMLU o HumanEval. Estas cifras comparan este paquete FLARE frente a vLLM con caché KV FP8 sobre los mismos pesos en 1x RTX PRO 6000 Blackwell (300 W):

| Metrica | FLARE (gb202 TP1) | vLLM (FP8 KV) | Diferencia |
|---|---|---|---|
| Contexto maximo por peticion en 96 GB | 131.072 tokens | 65.536 tokens (límite KV de 69.586) | +100 % (2.00x) |
| Prefill en frio de 64k | 24,49 s (2.613 tok/s) | 48,40 s (1.324 tok/s) | +97,6 % rapido |
| Prefill en frio de 32k | 9,01 s (3.637 tok/s) | 12,98 s (2.524 tok/s) | +44,1 % rapido |
| Cola p95 en casos largos multi-pregunta | 9,89 s | 12,98 s | -23,8 % latencia |
| Throughput global en frio C1 | 48.450 tok/s | 44.016 tok/s | +10,1 % |
| Concurrencia sostenida | C4 y C8 estables | timeouts a 64k en C4 | No comparable |

## Requisitos de hardware

- GPU objetivo: 1x NVIDIA RTX PRO 6000 Blackwell de 96 GB (`gb202`, `sm_120`), TP1, con límite de potencia de 300 W en las mediciones.
- Asignación fija de dispositivo de 33,46 GiB con 16 peticiones concurrentes y 72 grafos CUDA.
- No se documenta soporte para A100, H100 ni GPUs de consumo (RTX 4090, etc.); los kernels son específicos de SM120.
- Despliegue exclusivamente vía Hyperflare (`flare run`), con binario construido desde `NVIDIA/hyperflare-inference` PR `#1547` (commit 9515ebeb) y `local-inference-lab/hyperflare-recipes` PR `#800` (commit 951081c8). No es cargable con Transformers, vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput de referencia: 24,49 s para prefill de 64k, 9,89 s de p95 en cola larga, 48.450 tok/s globales en frío C1.
- El repositorio ocupa 31,6 GB en disco (66 ficheros).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bison-1-NVFP4-FLARE (este) | 31B (base Gemma 4 31B IT) | 131.072 | Hyperflare (SM120) | MIT + Apache 2.0 | Repo de 31,6 GB, 0 descargas, 0 likes |
| Dsturb/bison-1-NVFP4 (base directa) | 31B | No disponible | vLLM 0.35 (medido), otros no probados | MIT + Apache 2.0 | Checkpoint ModelOpt; requiere cuantización offline |
| Dsturb/bison-1/src | 31B | No disponible | Transformers/vLLM habituales | MIT + Apache 2.0 | No disponible |
| google/gemma-4-31B-it | 31B | No disponible | Ecosistema estándar | Apache 2.0 | Modelo base público |

## Limitaciones y advertencias

- Restricción de hardware: solo funciona en NVIDIA Blackwell SM120 (`gb202`) con una GPU de 96 GB o superior en memoria; no hay camino documentado en arquitecturas anteriores.
- Dependencia de PRs sin fusionar: sin el binario `flare` construido desde PR `#1547`, el paquete no carga. `flare --version` informa de `0.0.0` en compilaciones desde fuente.
- No hay pesos en formato estándar cargable; el uso está atado al runtime Hyperflare y no hay interoperabilidad con vLLM, SGLang, llama.cpp ni Transformers.
- Firmado con clave de desarrollo (`local-development`), fingerprint `e151565c...35c4c648`; no es una firma de publicación de producción.
- Sin resultados de benchmarks de calidad del modelo: no hay datos de MMLU, HumanEval ni similares que permitan evaluar la calidad de las decisiones.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la model card.
- Idiomas soportados: no disponibles; no hay garantía documentada de rendimiento en castellano.
- Restricciones de licencia: conviven MIT (modificaciones de Baseten) y Apache 2.0 (base Gemma 4 31B IT); la etiqueta del repositorio es `license: other`, por lo que conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Repositorio recién creado (fecha de creación 2026-12-29) con 0 descargas y 0 likes; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Dsturb/bison-1-NVFP4-FLARE
- Modelo base cuantizado: https://huggingface.co/Dsturb/bison-1-NVFP4 (revisión f88b389d)
- Modelo base: https://huggingface.co/baselabs/bison-1
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Dataset declarado: https://huggingface.co/datasets/avbiswas/bev-decision
- PR de runtime: https://github.com/NVIDIA/hyperflare-inference/pull/1537 y https://github.com/NVIDIA/hyperflare-inference/pull/1547
- PR de recetas: https://github.com/local-inference-lab/hyperflare-recipes/pull/800
