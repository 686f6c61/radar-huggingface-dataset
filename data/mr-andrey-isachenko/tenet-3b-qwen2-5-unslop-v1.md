# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen
Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-3B-Instruct publicado por el usuario mr-andrey-isachenko dentro de su familia "Tenet". El modelo conserva la arquitectura transformer densa del Qwen2.5-3B original (3.085.938.688 parametros) y se distribuye bajo licencia Apache-2.0, con pesos en safetensors y cuantizaciones GGUF en un repositorio complementario.

El ajuste se orienta a tres objetivos declarados por el autor: reducir el "slop" (estilo generico y de relleno) y las tasas de rechazo en escritura creativa, mejorar el seguimiento de instrucciones y reforzar el uso de herramientas y flujos agenticos mediante tecnicas de RL (GRPO) sobre datasets propios como Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

Su relevancia practica radica en que ofrece un modelo de 3B parametros ejecutable en GPU de consumo (4-8 GB en cuantizacion de 4 bits) con soporte declarado de tool calling, codigo y despliegue en vLLM, llama.cpp, Ollama y LM Studio, lo que lo hace util para prototipado local y pipelines ligeros. No obstante, los benchmarks publicados por el autor muestran resultados muy irregulares (por ejemplo, 0% de acierto estricto en GSM8K), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), derivado de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32K tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repo complementario; safetensors en el repo principal; etiqueta fp8 |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso con atencion causal estandar y 3.085.938.688 parametros. No se introduce ningun cambio arquitectonico declarado: el trabajo del autor se centra en el post-entrenamiento. La model card menciona el uso de GRPO (Group Relative Policy Optimization) junto con datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, orientados respectivamente a contraste de respuestas, evaluacion de estilo "unslop" y refuerzo de tareas SQL/incidentes.

El autor denomina "Lancet" a su metodologia de proyeccion/ablacion de subespacios y advierte que cuantizadores genericos de terceros pueden degradar la ortogonalidad de esos subespacios, recomendando sus GGUF "CKA-protected". No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases adicionales de SFT o DPO. Tampoco se documenta el uso de decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades
- Generacion de texto conversacional en ingles, chino y ruso.
- Seguimiento de instrucciones (IFEval reportado por el autor: 0,60 de precision estricta a nivel de prompt y 0,667 a nivel de instruccion).
- Tool calling y function calling, segun las etiquetas del repositorio (tool-use, agentic).
- Razonamiento multi-paso y flujos agenticos declarados por el autor.
- Generacion de codigo (etiqueta coding), sin benchmarks publicados que lo respalden.
- Escritura creativa con reduccion declarada de "slop" y rechazos (tasa 0,0 en EQ-Bench Creative Writing & Slop segun el autor).
- Capacidades matematicas muy limitadas segun los propios datos del autor (GSM8K: 0% de acierto estricto, 45% de extraccion flexible).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistente conversacional local en GPU de consumo: con 3B parametros y cuantizacion Q4_K_M cabe en tarjetas de 4-8 GB, permitiendo desplegar un chatbot multilingue (en/zh/ru) en estaciones de trabajo sin GPU de datacenter.
- Prototipado de agentes con tool calling: las etiquetas agentic y tool-use indican soporte para invocar funciones; es adecuado para validar disenos de agentes en local antes de escalar a modelos mayores.
- Generacion de texto creativo con estilo controlado: el ajuste "Unslop" busca reducir muletillas y rechazos, util para borradores de marketing, ficcion o guiones donde se quiere evitar el tono generico de modelos base.
- Tareas de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y analisis de incidentes; puede emplearse como asistente de consultas en herramientas internas.
- Evaluacion comparativa de tecnicas de post-entrenamiento: investigadores pueden usar este modelo como referencia para estudiar el efecto de GRPO y ablaciones de subespacios frente al Qwen2.5-3B-Instruct original.
- Despliegue en entornos air-gapped o edge: al distribuirse en GGUF y con licencia Apache-2.0, es apto para ejecucion offline con llama.cpp u Ollama en equipos sin conectividad.
- Generacion de codigo asistida en IDE local: aunque no hay benchmarks de codigo, el modelo puede integrarse en extensiones ligeras para autocompletado o explicacion de fragmentos en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, fuente "Tenet OpenEvals (vLLM)"):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El autor tambien cita un resultado en "Model Fight — Card 16 (2026-11-20) Minors Division Champion" con 90 HP y 22/22 artefactos clasificables, pero se trata de una evaluacion de terceros no estandarizada y no verificada. No hay datos publicados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16/BF16 (3.085 M de parametros); en torno a 2-3 GB con cuantizacion Q4_K_M y 3,5-4,5 GB con Q8_0.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para pesos completos; RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB con cuantizacion de 4 bits (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB); en Mac con Apple Silicon de 8 GB o mas mediante GGUF.
- Opciones de despliegue: vLLM (usado por el autor para sus evaluaciones), llama.cpp, Ollama, LM Studio, transformers y text-generation-inference (etiqueta del repo). El autor distribuye GGUF oficiales en el repositorio Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09B | no disponible | IFEval 0,60 estricto; GSM8K 0% estricto | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | hasta 32K (segun documentacion del base) | Referencia estandar de la familia Qwen2.5-3B | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128K | Menor capacidad general por tamano | Llama 3.2 Community License | Hugging Face |
| Gemma-3-4B | ~4B | 128K | Buen rendimiento general en su rango | Gemma Terms of Use | Hugging Face |

Nota: los datos de contexto y rendimiento de los modelos comparables no provienen de la informacion proporcionada en esta ficha, salvo el tamano del base Qwen2.5-3B-Instruct; se incluyen como referencia de categoria y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias
- Rendimiento matematico nulo en GSM8K segun los propios datos del autor (0% de acierto estricto), lo que desaconseja su uso en tareas cuantitativas.
- Los benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente estandar.
- Solo se declaran tres idiomas (en, zh, ru); el espanol no figura entre los idiomas soportados, por lo que la calidad en castellano no esta garantizada.
- La cuantizacion con herramientas genericas de terceros puede degradar el comportamiento segun el autor, que recomienda usar sus GGUF "CKA-protected".
- El modelo base Qwen2.5-3B-Instruct tiene sesgos conocidos de su corpus de entrenamiento; el fine-tune no documenta mitigaciones de sesgo.
- Riesgo de alucinacion inherente a un modelo de 3B parametros; no se aportan datos de calibracion ni de tasa de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor ofrece un "AppSec Pro Pack" de pago y servicios B2B que no forman parte del modelo; conviene revisar terminos adicionales del ecosistema Tenet.
- La model card incluye afirmaciones de marketing (campeonatos en "Model Fight", creditos gratuitos, auditorias) que no constituyen evidencia tecnica verificable.
- No se documenta la longitud de contexto efectiva del fine-tune; asumir la del modelo base sin verificacion puede provocar degradacion en prompts largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Coleccion Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Discusion con resultados de terceros: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1/discussions/1
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
