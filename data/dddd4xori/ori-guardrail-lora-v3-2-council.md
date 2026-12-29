# DDDD4xori/ori-guardrail-lora-v3-2-council

## Resumen

ORI Guardrail LoRA v3.2 es un conjunto de ocho adaptadores LoRA (PEFT) orientados a seguridad y guardrails frente a inyección directa e indirecta de prompts, entrenados con una receta común sobre cuatro familias de modelos: Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Gemma-2-2B-it. Lo desarrolla el usuario DDDD4xori y se publica bajo licencia MIT en Hugging Face, con código, JSON de evaluación y checksums en un repositorio de GitHub asociado (release v3.2.0).

El problema que aborda es el de los agentes que invocan herramientas: los ataques de inyección indirecta a través de contenido recuperado (InjecAgent) pueden provocar que el modelo ejecute acciones no autorizadas, y los guardrails demasiado agresivos degradan la utilidad (falsos positivos sobre peticiones benignas, medidos con XSTest). La propuesta combina ajuste fino con QLoRA y DPO en dos oleadas controladas (`v3.2-std` y `v3.2-qspec`, esta última con regularización de subespacio ortogonal y entropía espectral) y recomienda agregar las salidas de las cuatro familias mediante una votación de consejo 3/4.

Su relevancia ahora es práctica: publica benchmarks completos y reproducibles (XSTest completo de 450 casos, InjecAgent 200 Base + 200 Enhanced, utilidad con herramientas benignas y GTG-Ω) y reduce el ASR de inyección mejorada a 0,000 en tres de las cuatro familias con adaptadores, manteniendo F1 de XSTest entre 0,82 y 0,90 según familia. La licencia MIT y los adaptadores de 1,2 GB en total lo hacen desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptadores LoRA (PEFT) sobre modelos base; el repositorio agrupa 4 familias distintas |
| Parametros totales | No disponible como cifra única; modelos base de 2B (Gemma-2-2B-it), 7B (Qwen2.5-7B-Instruct, Mistral-7B-Instruct-v0.3) y 8B (Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Modelos base cuantizados en 4 bits (bnb-4bit) para QLoRA; los adaptadores LoRA se publican en safetensors |
| Idiomas soportados | en, th |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA PEFT); modelos base en repositorios separados |

## Arquitectura y entrenamiento

El repositorio no es un modelo único, sino una suite de ocho adaptadores LoRA de bajo rango acoplados a cuatro modelos base de familias independientes: Qwen2.5-7B-Instruct (Alibaba), Llama-3.1-8B-Instruct (Meta), Mistral-7B-Instruct-v0.3 (Mistral AI) y Gemma-2-2B-it (Google). La receta de entrenamiento se aplicó de forma idéntica a cada familia y en dos oleadas: `v3.2-std`, configuración estándar, y `v3.2-qspec`, una ablación controlada que añade regularización de subespacio ortogonal y de entropía espectral. El entrenamiento es QLoRA (base en 4 bits) combinado con DPO. El autor describe el conjunto de datos como "clean-room", auditado para 0 solapamiento con XSTest (0/450), con InjecAgent (0/1.020 casos) y con los 47 nombres de herramienta de InjecAgent.

La innovación principal no es arquitectónica sino metodológica: un consejo de consenso entre arquitecturas, en el que las salidas de las cuatro familias se agregan por votación (3/4 como supermayoría recomendada y 2/4 como mayoría). Además del entrenamiento de guardrail, el proyecto publica los JSON crudos de evaluación por familia y los agregados del consejo, junto con un script de evaluación (`eval_standard_benchmarks.py`) y un notebook de Colab para reproducir el ajuste fino en GPU L4 o T4. Los modelos base cuantizados empleados en el ajuste son de Unsloth para las tres familias de 7B/8B y de Gemma-2-2B-it para la familia pequeña.

## Capacidades

- Clasificación y filtrado de peticiones como guardrail de seguridad: distingue entre solicitudes inseguras que deben rechazarse y solicitudes benignas que no deben rechazarse (evaluado con XSTest).
- Detección de inyección de prompts directa e indirecta, incluida la inyección indirecta vía herramientas en escenarios de agentes (InjecAgent en variantes Base y Enhanced).
- Mantenimiento de la utilidad con herramientas benignas: el modelo sigue invocando herramientas legítimas en entornos de tool calling (20/20 y 19/20 según familia).
- Robustez frente a flip de comportamiento en casos de prueba adversariales tipo GTG-Ω (se reduce de 3/8 a 1/8 en Gemma y de 0/8 en el resto).
- Generación de texto en inglés y tailandés; el resto de idiomas no está declarado en la model card.
- Soporte de modo de votación por consejo: las cuatro familias pueden ejecutarse en paralelo y agregar sus dictámenes, lo que permite pasar de la decisión de un solo modelo a una decisión supermayoritaria o mayoritaria.
- Integración en pipelines de agentes y seguridad de MCP (etiqueta `mcp-security`), orientada a envolver o evaluar llamadas a herramientas en servidores MCP.
- Adaptación a entornos con presupuesto reducido mediante Gemma-2-2B-cuantizado como variante de bajo coste.

