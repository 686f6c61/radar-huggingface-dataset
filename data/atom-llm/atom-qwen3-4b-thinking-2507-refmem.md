# atom-llm/atom-Qwen3-4B-Thinking-2507-refmem

## Resumen
atom-Qwen3-4B-Thinking-2507-refmem es un ajuste fino del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, desarrollado por el equipo atom-llm (Farid Adilazuarda, Piotr Nawrot y Edoardo M. Ponti). El modelo aplica aprendizaje por refuerzo con verificacion (RLVR) sobre prompts de hasta 160.000 tokens e incorpora una innovacion denominada refreshable memory (RefMem): la cache KV se trata como un estado aprendido cuyas entradas se vuelven a decidir en cada cruce de ventana, en lugar de almacenarse de forma estatica.

El objetivo es mejorar el rendimiento en tareas de contexto largo sin disparar el coste de memoria. Segun la model card, RefMem mantiene una precision media del 56,0 % frente al 56,8 % de la atencion completa, pero con un porcentaje de respuestas truncadas por limite de tokens del 0,6 % (frente al 0,3 % del modelo completo), lo que sugiere un uso mas eficiente del presupuesto de generacion en tareas de recuperacion y razonamiento sobre documentos extensos.

El modelo tiene 4.028.016.128 parametros (aproximadamente 4B), se distribuye bajo licencia Apache 2.0 y requiere el paquete `atom` de GitHub para su uso, ya que emplea codigo personalizado (`trust_remote_code=True`). Es relevante para desarrolladores que necesitan procesar documentos muy largos en hardware modesto y estan dispuestos a asumir la dependencia de una implementacion no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con memoria refrescable (RefMem) sobre la cache KV |
| Parametros totales | 4.028.016.128 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con prompts de hasta 160K tokens; contexto nativo de Qwen3-4B-Thinking-2507 no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Thinking-2507, un transformer decoder-only de la familia Qwen3 con modo de razonamiento (thinking). Sobre esa base, atom-llm aplica RLVR (aprendizaje por refuerzo con recompensas verificables) utilizando prompts de hasta 160.000 tokens. La innovacion principal es RefMem: la cache KV deja de ser un buffer pasivo y se convierte en un estado aprendido cuyas entradas se reevaluan y redeciden en cada cruce de ventana de contexto. Esto permite comprimir la memoria de forma adaptativa y mantener el rendimiento en tareas de contexto largo.

La model card reporta resultados con tres semillas y compara tres estrategias de memoria: atencion completa (Full), RefMem y DMS. RefMem obtiene una media de 56,0 % frente a 56,8 % de Full y 54,3 % de DMS, con un porcentaje de respuestas truncadas del 0,6 %. El entrenamiento se documenta en el paper "Training at Long Context via an Adaptive-Size Refreshable Memory" (arXiv:2612.10052). No se detalla en la informacion disponible la composicion exacta del dataset de RLVR ni si se aplicaron tecnicas adicionales como DPO.

## Capacidades
- Generacion de texto y razonamiento multi-paso en modo thinking (etiquetas think), heredado de Qwen3-4B-Thinking-2507.
- Procesamiento de contexto largo: entrenado con prompts de hasta 160K tokens y evaluado en tareas de recuperacion y comprension sobre documentos extensos.
- Memoria refrescable (RefMem): gestion adaptativa de la cache KV que reduce el coste de memoria en contextos largos.
- Razonamiento sobre documentos: evaluado en MRCR, LongBench v1 y v2, CorpusQA, DocMath y FRAMES.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; se heredaria del modelo base Qwen3, pero no se documenta en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).
- Integracion con SGLang v0.5.23 mediante el modulo `sglang_atom.serve` para servir el modelo con memoria comprimida y API compatible con OpenAI.

