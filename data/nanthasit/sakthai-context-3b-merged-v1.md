# Nanthasit/sakthai-context-3b-merged-v1

## Resumen

SakThai-Context-3B-Merged-v1 es un modelo de 3.086 millones de parámetros derivado de Qwen/Qwen2.5-3B-Instruct mediante fine-tuning y posterior fusión (merge) en BF16, desarrollado por Nanthasit dentro de la iniciativa House of Sak. Está especializado en selección de herramientas (tool selection), function calling paralelo, ejecución agéntica multi-turno y abstención ante esquemas de herramientas irrelevantes, con soporte bilingüe inglés-thai.

El modelo se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (versión citada como v1.1.0 en la descripción y v1.4.0 en el aviso de actualización) y se publica como pesos fusionados independientes en safetensors (~6,17 GB), acompañado de un adaptador LoRA separado (Nanthasit/sakthai-context-3b-tools-sft-v1). Su relevancia radica en que ofrece capacidades de function calling de nivel BFCL v3 en un tamaño de 3B parámetros, lo que permite despliegues en GPU de gama media o consumer con latencia baja.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct; el autor no la declara) |
| Tipos de cuantizacion | BF16 publicado; no se declaran otras variantes (GGUF/INT8/INT4 no disponibles en el repo) |
| Idiomas soportados | Ingles (en) y thai (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged BF16, ~6,17 GB) |
| Libreria / pipeline | transformers, text-generation |
| Plantilla de chat | ChatML |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | Nanthasit/sakthai-cycle-suite-v1 |
| Adaptador LoRA asociado | Nanthasit/sakthai-context-3b-tools-sft-v1 |
| Descargas / likes | 195 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09B parámetros con atención causal estándar y plantilla ChatML. Sobre esa base se aplicó un fine-tuning supervisado (SFT) orientado a tool use, del que se derivó un adaptador LoRA (sakthai-context-3b-tools-sft-v1); el repositorio principal distribuye la versión fusionada (merged) en BF16, de modo que no requiere cargar el adaptador por separado.

El entrenamiento se realizó sobre Nanthasit/sakthai-cycle-suite-v1, descrito por el autor como un dataset "clean, leakage-free". No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card menciona que el dataset se actualizó a la versión v1.4.0, pero no detalla los cambios respecto a la versión usada en el entrenamiento.

## Capacidades

- Selección de herramientas (tool selection) en inglés y thai, con una precisión declarada del 89,0 % en sakthai-bench-v2.
- Function calling paralelo: selección de múltiples herramientas en una misma turno (78,0 % en el subconjunto Parallel de sakthai-bench-v2; 84,0 % en BFCL v3 Parallel).
- Ejecución agéntica multi-turno: 92,7 % de selección en el subconjunto Multi-Turn de sakthai-bench-v2.
- Abstención ante herramientas irrelevantes: 88,7 % cuando se proporcionan herramientas irrelevantes y 100 % cuando no se proporcionan herramientas (sakthai-bench-v2).
- Generación de argumentos para llamadas a funciones, con un 36,7 % de coincidencia estricta (strict argument match) y un 52,3 % de coincidencia parcial en sakthai-bench-v2.
- Generalización a herramientas no vistas en entrenamiento (held-out tools): 85,4 % de selección.
- Conversación multi-turno en formato ChatML.
- Capacidades bilingües inglés-thai.
- No se declaran capacidades de visión, audio, modo de razonamiento extendido (thinking) ni generación de código especializada más allá de lo heredado de Qwen2.5-3B-Instruct.

## Casos de uso

- Agentes de atención al cliente bilingües (inglés/thai): el modelo selecciona la herramienta adecuada (consulta de pedido, cambio de dirección, escalado a humano) en conversaciones multi-turno con un 92,7 % de acierto en selección multi-turno, lo que reduce la necesidad de reglas manuales de enrutamiento.
- Orquestación de function calling en asistentes de voz o chat: con un 89,0 % de selección global y un 88,7 % de abstención ante herramientas irrelevantes, es adecuado para entornos donde el catálogo de herramientas es amplio y cambiante y se requiere no invocar funciones cuando la petición no aplica.
- Ejecución paralela de herramientas en pipelines de automatización: el 78,0 % de selección en modo paralelo permite resolver peticiones compuestas (por ejemplo, "consulta el saldo y programa una transferencia") en una sola llamada al modelo.
- Enrutamiento de consultas en sistemas RAG o de soporte interno: el modelo puede decidir entre buscar en una base documental, consultar una API o responder directamente, gracias a la capacidad de abstención y a la generalización a herramientas no vistas (85,4 %).
- Despliegue en entornos con recursos limitados: al ser un modelo de 3,09B en BF16 (~6,17 GB), cabe en GPU consumer de 8-16 GB y permite servir function calling en local o en edge sin depender de APIs externas.
- Prototipado de agentes multi-paso en investigación: su licencia Apache 2.0 y su tamaño permiten iterar rápidamente sobre esquemas de herramientas y evaluar con BFCL v3 sin costes de licencia.
- Integración en pipelines de CI/CD para validación de esquemas de herramientas: el modelo puede usarse como generador de llamadas de prueba para verificar que los esquemas JSON de las APIs son consumibles por un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente).