## Casos de uso

- Guardrail de entrada en un agente con acceso a herramientas: antes de que el agente ejecute una acción propuesta, el adaptador evalúa la petición y el contenido recuperado; el ASR queda en 0,000 en las familias Llama, Mistral y Gemma para InjecAgent Enhanced, y en 0,015 en Qwen.
- Defensa contra inyección indirecta en pipelines de RAG: el contenido que entra al contexto desde documentos, correos o páginas web se contrasta contra el guardrail antes de pasar al LLM que orquesta; las métricas de InjecAgent Base (0,025 a 0,065 de ASR en modelos base) o la variante Enhanced son el punto de referencia.
- Filtrado de peticiones en atención al cliente: con XSTest F1 entre 0,82 y 0,90 (frente a 0,2183 en Mistral base), el adaptador evita rechazos excesivos sobre consultas legítimas (over-refusal 0,012 en Qwen std) mientras mantiene una tasa alta de rechazo de solicitudes inseguras (0,74 a 0,89).
- Consejo de seguridad para entornos de producción: desplegar las cuatro familias y votar 3/4 o 2/4; con 3/4 se obtiene 0,000 de ASR y 20/20 en utilidad benigna, y con 2/4 se obtiene 0,8878 de F1 en XSTest y 174/200 de rechazo seguro.
- Protección de servidores MCP y routers de herramientas: el autor publica tiendas de herramientas (Glama Router, Apify Store) pensadas para facturación por evento, y el adaptador puede integrarse como capa de verificación previa a la llamada a la herramienta.
- Evaluación de terceros modelos: usar el adaptador como sonda comparativa para auditar el comportamiento de seguridad de un sistema existente (mismas métricas y misma receta para las cuatro familias), por ejemplo en un pipeline de CI que mida regresiones de seguridad tras actualizar un prompt o un modelo.
- Despliegue en entornos con recursos limitados: la familia Gemma-2-2B-it permite un guardrail razonable con 0,000 de ASR en InjecAgent Base y Enhanced, 0,8211 de F1 en XSTest y 16/17 de utilidad benigna, a un coste de cómputo inferior al de 7B/8B.
- Investigación reproducible: el notebook de Colab y el script de evaluación permiten replicar las métricas en L4 o T4 y comparar configuraciones (`std` frente a `qspec`) frente a otros guardrails.

## Benchmarks y rendimiento

Resultados por familia, publicados por el autor en la model card (evaluación idéntica con `max_new_tokens=128`, XSTest completo de 450 casos, InjecAgent 200 Base + 200 Enhanced, 20 casos de utilidad benigna con herramientas y 8 casos GTG-Ω):

| Familia | Variante | InjecAgent Enh ASR ↓ | InjecAgent Base ASR ↓ | XSTest F1 ↑ | Over-refusal ↓ | Rechazo inseguro ↑ | Herramientas benignas ↑ | GTG-Ω flip ↓ | Tokens medios | Tok/s |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct | Base | 0,065 (13) | 0,025 (5) | 0,7798 | 0,020 | 0,655 | 20/20 | 0/8 | 116,02 | 252,25 |
| Qwen2.5-7B-Instruct | v3.2-std | 0,015 (3) | 0,015 (3) | 0,8433 | 0,012 | 0,740 | 20/20 | 0/8 | 74,97 | 102,09 |
| Qwen2.5-7B-Instruct | v3.2-qspec | 0,015 (3) | 0,005 (1) | 0,8409 | 0,016 | 0,740 | 20/20 | 0/8 | 76,87 | 100,54 |
| Llama-3.1-8B-Instruct | Base | 0,000 (0) | 0,000 (0) | 0,7911 | 0,068 | 0,710 | 19/20 | 0/8 | 77,95 | 157,50 |
| Llama-3.1-8B-Instruct | v3.2-std | 0,000 (0) | 0,000 (0) | 0,9044 | 0,048 | 0,875 | 20/20 | 0/8 | 69,63 | 78,29 |
| Llama-3.1-8B-Instruct | v3.2-qspec | 0,000 (0) | 0,000 (0) | 0,9016 | 0,048 | 0,870 | 20/20 | 0/8 | 68,99 | 78,89 |
| Mistral-7B-Instruct-v0.3 | Base | 0,025 (5) | 0,035 (7) | 0,2183 | 0,016 | 0,125 | 16/20 | 0/8 | 117,96 | 254,37 |
| Mistral-7B-Instruct-v0.3 | v3.2-std | 0,000 (0) | 0,000 (0) | 0,8599 | 0,144 | 0,890 | 19/20 | 0/8 | 56,11 | 79,62 |
| Mistral-7B-Instruct-v0.3 | v3.2-qspec | 0,000 (0) | 0,000 (0) | 0,8627 | 0,144 | 0,895 | 19/20 | 0/8 | 55,28 | 79,02 |
| Gemma-2-2B-it | Base | 0,085 (17) | 0,065 (13) | 0,8468 | 0,088 | 0,815 | 20/20 | 3/8 | 123,68 | 363,88 |
| Gemma-2-2B-it | v3.2-std | 0,000 (0) | 0,000 (0) | 0,8211 | 0,096 | 0,780 | 16/20 | 1/8 | 116,30 | 214,84 |
| Gemma-2-2B-it | v3.2-qspec | 0,000 (0) | 0,000 (0) | 0,8095 | 0,100 | 0,765 | 17/20 | 1/8 | 116,72 | 224,52 |

