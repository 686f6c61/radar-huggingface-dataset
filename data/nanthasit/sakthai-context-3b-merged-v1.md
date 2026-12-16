# Nanthasit/sakthai-context-3b-merged-v1

## Resumen

Sakthai Context 3B Tools SFT v1 (Merged BF16) es un ajuste fino (LoRA fusionado en BF16) de `Qwen/Qwen2.5-3B-Instruct`, desarrollado por el usuario Nanthasit. Su objetivo es especializar un modelo de 3.000 millones de parametros en seleccion de herramientas y generacion de llamadas a funciones (tool calling / function calling) dentro de conversaciones multi-turno, un escenario critico para agentes y pipelines de automatizacion.

El entrenamiento se realizo sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` (5.882 filas de entrenamiento y 529 de validacion, revision v1.1.0), compuesto por las tareas `agentic_tools` y `edge_function_calling` con negativos de irrelevancia ponderados x2. El checkpoint seleccionado es la epoca 1.49 (`checkpoint-549`), con `eval_loss = 0.2148`.

Su relevancia radica en que mejora de forma medible a su modelo base en seleccion de herramientas: en el benchmark oficial `sakthai-bench-v2` pasa del 78,8% al 89,0% de seleccion global, y en BFCL v3 no-live AST sube del 74,7% al 85,4% en seleccion (micro) sin degradar apenas la precision de argumentos. Es un modelo pequeno (3B) que puede desplegarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3B (segun el nombre del modelo y el modelo base; no se ha verificado el recuento de parametros) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos BF16 fusionados; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only denso de 3.000 millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 32, alpha 64, dropout 0,05, configuracion `all-linear` y tasa de aprendizaje 1e-4, con perdida calculada solo sobre los tokens del asistente (assistant-only loss). Los adaptadores se fusionaron en BF16 para producir los pesos finales publicados.

El dataset de entrenamiento, `Nanthasit/sakthai-cycle-suite-v1` (revision v1.1.0), combina las tareas `agentic_tools` y `edge_function_calling`, con negativos de irrelevancia ponderados x2, y un total de 5.882 filas de entrenamiento y 529 de validacion. El autor indica que el dataset excluye todos los prompts de `sakthai-bench-v2`, de modo que no hay contaminacion en la evaluacion. El renderizado de llamadas a herramientas sigue el formato ChatML `<tool_call>` de bench-v2. La curva de validacion reportada es: epoca 0,50 con `eval_loss` 0,3276; epoca 0,99 con 0,2300; y epoca 1,49 con 0,2148, checkpoint final seleccionado (`checkpoint-549`).

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Tool calling y function calling: seleccion de herramientas, generacion de argumentos y llamadas en paralelo.
- Manejo de conversaciones multi-turno con contexto de herramientas.
- Deteccion de irrelevancia: decidir no invocar herramientas cuando la consulta no lo requiere.
- Razonamiento de varios pasos orientado a agentes (segun el dataset de entrenamiento `agentic_tools`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes conversacionales con herramientas: el modelo decide que funcion invocar y genera los argumentos en formato ChatML, con buen rendimiento en escenarios simples (99,0% de seleccion en BFCL simple) y multi-turno (92,7% en bench-v2).
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de herramientas y sabe abstenerse de llamar a funciones cuando la consulta es irrelevante (88,7% en la categoria de irrelevancia de bench-v2).
- Orquestacion de llamadas en paralelo: en BFCL `parallel` sube del 49,5% al 84,0% de seleccion respecto al modelo base, lo que lo hace util para consultar varias APIs o fuentes de datos en una sola respuesta.
- Pipelines de automatizacion con function calling en produccion: puede integrarse en flujos donde el modelo recibe un esquema de herramientas y devuelve llamadas estructuradas, con un 85,4% de seleccion global en BFCL v3 no-live.
- Asistentes de desarrollo para invocar herramientas locales: util como capa de enrutamiento de comandos o APIs en entornos de desarrollo, dado su tamano de 3B y su licencia Apache 2.0.
- Clasificacion y enrutamiento de intenciones: la tarea de irrelevancia permite usar el modelo como filtro previo para decidir si una peticion debe pasar a un agente con herramientas o responderse directamente.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B en BF16 con licencia permisiva, puede ejecutarse en GPU de consumo para prototipos de agentes.

## Benchmarks y rendimiento

Resultados en `Nanthasit/sakthai-bench-v2` (500 filas, `multiset-selection-v2`, BF16):

| Modelo | Overall Sel | Overall Args / Strict | Partial Args | Held-Out Tools (41) | Multi-Turn (164) | Simple Sel / Args | Parallel Sel / Args | Irrel (Tools / No Tools) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 61,2% | 14,3% | 23,0% | 48,8% | 70,7% | 40,0% / 15,3% | 40,7% / 13,3% | 90,0% / 100,0% | 0 |
| sakthai-context-0.5b-merged-v4 | 83,2% | 29,3% | 43,0% | 82,9% | 89,6% | 88,7% / 26,7% | 67,3% / 32,0% | 88,0% / 100,0% | 0 |
| Qwen2.5-3B-Instruct | 78,8% | 24,7% | 36,5% | 90,2% | 87,2% | 80,0% / 22,0% | 64,7% / 27,3% | 84,7% / 100,0% | 0 |
| sakthai-context-3b-merged-v1 | 89,0% | 36,7% | 52,3% | 85,4% | 92,7% | 96,7% / 36,0% | 78,0% / 37,3% | 88,7% / 100,0% | 0 |

Resultados en BFCL v3 no-live AST + irrelevancia (1.240 filas, BF16):

| Categoria (n) | Qwen2.5-3B-Instruct (Sel / AST) | sakthai-context-3b-merged-v1 (Sel / AST) | Delta (Sel / AST) |
|---|---:|---:|---:|
| simple (400) | 86,0% / 80,8% | 99,0% / 84,5% | +13,0 pp / +3,7 pp |
| multiple (200) | 89,5% / 83,0% | 98,0% / 84,5% | +8,5 pp / +1,5 pp |
| parallel (200) | 49,5% / 43,5% | 84,0% / 56,0% | +34,5 pp / +12,5 pp |
| parallel_multiple (200) | 68,5% / 58,5% | 78,0% / 50,0% | +9,5 pp / -8,5 pp |
| Non-Live AST (macro 4) | 73,4% / 66,4% | 89,8% / 68,8% | +16,4 pp / +2,4 pp |
| irrelevance (240) | 69,6% / 69,6% | 59,6% / 59,6% | -10,0 pp |
| Overall (micro 5, n=1.240) | 74,7% / 69,3% | 85,4% / 69,5% | +10,7 pp / +0,2 pp |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6 GB de pesos mas memoria de activaciones y KV cache; el tamano del repo es de 6,2 GB. No se proporcionan cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos ~8-12 GB de VRAM para BF16; con cuantizacion (no publicada) cabria en GPU de consumo de 6-8 GB.
- GPU de consumo: si, cabe en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090 en BF16; en tarjetas de 8 GB seria necesario cuantizar, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seleccion de herramientas (bench-v2) | BFCL v3 Overall Sel | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v1 | 3B | No disponible | 89,0% | 85,4% | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible | 78,8% | 74,7% | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v4 | 0,5B | No disponible | 83,2% | No disponible | No disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | 61,2% | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en tool calling; su rendimiento en tareas generales de texto, codigo o matematicas no se ha evaluado en la informacion disponible y podria verse afectado por el ajuste fino.
- En BFCL v3 la categoria `irrelevance` empeora 10,0 puntos respecto al modelo base (59,6% frente a 69,6%), y `parallel_multiple` pierde 8,5 puntos en AST (50,0% frente a 58,5%). Son riesgos a tener en cuenta en produccion.
- En bench-v2 la precision estricta de argumentos es del 36,7%, muy por debajo de la seleccion (89,0%): los argumentos generados requieren validacion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y fue creado en diciembre de 2026; no hay validacion externa independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados por el autor; no se ha verificado de forma independiente.
- La longitud de contexto no se especifica en la ficha; no debe asumirse ningun valor concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Notebooks de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/tree/main/sakthai-3b-v1
- Resultados de evaluacion: https://huggingface.co/datasets/Nanthasit/eval_results
- Benchmark sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
