# ghostcitadel/evidence-reranker

## Resumen

EvidenceRank es un adaptador LoRA de reordenamiento (reranking) de evidencia desarrollado por Ghost Citadel, construido sobre el cross-encoder BAAI/bge-reranker-v2-m3. Su proposito es ordenar fragmentos candidatos recuperados por un sistema de busqueda segun su relevancia para una consulta, incorporando senales de procedencia (provenance) y razonamiento temporal en dominios sinteticos en ingles y sueco. El repositorio conserva dos artefactos de investigacion: el adaptador original y un candidato de protocolo v1.1.

Es relevante no por su rendimiento sino por su valor metodologico: la model card documenta de forma publica un resultado nulo, en el que el fine-tune v1.1 no supero al reranker base congelado, junto con las trazas de evaluacion, el dataset generador y correcciones de interpretacion. El autor declara explicitamente que no es un modelo de produccion ni un estimador calibrado de probabilidades.

El entrenamiento empleo 4.589.569 parametros entrenables (LoRA mas cabeza de scoring), 360 grupos de entrenamiento y 72 de desarrollo, con una longitud maxima de entrada de 384 tokens y un pico de memoria de 2.592 MiB en una NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en BGE-reranker-v2-m3 con adaptador LoRA y cabeza de scoring |
| Parametros totales | Adaptador: 4.589.569 parametros entrenables (los pesos base no se duplican en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens en entrenamiento (longitud maxima de entrada); contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (artefacto PEFT en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) y sueco (sv) |
| Licencia | Apache-2.0 (adaptador y codigo); datos de evaluacion CC BY 4.0 |
| Formato de pesos | safetensors (PEFT/LoRA); modelo base no incluido |

## Arquitectura y entrenamiento

Se trata de un cross-encoder de reordenamiento derivado de BAAI/bge-reranker-v2-m3 (revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`), al que se anaden adaptadores LoRA y una cabeza de scoring entrenable. El objetivo de entrenamiento es pairwise a nivel de grupo de consultas (query-group root-diverse) con un termino diferenciable de LambdaLoss nDCG. Se siguio un protocolo con dos tasas de aprendizaje candidatas, maximo de dos epocas y seleccion de checkpoint previa a ver los resultados independientes, con maxima longitud de entrada de 384, batch efectivo de 16 y autocast fp16. La epoca 1 seleccionada presento una perdida de entrenamiento de 0,07403.

Los datos son sinteticos: 360 grupos de entrenamiento y 72 de desarrollo, separados por entidad, incidente, linaje y parafraseo, con variantes emparejadas en ocho familias y entre 4 y 9 registros por caso. La evaluacion independiente consta de 24 casos. No se documenta RLHF ni DPO. Como innovacion destacable, el repositorio publica el historial exacto de entrenamiento, los hashes de desarrollo, la configuracion completa y una correccion de interpretacion (`interpretation_correction.json`) que enmienda un flag booleano erroneo (`candidate_preferred_on_dev=false`) sin alterar la evidencia original.

## Capacidades

- Reordenamiento de fragmentos candidatos en ingles y sueco mediante puntuaciones de ranking (logits brutos), no probabilidades calibradas.
- Modelado de procedencia (provenance) y razonamiento temporal sobre registros de evidencia, segun las etiquetas del autor.
- Recuperacion de evidencia obligatoria: el recall@50 del candidato sobre la raiz requerida fue de 1,0.
- Manejo de abstencion en casos sin fuente requerida (familias zero-required-source).
- Integracion como cross-encoder mediante sentence-transformers y PEFT.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision: es un modelo exclusivamente de ranking.

## Casos de uso

- Reproducibilidad de investigacion en recuperacion: ejecutar el ejemplo CPU publicado para verificar las puntuaciones del adaptador original y del candidato v1.1 con una tolerancia de 1e-5 en los logits brutos.
- Auditoria metodologica de fine-tuning: analizar las trazas de entrenamiento y el dataset para estudiar como la seleccion de checkpoint en desarrollo no se transfirio a la evaluacion independiente.
- Estudio de resultados nulos: usar el caso como referencia documentada de que un ajuste LoRA sobre un cross-encoder fuerte puede no aportar ganancias, evitando repetir el protocolo sin mejoras.
- Reordenamiento de evidencia en un sistema RAG sueco/ingles: aplicar el cross-encoder para reordenar los 4-9 fragmentos candidatos que devuelve un recuperador previo antes de la respuesta final.
- Evaluacion de metricas en corpus pequenos: emplear los casos sinteticos (24 casos) para ilustrar el problema de metricas como Coverage@5, cuyo valor aleatorio ya es 0,88 en ingles y 0,87 en sueco.
- Verificacion de pipelines de inferencia en CPU: usar el script y el JSON de salidas esperadas para comprobar reproducibilidad de revisiones PEFT en un entorno fijado con `requirements-v1_1.txt`.

## Benchmarks y rendimiento

Resultados publicados en la evaluacion independiente (24 casos sinteticos):

| Modelo | Idioma | Coverage@5 | nDCG@10 | Recall@5 | MRR |
|---|---|---:|---:|---:|---:|
| BGE congelado | Ingles | 0,9167 | 0,8808 | 0,9167 | 0,7333 |
| EvidenceRank v1.1 | Ingles | 0,9167 | 0,8808 | 0,9167 | 0,7333 |
| BGE congelado | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |
| EvidenceRank v1.1 | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |
| EvidenceRank original | Ingles | 0,8667 | 0,9560 | 0,8667 | 0,8333 |
| EvidenceRank original | Sueco | 0,9167 | 0,8620 | 0,9167 | 0,7000 |

Advertencias del propio autor: el orden aleatorio ya alcanza Coverage@5 de 0,88 (ingles) y 0,87 (sueco), y nDCG@10 de 0,66 y 0,67; MRR cuenta cuatro casos sin registro relevante como 0, por lo que su maximo posible es 0,8333. En desarrollo, el nDCG del checkpoint seleccionado fue 0,98733 frente a 0,97266 del congelado, pero la ganancia no se transfirio. No hay resultados en MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

## Requisitos de hardware

- Memoria de GPU para entrenamiento observada: 2.592 MiB de pico en una NVIDIA L4 con fp16 y longitud maxima 384.
- Inferencia con el modelo base BGE-reranker-v2-m3 mas adaptador: cabe en GPU de consumo (p. ej. RTX 3060/4060 de 8 GB o superiores); el ejemplo CPU se ejecuto sin GPU.
- GPU recomendadas: para entrenamiento, L4, A10, RTX 4090 o superiores segun el lote; para prototipos, CPU viable con 4 pares de ejemplo.
- Despliegue: carga via PEFT y sentence-transformers; el ejemplo CPU ejecuta el script `examples/cpu_v1_1.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un cross-encoder PEFT sin GGUF).
- Latencia y throughput: no disponibles; el autor solo publica la ejecucion de verificacion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (en/sv, nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvidenceRank v1.1 (este) | LoRA de 4,59 M sobre BGE | 384 en entrenamiento | 0,8808 / 0,8620 | Apache-2.0 | HF, repo de 0,3 GB |
| BGE-reranker-v2-m3 congelado | Modelo base (tamano no disponible) | No disponible | 0,8808 / 0,8620 | Apache-2.0 | HF |
| EvidenceRank original | LoRA sobre BGE | 384 en entrenamiento | 0,9560 / 0,8620 | Apache-2.0 | HF |

El adaptador v1.1 empata exactamente con el reranker base; el adaptador original supera al congelado solo en nDCG@10 en ingles, aunque el autor advierte de que las metricas pueden estar condicionadas por el tamano reducido del corpus.

## Limitaciones y advertencias

- No es un modelo de produccion: el autor exige aprobacion humana para cualquier decision posterior y lo califica como artefacto de investigacion.
- Rendimiento nulo documentado: el fine-tune v1.1 no mejoro al reranker congelado en ninguna metrica.
- Los logits brutos son puntuaciones de ranking, no probabilidades calibradas; no deben usarse como estimador de confianza.
- El corpus de evaluacion es de 24 casos sinteticos; no sostiene afirmaciones poblacionales ni de produccion.
- Metricas fragiles: Coverage@5 no discrimina (aleatorio 0,87-0,88) y MRR esta limitado a 0,8333 por los casos sin registro relevante.
- Restriccion de licencia: adaptador y codigo son Apache-2.0 y los datos de evaluacion CC BY 4.0; los pesos base pertenecen a BAAI y siguen su propia licencia Apache-2.0 (ver `NOTICE`).
- Nota metodologica: el informe bruto de entrenamiento contenia un flag booleano erroneo, corregido en el dataset; cualquier reuso debe consultar la correccion.
- Solo ingles y sueco: no hay evidencia de generalizacion a otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/evidence-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset, generador y trazas de evaluacion: https://huggingface.co/datasets/ghostcitadel/the-missing-evidence
- Paper LoRA (arXiv:2106.09685): https://arxiv.org/abs/2106.09685
- ML Intern (etiqueta "built with"): https://hf.co/chat?mode=ml-intern