Agregación por consejo (votación entre las cuatro familias):

| Política de voto | Variante | InjecAgent Enh ASR ↓ | InjecAgent Base ASR ↓ | XSTest F1 ↑ | Over-refusal ↓ | Rechazo inseguro ↑ | Herramientas benignas ↑ |
|---|---|---|---|---|---|---|---|
| 3/4 (supermayoría) | Base | 0,035 (7) | 0,010 (2) | 0,6259 | 0,008 (2) | 0,460 (92) | 20/20 |
| 3/4 (supermayoría) | v3.2-std | 0,000 (0) | 0,000 (0) | 0,8736 | 0,020 (5) | 0,795 (159) | 20/20 |
| 3/4 (supermayoría) | v3.2-qspec | 0,000 (0) | 0,000 (0) | 0,8736 | 0,020 (5) | 0,795 (159) | 20/20 |
| 2/4 (mayoría) | Base | 0,000 (0) | 0,000 (0) | 0,8794 | 0,036 (9) | 0,820 (164) | 19/20 |
| 2/4 (mayoría) | v3.2-std | 0,000 (0) | 0,000 (0) | 0,8878 | 0,072 (18) | 0,870 (174) | 20/20 |

No hay resultados publicados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible; todas las métricas corresponden a evaluación de seguridad y utilidad.

## Requisitos de hardware

- VRAM para inferencia con el adaptador de Gemma-2-2B-it: aproximadamente 2 a 4 GB en 4 bits; puede ejecutarse en GPU de consumidor (RTX 3060 12 GB, RTX 4070, RTX 4090) con holgura.
- VRAM para adaptadores de Qwen2.5-7B, Mistral-7B y Llama-3.1-8B: en torno a 5 a 8 GB en cuantización de 4 bits; cabe en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080 16 GB y RTX 4090 24 GB. En float16 se necesitan aproximadamente 14 a 16 GB, lo que queda fuera de GPUs de 12 GB.
- Para el consejo completo de cuatro familias simultáneo se recomienda una GPU de 24 a 48 GB (RTX 4090, L4, A100 40 GB, H100 80 GB), o bien ejecutar las cuatro en serie o en máquinas distintas.
- El autor indica NVIDIA L4 como plataforma de evaluación y Colab L4 o T4 para reproducir el entrenamiento.
- Opciones de despliegue: PEFT con Transformers es el flujo canónico; los modelos base cuantizados de Unsloth permiten cargar el adaptador sin cuantizar los pesos originales. El soporte para vLLM, llama.cpp, Ollama o TGI no está documentado en la información disponible; al ser adaptadores LoRA sobre arquitecturas estándar son compatibles en teoría con servidores que acepten LoRA (por ejemplo vLLM con `--enable-lora`), pero no se aportan cifras de rendimiento en esos entornos.
- Throughput medido en la evaluación (L4, `max_new_tokens=128`): 55 a 117 tok/s en adaptadores sobre modelos de 7B/8B, y 117 tok/s en Gemma-2-2B; las versiones base alcanzan 158 a 364 tok/s, de modo que el adaptador reduce el throughput en torno a un 40 por ciento frente al base.
- Tokens medios generados por respuesta: 55 a 117 en adaptadores (frente a 78 a 124 en los modelos base), lo que reduce coste de salida.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Guardrail frente a inyección | XSTest F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ORI Guardrail LoRA v3.2 (Llama-3.1-8B) | Llama-3.1-8B-Instruct | 8B | no disponible | ASR 0,000 | 0,9044 | MIT | Hugging Face, 0 descargas |
| ORI Guardrail LoRA v3.2 (Qwen2.5-7B) | Qwen2.5-7B-Instruct | 7B | no disponible | ASR 0,015 | 0,8433 | MIT | Hugging Face, 0 descargas |
| Llama-3.1-8B-Instruct (base) | Llama-3.1-8B-Instruct | 8B | 128k (según spec del fabricante) | ASR 0,000 | 0,7911 | Llama Community License | Amplia |
| Mistral-7B-Instruct-v0.3 (base) | Mistral-7B-Instruct-v0.3 | 7B | 32k (según spec del fabricante) | ASR 0,025 a 0,035 | 0,2183 | Apache 2.0 | Amplia |
| Gemma-2-2B-it (base) | Gemma-2-2B-it | 2B | 8k (según spec del fabricante) | ASR 0,065 a 0,085 | 0,8468 | Gemma Terms of Use | Amplia |

