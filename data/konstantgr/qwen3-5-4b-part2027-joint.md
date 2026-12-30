# konstantgr/Qwen3.5-4B-part2027-joint

## Resumen
Qwen3.5-4B-part2027-joint es un ajuste fino del modelo base Qwen/Qwen3.5-4B (4.539.265.536 parametros) desarrollado por Konstantin Grotov (JetBrains Research) como envio oficial del equipo KG a la tarea compartida PART 2027 sobre razonamiento argumentativo parametrizado (ArgMining 2027 / EACL 2027). Resuelve dos subtareas: clasificacion binaria de ataques (Task 1) y etiquetado multi-etiqueta con identificacion de testigos (Task 2), dentro del marco de semantica fundamentada (grounded semantics) de marcos de argumentacion.

El metodo combina ajuste con aprendizaje por refuerzo mediante Group Relative Policy Optimization (GRPO) para que el modelo responda en formato "codigo y luego traza": escribe un bloque Python con el diccionario de ataques y una funcion memoizada `believed(w)`, traza la semantica fundamentada de abajo arriba en lenguaje natural y termina con una linea `Answer:` analizable. Un sandbox de Python ejecuta el codigo generado unicamente como recompensa durante el entrenamiento; en inferencia no se ejecuta codigo alguno y las predicciones se obtienen por votacion de autoconsistencia (K=8 en Test 1, K=16 en Tests 2 y 3).

Es relevante porque demuestra que un modelo abierto de 4,54B parametros con licencia Apache 2.0 puede superar ampliamente al modelo base en tareas de razonamiento formal sin invocar un solucionador simbolico externo en produccion, y sin usar APIs comerciales ni ejecucion de codigo en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); no se detalla en la model card |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible en la model card; la configuracion de ejemplo de vLLM usa `max_model_len=32768` |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16` segun el ejemplo de carga con `dtype="bfloat16"`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B` y se ajusta en tres etapas: una etapa 1 con presupuestos de longitud de hasta 35 palabras (120 pasos), una etapa 2 con 21-50 palabras (60 pasos) y una etapa 3 conjunta para ambas subtareas (25 + 45 = 70 pasos). El entrenamiento usa GRPO con lo que el autor denomina "code-scaffolded RL": el modelo aprende a generar codigo Python (diccionario de ataques y funcion `believed(w)`) seguido de una traza en lenguaje natural y una linea `Answer:` final. Un sandbox de Python evalua ese codigo exclusivamente como senal de recompensa durante el entrenamiento; en inferencia no se ejecuta codigo y solo se agregan las lineas `Answer:` mediante votacion por mayoria (Task 1) o mayoria >50% por testigo (Task 2).

Los datos de entrenamiento combinan un 50% de PART local train (21-50 palabras mas replay) y un 50% de datos sinteticos abiertos (`oss_train_1200`, hasta 80 palabras), con una ponderacion 2:1 de Task 2 frente a Task 1. El perfil de recompensa `v3` usa los pesos (0,25; 0,75; 1,5; 0,25; 0,25), con credito parcial F1 de 0,25 para Task 2 y presupuestos compactos de longitud (350+35M de codigo y 250+95M de traza, donde M = N_cone en Task 1 y N en Task 2). La configuracion de inferencia reportada es K=8 en Test 1 y K=16 en Tests 2-3, con T=1.0, top_p=0.95, top_k=20, max_tokens=20480 y modo thinking desactivado (`enable_thinking=False`).

## Capacidades
- Generacion de texto y razonamiento especializado en argumentacion: semantica fundamentada, ataques y etiquetado multi-etiqueta con testigos.
- Salida estructurada en formato "codigo y luego traza", con linea final `Answer:` parseable.
- Razonamiento iterativo asistido por la escritura de codigo Python como andamiaje cognitivo durante el entrenamiento (en inferencia no se ejecuta el codigo).
- Autoconsistencia: genera K muestras independientes y las agrega por votacion, lo que mejora la fiabilidad de la prediccion.
- Compatible con el chat template de Qwen3.5 con la etiqueta de control `enable_thinking=False`, es decir, admite modo thinking desactivable.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni multilingueismo: el modelo esta ajustado solo para ingles y para las dos subtareas de PART 2027.

## Casos de uso
- **Participacion en la tarea compartida PART 2027**: reproduccion directa del envio oficial KG_2 Joint sobre los conjuntos Test 1, Test 2 y Test 3, con K=8 o K=16 muestras y agregacion por votacion para obtener las predicciones finales.
- **Clasificacion de ataques entre argumentos (Task 1)**: dado un marco argumentativo en forma de cuestion, se pide al modelo que determine si existe un ataque; con K=8 muestras y mayoria yes/no se obtienen F1 de clama de 0,983 y F1 de testigo de 0,994 en Test 1.
- **Identificacion de testigos en etiquetado multi-etiqueta (Task 2)**: el modelo emite un conjunto de testigos y se conservan los presentes en mas del 50% de las muestras validas, alcanzando F1 de testigo de 0,836 en Test 2.
- **Investigacion educativa en argumentacion**: usar las trazas en lenguaje natural en formato "code-then-trace" como explicaciones sobre por que un argumento ataca a otro, aprovechando que la traza se genera sin ejecutar codigo.
- **Generacion de datos sinteticos de entrenamiento**: el autor reporta un corpus sintetico de codigo abierto (`oss_train_1200`, hasta 80 palabras) que se pueden usar como base para refinar o evaluar otros modelos de razonamiento argumentativo.
- **Pipeline de investigacion con vLLM**: el ejemplo de uso incluido (carga con `LLM(model=REPO_ID, max_model_len=32768, dtype="bfloat16")`, `SamplingParams(n=8, temperature=1.0, top_p=0.95, top_k=20, max_tokens=20480)`) sirve como plantilla para servir el modelo en un endpoint local de alto throughput dentro de un servicio de investigacion.
- **Comparacion de metodos de RL para razonamiento formal**: dado que el modelo incluye estado base, pesos de recompensa y presupuestos de longitud, es un punto de partida para reproducir o modificar el esquema GRPO en tareas de semantica fundamentada.

