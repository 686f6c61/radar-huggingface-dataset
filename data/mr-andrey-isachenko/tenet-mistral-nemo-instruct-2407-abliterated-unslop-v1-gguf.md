# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF oficial del ajuste fino Tenet-12B-Nemo-Unslop-v1, desarrollado por mr-andrey-isachenko sobre `mistralai/Mistral-Nemo-Instruct-2407`. El objetivo del ajuste es quirurgico: reducir el comportamiento de rechazo ("de-refusal") y el estilo de respuesta generico y formulaico ("de-slop") del modelo base, preservando sus capacidades conversacionales, de codigo y de uso de herramientas. El autor denomina a su pipeline de ajuste "Lancet".

El modelo conserva la arquitectura y el tamano del Nemo original (12.247.782.400 parametros), por lo que mantiene su ventana de contexto nativa y su tokenizador multilingue. La aportacion diferencial de esta publicacion es el proceso de cuantizacion: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta de precision mixta "CKA-protected" que pretende preservar la geometria de representaciones internas (CKA, Centered Kernel Alignment) y minimizar la degradacion respecto al checkpoint FP8 padre.

El modelo es relevante para quienes despliegan LLMs en local con llama.cpp, Ollama, LM Studio o Jan y necesitan un asistente con menos negativas y menos muletillas, manteniendo licencia Apache-2.0 y un tamano manejable en GPU de consumo. Las cifras de rendimiento publicadas proceden de evaluaciones del propio autor (Tenet OpenEvals sobre vLLM) y no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF con receta de precision mixta CKA-protected (escalera de cuantizaciones; Q4_K_M mencionado explicitamente) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint padre) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Nemo-Instruct-2407: un transformer decoder-only de aproximadamente 12.200 millones de parametros, sin mezcla de expertos. Sobre ese checkpoint, el autor aplica su pipeline "Lancet" de ajuste fino orientado a dos objetivos: eliminar rechazos innecesarios (abliteracion quirurgica) y eliminar el estilo de respuesta "slop" (formulaico, repetitivo, con exceso de disclaimers). La model card menciona tres datasets propios: `Tenet-Contrast-TriAnchor` (contraste), `Tenet-Unslop-Arena-Bench` (evaluacion de estilo) y `Tenet-Incident-SQL-RLVR` (refuerzo con verificacion para SQL). No se detalla el volumen de tokens ni la composicion exacta del corpus de entrenamiento.

La innovacion tecnica declarada esta en la cuantizacion: la receta "CKA-protected" de precision mixta busca preservar la estructura representacional del checkpoint FP8 padre, midiendo la similitud de activaciones mediante CKA y asignando precision de forma no uniforme por capa. El autor afirma que la escalera de cuantizaciones mantiene las puntuaciones de evaluacion dentro del ruido de medida respecto al FP8. No se documenta en la informacion disponible el uso de RLHF/DPO clasico ni de decodificacion especulativa; el dataset RLVR sugiere refuerzo con recompensa verificable en dominios concretos.

## Capacidades

- Generacion de texto conversacional multi-turno, con estilo menos evasivo que el modelo base.
- Generacion de codigo y tareas de tipo agentic, segun los tags de la model card (`coding`, `agentic`).
- Uso de herramientas y function calling (`tool-use` en los tags).
- Razonamiento matematico basico: GSM8K con resultados declarados (ver seccion de benchmarks).
- Capacidades multilingues en ingles, chino y ruso (idiomas declarados).
- Control de estilo "anti-slop": la model card reporta tasa de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio/Jan.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia conversacional local: desplegado con Ollama o LM Studio en una estacion de trabajo, sirve como asistente de proposito general con menos negativas a peticiones legitimas, gracias al ajuste de de-refusal.
- Generacion de codigo en pipelines de desarrollo: los tags `coding` y `tool-use` permiten integrarlo en editores o agentes que invocan funciones, con cuantizacion Q4_K_M para caber en GPU de consumo.
- Agentes automatizados de varios pasos: su soporte de tool calling y su formato GGUF compatible con llama.cpp lo hacen apto para orquestadores ligeros en local o en servidores modestos.
- Atencion al cliente y chatbots de dominio: el ajuste reduce respuestas formulaicas y disclaimers, lo que produce conversaciones mas naturales; el multilingue en/zh/ru cubre mercados de habla inglesa, china y rusa.
- Generacion de contenido creativo: la tasa declarada de slop y rechazo de 0,0 en EQ-Bench indica utilidad para redaccion y ficcion donde el modelo base tenderia a respuestas genericas.
- Procesamiento de SQL e incidentes tecnicos: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico para consultas SQL y analisis de incidentes, aprovechable en herramientas internas de operaciones.
- Evaluacion y experimentacion en investigacion: sirve como caso de estudio de cuantizacion CKA-protected y de tecnicas de abliteracion, con DOI de informe de sistemas para citacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Comparativa de tres brazos publicada en la model card (base, abliteracion ingenua y Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta vs base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,60 | 0,55 | +0,03 | -0,05 |
| IFEval (inst strict) | 0,63 | 0,68 | 0,65 | +0,02 | -0,03 |
| GSM8K CoT (strict) | 0,28 | 0,38 | 0,35 | +0,07 | -0,03 |
| GSM8K CoT (flexible) | 0,72 | no disponible en el extracto | no disponible en el extracto | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, alrededor de 7-8 GB de pesos mas overhead de contexto; en Q8_0, en torno a 13 GB; en FP16, aproximadamente 24,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q8_0; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con cuantizaciones Q4 y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y servidores compatibles con endpoints; el autor evalua con vLLM sobre el checkpoint padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Unslop-v1 (este) | 12,25 B | no disponible | Apache-2.0 | De-refusal y de-slop sobre Nemo | GGUF en HF |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25 B | no disponible | Apache-2.0 | Instruct generalista | Safetensors y GGUF de terceros |
| Abliteracion ingenua de Nemo | 12,25 B | no disponible | Apache-2.0 | Eliminacion de rechazo sin control de calidad | Comunidad |
| Mistral-7B-Instruct-v0.3 | 7,25 B | no disponible | Apache-2.0 | Instruct generalista, menor tamano | Safetensors y GGUF |

La ventaja declarada de Tenet frente a la abliteracion ingenua es un mejor equilibrio: gana capacidad de respuesta sin rechazo pero pierde menos precision en IFEval y GSM8K que la variante ingenua, que obtiene mas instruccion estricta a costa de mayor degradacion en otras areas. Frente al Nemo base, mejora ligeramente en las tres metricas reportadas.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La abliteracion puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; requiere filtros de seguridad propios en produccion.
- El ajuste anti-slop puede reducir la verbosidad de forma excesiva en tareas que requieren explicaciones detalladas o disclaimers regulatorios.
- Idiomas declarados limitados a en, zh y ru; el rendimiento en castellano no esta documentado.
- No se especifica la longitud de contexto efectiva ni el volumen de datos de entrenamiento, lo que dificulta estimar el riesgo de olvido catastrofico.
- La licencia Apache-2.0 permite uso comercial, pero la model card incluye enlaces a productos de pago del autor que no afectan a la licencia del modelo.
- El proceso de cuantizacion CKA-protected no esta descrito con detalle suficiente para reproducirlo de forma independiente en la informacion disponible.
- Riesgo de alucinacion inherente a un modelo de 12 B; el GSM8K strict de 0,35 indica fiabilidad matematica limitada en respuestas exactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de evaluacion de estilo: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset SQL RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
