# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-Flash-Next, desarrollado por un laboratorio de investigacion independiente de una sola persona (mr-andrey-isachenko). El modelo parte de una arquitectura MoE (mezcla de expertos) con 179.999.981.459 parametros totales y 6.000 millones de parametros activos por token (el sufijo A6B del nombre asi lo indica), y se distribuye como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

El trabajo diferencial del autor es el motor "Lancet", una tecnica de cirugia de subespacios que elimina la direccion de rechazo (refusal) de forma bi-proyectada y preservando la norma, seguida de un proceso de GRPO con compuertas ("gated unslop GRPO") para reducir el estilo de respuesta generico. El resultado es un modelo "abliterated" y "uncensored" orientado a uso agentico, tool calling y generacion de codigo, con soporte declarado de decodificacion especulativa mediante MTP (multi-token prediction).

Es relevante ahora porque se publica bajo licencia Apache 2.0, sin codigo personalizado ni `trust_remote_code`, y con un ladder completo de cuantizaciones GGUF oficiales, lo que lo hace desplegable tanto en vLLM como en llama.cpp, Ollama y LM Studio. La model card declara resultados en IFEval, GSM8K, MATH-500, GPQA Diamond y MMLU-Pro, aunque el autor los marca como no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), fine-tune de Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | 6B (aproximado, segun el sufijo A6B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; GGUF IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en el repo companero |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo companero) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-Flash-Next: un transformer con capas de mezcla de expertos, 180B parametros totales y unos 6B activos por token. El autor no detalla el numero de expertos, la dimension oculta ni la longitud de contexto nativa en la informacion disponible. El checkpoint se exporta en FP8 (E4M3) sin codigo personalizado, sin `trust_remote_code` y sin `auto_map`, lo que permite cargarlo directamente en vLLM y en proveedores tipo OpenRouter.

El entrenamiento combina tres piezas: primero, la cirugia "Lancet", que identifica la direccion de rechazo tanto en la proyeccion de entrada (residual stream) como en la de salida (unembedding), la elimina de forma bidireccional y restaura exactamente la norma residual para mantener las magnitudes de activacion en la variedad original. Despues, un proceso de GRPO con compuertas ("gated unslop GRPO") cuyo objetivo es reducir respuestas genericas y mejorar el estilo. Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El modelo incorpora MTP (multi-token prediction) para decodificacion especulativa. No se especifican el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y aritmetico, con resultados altos en GSM8K (96,97 % de exactitud) y moderados en MATH-500 (53,2 %).
- Generacion de codigo y uso en entornos de desarrollo, segun los tags "coding" y "agentic".
- Tool calling y function calling, con soporte declarado para flujos agenticos.
- Razonamiento multi-paso para agentes.
- Capacidades multilingues limitadas a ingles, chino y ruso.
- Modo de respuesta "uncensored" y "abliterated": el modelo ha sido intervenido para reducir rechazos.
- Decodificacion especulativa mediante MTP, que puede acelerar la inferencia.
- Soporte de entrada image-text-to-text segun los tags, aunque la pipeline declarada es text-generation y no se detalla la implementacion de vision.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM, llama.cpp, Ollama, LM Studio y MLX.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y, al estar disponible en FP8 y GGUF, desplegarse en vLLM para servir a muchos usuarios concurrentes con un coste de VRAM contenido gracias a sus 6B parametros activos.
- Generacion de codigo en produccion: los tags "coding" y "tool-use" indican que puede integrarse en pipelines de CI/CD y asistentes de IDE que necesiten invocar herramientas externas y generar parches de codigo.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento agentico y MTP para decodificacion especulativa lo hace adecuado para orquestadores que encadenan llamadas a APIs y verifican resultados intermedios.
- Analisis de datos con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en generacion y correccion de consultas SQL, util para asistentes de analitica que traducen preguntas en lenguaje natural a consultas sobre bases de datos.
- Razonamiento matematico asistido: con un 96,97 % en GSM8K, puede emplearse en tutoria o verificacion de problemas aritmeticos de nivel escolar y en la generacion de explicaciones paso a paso.
- Procesamiento de documentacion tecnica en ingles, chino y ruso: el soporte trilingue permite construir buscadores y resumidores multilingues para equipos distribuidos.
- Despliegue en hardware de consumo: gracias al ladder GGUF oficial (IQ2_XS a Q8_0), es posible ejecutarlo en estaciones de trabajo con una sola GPU mediante llama.cpp u Ollama, con la advertencia de que las cuantizaciones uniformes de terceros degradan el modelo.
- Experimentacion en investigacion sobre alineacion y rechazo: al ser un modelo "abliterated" con auditoria interactiva publicada, sirve como caso de estudio para medir el efecto de la cirugia de subespacios en el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor (marcados como no verificados, fuente Tenet OpenEvals sobre vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| MATH-500 | Accuracy | 0,532 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

No se han publicado en la informacion disponible resultados de HumanEval ni de otros benchmarks de codigo, ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 180 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU de alta capacidad.
- En GGUF Q4_K_M el peso ronda los 90-100 GB, todavia por encima de una GPU de consumo individual; las cuantizaciones IQ2_XS e IQ3_M reducen el requisito pero con perdida de calidad.
- GPU recomendadas: H100 80 GB (varias unidades para FP8), A100 80 GB, y configuraciones multi-GPU para el checkpoint completo. En consumer GPU solo caben las cuantizaciones mas agresivas y aun asi requieren offloading a RAM o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (recomendado por el autor y usado para los benchmarks), llama.cpp, Ollama, LM Studio y MLX.
- El autor advierte de que las cuantizaciones uniformes de terceros comprimen las compuertas del router MoE de forma uniforme y degradan la ortogonalidad del subespacio Lancet; recomienda usar exclusivamente el GGUF oficial con receta CKA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | 180B | 6B | no disponible | Apache 2.0 | Hugging Face (safetensors FP8 + GGUF) |
| Qwen/Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables ni de sus especificaciones completas, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados; deben tomarse con cautela.
- El modelo ha sido sometido a "abliteration" y "unslop": la reduccion de rechazos puede aumentar la probabilidad de generar contenido inapropiado, sesgado o inseguro, lo que exige filtros adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el 34,8 % en GPQA Diamond y el 51,3 % en MMLU-Pro indican un rendimiento moderado en conocimiento experto y razonamiento cientifico.
- Soporte idiomatico limitado a ingles, chino y ruso; no se declara castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con ventanas largas.
- Las cuantizaciones de terceros pueden degradar el modelo; solo el GGUF oficial con receta CKA esta recomendado por el autor.
- El modelo procede de un laboratorio de una sola persona y de un modelo base cuya disponibilidad y condiciones no se detallan en la informacion; conviene verificar la licencia del modelo base antes de uso comercial, aunque el fine-tune se publica como Apache 2.0.
- El tag image-text-to-text sugiere capacidades multimodales, pero la pipeline declarada es text-generation y no se documenta la implementacion de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Codigo y reporte tecnico: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
