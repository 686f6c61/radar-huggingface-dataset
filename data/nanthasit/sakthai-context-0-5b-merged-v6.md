# Nanthasit/sakthai-context-0.5b-merged-v6

## Resumen

SakThai Context 0.5B — Merged v6 es un modelo de generacion de texto de 494 millones de parametros (etiquetado como 0.5B) especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v6 (rango 16), orientado a agentes conversacionales que deben seleccionar y emitir llamadas a herramientas en formato estructurado.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y la ventana de contexto de Qwen2.5-0.5B-Instruct, y se publica bajo licencia Apache 2.0 con pesos en safetensors. Su relevancia practica es la de un modelo de borde: ocupa aproximadamente 1 GB en el repositorio y esta disenado para ejecutarse en entornos con recursos muy limitados, donde el objetivo es la seleccion de herramientas y no la generacion de prosa compleja.

Es importante senalar que la propia model card lo marca como DEPRECATED y superseded: el autor recomienda las versiones sakthai-context-0.5b-merged-v8 o v9. La version v6 presenta 83,6% de seleccion en SakThai Bench v2 pero solo 34,7% de coincidencia estricta y 43,38% de AST en BFCL v3 non-live, lo que indica que acierta la herramienta correcta con mas frecuencia que los argumentos exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2, transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la documentacion proporcionada |
| Tipos de cuantizacion | no disponible; el autor reporta entrenamiento y evaluacion en fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Adaptador de origen | Nanthasit/sakthai-context-0.5b-tools-sft-v6 (LoRA r16) |
| Tamano del repositorio | 1,0 GB |
| Estado | Deprecated / superseded segun la model card |

## Arquitectura y entrenamiento

El modelo es un merge completo de pesos: parte de Qwen/Qwen2.5-0.5B-Instruct y fusiona el adaptador LoRA sakthai-context-0.5b-tools-sft-v6 (rango 16) entrenado para tool calling. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, denso, de 494 millones de parametros. No hay innovaciones tecnicas propias declaradas mas alla del procedimiento de merge; las ventajas en tool calling provienen del ajuste supervisado sobre el conjunto de datos del autor.

El entrenamiento se realizo sobre Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles unicamente, durante 2 epocas, en una Colab T4 en precision fp16. No se documenta el numero de tokens, la composicion detallada del dataset, ni el uso de RLHF o DPO. Tampoco se indica si el merge employ un metodo especifico (por ejemplo, task arithmetic o TIES); la model card solo indica que es un merge de pesos completos del modelo base con el adaptador.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a turnos cortos de asistente.
- Tool calling y function calling: seleccion de herramientas y emision de argumentos en formato estructurado, evaluado con BFCL v3 y SakThai Bench v2.
- Uso en agentes: la model card etiqueta el modelo como agent, orientado a flujos donde el asistente debe decidir que funcion invocar.
- Deteccion de irrelevancia (non-live irrelevance de BFCL v3), es decir, reconocer cuando no debe invocarse ninguna herramienta.
- Capacidades multilingues: limitadas a ingles segun el metadato language: en.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento matemático dedicado.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo puede recibir una peticion del usuario y una lista de funciones disponibles y devolver la llamada correspondiente, con una ventana de contexto heredada de Qwen2.5-0.5B-Instruct (no documentada), lo que permite gestionar dialogos multi-turno breves en el borde.
- Agentes de automatizacion en dispositivos con poca memoria: al ocupar aproximadamente 1 GB el repositorio y ser un modelo de 0.5B, puede desplegarse en CPUs o GPUs consumer modestas para decidir llamadas a APIs internas.
- Clasificacion de intenciones con salida estructurada: dado un catalogo de funciones, el modelo selecciona la funcion mas apropiada (83,6% en SakThai Bench v2), util en pipelines de enrutado previos a un modelo mayor.
- Evaluacion de frameworks de tool calling: puede usarse como linea base experimental en pruebas de integracion de funciones, dado que el autor publica scores comparables contra BFCL v3 y su propio bench.
- Prototipado de asistentes conversacionales en ingles: la naturaleza instruct de Qwen2.5-0.5B-Instruct subyacente le permite sostener respuestas conversacionales simples, aunque con calidad limitada por su tamano.
- Generacion de llamadas en pipelines de bajo coste: para tareas donde la precision estricta de argumentos no es critica (34,7% strict en bench-v2), puede emplearse como primer filtro que reduce el numero de peticiones a un modelo de mayor capacidad.
- Agentes embebidos en entornos offline: al ser un modelo pequeno de pesos completos, cabe en imagenes de contenedor pequenas y no requiere acceso a un proveedor externo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (text-generation, Tool Calling) | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict | 34,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 Official (n=1240) | Non-Live Selection (macro) | 79,56 |
| BFCL v3 Official (n=1240) | Non-Live AST (macro) | 43,38 |
| BFCL v3 Official (n=1240) | Overall AST (micro) | 46,85 |