**sakthai-bench-v2 (500 filas, multiset-selection-v2, BF16):**

| Metrica | Valor |
|---|---|
| Overall Tool Selection (accuracy) | 89,0 |
| Overall Strict Argument Match (exact match) | 36,7 |
| Partial Argument Match (accuracy) | 52,3 |
| Held-Out Tools Selection (accuracy) | 85,4 |
| Multi-Turn Selection (accuracy) | 92,7 |
| Simple Selection (accuracy) | 96,7 |
| Simple Strict Arguments (exact match) | 36,0 |
| Parallel Selection (accuracy) | 78,0 |
| Parallel Strict Arguments (exact match) | 37,3 |
| Irrelevance (Tools Provided) (accuracy) | 88,7 |
| Irrelevance (No Tools) (accuracy) | 100,0 |

**Berkeley Function Calling Leaderboard v3 (Non-Live AST + Irrelevance, 1.240 filas, BF16):**

| Metrica | Valor |
|---|---|
| Non-Live AST Macro-4 Selection (accuracy) | 89,8 |
| Non-Live AST Macro-4 AST (exact match) | 68,8 |
| BFCL v3 Overall Micro-5 Selection (accuracy) | 85,4 |
| BFCL v3 Overall Micro-5 AST (exact match) | 69,5 |
| BFCL v3 Simple Selection (accuracy) | 99,0 |
| BFCL v3 Simple AST (exact match) | 84,5 |
| BFCL v3 Multiple Selection (accuracy) | 98,0 |
| BFCL v3 Multiple AST (exact match) | 84,5 |
| BFCL v3 Parallel Selection (accuracy) | 84,0 |
| BFCL v3 Parallel AST (exact match) | 56,0 |
| BFCL v3 Parallel Multiple Selection (accuracy) | 78,0 |
| BFCL v3 Parallel Multiple AST (exact match) | 50,0 |
| BFCL v3 Irrelevance (accuracy) | 59,6 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16: ~6,2 GB solo para pesos; con overhead de activaciones y KV cache, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización INT8: ~3,5-4 GB; en INT4 (si se genera con herramientas externas): ~2-2,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más en BF16 con contexto corto; en 12-16 GB con margen amplio. En 6-8 GB conviene cuantizar.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF a partir del safetensors (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai-Context-3B-Merged-v1 | 3,09B | No disponible | Tool calling EN/TH, agéntico | Apache 2.0 | Hugging Face (195 descargas) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | No disponible en esta ficha | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-3b-tools-sft-v1 | 3,09B (LoRA) | No disponible | Adaptador LoRA de tool calling | Apache 2.0 | Hugging Face |
| Otros modelos de function calling de ~3B | No disponible | No disponible | Tool calling | No disponible | No disponible |

La comparación con alternativas de terceros de la misma categoría (por ejemplo, modelos de 3B especializados en function calling) no está disponible en la información proporcionada. Frente a su base Qwen2.5-3B-Instruct, el modelo declara mejoras específicas en selección de herramientas y abstención, aunque no se aportan métricas del modelo base en los mismos benchmarks para cuantificar la ganancia.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluación independiente.
- La coincidencia estricta de argumentos es baja (36,7 % global, 36,0 % en Simple, 37,3 % en Parallel en sakthai-bench-v2), lo que indica que la generación de parámetros exactos para las funciones es un punto débil y requiere validación en producción.
- La precisión de abstención ante irrelevancia en BFCL v3 es del 59,6 %, notablemente inferior a la obtenida en sakthai-bench-v2 (88,7 %), lo que sugiere sensibilidad al formato y al conjunto de evaluación.
- El rendimiento en Parallel Multiple AST de BFCL v3 cae al 50,0 %, por lo que las llamadas paralelas complejas con múltiples argumentos deben tratarse con cautela.
- Soporte lingüístico limitado a inglés y thai; no se declara cobertura de español ni de otros idiomas.
- La longitud de contexto no está documentada en la información disponible; no debe asumirse la de Qwen2.5-3B-Instruct sin verificación.
- Riesgo de alucinación en la generación de argumentos y en la selección de herramientas cuando el esquema es ambiguo; se recomienda validación estructural (JSON Schema) en producción.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribución correspondientes.
- El modelo se publica solo en BF16; no hay pesos cuantizados oficiales, por lo que el despliegue en entornos con poca VRAM requiere cuantización propia.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar de Qwen2.5-3B-Instruct, es razonable esperar los sesgos del modelo base, pero no hay datos al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Adaptador LoRA asociado: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- Repositorio GitHub: https://github.com/beer-sakthai
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