## Benchmarks y rendimiento
Resultados oficiales publicados en la model card (Test 1, Test 2 y Test 3, 1.000 problemas cada uno; Claim = Task 1 macro-F1; Exact = Task 2 exactitud estricta; Witness = Task 2 F1 de testigo medio por problema):

| Sistema | Test 1 Claim F1 | Test 1 Exact | Test 1 Witness F1 | Test 2 Claim F1 | Test 2 Exact | Test 2 Witness F1 | Test 3 Claim F1 | Test 3 Exact | Test 3 Witness F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base `Qwen3.5-4B` (1 muestra greedy) | 0,748 | 0,258 | 0,652 | 0,643 | 0,034 | 0,170 | 0,351 | 0,001 | 0,015 |
| KG_2 Joint (este modelo) | 0,983 | 0,939 | 0,994 | 0,899 | 0,300 | 0,836 | 0,618 | 0,003 | 0,302 |

Las cifras de Exact en Test 2 (0,300) y Test 3 (0,003) son bajas en terminos absolutos; en Test 3 el modelo gana sobre el base en Claim y Witness pero la exactitud estricta es practicamente nula, algo que conviene tener en cuenta antes de usar esta variante fuera del contexto de la tarea compartida.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Con 4,539.265.536 parametros en `bfloat16` ocupan unos 9,1 GB solo en pesos; el ejemplo de carga de vLLM usa `dtype="bfloat16"` y `max_model_len=32768`, de modo que la KV cache y el overhead del servidor se anaden sobre esa base.
- GPUs recomendadas: no se indican GPU concretas ni modelo (no disponible). Por tamano, cualquier GPU con >=24 GB (RTX 4090, L40S, A10G de 80 GB o A100/H100) deberia poder alojar el modelo en `bfloat16` con margen para KV cache; en consumer GPU de 16 GB requeriria cuantizacion, no documentada por el autor.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en `bfloat16` segun el conteo de parametros, pero el autor no lo detalla (no disponible).
- Opciones de despliegue: el ejemplo oficial usa vLLM (`from vllm import LLM, SamplingParams`), Hugging Face Transformers con `huggingface_hub` para `demos.json` y el chat template de Qwen3.5 con `tokenizer.apply_chat_template`. No se proporcionan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El ejemplo fija K=8 (Test 1) y K=16 (Tests 2-3), `max_tokens=20480`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, lo que implica multiples generaciones por prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PART 2027 (Test 1 Claim F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4,54B | no disponible | 0,748 (1 muestra greedy) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-part2027-joint (este) | 4,54B | no disponible (ejemplo vLLM: 32768) | 0,983 (K=8) | Apache 2.0 | Hugging Face |
| Otros envios a PART 2027 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible otros sistemas comparables de la misma categoria o tamano; la unica comparativa formal es contra el modelo base.

## Limitaciones y advertencias
- El ajuste esta orientado a las dos subtareas de PART 2027 (clasificacion binaria y multi-etiqueta con testigos) y a formato de salida "code-then-trace"; fuera de ese dominio el comportamiento no esta documentado y puede degradarse respecto al base.
- Solo cubre ingles (`en`); no hay garantia de funcionamiento en castellano ni en otros idiomas.
- La exactitud estricta en Test 2 (0,300) y Test 3 (0,003) es baja, aunque la recompensa por testigos y F1 sea alta; deben interpretarse los resultados segun la metrica de la tarea.
- El requisito de K=8/K=16 muestras y votacion multiplica el coste de inferencia frente a una decodificacion greedy; el ejemplo usa `max_tokens=20480`, lo que implica respuestas largas.
- Dependencia del modo thinking desactivado: la model card indica explicitamente `enable_thinking=False`; si se deja activo, el formato de salida puede romperse y la agregacion por `Answer:` fallar.
- El sandbox de Python solo se usa en entrenamiento; en inferencia no se valida el codigo generado, por lo que el modelo puede escribir codigo incorrecto y aun asi acertar por la traza.
- Licencia Apache 2.0 sobre los pesos fabricados; los tres episodios de demostracion de `demos.json` provienen de `michiel/argpart` con licencia CC BY-SA 4.0, cuyas obligaciones de atribucion y compartir-igual se aplican a las demostraciones copiadas del repositorio.
- Riesgo de sesgo y de alucinacion: no se han publicado evaluaciones de sesgo ni de alucinacion en la informacion disponible.
- El autor declara que no se uso ejecucion de codigo en inferencia ni APIs comerciales para construir o ejecutar el envio; esto conviene verificarlo si se reutiliza el pipeline en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/konstantgr/Qwen3.5-4B-part2027-joint
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos de la tarea: https://huggingface.co/datasets/michiel/argpart
- Referencia al articulo (model card): "KG at PART 2027: Code-Scaffolded Reinforcement Learning for Argumentative Reasoning", Konstantin Grotov, ArgMining 2027.
- Repositorio del codigo o paper completo: no disponible en la informacion proporcionada.
- Demos de inferencia: `demos.json` dentro del repositorio de Hugging Face del modelo.