Datos adicionales aportados en el texto de la model card: bench-v2 (500 casos) 83,6% selection / 34,7% strict / 46,1% partial / 87,8% held-out / 0 degenerados; BFCL v3 (non-live AST + irrelevance, n=1240) sel_macro=79,56%, ast_macro=43,38%, overall_sel=76,05%, overall_ast=46,85%, con un tiempo de evaluacion de 304,8 s en Colab T4.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,0-1,2 GB de memoria para los pesos (494 millones de parametros); en cuantizacion de 4 bits, el espacio de pesos bajaria a unos 250-300 MB, cifra estimada y no documentada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para fp16; las pruebas del autor se realizaron en una Colab T4 (16 GB).
- Cabe en GPUs consumer: si, incluidas GTX 1650 de 4 GB, RTX 3050, RTX 4060 y superiores; tambien en inferencia por CPU dada su escala.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; no se declaran pesos GGUF para esta version concreta.
- Latencia y throughput: no disponibles; la unica referencia temporal es la evaluacion completa de BFCL v3 en 304,8 s sobre una T4.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v6 (este) | 0,5B | Pesos completos, deprecated | 43,4% | 83,6% | 34,7% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos, recomendado | 47,6% | 84,4% | 32,0% | Apache 2.0 |
| sakthai-context-0.5b-merged-v9 | 0,5B | Pesos completos | 44,2% | 83,8% | 30,7% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | no disponible | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5% | 86,0% | 30,3% | Apache 2.0 |

Las alternativas de la misma familia superan a v6 en BFCL v3 AST con el mismo o mayor tamano; dentro del tramo 0.5B, v8 y v9 son las versiones que el autor recomienda. No se dispone en la informacion proporcionada de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Estado deprecated: la model card indica explicitamente que v6 esta superseded y recomienda usar sakthai-context-0.5b-merged-v8 o v9.
- Precision de argumentos baja: el 34,7% de strict matching en SakThai Bench v2 y el 43,38% de AST en BFCL v3 implican que, aunque la herramienta elegida suele ser correcta, los parametros generados fallan con frecuencia.
- Solo ingles: el metadato language: en y el entrenamiento EN-only limitan el uso en castellano u otros idiomas.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base, no caracterizados en esta ficha.
- Riesgo de alucinacion: no cuantificado; en tareas de function calling puede inventar argumentos o nombres de funciones no presentes en el catalogo, especialmente fuera de las herramientas vistas en entrenamiento (held-out tools 87,8% en bench-v2, aunque la metrica no mide exactitud estricta).
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no hay restricciones adicionales declaradas.
- Caveats de produccion: los benchmarks son declarados por el autor y no verificados (verified: false); el contexto maximo no esta documentado, por lo que conviene validar el comportamiento en conversaciones largas antes de desplegar.
- Capacidades generativas limitadas: al ser un modelo de 0.5B, la calidad de la generacion libre es inferior a la de modelos mayores de la misma familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador de origen (LoRA r16): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Version recomendada 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version 0.5B v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Version 0.5B tools-sft v10: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Modelo flagship 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 1.5B tools-sft v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
