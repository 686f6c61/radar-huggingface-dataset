# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen
Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino (finetune) del modelo zai-org/GLM-4.5-Air, desarrollado por mr-andrey-isachenko dentro del proyecto Tenet. Se trata de un modelo de mezcla de expertos (MoE) de 110.468.824.832 parámetros totales con aproximadamente 12B parámetros activos por token, orientado a generacion de texto conversacional, uso de herramientas (tool use), razonamiento agéntico y código. El autor lo presenta como una variante "Unslop" y "Lancet" con pesos en FP8 y soporte para decodificacion especulativa mediante MTP (multi-token prediction).

El modelo hereda la arquitectura glm4_moe de GLM-4.5-Air y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial. Su relevancia actual reside en que ofrece un MoE de gran tamano con activacion reducida (12B activos), lo que abarata la inferencia frente a modelos densos equivalentes, y en que incorpora recetas propias de ajuste (GRPO, datasets de contraste TriAnchor, Unslop-Arena-Bench e Incident-SQL-RLVR) documentadas en un informe de sistemas con DOI.

La model card esta fuertemente orientada a producto: incluye enlaces a una CLI (`tenet-lab`), GGUFs oficiales, un "AppSec Pro Pack" de pago y créditos de GPU. Conviene leerla con cautela, ya que mezcla informacion tecnica con material promocional. Los benchmarks publicados son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe (transformer MoE, heredada de GLM-4.5-Air) |
| Parametros totales | 110.468.824.832 (~110,5B) |
| Parametros activos | ~12B (indicado por el sufijo A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo en el repo principal; GGUFs oficiales en IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 (repo companion) |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo companion) |

## Arquitectura y entrenamiento
El modelo es un transformer de mezcla de expertos con arquitectura glm4_moe, tomado como base de zai-org/GLM-4.5-Air y ajustado por el autor. El repo principal pesa 286,5 GB y contiene pesos en FP8, lo que reduce el footprint frente a una version BF16 del mismo numero de parametros. El tag `mtp` y `speculative-decoding` indican que conserva el modulo de multi-token prediction de la familia GLM-4.5, utilizable para decodificacion especulativa y para acelerar la generacion en vLLM.

El ajuste se documenta con tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El tag `grpo` sugiere el uso de Group Relative Policy Optimization como metodo de refuerzo, y los tags `lancet` y `unslop` describen recetas del autor orientadas a preservar subespacios del router MoE y a reducir respuestas genericas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RLHF/DPO. El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar sus GGUFs CKA-protegidos.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento matematico (resultados declarados en MATH-500 y GSM8K).
- Generacion de codigo y tareas de programacion (tag `coding`).
- Tool calling y function calling (tags `tool-use`, `agentic`).
- Razonamiento agéntico multi-paso.
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa mediante MTP.
- Soporte de despliegue en vLLM y compatibilidad con endpoints (tag `endpoints_compatible`).
- Modo "Unslop" orientado a respuestas menos genericas (segun el autor).

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, aprovechando su naturaleza MoE de 12B activos para mantener coste de inferencia contenido en despliegues con muchas peticiones concurrentes.
- Generacion de codigo en produccion: con soporte de tool calling y tags de coding, puede integrarse en pipelines de CI/CD como asistente de revision o generacion de parches, siempre que se validen las salidas.
- Agentes autonomos con uso de herramientas: el tag `agentic` y el ajuste GRPO lo orientan a tareas de planificacion y ejecucion multi-paso con llamadas a APIs.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para consultas SQL y diagnostico de incidentes, util en herramientas de observabilidad y SRE.
- Razonamiento matematico asistido: con resultados declarados de 0,756 en MATH-500, puede emplearse en tutoria o verificacion de calculos, con supervision humana.
- Despliegue en infraestructura con vLLM: la combinacion de FP8, MTP y compatibilidad con endpoints facilita servirlo en clusters con GPUs de datacenter.
- Experimentacion en local con GGUF: la escalera oficial de cuantizaciones permite probar el modelo en estaciones de trabajo con llama.cpp, Ollama o LM Studio, aunque los niveles bajos degradan calidad.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy | 0,8878 |
| GSM8K | Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

No se han publicado en la informacion disponible resultados comparativos con el modelo base GLM-4.5-Air ni con alternativas, por lo que no es posible atribuir las diferencias al ajuste Tenet.

## Requisitos de hardware
- VRAM estimada en FP8: en torno a 110 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 2x H100 80GB o 4x A100 80GB para servicio comodo.
- En BF16 el modelo no cabria en configuraciones habituales de una sola GPU; el repo principal ya se distribuye en FP8.
- GGUFs oficiales: los niveles IQ2_XS, IQ3_M e IQ4_XS permiten intentar despliegue en estaciones con 32-48 GB de VRAM o en Mac con memoria unificada amplia; Q4_K_M y superiores requieren mas memoria.
- GPU recomendadas: H100, H200, A100 80GB para produccion; RTX 4090 (24 GB) solo viable con cuantizaciones muy agresivas y degradacion notable.
- Opciones de despliegue: vLLM (recomendado por el autor, con MTP y FP8), llama.cpp, Ollama y LM Studio mediante los GGUFs oficiales, y TGI como alternativa no confirmada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | ~110,5B | ~12B | no disponible | Apache-2.0 | Finetune de GLM-4.5-Air con recetas Tenet |
| zai-org/GLM-4.5-Air (base) | ~106B | ~12B | no disponible | no disponible en la informacion | Modelo original del que deriva |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados |

La comparacion con otras familias (por ejemplo, MoE de ~100B con ~12B activos) no puede realizarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados en los mismos benchmarks.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; conviene tratarlos como orientativos.
- La model card incluye contenido promocional (packs de pago, creditos de GPU, enlaces de afiliacion) que no debe confundirse con documentacion tecnica.
- No se especifican la longitud de contexto, el numero de tokens de entrenamiento ni los detalles del dataset, lo que dificulta evaluar el riesgo de sobreajuste a las recetas del autor.
- El ajuste "Unslop" y "Lancet" son recetas propias sin validacion externa publicada; su efecto real frente al modelo base no esta cuantificado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en GPQA Diamond (0,414) y MMLU-Pro (0,462), donde los resultados son moderados.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no figura como idioma soportado oficialmente.
- Los cuantizadores uniformes de terceros pueden degradar el modelo segun el autor; se recomienda usar los GGUFs oficiales CKA-protegidos.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones de los datasets derivados.
- El modelo base GLM-4.5-Air puede tener sus propias restricciones de uso que conviene revisar antes de desplegar en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- GGUFs oficiales: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
