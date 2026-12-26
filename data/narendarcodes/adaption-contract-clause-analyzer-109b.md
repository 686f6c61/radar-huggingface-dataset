# narendarcodes/adaption-contract-clause-analyzer-109b

## Resumen

Adaption Contract Clause Analyzer (109B LoRA) es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, un transformer MoE de 109.000 millones de parametros totales con 17.000 millones activos y 16 expertos. Lo publica el usuario narendarcodes en Hugging Face dentro del programa AutoScientist de Adaption Labs, con la etiqueta de hackathon, y esta especializado en tres tareas legales en ingles: clasificacion de clausulas contractuales en 41 categorias CUAD, determinacion de admisibilidad de testimonio de oido (hearsay) y entailment de estatutos fiscales del IRS frente a patrones de hechos.

El problema que aborda es la falta de fundamentacion de los LLM generales en tareas juridicas: el adaptador se entrena para razonar unicamente sobre el texto aportado, estructurar la respuesta segun la metodologia IRAC (Issue, Rule, Application, Conclusion) y emitir trazas de razonamiento delimitadas por etiquetas think antes de la respuesta final, sin citar jurisprudencia ni estatutos externos.

Es relevante como ejemplo de adaptacion parametro-eficiente de un MoE grande con un dataset pequeno y depurado (800 filas tras limpieza de 997), y porque documenta la mejora del adaptador frente al base en evaluacion de preferencia automatizada: 19% a 81% en el conjunto propio y 35% a 66% en categorias reservadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Llama 4 Scout, 16 expertos) con adaptador LoRA |
| Parametros totales | 109.000 millones (modelo base) |
| Parametros activos | 17.000 millones (16 expertos) |
| Longitud de contexto | no disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | 4-bit (bitsandbytes); adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 (adaptador); el modelo base tiene su propia licencia de Llama 4 |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |
| Libreria | peft (compatible con transformers) |
| Tamano del repo | 0,9 GB |
| Rango LoRA (r) / alpha | 64 / 128 |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, shared_expert.*, feed_forward.* |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128, dropout 0, montado sobre Llama 4 Scout 17B-16E Instruct, un transformer con mezcla de expertos de 109.000 millones de parametros totales y 17.000 millones activos. Los modulos objetivo del adaptador son las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), los expertos compartidos y las capas feed-forward, que es lo que permite adaptar tanto el mecanismo de atencion como el enrutado de expertos. El entrenamiento se realizo con SFT en la plataforma Adaption Labs AutoScientist, con 4 epocas, learning rate 5e-5, scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,02 y max grad norm 1,0.

El dataset de entrenamiento consta de 800 filas (depuradas desde 997) y procede de tres fuentes: unas 550 filas de `zenml/cuad-deepseek` para clasificacion de clausulas en 41 categorias CUAD, unas 125 de `nguha/legalbench` (hearsay) para admisibilidad de testimonio de oido y unas 125 de `nguha/legalbench` (sara_entailment) para entailment de estatutos fiscales. El pipeline aplico deduplicacion de prompts, desactivacion de reescritura de prompts para preservar definiciones estatutarias exactas y restricciones de blueprint que fuerzan razonamiento IRAC y grounding estricto en el contexto aportado. La calidad del dataset paso de grado B (9,0) a grado A (9,8), con percentil 78,4 segun la metrica interna de la plataforma.

## Capacidades

