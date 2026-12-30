# Nanthasit/sakthai-context-1.5b-merged-v2

## Resumen

SakThai Context 1.5B — Merged V2 es un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct orientado al uso de herramientas (*tool calling*) y *function calling*, publicado por el usuario Nanthasit dentro de la familia SakThai. El modelo tiene 1.543.714.304 parámetros (1,5B) y se distribuye como pesos completos fusionados (*merged*) en formato safetensors para la librería transformers. Su objetivo original era ofrecer una alternativa ligera que pudiera ejecutarse en CPU o en GPUs de gama baja con llama.cpp u Ollama, manteniendo la capacidad de conversación y de llamada a herramientas del modelo base.

La relevancia de este checkpoint es, sin embargo, histórica más que práctica. La propia model card lo marca como **deprecado** y *superseded*: en las evaluaciones BF16 verificadas de diciembre de 2026 obtuvo un 6,0 % de acierto estricto en sakthai-bench-v2 y un 1,4 % en BFCL v3 AST, muy por debajo de la generación posterior de la misma familia (por ejemplo, `sakthai-context-3b-merged-v8.1` con 86,5 % en BFCL v3 AST o `sakthai-context-0.5b-merged-v8` con 47,6 %). Se mantiene aquí como referencia retrospectiva de la evolución de la familia.

El modelo está licenciado bajo Apache 2.0, soporta únicamente inglés según los metadatos, y se entrenó sobre los datasets propietarios `sakthai-combined-v6`, `sakthai-combined-v7` y `sakthai-irrelevance-supplement`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (no disponible el detalle de capas y cabezas) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct; el autor no la declara) |
| Tipos de cuantizacion | No especificados por el autor; la card menciona ejecución en CPU, llama.cpp y Ollama, lo que implica compatibilidad con cuantizaciones GGUF estándar |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tipo de publicacion | Pesos completos fusionados (*merged*) de un LoRA ajustado |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Datos de entrenamiento | Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7, Nanthasit/sakthai-irrelevance-supplement |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,5B de parámetros heredado de Qwen2.5-1.5B-Instruct y especializado mediante ajuste fino supervisado (SFT) con adaptadores LoRA que posteriormente se fusionaron en los pesos base, de ahí la denominación *merged*. La arquitectura resultante es idéntica a la del modelo base en cuanto a disposición de capas y mecanismo de atención; no se han publicado detalles adicionales sobre número de tokens de entrenamiento, composición exacta del dataset ni técnicas específicas de alineación (RLHF/DPO) en la información disponible.

Los datasets empleados (`sakthai-combined-v6`, `sakthai-combined-v7` e `irrelevance-supplement`) apuntan a un entrenamiento centrado en selección de herramientas, generación de argumentos en JSON y detección de consultas que no requieren llamada a herramienta. La model card indica además que este checkpoint queda superado por la generación "Leak-Checked" de diciembre de 2026, entrenada sobre `Nanthasit/sakthai-cycle-suite-v1`, lo que sugiere que los primeros checkpoints de la familia presentaban problemas de contaminación de datos o de generalización que la revisión posterior corrigió.

## Capacidades

- Generación de texto conversacional en inglés.
- Selección de herramientas (*tool selection*) en escenarios de una o varias herramientas, con resultados bajos en las evaluaciones publicadas.
- Generación de argumentos en JSON y formato validable (según el autor, 100 % de tasa de JSON válido en una prueba interna *smoke test*).
- Soporte de *function calling* mediante bloques estructurados, orientado a agentes simples.
- Detección de irrelevancia / no-llamada gracias al dataset `sakthai-irrelevance-supplement` (aunque no hay métricas específicas para este caso en el check de v2).
- Ejecución prevista en CPU y en entornos con llama.cpp/Ollama.
- Razonamiento multi-paso: no disponible de forma explícita en la documentación; el modelo es de 1,5B y no se menciona un modo de razonamiento extendido.
- Multilingüismo: no disponible (solo inglés declarado).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Enrutado de consultas a herramientas API en prototipos internos: el modelo recibe la descripción del catálogo de herramientas y decide cuál invocar; su tamaño de 1,5B permite ejecutarlo en un portátil con llama.cpp. Adecuado para experimentación, no para producción, dado su 6 % de acierto estricto en bench-v2.
- Pruebas de concepto sobre formato JSON estricto: la card reporta 100 % de tasa de JSON válido en una prueba interna *smoke test*, útil para validar pipelines de validación de esquemas antes de pasar a un modelo mayor.
- Generación de ejemplos sintéticos de llamadas a herramientas: se puede emplear para crear datos de entrenamiento o de test en una fase inicial, siempre filtrando por calidad dada la baja precisión del checkpoint.
- Agente didáctico o de demostración académica: sirve para explicar cómo funciona un bucle *ReAct* o un patrón de llamadas a herramientas sin necesidad de infraestructura GPU.
- Ejecución en dispositivos con recursos muy limitados (NUC, Raspberry Pi con llama.cpp, contenedores sin GPU) donde un modelo de 1,5B cabe en memoria.
- Comparativa histórica de la familia SakThai: útil para evaluar cómo las sucesivas iteraciones (`v3`, `v7`, `v8.1`) mejoran las métricas en BFCL v3 AST y bench-v2.
- Generación de texto general y conversación corta en inglés en tareas no críticas, como resúmenes breves o reescritura de instrucciones.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado | Fecha |
|---|---|---|---|---|
| SakThai Bench v2 | Selection Accuracy | 48 % | No | 2026-12-15 |
| SakThai Bench v2 | Arguments Accuracy | 6 % | No | 2026-12-15 |
| SakThai Bench v2 | Strict Accuracy | 6 % | No | 2026-12-15 |
| Internal tool-call smoke test | multi-tool correctness (pass@3) | 100 % | No | 2026-07-31 |
| Internal tool-call smoke test | valid JSON rate | 100 % | No | 2026-07-31 |