## Casos de uso
- Analisis de contratos y documentacion legal extensa: el modelo puede procesar prompts de hasta 160K tokens, lo que permite introducir contratos completos y formular preguntas de recuperacion (evaluado en CorpusQA y DocMath) sin fragmentar el documento.
- Revision de literatura cientifica: con contexto largo y razonamiento thinking, es adecuado para resumir y comparar multiples articulos en una sola pasada, usando la memoria refrescable para mantener el hilo entre secciones.
- Auditoria de codigo en repositorios grandes: aunque no se documenta tool calling, el contexto extendido permite cargar varios ficheros y razonar sobre dependencias; requiere validacion adicional en produccion.
- Asistente de investigacion sobre corpus documentales: combinado con SGLang y la API OpenAI-compatible, se puede desplegar como servicio interno que responde preguntas sobre un corpus fijo de gran tamano.
- Analisis financiero de informes anuales: DocMath es una de las tareas evaluadas; el modelo puede extraer y calcular metricas a partir de informes extensos en una sola ventana.
- Sistemas de preguntas y respuestas sobre knowledge bases largas: LongBench v1 QA y FRAMES son tareas directamente evaluadas, lo que respalda su uso en QA documental con contexto de decenas de miles de tokens.
- Prototipado de agentes con memoria persistente: la cache KV como estado aprendido facilita experimentar con agentes que mantienen contexto entre interacciones, aunque la madurez de la implementacion es limitada.

## Benchmarks y rendimiento
Resultados de la model card (precision en %, media de tres semillas; *Capped* es la proporcion de respuestas que alcanzaron el limite de tokens):

| Memoria | MRCR | LongBench v2 | CorpusQA | DocMath | FRAMES | LongBench v1 QA | Media | Capped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 49,3 | 44,7 | 57,0 | 62,6 | 65,6 | 61,4 | 56,8 | 0,3 |
| **RefMem** | **45,6** | **45,9** | **56,6** | **62,7** | **64,0** | **61,3** | **56,0** | **0,6** |
| DMS | 43,2 | 42,5 | 55,1 | 62,4 | 62,5 | 60,2 | 54,3 | 0,3 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este ajuste.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4B parametros x 2 bytes), mas cache KV y overhead; el repo ocupa 8,1 GB.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB (estimaciones teoricas, no confirmadas para este modelo).
- GPU recomendadas: A100 o H100 para contexto de 160K tokens con atencion completa; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero el contexto largo dependera de la gestion de memoria de RefMem.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para contextos moderados; para 160K tokens se recomienda memoria unificada o GPU de datacenter.
- Despliegue: transformers con `trust_remote_code=True` y el paquete `atom`; SGLang v0.5.23 mediante `sglang_atom.serve --arm mw` con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-Qwen3-4B-Thinking-2507-refmem | 4B | hasta 160K en entrenamiento | RefMem (cache KV refrescable) | Apache 2.0 | Hugging Face, requiere paquete `atom` |
| Qwen3-4B-Thinking-2507 (base) | 4B | contexto nativo de Qwen3 (no detallado aqui) | atencion completa estandar | Apache 2.0 | Hugging Face, transformers estandar |
| Modelos con memoria comprimida tipo DMS | no disponible | no disponible | compresion estatica | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (modelos de 4B con contexto largo y memoria comprimida) no esta disponible en la informacion proporcionada mas alla de la comparacion interna Full/RefMem/DMS de la model card.

## Limitaciones y advertencias
- Requiere codigo personalizado (`trust_remote_code=True`) y el paquete `atom` instalado desde GitHub; no funciona con un pipeline estandar de transformers sin esa dependencia.
- El soporte de serving esta limitado a SGLang v0.5.23 con el modulo `sglang_atom`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- RefMem obtiene una precision media ligeramente inferior a la atencion completa (56,0 % frente a 56,8 %) y un mayor porcentaje de respuestas truncadas (0,6 % frente a 0,3 %).
- Riesgo de alucinacion inherente a los modelos de 4B en tareas de razonamiento complejo; no se documentan evaluaciones de factualidad fuera de los benchmarks de contexto largo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian los del modelo base Qwen3.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue mas alla del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de codigo personalizado y de un paper reciente (2026) implica menor madurez y soporte que el modelo base.
- El modelo tiene pocas descargas (337) y un solo like en el momento de la ficha, lo que indica adopcion limitada y escasa validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/atom-llm/atom-Qwen3-4B-Thinking-2507-refmem
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper (PDF): https://github.com/atom-llm/atom/blob/main/paper.pdf
- Codigo: https://github.com/atom-llm/atom
- arXiv del paper: https://arxiv.org/abs/2612.10052
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
