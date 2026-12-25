# Nanthasit/sakthai-context-7b-128k

## Resumen
SakThai Context 7B 128K es un repositorio de adaptación de contexto largo (receta YaRN a 128K) y scripts de ajuste sobre el checkpoint fusionado `Nanthasit/sakthai-context-7b-merged`, un modelo de 7.6B parámetros derivado de Qwen2.5-7B-Instruct mediante QLoRA y posterior fusión a pesos completos. Lo publica el autor independiente Nanthasit dentro de la familia "SakThai" (House of Sak), orientada a tool calling y function calling con salida estructurada basada en etiquetas tools y etiquetas function_call.

El modelo resuelve el ajuste fino de un modelo conversacional de 7B para agentes con llamadas a herramientas, manteniendo la posibilidad de ejecutarse en una única GPU T4 de gama gratuita en la nube (el checkpoint base ocupa unos 5,6 GB de VRAM en BF16). Su relevancia es práctica: es un caso de especialización de bajo coste sobre Qwen2.5-Instruct, con licencia Apache 2.0 y datasets propios de instrucciones combinadas, y con una receta abierta para extender la ventana de contexto de 32K a 128K mediante YaRN.

Es importante la advertencia explícita de la model card: este repositorio concreto (con el sufijo 128k) no aloja shards de pesos completos, sino la configuración YaRN de 128K y el script de adaptación; para ejecutar el modelo en producción hay que usar el checkpoint fusionado `Nanthasit/sakthai-context-7b-merged`, que sí incluye safetensors y GGUF. Todos los números citados por el autor (7,62B parámetros, ~5,6 GB de VRAM, 8/8 checks en T4) corresponden a ese checkpoint fusionado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2 / Qwen2.5), extensión de contexto por YaRN |
| Parámetros totales | 7,62B (~7.6B); el checkpoint base de Qwen2.5-7B-Instruct declara 7.6B |
| Parámetros activos | No aplica: no es un modelo MoE (no disponible como dato específico) |
| Longitud de contexto | 32K en el checkpoint fusionado; 128K declarado como objetivo de la receta YaRN de este repositorio |
| Tipos de cuantización | No disponible explícitamente en la información; el ecosistema Qwen2.5 admite GGUF (4/5/6/8 bits) y BF16/FP16. El GGUF mencionado está en el checkpoint fusionado |
| Idiomas soportados | `en` (inglés) según la metadata de Hugging Face |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (en `sakthai-context-7b-merged`); este repositorio 128k contiene configuración YaRN y script `yarn-128k-adapt.py`, sin shards de pesos |

## Arquitectura y entrenamiento
SakThai Context 7B parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención completa (GQA) y un tokenizer de Qwen2.5. Sobre esa base se aplicó un ajuste fino con QLoRA y se fusionaron los adaptadores resultantes en pesos completos (`sakthai-context-7b-merged`). El entrenamiento usa tres conjuntos de datos propios listados en la card: `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`; no se detalla número de tokens, composición exacta ni si se empleó RLHF o DPO más allá del ajuste supervisado de instrucciones indicado por la licencia `nanthasit/sakthai-combined-*`.

La innovación técnica destacable del repositorio 128k es la receta de escalado de contexto mediante YaRN (`yarn-128k-adapt.py`), que ajusta los factores de interpolación rotacional para llevarlo de 32K a 128K. La card indica además que está en progreso y que sus mediciones (8/8 checks del workbench, 7,62B parámetros y ~5,6 GB de VRAM en BF16) se tomaron sobre el modelo fusionado. El formato de tool calling está integrado en el prompt de sistema: el modelo recibe las firmas de las herramientas en el bloque etiquetas tools y responde con llamadas en etiquetas function_call.

## Capacidades
- Generación de texto conversacional multi-turno en inglés, con instrucciones y rol de asistente.
- Tool calling y function calling con formato estructurado mediante etiquetas tools y etiquetas function_call, tal y como se muestra en el widget de la model card.
- Comportamiento de agente y razonamiento en varios pasos, orientado a pipelines de llamadas a funciones.
- Ajuste específico para no invocar herramientas cuando no corresponde: el conjunto `sakthai-irrelevance-supplement` apunta a preguntas sin llamada, aunque no hay ejemplos numéricos verificados en esta ficha.
- Capacidades de razonamiento y código heredadas de la base Qwen2.5-7B-Instruct, no verificadas de forma específica en este repositorio.
- Modo de contexto largo hasta 128K con YaRN, sujeto a validación empírica en el checkpoint final.
- Capacidades multilingües limitadas: la metadata declara únicamente inglés.