La propia model card indica además, en las evaluaciones BF16 verificadas de diciembre de 2026, un 6,0 % de *strict* en sakthai-bench-v2 y un 1,4 % en BFCL v3 AST. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estándar. Todos los valores listados proceden del modelo-index del autor y figuraban como `verified: false` en los metadatos del Hub; la versión de la card citada en texto los marca como verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, alrededor de 3,1 GB de pesos, por lo que pueden ser necesarios 4 GB libres de VRAM; en cuantización de 8 bits, aproximadamente 1,7 GB; en Q4, en torno a 0,9-1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en BF16 (RTX 3050, RTX 4060, T4, L4). En cuantización Q4 cabe en GPUs integradas con 2 GB o en CPU.
- Cabe en GPU de consumo: sí, sin restricciones, incluso en portátiles modestos.
- Opciones de despliegue: transformers (referencia), text-generation-inference (compatible según los metadatos), llama.cpp y Ollama (etiquetas de la card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (BFCL v3 AST / bench-v2 sel) | Licencia | Notas |
|---|---|---|---|---|---|
| SakThai Context 1.5B Merged V2 (este) | 1,5B | No disponible | 1,4 % / 48 % (6 % strict) | Apache 2.0 | Deprecado |
| SakThai Context 1.5B Tools SFT V7 | 1,5B | No disponible | 65,6 % / 90,6 % | Apache 2.0 (familia) | Adaptador LoRA, recomendado por el autor para el tamaño 1,5B |
| SakThai Context 3B Merged V8.1 | 3B | No disponible | 86,5 % / 86,0 % | Apache 2.0 (familia) | Referencia de la familia, con GGUF |
| SakThai Context 0.5B Merged V8 | 0,5B | No disponible | 47,6 % / 84,4 % | Apache 2.0 (familia) | Ejecutable en torno a 1 GB |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | 32.768 tokens (dato público de Qwen; no verificado en la card) | No disponible en esta ficha | Apache 2.0 | Punto de partida; no especializado en tool calling |

La comparativa se limita a la propia familia SakThai, ya que la información disponible no incluye referencias a otras familias comparables del ecosistema.

## Limitaciones y advertencias

- **Modelo deprecado**: la model card lo marca explícitamente como *superseded* por la generación "Leak-Checked" de diciembre de 2026; no se recomienda su uso en producción.
- **Rendimiento muy bajo en tool calling**: 6 % de acierto estricto en sakthai-bench-v2 y 1,4 % en BFCL v3 AST en evaluaciones BF16 verificadas; el 100 % reportado en el *smoke test* interno no es representativo.
- **Riesgo de alucinación**: al ser un modelo de 1,5B especializado en formato JSON, puede generar argumentos plausibles pero incorrectos; deben validarse esquemas y parámetros en el cliente.
- **Idioma**: solo inglés declarado; no se garantiza calidad en español u otros idiomas.
- **Contexto**: la longitud máxima no está documentada por el autor; se asume la del modelo base, pero conviene verificarla antes de diseñar conversaciones multi-turno largas.
- **Sesgos**: no hay información sobre evaluaciones de sesgo; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones relevantes, pero la condición de deprecado y las métricas hacen que no sea una elección sensata en producción.
- **Datos de entrenamiento limitados**: los datasets utilizados son específicos del autor y no se detalla su tamaño o composición; el riesgo de sobreajuste a la plantilla de evaluación es alto.

## Enlaces

- [Hugging Face: Nanthasit/sakthai-context-1.5b-merged-v2](https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2)
- [Modelo base: Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [Dataset Nanthasit/sakthai-combined-v6](https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6)
- [Dataset Nanthasit/sakthai-combined-v7](https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7)
- [Dataset Nanthasit/sakthai-irrelevance-supplement](https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement)
- [Sucesor recomendado 3B: Nanthasit/sakthai-context-3b-merged-v8.1](https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1)
- [Sucesor recomendado 0.5B: Nanthasit/sakthai-context-0.5b-merged-v8](https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8)
- [SakThai Leaderboard (Space)](https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard)
- [Dataset de la generacion Leak-Checked: Nanthasit/sakthai-cycle-suite-v1](https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1)