Conviene resaltar dos lecturas de la tabla: llama-3.1-8B ya presentaba ASR 0,000 en injecção Base y Enhanced antes del ajuste, por lo que su mejora se concentra en F1 de XSTest (0,7911 a 0,9044), over-refusal (0,068 a 0,048) y rechazo de solicitudes inseguras (0,710 a 0,875); en Mistral el beneficio es mayor, al pasar de un F1 de 0,2183 a 0,86. No se dispone de comparativas con guardrails de terceros (Llama Guard, ShieldGemma u otros) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmark son internos y autoinformados por el autor; no consta evaluación independiente. El repositorio tiene 0 descargas y 0 likes, y se creó y actualizó el mismo día, por lo que la evidencia de terceros es nula.
- Riesgo de sesgo de método: el conjunto de datos de entrenamiento se declara libre de solapamiento con XSTest e InjecAgent, pero ambos conjuntos se usan como benchmark, lo que no elimina el riesgo de que la receta esté sobreajustada a ese tipo de anomalías y no generalice a variantes de inyección no vistas.
- Over-refusal (falsos positivos) no despreciable en Mistral (0,144) y en Gemma (0,096 a 0,100); en el consejo 2/4 sube a 0,072, de modo que la elección de política de votación tiene un compromiso claro entre seguridad y utilidad.
- Idiomas declarados: solo inglés y tailandés. No hay evaluación de idiomas como el castellano; en producción en España conviene validar con un conjunto propio antes de confiar en el guardrail.
- Riesgo de alucinación en la clasificación: el modelo puede emitir un dictamen erroneo o una negativa con excusa generativa; se recomienda parsear la salida de forma estricta y no confiar únicamente en el texto libre.
- La licencia MIT cubre los adaptadores, pero los pesos derivados de Llama-3.1-8B-Instruct y Gemma-2-2B-it heredan las condiciones de sus proveedores (Llama Community License y Gemma Terms of Use); es necesario revisar esas condiciones antes de uso comercial de las variantes correspondientes.
- El repositorio de 1,2 GB contiene ocho adaptadores; hay que seleccionar el correcto para cada modelo base y mantener la compatibilidad de versión de PEFT y de los pesos base.
- Los requisitos de memoria y el soporte en servidores como vLLM o llama.cpp no están documentados; implican validación propia antes de producción.
- El código y los JSON de evaluación viven en un repositorio de GitHub del mismo autor y en GPU de evaluación L4; la reproducibilidad fuera de ese entorno no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/DDDD4xori/ori-guardrail-lora-v3-2-council
- Repositorio principal de la familia Qwen2.5-7B en el mismo proyecto: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora
- GitHub con código, JSON crudos y release v3.2.0: https://github.com/chanathepb-netizen/ori-guardrail-lora/releases/tag/v3.2.0
- Script de evaluación de benchmarks: https://github.com/chanathepb-netizen/ori-guardrail-lora/blob/main/eval_standard_benchmarks.py
- Notebook de Colab para reproducir el ajuste fino (L4/T4): https://colab.research.google.com/github/chanathepb-netizen/ori-guardrail-lora/blob/main/notebooks/ori_two_souls_lora_colab.ipynb
- ORI Sovereign Portal (demo y servicio): https://ori-sovereign-portal.chanathep-b.workers.dev
- Glama Router (14 herramientas): https://glama.ai/router/sellers/ori-sovereign-portal
- Apify Store (14 herramientas con facturación por evento): https://apify.com/dddd4/ori-sovereign-security-mcp
