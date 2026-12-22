# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 es un fine-tune del modelo base Qwen/Qwen4-35B-A3B, desarrollado por mr-andrey-isachenko dentro del proyecto Tenet Lab. Su objetivo es recuperar comportamientos de "de-refusal" (eliminacion de rechazos excesivos) y "de-slop" (reduccion de texto generico o de relleno) sin provocar el deterioro de razonamiento que suele acompanar a la ablacion ingenua de direcciones de rechazo en modelos alineados.

El modelo emplea un motor propio denominado Lancet para realizar el trabajo quirurgico de de-refusal y de-slop, y se finaliza con GRPO con compuertas (gated unslop GRPO). Se distribuye como checkpoint completo en BF16 safetensors, acompanado de un LoRA GGUF nativo de 281 KB y una escalera CKA-GGUF. No requiere codigo personalizado ni `trust_remote_code`, por lo que es compatible directamente con vLLM, proveedores de OpenRouter, GGUF y MLX.

Con 56.823.261.843 parametros totales en metadatos del Hub y un tamano de repositorio de 113,7 GB, esta orientado a casos de uso agenticos, tool calling y generacion de codigo en entornos donde se necesita un modelo menos restrictivo pero con capacidades de razonamiento preservadas. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) basada en transformer, con soporte de decodificacion especulativa (MTP) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla el numero exacto de activos en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, BF16 (checkpoint completo), GGUF (escalera CKA-GGUF), LoRA GGUF nativo de 281 KB |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de tipo qwen4_moe. Sobre esa base, el autor aplica el motor Lancet para realizar una ablacion selectiva de las direcciones responsables de rechazos y de respuestas genericas, evitando el dano colateral en capacidades de razonamiento que produce la ablacion lineal ingenua. El proceso se completa con una fase de GRPO con compuertas orientada a "unslop", es decir, a reducir la verbosidad y el texto de relleno.

El entrenamiento utiliza tres conjuntos de datos propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El modelo incorpora soporte de decodificacion especulativa mediante MTP (multi-token prediction), lo que puede mejorar el throughput en inferencia. No se dispone de detalles sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset mas alla de los nombres citados.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento matematico y resolucion de problemas (respaldado por resultados en MATH-500 y GSM8K).
- Generacion de codigo y tareas de programacion.
- Soporte de tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidad de vision por imagen (el pipeline declarado es image-text-to-text, aunque los benchmarks publicados son de texto).
- Modo de razonamiento con etiquetas think (segun los tags del modelo, que mencionan capacidades de razonamiento extendido).
- Comportamiento de de-refusal: responde a solicitudes que modelos alineados convencionales rechazan, manteniendo el razonamiento.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con un comportamiento menos restrictivo que evita rechazos innecesarios ante consultas legitimas, lo que reduce la friccion en soporte tecnico y comercial.
- Generacion de codigo en produccion: su soporte de tool calling y su orientacion agentica permiten integrarlo en pipelines de CI/CD para generar parches, escribir tests o revisar codigo, con la ventaja de no rechazar solicitudes tecnicas complejas por falsos positivos de seguridad.
- Agentes autonomos multi-paso: el modelo esta disenado para razonamiento agentico y uso de herramientas, por lo que resulta adecuado en flujos donde el agente debe encadenar llamadas a APIs, consultas SQL y decisiones intermedias.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en tareas de diagnostico de incidentes y generacion de consultas SQL, aplicable a plataformas de observabilidad y SRE.
- Evaluacion de seguridad y red teaming: al ser un modelo abliterado, puede emplearse en entornos controlados para probar defenses, generar casos adversarios o auditar sistemas de moderacion, siempre con las precauciones legales y eticas correspondientes.
- Procesamiento multimodal de documentos: con pipeline image-text-to-text, puede extraer informacion de imagenes y documentos combinados con texto, util en digitalizacion y extraccion de datos.
- Investigacion sobre alineacion y ablacion: el modelo y su escalera CKA-GGUF sirven como caso de estudio reproducible para investigar el efecto de la ablacion de direcciones de rechazo sobre el rendimiento, con un informe tecnico y DOI publicados.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor del modelo en el model-index de la model card (fuente: Tenet OpenEvals sobre vLLM). No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,785582 |
| IFEval | Instruction-level Strict Accuracy | 0,85012 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,854435 |
| GSM8K | Accuracy | 0,949204 |
| GSM8K | Flexible Extract | 0,949204 |
| GPQA Diamond | Accuracy | 0,69697 |
| GPQA Diamond | Zero-shot Accuracy | 0,69697 |
| MMLU-Pro | Accuracy | 0,764881 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 56.823.261.843 parametros totales, un checkpoint BF16 completo requiere del orden de 113 GB de VRAM, lo que exige multiples GPU. Las versiones cuantizadas (FP8, GGUF) reducen sustancialmente el requisito, pero no se detallan cifras concretas para este modelo.
- GPU recomendadas: no disponible. Por tamano, el checkpoint BF16 completo no cabe en una GPU consumer y requeriria configuraciones multi-GPU tipo A100/H100. Las cuantizaciones GGUF podrian permitir despliegue en GPUs consumer de gama alta, aunque el autor no publica cifras especificas para esta variante.
- Opciones de despliegue: vLLM (soportado explicitamente), proveedores de OpenRouter, GGUF (llama.cpp y similares), MLX. No requiere `trust_remote_code` ni codigo personalizado.
- Latencia y throughput: no disponible. El modelo soporta decodificacion especulativa mediante MTP, lo que puede mejorar el throughput, pero no se publican mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3 | 56,8B totales (MoE) | no disponible | Apache 2.0 | Fine-tune abliterado y unslop de Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | no disponible | Modelo base sin ablacion ni unslop |
| Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF | no disponible | no disponible | no disponible | Version v4 del mismo autor, orientada a GGUF y split CPU/GPU |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad; el rendimiento relativo no esta documentado.

## Limitaciones y advertencias

- El modelo es una version abliterada: se ha eliminado deliberadamente parte de los mecanismos de rechazo, por lo que puede producir respuestas que otros modelos alineados bloquearian. Esto implica un riesgo mayor de contenido inapropiado o danino y exige controles adicionales si se despliega en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual; como cualquier modelo de lenguaje, puede inventar datos, especialmente en dominios especializados.
- Idiomas: solo se declaran ingles, chino y ruso. El espanol no esta listado como idioma soportado, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- Los benchmarks declarados no estan verificados de forma independiente; conviene reproducirlos antes de tomar decisiones de produccion.
- El modelo es un fine-tune de terceros, no oficial de Qwen; el soporte y mantenimiento dependen del autor.
- El pipeline declarado es image-text-to-text, pero la model card y los benchmarks se centran en texto; la calidad multimodal no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Coleccion Tenet v3 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoria FP8 y abliteracion: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Variante v4 GGUF: https://huggingface.co/tenet-lab/Tenet-Qwen4-35B-A3B-Terse-Unslop-v4-GGUF
- Variante v4 Compact: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
