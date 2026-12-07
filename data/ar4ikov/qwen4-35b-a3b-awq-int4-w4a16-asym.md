# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM

## Resumen
Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM es una cuantizacion INT4 de solo pesos (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base es un transformer MoE (mixture of experts) de Qwen con capacidad image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Esta version reduce el checkpoint BF16 original de 113,7 GB a 45,5 GB aplicando cuantizacion asimetrica de 4 bits con grupo de 128 a los expertos enrutados, manteniendo el resto de componentes en BF16 o FP8.

La relevancia de esta ficha radica en que es una de las primeras cuantizaciones AWQ publicadas para Qwen4, un modelo con una arquitectura poco convencional: incorpora atencion lineal Gated DeltaNet, un indexador QSA, hyper-connections y una tabla de lookup n-gram PLE de aproximadamente 20B parametros que vLLM mantiene en RAM de host. El resultado es un modelo que cabe en una GPU de 24 GB para la parte residente en VRAM (unos 25 GB, con offload parcial), pero que exige unos 20,5 GB adicionales de RAM de sistema para la tabla PLE en FP8.

La cuantizacion fue generada con llm-compressor y compressed-tensors, en formato pack-quantized compatible de forma nativa con vLLM. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet, atencion completa con indexador QSA, hyper-connections y tabla de lookup n-gram PLE; torre de vision de 27 bloques + merger |
| Parametros totales | 56.823.261.843 (segun safetensors); el modelo base se denomina 35B-A3B, con ~3B activos por token segun la nomenclatura |
| Parametros activos | ~3B (denominacion A3B del modelo base; no se detalla el reparto exacto en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica con zero-points, group_size=128, solo pesos (W4A16), AWQ; tabla PLE en FP8 e4m3; resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors pack-quantized (tensores `*.weight_packed` int32); compatible con vLLM |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un MoE multimodal con una arquitectura hibrida. Combina capas de atencion lineal Gated DeltaNet con capas de atencion completa que incorporan un indexador QSA. El bloque MoE se alimenta a traves de hyper-connections: cuatro flujos residuales se mezclan con pesos sigmoideos dependientes de los datos, lo que elimina la arista directa norm → experts. Incorpora ademas una tabla de embedding n-gram PLE de aproximadamente 20B parametros organizada en 128 shards de 160M × 128, un experto compartido, router, cabezas MTP (una capa) para decodificacion especulativa y una torre de vision de 27 bloques mas merger.

El proceso de cuantizacion de esta version, documentado en la model card, aplica el esquema W4A16_ASYM con AWQ (duo_scaling=True, n_grid=20) seguido de QuantizationModifier, usando llm-compressor 0.15.1.dev, transformers 5.26.0 y compressed-tensors 0.20.2a. Dado que las hyper-connections impiden plegar escalas en una arista norm → experts, AWQ se aplica a la arista lineal interna de cada experto enrutado (experts.{i}.up_proj → experts.{i}.down_proj, 10.240 mapeos). La calibracion usa 256 muestras de HuggingFaceH4/ultrachat_200k (train_sft, semilla 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens (227.782 tokens en total); los expertos sin tokens de calibracion caen a RTN simple. Solo se cuantizan las proyecciones gate/up/down de los expertos enrutados de las 40 capas; el resto de componentes (atencion, DeltaNet, experto compartido, router, normas, embeddings, lm_head, vision y MTP) permanece en BF16. La tabla PLE se copia byte a byte del release oficial Qwen/Qwen4-35B-A3B-FP8 en FP8 e4m3. El proceso se ejecuto en 2× RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco.

## Capacidades
- Generacion de texto y razonamiento multilingue en ingles, ruso y chino.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision de 27 bloques, mantenida en BF16.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base (no se detallan evaluaciones especificas en la informacion disponible).
- Decodificacion especulativa mediante la cabeza MTP de una capa, copiada sin cambios y utilizable para acelerar la inferencia.
- Procesamiento de contexto largo: la arquitectura combina atencion lineal y atencion completa, aunque la longitud de contexto concreta no esta disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso
- Despliegue de un MoE multimodal de gran tamano en infraestructura modesta: con la parte residente en VRAM en torno a 25 GB y la tabla PLE en RAM de host (20,5 GB en FP8), se puede servir el modelo en una sola GPU de 24 GB con offload parcial o en dos GPU consumer, algo inviable con el checkpoint BF16 de 113,7 GB.
- Analisis de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios y generar resumenes o respuestas en texto, manteniendo la calidad del codificador visual intacta tras la cuantizacion.
- Asistentes multilingues para ingles, ruso y chino: el modelo cubre los tres idiomas declarados, adecuado para atencion al cliente o soporte interno en organizaciones con esas comunidades.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion de solo pesos preserva las activaciones en BF16, lo que reduce el riesgo de degradacion en tareas sensibles a la precision como la sintesis de codigo, y el formato pack-quantized es compatible con vLLM para servirla por API OpenAI.
- Servicio de inferencia de alto rendimiento con vLLM: el checkpoint usa el mismo layout que el release oficial FP8 (tensores por experto, shards PLE, MTP en mtp.*), lo que simplifica la integracion con el stack de vLLM y permite aprovechar la decodificacion especulativa con la cabeza MTP.
- Experimentacion e investigacion en cuantizacion: el repositorio incluye recipe.yaml reproducible y documenta el esquema AWQ aplicado a las aristas internas de los expertos, util para estudiar el impacto de la cuantizacion en arquitecturas MoE con hyper-connections.
- Prototipado local en estaciones de trabajo con 2× RTX 3090 o equivalentes: el propio autor genero la cuantizacion en ese hardware, lo que confirma que el modelo puede ejecutarse en equipos de gama alta consumer con suficiente RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones, pero no incluye cifras propias.

## Requisitos de hardware
- VRAM estimada: unos 25,0 GB para la parte residente en GPU (expertos INT4 + atencion/DeltaNet/experto compartido/vision/MTP/embeddings en BF16). La tabla PLE (20,5 GB en FP8) se mantiene en RAM de host con vLLM, no en VRAM.
- RAM de host: aproximadamente 20,5 GB para la tabla PLE en la variante FP8; unos 41 GB en las variantes con tabla BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para despliegue comodo en una sola GPU; en consumer, 2× RTX 3090 (24 GB) o 2× RTX 4090 con reparto de capas y offload.
- Cabe en GPU consumer: si, en configuraciones multi-GPU o con offload parcial; una sola GPU de 24 GB requiere gestion cuidadosa del reparto entre VRAM y RAM.
- Opciones de despliegue: vLLM es el runtime recomendado (imagen vllm/vllm-openai:qwen4 o vLLM main; la release 0.34 no mapea aun la arquitectura Qwen4MoeForConditionalGeneration). transformers no aplica la escala FP8 a la tabla PLE, por lo que con transformers debe usarse una variante con tabla BF16. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (esta ficha) | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 AWQ + PLE FP8 | apache-2.0 | Hugging Face, 45,5 GB |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | BF16 | apache-2.0 | Hugging Face, 113,7 GB |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales, ~3B activos | no disponible | FP8 e4m3 | apache-2.0 | Hugging Face, origen de la tabla PLE |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (variante bf16-ple) | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 AWQ + PLE BF16 | apache-2.0 | Hugging Face, 66,0 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias
- La tabla PLE en FP8 solo se lee correctamente en runtimes que respeten la clave text_config.ple_embedding_dtype = "float8_e4m3fn" (vLLM con soporte de la ruta FP8 PLE). transformers no aplica la escala FP8 a esta tabla y la leera mal; en ese caso debe usarse una variante con tabla BF16.
- La cuantizacion INT4 se aplica unicamente a los expertos enrutados; el resto del modelo queda en BF16, por lo que el ahorro de memoria es menor de lo que sugiere la etiqueta "4-bit" (45,5 GB frente a 113,7 GB del BF16).
- Los expertos que no reciben tokens de calibracion usan RTN en lugar de AWQ, lo que puede introducir una degradacion de calidad desigual entre expertos.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones especificas de fidelidad tras la cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible; deben consultarse en la model card del modelo base.
- Cobertura idiomatica limitada a ingles, ruso y chino; el castellano no figura entre los idiomas declarados.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- Requiere una version de vLLM que soporte la arquitectura Qwen4MoeForConditionalGeneration; la release 0.34 no la mapea, lo que obliga a usar main o la imagen oficial qwen4.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones y limitaciones del modelo base deben verificarse en su model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante principal con tabla PLE FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante con tabla PLE BF16 (rama bf16-ple): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
