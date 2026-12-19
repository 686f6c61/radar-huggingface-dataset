# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen

SakThai Context 3B Tools SFT v1 es un adaptador LoRA (PEFT) desarrollado por Nanthasit sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su objetivo es especializar un modelo de 3.000 millones de parámetros en la selección y ejecución de llamadas a funciones (function calling) en entornos bilingües inglés-tailandés, incluyendo orquestación multi-turno, invocación paralela de herramientas y abstención ante consultas irrelevantes. El adaptador ocupa aproximadamente 240 MB en formato safetensors y se distribuye con licencia Apache 2.0.

La relevancia de este modelo radica en que demuestra que un adaptador LoRA de rango 32 puede mejorar de forma sustancial el rendimiento en tool calling de un modelo pequeño: según los datos del autor, la selección de herramientas en el benchmark interno sakthai-bench-v2 pasa del 78,8 % al 89,0 %, y en el benchmark externo BFCL v3 (Non-Live AST) del 73,4 % al 89,8 %. Está pensado para despliegues con recursos limitados que necesiten agentes conversacionales con soporte de herramientas en tailandés e inglés.

El adaptador se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 con pérdida únicamente sobre las respuestas del asistente y con un peso doble en ejemplos negativos de irrelevancia. El autor publica además una versión fusionada en BF16 (Nanthasit/sakthai-context-3b-merged-v1) para servir sin cargador PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA PEFT (r=32, alpha=64, modulos all-linear) |
| Parametros totales | ~3.000 millones en el modelo base; adaptador LoRA de ~240 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | BF16 para el adaptador; el modelo base admite cuantizacion GGUF/AWQ/GPTQ segun el ecosistema de Qwen2.5 |
| Idiomas soportados | Ingles y tailandes (en, th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, ~240 MB); existe version fusionada en BF16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todos los módulos lineales de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (versión 1.1.0 en el momento del entrenamiento; el autor indica que el dataset ha sido actualizado a v1.4.0). La pérdida se calculó únicamente sobre los turnos del asistente y se aplicó un peso doble a los ejemplos negativos de irrelevancia, lo que explica el 100 % de acierto en la métrica "Irrelevance (No Tools)" del benchmark interno.

El autor describe el adaptador como "Zero-Leak", es decir, sin fuga de datos entre entrenamiento y evaluación. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas adicionales más allá del propio ajuste LoRA. El adaptador está etiquetado como compatible con vLLM y multi-LoRA, lo que permite servirlo junto a otros adaptadores sobre una misma instancia del modelo base.

## Capacidades

- Selección de funciones y herramientas (function calling) en inglés y tailandés, con métricas declaradas del 89,0 % en sakthai-bench-v2 y 89,8 % en BFCL v3 Non-Live AST Selection.
- Orquestación de herramientas multi-turno: 92,7 % de acierto en selección multi-turno según el benchmark interno del autor.
- Invocación paralela de múltiples herramientas: 78,0 % de selección en el benchmark interno y 84,0 % en BFCL v3.
- Abstención ante consultas irrelevantes: 88,7 % cuando se proporcionan herramientas y 100 % cuando no se proporcionan.
- Generación de texto conversacional bilingüe (inglés y tailandés) heredada del modelo base Qwen2.5-3B-Instruct.
- Soporte de agentes y razonamiento multi-paso mediante encadenamiento de llamadas a herramientas.
- Compatibilidad con despliegue multi-LoRA en vLLM, lo que permite alternar adaptadores sin recargar el modelo base.

## Casos de uso

