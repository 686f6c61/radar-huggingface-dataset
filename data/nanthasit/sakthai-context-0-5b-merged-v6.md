# Nanthasit/sakthai-context-0.5b-merged-v6

## Resumen

SakThai Context 0.5B Merged v6 es un modelo de generacion de texto de 0,5B parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA sakthai-context-0.5b-tools-sft-v6 (rango 16), lo que permite obtener un checkpoint independiente listo para desplegar sin necesidad de cargar el adaptador por separado.

Su relevancia radica en que demuestra que un modelo extremadamente pequeno (494 millones de parametros) puede alcanzar un 83,6% de seleccion correcta de herramientas en el benchmark propio SakThai Bench v2 y un 46,85% de AST global en BFCL v3, resultados competitivos para su tamano en tareas de invocacion de funciones. El modelo esta entrenado exclusivamente en ingles sobre el dataset SakThai Cycle Suite v1.4.0 y se distribuye bajo licencia Apache 2.0.

Es importante senalar que la model card marca este checkpoint como obsoleto (deprecated) y recomienda usar versiones posteriores de la misma familia (merged-v8 o merged-v9), que obtienen puntuaciones ligeramente superiores en BFCL v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de su base, Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parametros. Sobre esa base se aplico un ajuste fino supervisado (SFT) mediante LoRA con rango 16, entrenado en una GPU Colab T4 en precision fp16 durante 2 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su version 1.4.0, compuesto exclusivamente por datos en ingles orientados a tool calling.

Posteriormente, el adaptador LoRA se fusiono con los pesos base para producir el checkpoint merged que constituye este modelo. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas adicionales como decodificacion especulativa o atencion lineal. El numero total de tokens de entrenamiento no esta disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de llamadas estructuradas.
- Razonamiento multi-paso orientado a agentes, segun las etiquetas del modelo (agent).
- Capacidad de abstenerse de invocar herramientas cuando la consulta no lo requiere, evaluada en BFCL v3 mediante las preguntas de irrelevancia.
- Soporte de llamadas paralelas a herramientas (mencionado en la familia SakThai, aunque no cuantificado para este checkpoint concreto).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declara soporte de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Agentes conversacionales ligeros en produccion: el modelo puede gestionar flujos de invocacion de funciones con un coste computacional minimo, adecuado para entornos con recursos limitados donde se prioriza la seleccion correcta de herramientas (83,6% en SakThai Bench v2).
- Asistentes de automatizacion de tareas: integrado en pipelines que requieren decidir que API o funcion invocar a partir de lenguaje natural, gracias a su entrenamiento especifico en function calling.
- Despliegue en dispositivos edge: con 494 millones de parametros y un repositorio de 1,0 GB, puede ejecutarse en hardware modesto o incluso en CPU, lo que lo hace viable para aplicaciones embebidas de asistencia.
- Prototipado rapido de sistemas de agentes: sirve como modelo de referencia para validar arquitecturas de orquestacion de herramientas antes de escalar a modelos mayores de la misma familia (3B).
- Filtrado y enrutamiento de consultas: el modelo puede clasificar si una peticion requiere invocar una herramienta o responder directamente, util como primera capa en sistemas de enrutamiento.
- Investigacion sobre eficiencia en tool calling: util para estudiar el limite inferior de tamano necesario para tareas de invocacion de funciones, comparando con versiones mayores de la familia SakThai.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,6% |
| SakThai Bench v2 | Overall Strict | 34,7% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8% |
| SakThai Bench v2 | Partial | 46,1% |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 79,56% |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 43,38% |
| BFCL v3 (n=1240) | Overall Selection | 76,05% |
| BFCL v3 (n=1240) | Overall AST (micro) | 46,85% |

La evaluacion BFCL v3 se ejecuto en 304,8 segundos sobre una Colab T4. La model card reporta 0 casos degenerados en bench-v2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (494M parametros), y menos de 0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el autor lo entreno y evaluo en una Colab T4.
- Cabe en GPU consumer: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y similares; tambien es viable en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se declara GGUF en la informacion disponible.
- Latencia y throughput: no disponibles de forma explicita; la evaluacion completa de BFCL v3 (1240 filas) tardo 304,8 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v6 (este) | 0,5B | 43,4% | 83,6% | Apache 2.0 | Deprecated |
| sakthai-context-0.5b-merged-v8 | 0,5B | 47,6% | 84,4% | Apache 2.0 | Recomendado |
| sakthai-context-0.5b-merged-v9 | 0,5B | 44,2% | 83,8% | Apache 2.0 | Publico |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | 65,6% | 90,6% | Apache 2.0 | Recomendado |
| sakthai-context-3b-merged-v8.1 | 3B | 86,5% | 86,0% | Apache 2.0 | Flagship |

La comparativa se limita a la propia familia SakThai porque no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated): el autor recomienda usar merged-v8 o merged-v9 en su lugar.
- Entrenado exclusivamente en ingles; no hay garantia de rendimiento en otros idiomas.
- El rendimiento "strict" en SakThai Bench v2 es bajo (34,7%), lo que indica que aunque selecciona bien las herramientas, la generacion exacta de los argumentos puede fallar con frecuencia.
- El AST de BFCL v3 (43,38% macro) es moderado, reflejando limitaciones en la generacion precisa de llamadas complejas.
- Riesgo de alucinacion inherente a modelos de 0,5B; no se han publicado evaluaciones de fidelidad factual.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false).
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-0.5B-Instruct conviene revisar tambien las condiciones de la licencia base.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Version recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version posterior 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
