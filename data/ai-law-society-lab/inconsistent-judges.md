# ai-law-society-lab/inconsistent-judges

## Resumen

Inconsistent judges es un conjunto de dos adaptadores LoRA publicados por el laboratorio POLARIS (Princeton University) junto con MATS, asociados al paper "Aligning Judge Models to Be Logically Consistent Multi-Rule Interpreters". El problema que abordan es concreto: un modelo juez que evalua un conjunto completo de reglas puede emitir un veredicto global incoherente con los veredictos que da cuando evalua cada regla por separado. Los adaptadores se entrenan con GRPO para reducir esa inconsistencia entre el juicio sobre el ruleset completo y los juicios individuales regla a regla.

Se distribuyen dos adaptadores: uno para google/gemma-4-31b-it (checkpoint 600) y otro para Qwen/Qwen3-8B (checkpoint 300). El entrenamiento emplea LoRA de rango 32 y una variante de prompt forzado para GRPO descrita en el paper. No son modelos completos sino deltas PEFT que deben cargarse sobre el modelo base correspondiente, lo que condiciona tanto el despliegue como los requisitos de hardware.

La relevancia es de nicho pero clara para investigacion en alineamiento y evaluacion automatica: ofrece un artefacto reproducible para estudiar consistencia logica en modelos juez, con codigo asociado (ruleforge) y dataset publicado. No es un modelo de proposito general ni un modelo afinado para seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformers causales: Gemma-4-31B-it y Qwen3-8B |
| Parametros totales | no disponible (adaptadores LoRA rango 32; el modelo base Qwen3-8B tiene 8B y Gemma-4-31B-it 31B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la hereda del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el paper evalua los adaptadores fusionados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | adapter CC-BY-4.0 para Qwen3-8B (base Apache-2.0); para Gemma-4-31B-it, CC-BY-4.0 donde lo permitan los Gemma Terms of Use, con uso regido por dichos terminos y la Prohibited Use Policy |
| Formato de pesos | safetensors (adapter_model.safetensors), con adapter_config.json y trainer_state.json por subcarpeta |

## Arquitectura y entrenamiento

El artefacto no es un modelo base sino dos adaptadores LoRA de rango 32 entrenados mediante GRPO (Group Relative Policy Optimization) sobre los modelos Gemma-4-31B-it y Qwen3-8B. La innovacion metodologica del paper es el "Forced Prompt for GRPO" (Tabla 4, Apendice E), un esquema de prompting que estructura la recompensa en torno a la coherencia entre el juicio global sobre un ruleset y los juicios individuales por regla. El objetivo de entrenamiento penaliza la inconsistencia multi-regla, no la calidad per se de los veredictos.

Los checkpoints publicados son los que la herramienta `ruleforge grpo report saves` selecciona en su ejecucion: aquel con la menor inconsistencia de desarrollo (`m1`) sobre un conjunto de desarrollo de 300 escenarios (Apendice F.4). Para Gemma-4-31B-it es el step 600; para Qwen3-8B, el step 300. La evaluacion del paper se realizo fusionando los adaptadores en sus bases en fp32. El repositorio de codigo documenta el proceso de merge y evaluacion en `docs/training.md`.

## Capacidades

- Evaluacion de reglas y rulesets: el adaptador esta disenado para que un modelo juez emita juicios sobre un conjunto de reglas coherentes con sus juicios regla a regla.
- Razonamiento multi-regla: el entrenamiento con GRPO incide directamente en la consistencia entre evaluaciones agregadas y desagregadas.
- Juicio estructurado sobre escenarios legales o normativos (el dataset y el nombre del laboratorio apuntan a este dominio).
- Hereda las capacidades del modelo base: generacion de texto, razonamiento e instrucciones en el caso de Qwen3-8B y Gemma-4-31B-it.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card; depende del base).
- Soporte de agentes y multi-step reasoning: no disponible de forma especifica.
- Capacidades multilingues: no disponibles (no se documentan).
- Capacidades especiales: no se documenta modo thinking, vision ni audio; el adaptador modifica el comportamiento de juicio, no anade modalidades.

## Casos de uso