- Asistentes de atención al cliente en tailandés e inglés: el adaptador selecciona correctamente la herramienta adecuada (consulta de pedidos, gestión de tickets, etc.) en conversaciones multi-turno, con un 92,7 % de acierto en selección multi-turno según el benchmark del autor.
- Agentes de automatización de tareas internas: con un 89,0 % de selección global en sakthai-bench-v2, el modelo puede enrutar peticiones de usuario hacia APIs internas (calendario, correo, CRM) en despliegues con presupuesto de GPU reducido.
- Integración en pipelines de CI/CD para validación de contratos de herramientas: el adaptador permite comprobar automáticamente si un modelo selecciona la función correcta ante un conjunto de prompts de prueba, gracias a su compatibilidad con vLLM y multi-LoRA.
- Chatbots de comercio electrónico con invocación paralela: el 78-84 % de acierto en selección paralela permite lanzar varias consultas simultáneas (stock, precio, envío) en una sola respuesta.
- Filtrado de consultas fuera de dominio: el 100 % de acierto en "Irrelevance (No Tools)" y el 88,7 % en "Irrelevance (Tools Provided)" lo hacen adecuado como primera capa de un enrutador que descarta peticiones no relacionadas con las herramientas disponibles.
- Despliegue multi-tenant con adaptadores intercambiables: al ser un adaptador LoRA de ~240 MB, se puede servir junto a otros adaptadores sobre una única instancia de Qwen2.5-3B-Instruct en vLLM, reduciendo el coste de servir múltiples especializaciones.
- Prototipado de agentes en entornos con GPU consumer: el tamaño del modelo base (3B) y el formato del adaptador permiten ejecutar pruebas en GPUs de gama media con cuantización del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false` en el model-index):

**SakThai Bench v2 (500 filas, multiset-selection-v2)**

| Metrica | Valor |
|---|---|
| Overall Selection | 89,0 |
| Overall Args (Strict) | 36,7 |
| Partial Args | 52,3 |
| Held-Out Tools Selection | 85,4 |
| Multi-Turn Selection | 92,7 |
| Simple Selection | 96,7 |
| Simple Args | 36,0 |
| Parallel Selection | 78,0 |
| Parallel Args | 37,3 |
| Irrelevance (Tools Provided) | 88,7 |
| Irrelevance (No Tools) | 100,0 |

**BFCL v3 Non-Live AST + Irrelevance (1.240 filas)**

| Metrica | Valor |
|---|---|
| Non-Live AST Selection (Macro 4) | 89,8 |
| Non-Live AST Exact (Macro 4) | 68,8 |
| Overall Selection (Micro 5) | 85,4 |
| Overall AST (Micro 5) | 69,5 |
| Simple Selection | 99,0 |
| Simple AST | 84,5 |
| Multiple Selection | 98,0 |
| Multiple AST | 84,5 |
| Parallel Selection | 84,0 |
| Parallel AST | 56,0 |
| Parallel Multiple Selection | 78,0 |
| Parallel Multiple AST | 50,0 |
| Irrelevance | 59,6 |

El autor declara mejoras respecto al modelo base de 78,8 % a 89,0 % en sakthai-bench-v2 (+10,2 puntos) y de 73,4 % a 89,8 % en BFCL v3 Non-Live AST Selection (+16,4 puntos), con 0 salidas degeneradas en 500 prompts de benchmark. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en BF16 ocupa aproximadamente 6 GB de pesos; el adaptador LoRA añade ~240 MB. Con cuantización de 4 bits del modelo base, el consumo puede situarse en torno a 2-3 GB, aunque estos valores son estimaciones no confirmadas en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para despliegues en producción, A10G, L4, A100 o H100 según concurrencia.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM en BF16 y en GPUs de 4-6 GB con cuantización del modelo base.
- Opciones de despliegue: vLLM (con soporte multi-LoRA declarado en las etiquetas), PEFT para carga directa del adaptador, y la versión fusionada Nanthasit/sakthai-context-3b-merged-v1 para servir sin PEFT. No se mencionan explícitamente llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v1 (adaptador LoRA) | 3B (base) + ~240 MB LoRA | No disponible | Especializado (89,0 % sakthai-bench-v2; 89,8 % BFCL v3 seleccion) | Apache 2.0 | Hugging Face, ~51 descargas |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3B | No disponible | Generico (78,8 % sakthai-bench-v2; 73,4 % BFCL v3 seleccion segun el autor) | Apache 2.0 | Hugging Face, ampliamente descargado |
| Nanthasit/sakthai-context-3b-merged-v1 | 3B (fusionado BF16) | No disponible | Especializado (mismo adaptador fusionado) | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de 3B especializados en tool calling (por ejemplo, variantes de Llama 3.2 3B o Phi-3.5-mini) con métricas verificadas, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben interpretarse con cautela hasta que exista validación independiente.
- El rendimiento en generación de argumentos es bajo: 36,7 % en "Overall Args (Strict)" y 52,3 % en "Partial Args" en sakthai-bench-v2; en BFCL v3, "Parallel Multiple AST" cae al 50,0 %. El adaptador selecciona bien las herramientas pero falla con frecuencia al construir los argumentos exactos.
- La métrica de irrelevancia en BFCL v3 es del 59,6 %, notablemente inferior al 88,7-100 % del benchmark interno, lo que sugiere sobreajuste al conjunto de evaluación propio.
- El adaptador está entrenado únicamente para inglés y tailandés; el rendimiento en otros idiomas no está documentado.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-3B-Instruct; no es un modelo autónomo salvo que se use la versión fusionada.
- No se documentan sesgos conocidos, riesgos específicos de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- El número de descargas (51) y likes (0) indica que el modelo es reciente y con poca validación comunitaria; el repositorio se creó en diciembre de 2026.
- La longitud de contexto no está especificada en la información disponible; debe consultarse la del modelo base Qwen2.5-3B-Instruct antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Version fusionada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
- Benchmark externo BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