## Casos de uso
- Asistentes de agentes con llamadas a herramientas: uso directo mediante el formato de etiquetas tools/function_call para orquestar APIs (por ejemplo, consultar clima, bases de datos o sistemas de tickets) en aplicaciones donde una T4 o una RTX con 8-12 GB de VRAM sea suficiente.
- Automatización de atención al cliente con flujo multi-turno: al soportar contexto de 32K en el modelo fusionado y 128K objetivo vía YaRN, puede manejar conversaciones largas e historiales extensos; el conjunto de no-llamada reduce el riesgo de invocar herramientas innecesarias.
- Integración en pipelines de automatización de operaciones: se puede desplegar como microservicio de function calling en un endpoint compatible con la librería transformers y usar respuestas estructuradas con etiquetas function_call para ejecutar acciones.
- Prototipado y evaluación en entornos de investigación con presupuesto de GPU muy reducido: el checkpoint fusionado cabe en una T4 (~5,6 GB en BF16) y existen pesos GGUF, lo que permite pruebas de calidad de tool calling en Hugging Face Spaces o notebooks gratuitas.
- Generación y revisión de código asistida por generación de texto: aprovechando la base Qwen2.5-7B-Instruct en tareas de programación de propósito general (no hay benchmarks de HumanEval publicados para esta variante).
- Extracción y normalización de datos estructurados desde texto: el patrón de llamada a funciones permite mapear texto a argumentos JSON siguiendo el esquema declarado en las herramientas.
- Evaluación comparativa de recetas de contexto largo: el repositorio 128k sirve como caso reproducible de adaptación YaRN de 32K a 128K sobre un 7B, útil para investigadores que quieran replicar o auditar el proceso.

## Benchmarks y rendimiento

| Benchmark | Modelo/evaluación | Resultado | Notas |
|---|---|---|---|
| Functional Workbench | SakThai Context 7B merged workbench (`eval/workbench-7b-2026-07-07.json`) | 8/8 checks passed | Ejecutado en Tesla T4 el 2026-07-07 sobre el checkpoint fusionado del que parte esta receta; verificado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, BFCL, etc.) en la información disponible. La model card menciona evaluaciones BFCL v3 Non-Live AST para otros modelos de la familia SakThai (3B, 1.5B, 0.5B), pero no para este 7B.

## Requisitos de hardware
- VRAM estimada: ~5,6 GB en BF16 para el checkpoint fusionado de 7,62B, según el autor; el repositorio 128k no contiene pesos, por lo que la cifra aplica al checkpoint base.
- GPU recomendadas: Tesla T4 (verificado con 8/8 checks), y cualquier GPU con al menos 8 GB de VRAM para BF16/FP16, o 4-6 GB con cuantización GGUF de 4 bits.
- Cabe en GPU de consumo: sí, con cuantización (RTX 3060/4060 de 8-12 GB) o en BF16 en GPUs de 12 GB o más; para contexto largo a 128K harán falta más GB para la caché KV.
- Opciones de despliegue: transformers (compatible con endpoints de Hugging Face), GGUF mediante llama.cpp u Ollama si se usan los pesos cuantizados del checkpoint fusionado; no se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El único dato de rendimiento es la ejecución de los 8 checks en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 7B 128K (este) | 7,62B | 32K (fusionado) / 128K objetivo YaRN | 8/8 checks en workbench propio (T4) | Apache 2.0 | Hugging Face, pesos en el repo fusionado |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32K nativo, con recetas de extensión | Benchmarks públicos extensos (no citados aquí) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B | no disponible en la información | BFCL v3 Non-Live AST: 86,5%; 78,8% en preguntas sin llamada | Apache 2.0 | Hugging Face, pesos completos y GGUF |
| Nanthasit/sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | BFCL v3 AST: 65,6%; 90,6% en selección bench-v2 | Apache 2.0 | Adaptador LoRA |

Dentro de la propia familia SakThai, el 3B fusionado v8.1 declara un 86,5% en BFCL v3 AST y es el "flagship" de tool calling según la card; el 7B es el modelo de mayor capacidad de razonamiento pero no tiene BFCL publicado en la información disponible. Para tareas de contexto largo, el 7B con la receta YaRN es la única variante de la familia con extensión a 128K anunciada.

## Limitaciones y advertencias
- Este repositorio concreto (7b-128k) no contiene shards de pesos completos; solo configuración YaRN y el script de adaptación. Para inferencia hay que usar `Nanthasit/sakthai-context-7b-merged`.
- La extensión a 128K está marcada como "in progress" en la model card; no hay validación pública de calidad de atención o degradación de rendimiento a 128K.
- Idioma: solo inglés declarado en la metadata; el uso en castellano u otros idiomas no está soportado oficialmente aunque la base Qwen2.5 tenga capacidades multilingües.
- Riesgo de alucinación y de llamadas a herramientas incorrectas: es un ajuste de 7B sin benchmarks generales publicados; conviene validar el formato de tool calling con el prompt de sistema exacto de la card.
- Sesgos: no hay análisis de sesgos publicado para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción; los resultados del workbench (8/8) son de un benchmark propio, no estandarizado.
- Los datos de cuantizaciones GGUF disponibles corresponden al repuesto fusionado, no a este repositorio.
- El ecosistema SakThai es de un único autor y tiene pocos likes y descargas relativamente bajas, por lo que la madurez de mantenimiento es limitada.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Checkpoint fusionado que sí contiene los pesos: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de referencia: arXiv:2412.15115 (Qwen2.5 Technical Report)
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Sitio House of Sak: https://house-of-sak.vercel.app
- Colección de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset combinado v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combinado v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de no-relevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Modelo 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 1.5B v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