- Investigacion en consistencia de modelos juez: cargar el adaptador sobre Qwen3-8B o Gemma-4-31B-it y medir la tasa de incoherencia entre juicio global y juicios por regla antes y despues del entrenamiento, replicando las Figuras 5c y 12c del paper.
- Evaluacion de cumplimiento normativo automatico: usar el modelo como juez que verifica si una respuesta cumple un conjunto de politicas y comprobar que el veredicto agregado coincide con el analisis regla a regla, reduciendo veredictos contradictorios en auditorias.
- Benchmarking de pipelines de evaluacion LLM-as-a-judge: integrar el adaptador como juez de referencia en un harness de evaluacion para detectar inconsistencias sistematicas en otros modelos.
- Estudio de metodos de alineamiento con RL: emplear los adaptadores y el codigo ruleforge como linea base reproducible para comparar GRPO con otras tecnicas (DPO, RLHF) en tareas de consistencia logica.
- Analisis de sensibilidad de veredictos: cuantificar como cambia la distribucion de respuestas (si/no) de un juez tras el entrenamiento, usando los conteos de las Figuras 5c y 12c como referencia metodologica.
- Docencia e investigacion en IA y derecho: usar el par adaptador + dataset para experimentos controlados sobre interpretacion multi-regla en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las Figuras 5c y 12c y al Apendice F del paper para los conteos de juicios y a la metrica de inconsistencia de desarrollo (`m1`) sobre 300 escenarios, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el adaptador Qwen3-8B requiere cargar el base de 8B (en fp16, del orden de 16 GB de pesos) mas el delta LoRA; el adaptador Gemma-4-31B-it requiere el base de 31B (en fp16, del orden de 62 GB). La evaluacion del paper se hizo en fp32, lo que duplica esas cifras.
- GPU recomendadas: para Qwen3-8B, una RTX 4090 (24 GB) o A100 40 GB en fp16; para Gemma-4-31B-it, A100 80 GB o H100 en fp16, y multiples GPU en fp32.
- Cabe en consumer GPU: el adaptador Qwen3-8B si, en GPUs de 24 GB o mas en fp16; el de Gemma-4-31B-it no de forma holgada en consumer.
- Opciones de despliegue: transformers + peft (carga indicada en la model card); fusion con `ruleforge grpo merge` para servir el modelo resultante con vLLM, TGI o llama.cpp (la compatibilidad con GGUF no se documenta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inconsistent judges (Qwen3-8B) | 8B | no disponible | LoRA GRPO para consistencia multi-regla | CC-BY-4.0 (base Apache-2.0) | Hugging Face |
| Inconsistent judges (Gemma-4-31B-it) | 31B | no disponible | LoRA GRPO para consistencia multi-regla | CC-BY-4.0 + Gemma Terms | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| Gemma-4-31B-it (base) | 31B | no disponible | LLM generalista | Gemma Terms | Hugging Face |

No se dispone de datos de rendimiento comparado con otros adaptadores de consistencia de jueces en la informacion proporcionada.

## Limitaciones y advertencias

- No son modelos de proposito general ni estan afinados para seguridad: la model card indica explicitamente que no son modelos safety-tuned.
- El entrenamiento altera la frecuencia con la que se emite cada juicio; tras el entrenamiento, Qwen3-8B rara vez responde "no" a un ruleset completo (Apendice F.3), lo que puede sesgar los veredictos hacia la afirmacion.
- Uso previsto limitado a investigacion sobre consistencia en seguimiento de reglas; no se documenta su validez fuera de ese dominio.
- Licencia dual y restrictiva en el caso de Gemma: el uso esta sujeto a los Gemma Terms of Use y la Prohibited Use Policy, lo que condiciona el uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador; estos dependen del modelo base.
- Requiere cargar el modelo base por separado; el adaptador por si solo no es desplegable.
- No se documentan resultados de benchmarks ni cifras de latencia, lo que dificulta estimar su rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ai-law-society-lab/inconsistent-judges
- Dataset: https://huggingface.co/datasets/ai-law-society-lab/inconsistent-judges
- Paper (arXiv): https://arxiv.org/abs/2611.29975
- Web del proyecto: https://www.polarislab.org/inconsistent-judges/
- Codigo: https://github.com/princeton-polaris-lab/inconsistent-judges
- Terminos de Gemma: https://ai.google.dev/gemma/terms
