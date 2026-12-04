# hwaking/qwen2.5-7b-rag-v3-dpo-lora

## Resumen

`hwaking/qwen2.5-7b-rag-v3-dpo-lora` es un adaptador LoRA (PEFT) publicado por el usuario hwaking que se aplica sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Se trata de un ajuste fino orientado a generacion aumentada por recuperacion (RAG), entrenado sobre un dataset denominado `gtht_rag_dpo_v3` y afinado mediante DPO (Direct Preference Optimization) para alinear las respuestas del modelo con contexto recuperado. El repositorio contiene unicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que requiere cargar el base Qwen2.5-7B-Instruct para su uso.

El interes de esta publicacion es limitado pero practico: demuestra un flujo de trabajo reproducible con LLaMA-Factory para especializar un modelo instruct de 7B en tareas de respuesta fundamentada en documentos. No obstante, la model card es practicamente vacia (todos los campos marcados como "More information needed"), no se declaran idiomas y no se publican resultados de evaluacion, lo que reduce considerablemente su trazabilidad y su idoneidad para produccion sin una validacion propia.

La relevancia actual del modelo deriva de su base: Qwen2.5-7B-Instruct es un transformer denso de 7B parametros con 128K tokens de contexto nativo, soporte multilingue amplio y buen rendimiento en generacion y tool calling. El adaptador hereda esas capacidades y anade un sesgo hacia respuestas ancladas en contexto, aunque sin garantias documentadas sobre su magnitud o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en disco |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en FP16, BF16, GPTQ, AWQ o GGUF |
| Idiomas soportados | no disponible (el base Qwen2.5 soporta multiples idiomas, pero el adaptador no declara ninguno) |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y 7.000 millones de parametros. El ajuste se realiza con LLaMA-Factory y PEFT 0.18.1, aplicando Low-Rank Adaptation sobre las capas del modelo base. El entrenamiento usa DPO (se infiere del nombre del dataset `gtht_rag_dpo_v3` y del sufijo `dpo`), lo que implica optimizacion sobre pares de preferencia en lugar de simple modelado de lenguaje supervisado.

Los hiperparametros declarados son: learning rate 3e-6, batch efectivo de 8 (batch 1 con 8 pasos de acumulacion de gradiente), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10%, una sola epoca y semilla 42. El dataset de entrenamiento no se describe en la model card (no se indica numero de ejemplos, composicion ni proceso de anotacion), y no se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. El framework declarado incluye Transformers 4.57.1, PyTorch 2.14.1+cu130, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del base Qwen2.5-7B-Instruct.
- Respuesta fundamentada en contexto recuperado (RAG): el adaptador esta entrenado para condicionar la respuesta al material proporcionado en el prompt.
- Razonamiento multi-turno y seguimiento de instrucciones complejas, segun las capacidades del modelo base.
- Generacion de codigo y matematicas basicas, limitada por el tamano del base (7B).
- Soporte de tool calling / function calling heredado del base Qwen2.5-Instruct.
- Capacidades multilingues del base (chino, ingles y otros), aunque el adaptador no declara idiomas especificos.
- No se documenta modo thinking, vision ni audio en el adaptador.

## Casos de uso

- Asistente de documentacion interna: el adaptador puede integrarse en un pipeline RAG que recupere fragmentos de manuales o wikis corporativas y genere respuestas ancladas a esas fuentes, aprovechando el sesgo DPO hacia respuestas basadas en contexto.
- Atencion al cliente sobre base de conocimiento: combinado con un retriever vectorial, permite responder consultas frecuentes citando el articulo recuperado, con la ventana de contexto del base (hasta 128K tokens) para conversaciones largas.
- Resumen extractivo de contratos o informes: se le pasa el documento como contexto y se le pide un resumen con referencias a las clausulas, adecuado por el entrenamiento en grounding.
- Generacion de respuestas con citas en buscadores internos: util en entornos donde se exige trazabilidad de la fuente y el modelo debe abstenerse cuando el contexto no contiene la respuesta.
- Prototipado rapido de asistentes RAG: al ser un adaptador ligero (0,2 GB), se puede cargar y descargar en entornos de experimentacion sin mover el base completo.
- Evaluacion comparativa de estrategias DPO en RAG: sirve como referencia para investigadores que quieran reproducir el pipeline de LLaMA-Factory con hiperparametros documentados.
- Filtrado y reescritura de respuestas en pipelines de QA: el adaptador puede usarse como segunda etapa que reformula la salida de un retriever o de otro modelo para alinearla con el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara el nombre `rag-grounded-v3-dpo-lora` con una lista de resultados vacia, y la model card no incluye metricas de evaluacion (ni MMLU, ni HumanEval, ni metricas especificas de RAG como fidelidad o groundedness).

## Requisitos de hardware

- VRAM estimada para inferencia del base en BF16/FP16: en torno a 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; recomendable 24 GB o mas para contexto largo.
- VRAM con cuantizacion de 8 bits: aproximadamente 8-9 GB; con 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 4,5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia y contexto completo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con BF16 y en RTX 3060 12 GB / RTX 4060 Ti 16 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM o TGI (requieren fusionar el adaptador con el base o cargarlo como adaptador PEFT), llama.cpp/Ollama (previo merge y conversion a GGUF), Transformers + PEFT para prototipado.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwaking/qwen2.5-7b-rag-v3-dpo-lora | 7B (adaptador LoRA) | no declarado; base 131.072 | Adaptador DPO para RAG | other | Hugging Face, 25 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 131.072 | Instruct generalista | Apache 2.0 (Qwen2.5, salvo excepciones) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 131.072 | Instruct generalista | Llama 3.1 Community License | Hugging Face |

La comparativa es estructural: no existen metricas publicadas del adaptador que permitan comparar su rendimiento real frente a estos modelos en tareas RAG.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, composicion del dataset, idiomas ni evaluacion, lo que impide auditar sesgos o calidad.
- Riesgo de alucinacion: aunque el entrenamiento DPO busca anclar respuestas al contexto, no hay evidencia publicada de que reduzca la tasa de alucinacion frente al base.
- Licencia "other" sin terminos detallados: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor o asumir la licencia del base Qwen2.5 (Apache 2.0 con posibles excepciones).
- Idiomas no declarados: el adaptador puede degradar el rendimiento multilingue del base si el dataset DPO era mayoritariamente en un solo idioma (no confirmado).
- Sin benchmarks: no hay forma de verificar mejoras sobre el base en tareas RAG sin evaluacion propia.
- Requiere cargar el modelo base completo (7B): el adaptador no es autonomo y anade complejidad de despliegue (merge o carga como adaptador PEFT).
- Repositorio con muy poca traccion (25 descargas, 0 likes): sin senales de validacion por la comunidad.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwaking/qwen2.5-7b-rag-v3-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
