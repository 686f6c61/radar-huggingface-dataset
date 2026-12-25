# Nanthasit/sakthai-context-0.5b-merged-v8

## Resumen

SakThai Context 0.5B Merged v8 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling para agentes. Lo desarrolla Nanthasit (House of Sak) como parte de la familia SakThai, y se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (r16, 2 epocas, datos simple x3 + parallel x3).

El modelo resuelve un problema muy concreto: disponer de un motor de seleccion de herramientas y generacion de llamadas a funciones que quepa en entornos de borde (aproximadamente 1 GB de repositorio), con licencia Apache 2.0 y en formato transformers/safetensors listo para inferencia. Su relevancia actual reside en que es la variante mas ligera de la familia y esta pensada explicitamente para despliegue en el borde, no para razonamiento general.

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct, de tipo transformer denso decodificador, con pesos completos en safetensors. Los idiomas declarados se limitan al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decodificador (Qwen2) |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existen pesos safetensors en precision completa; el repo ocupa 1.0 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers y text-generation-inference) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, heredado de Qwen/Qwen2.5-0.5B-Instruct, con 494.032.768 parametros. No es un modelo MoE ni hibrido: no hay parametros activos distintos del total. El proceso de obtencion es un merge de pesos completos entre la base instruct y el adaptador LoRA `Nanthasit/sakthai-context-0.5b-tools-sft-v8`, configurado con rango r16, 2 epocas y una mezcla de datos con llamadas simples (x3) y llamadas en paralelo (x3). Segun la model card, los modelos "merged" comparten la puntuacion del adaptador del que se fusionaron.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). La familia incluye etiquetas como `zero-leak`, `agent` y `function-calling`, que describen el objetivo de entrenamiento, pero no se detalla su implementacion tecnica.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de llamadas a funciones, incluyendo llamadas simples y llamadas en paralelo.
- Capacidad de agente en varios pasos (etiqueta `agent`), orientada a flujos de seleccion de herramienta.
- Cobertura de herramientas no vistas durante el entrenamiento: en SakThai Bench v2 declara un 78,0% en herramientas held-out (n=41).
- Diseño orientado a entornos de borde: aproximadamente 1 GB de huella de repositorio.
- No se declara soporte de vision, audio, modo de razonamiento explicito ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Orquestacion de agentes en el borde: el modelo selecciona la herramienta correcta y emite la llamada a funciones en entornos con recursos limitados (Raspberry Pi, mini-PC, contenedor en un dispositivo IoT). Es adecuado porque su huella es de aproximadamente 1 GB y la tarea principal del entrenamiento es la seleccion de herramientas.
- Enrutamiento de peticiones en microservicios: usar el modelo como clasificador previo que decide que API o funcion invocar antes de llamar a un modelo grande, lo que reduce coste y latencia en flujos de function calling de alta frecuencia.
- Asistentes conversacionales ligeros en ingles: mantener conversaciones multi-turno en aplicaciones de bajo coste, apoyandose en su base instruct y su soporte de tool calling para acciones como consultas a bases de datos o consulta de estado.
- Paralelizacion de acciones en clientes de escritorio: la mezcla de datos simple x3 + parallel x3 del entrenamiento apunta a llamadas multiples simultaneas, adecuado para clientes que necesitan ejecutar varias operaciones (por ejemplo, leer configuracion y consultar una API) en una sola respuesta.
- Validacion y prototipado de pipelines de agentes en CI: usar el modelo como caso de pruebas rapido (GPU T4 o incluso CPU) para validar esquemas de herramientas y plantillas de prompt antes de escalar a un modelo mayor de la misma familia.
- Integracion en espacios de trabajo con la evaluacion BFCL: el modelo publica puntuaciones en BFCL v3 no-live, lo que lo hace util como baseline de referencia interna aunque el resultado de AST (47,56%) es bajo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 84,4 |
| SakThai Bench v2 | Overall Strict | 32,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| SakThai Bench v2 (model card) | Partial | 42,7 |
| SakThai Bench v2 (model card) | Degeneracion | 0 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 77,69 |
| BFCL v3 Non-Live (n=1240) | Non-Live AST (macro) | 47,56 |
| BFCL v3 (n=1240) | Overall Selection | 75,24 |
| BFCL v3 (n=1240) | Overall AST (micro) | 50,73 |

La evaluacion de BFCL v3 se ejecuto en Kaggle T4 y tardo 287,2 segundos, segun la model card. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en FP16/BF16 para los pesos (494 millones de parametros); 0,6-0,7 GB en cuantizacion de 8 bits y en torno a 0,3-0,5 GB en 4 bits, segun formato.
- GPU recomendadas: el autor reporta ejecuciones en una T4 de Kaggle; cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) sobra ampliamente para el modelo.
- Cabe en GPU consumer y en dispositivos con poca memoria; tambien en CPU con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (la model card indica compatibilidad con endpoints), vLLM, llama.cpp y Ollama si se convierte a GGUF. Nota: la model card de este modelo no anuncia version GGUF propia; la de la familia 3B si la contempla.
- Latencia y throughput: no disponible en la informacion proporcionada. La unica referencia temporal es la evaluacion completa de BFCL v3 (1240 filas) en 287,2 segundos sobre una T4.

## Comparativa con modelos similares

Alternativas dentro de la propia familia SakThai, orientadas al mismo caso de tool calling:

| Modelo | Tamano | Tipo | Contexto | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|---|
| 0.5b-merged-v8 (este) | 0,5B | Pesos completos | no disponible | 47,6% | 84,4% | apache-2.0 |
| 1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | no disponible | 65,6% | 90,6% | no disponible en la informacion |
| 3b-merged-v6 | 3B | Pesos completos | no disponible | 77,3% | 89,4% | apache-2.0 |

Frente a la base Qwen/Qwen2.5-0.5B-Instruct: no se dispone de sus puntuaciones en BFCL v3 en la informacion proporcionada, pero este modelo se presenta como una especializacion de funcionamiento local para tool calling. El modelo mas grande de la familia, 3b-merged-v6, triplica la precision en AST a costa de un tamaño aproximadamente seis veces mayor.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor con `verified: false`, por lo que las cifras deben tratarse como no auditadas.
- El rendimiento en AST estricto es bajo: 47,56% en BFCL v3 Non-Live y 32,0% en Overall Strict de SakThai Bench v2. Las llamadas pueden ser semanticamente correctas en seleccion pero inexactas en argumentos.
- Solo ingles declarado; no hay evidencia de rendimiento multilingue aunque la base Qwen2.5 tenga soporte multilingue.
- Longitud de contexto no documentada en la informacion proporcionada; conviene comprobarla en la configuracion del modelo antes de usos con prompts largos.
- Riesgo de alucinacion en llamadas a herramientas no vistas: la puntuacion held-out es del 78%, lo que implica uno de cada aproximadamente cinco casos evaluados con problemas en herramientas no vistas.
- El campo `zero-leak` de las etiquetas sugiere un objetivo sobre filtracion de informacion sensible, pero no hay documentacion tecnica que lo respalde.
- La tarea de merge depura al adaptador que lo origino; los cambios en el adaptador original no se reflejan automaticamente en estos pesos.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion sin obligacion de atribucion adicional, a diferencia de modelos con licencias personalizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Autor: https://huggingface.co/Nanthasit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2 (referenciado en la model card como `Nanthasit/sakthai-bench-v2`)
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante 3B insignia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Variante 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Berkeley Function-Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html (referenciado como `gorilla-llm/Berkeley-Function-Calling-Leaderboard`)