- Clasificacion de clausulas contractuales en 41 categorias CUAD (propiedad intelectual, no competencia, terminacion, indemnizacion, etc.).
- Determinacion de admisibilidad de testimonio de oido evaluando cada elemento de la definicion de hearsay.
- Entailment de estatutos fiscales del IRS frente a patrones de hechos del contribuyente.
- Razonamiento estructurado IRAC (Issue, Rule, Application, Conclusion) con trazas de pensamiento delimitadas por etiquetas think antes de la respuesta final.
- Grounding estricto: el modelo razona solo sobre el texto proporcionado y se le entrena para no citar casos ni estatutos externos.
- Generacion de texto conversacional en ingles (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Triaje de revision contractual: dada una clausula extraida de un contrato, el modelo la clasifica en una de las 41 categorias CUAD, lo que permite enrutar automaticamente las clausulas de riesgo (indemnizacion, no competencia, propiedad intelectual) a revisores humanos especializados.
- Extraccion de clausulas en pipelines de due diligence: integrar el adaptador en un pipeline que segmenta contratos PDF en parrafos y consulta al modelo por cada uno, generando un inventario categorizado de clausulas sin intervencion manual.
- Formacion y asistencia a abogados junior: el modelo muestra el razonamiento IRAC paso a paso y cita solo el texto aportado, lo que permite revisar la logica juridica antes de emitir una conclusion.
- Analisis de admisibilidad de pruebas testificales: dado un testimonio y las circunstancias de la declaracion, el modelo evalua cada elemento del concepto de hearsay para apoyar decisiones de admisibilidad.
- Evaluacion de posiciones fiscales contra estatutos del IRS: el modelo compara un patron de hechos del contribuyente con el texto de un estatuto y determina si lo respalda o lo contradice, elemento por elemento.
- Revision de contratos de proveedores en un flujo automatizado: clasificar clausulas de terminacion e indemnizacion y marcar las que difieren del contrato estandar de la empresa para revision humana.
- Generacion de borradores de memo juridico: usar las trazas think del modelo como material de partida para memos estructurados en formato IRAC, siempre con revision humana por la naturaleza del dominio.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Modelo base | Modelo adaptado | Ganador |
|---|---|---|---|
| En el dataset propio | 19% | 81% | Adaptado |
| En categorias reservadas (held-out) | 35% | 66% | Adaptado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion documentada se basa en preferencia automatizada sobre prompts legales reservados, segun la model card.

| Metrica de calidad del dataset | Antes | Despues | Cambio |
|---|---|---|---|
| Grado | B | A | Mejora |
| Puntuacion | 9,0 | 9,8 | +8,9% |
| Percentil | — | 78,4% | — |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,9 GB y se puede cargar sobre Llama 4 Scout 17B-16E, que con 109.000 millones de parametros totales requiere cuantizacion para caber en GPU de consumo.
- Con cuantizacion 4-bit (bitsandbytes, la referenciada en los tags), el modelo base necesita del orden de 55-60 GB de VRAM, por lo que no cabe en una GPU de consumo de 24 GB; se recomienda A100 80 GB, H100 80 GB o un par de GPUs de 48 GB.
- En configuracion FP8 o BF16 completa los requisitos suben a mas de 109 GB y 218 GB respectivamente, por lo que se necesitan nodos multi-GPU.
- Opciones de despliegue: transformers + peft (procedimiento documentado en la model card), vLLM y TGI para el modelo base con soporte de LoRA; llama.cpp y Ollama requieren conversion a GGUF del adaptador, cuya disponibilidad no esta documentada.
- Latencia y throughput: no disponibles (no se documentan en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Adaption Contract Clause Analyzer (este) | 109.000 M totales / 17.000 M activos (LoRA) | no disponible | CC-BY-4.0 (adaptador) | Clasificacion de clausulas CUAD, hearsay, entailment fiscal | Hugging Face (14 descargas) |
| Llama 4 Scout 17B-16E Instruct (base) | 109.000 M totales / 17.000 M activos | no disponible | Licencia Llama 4 | Uso generalista, sin especializacion legal | Hugging Face (Meta) |
| LLM generalista para tareas legales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con modelos legales especializados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; cualquier uso en castellano u otros idiomas no esta soportado.
- El modelo base tiene su propia licencia (Llama 4) y su uso comercial esta sujeto a las condiciones de Meta, con independencia de la licencia CC-BY-4.0 del adaptador.
- El dataset de entrenamiento es pequeno (800 filas) y proviene de tres fuentes con etiquetado automatizado o derivado de DeepSeek, con el riesgo de sesgo y errores de propagacion que ello conlleva.
- La evaluacion documentada es de preferencia automatizada sobre prompts reservados, no una validacion juridica independiente; los porcentajes (81% y 66%) no equivalen a precision en un despliegue real.
- Aunque el modelo se entrena para no fabricar citas, la generacion de texto juridico sigue expuesta a alucinacion y requiere revision por un profesional; no debe usarse como unico fundamento de decisiones legales.
- La longitud de contexto del modelo base no se documenta en la informacion proporcionada, por lo que hay que consultar la model card de Llama 4 Scout antes de disenar flujos con documentos largos.
- El adaptador esta vinculado a la version especifica del modelo base; cambios de version o cuantizaciones incompatibles pueden degradar su rendimiento.
- Los datos de evaluacion no especifican tamanos de muestra ni intervalos de confianza, lo que limita la interpretacion de las mejoras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/narendarcodes/adaption-contract-clause-analyzer-109b
- Dataset de entrenamiento: https://huggingface.co/datasets/narendarcodes/adaption-contract-clause-analyzer-dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Plataforma Adaption Labs AutoScientist: https://www.adaptionlabs.ai/
- Dataset fuente CUAD: https://huggingface.co/datasets/zenml/cuad-deepseek
- Dataset fuente LegalBench: https://huggingface.co/datasets/nguha/legalbench
