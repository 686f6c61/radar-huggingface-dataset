# hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft

## Resumen

Halo dictation cleanup (Qwen2.5-0.5B SFT) es un ajuste fino supervisado del modelo Qwen2.5-0.5B-Instruct orientado a una tarea muy concreta: limpiar y corregir transcripciones de dictado. Lo desarrolla el usuario hemlo231 y se publica como checkpoint intermedio del modelo final, que anade una etapa de DPO (optimizacion directa de preferencias) sobre esta misma politica. Su interes es practico: demuestra como un modelo de apenas 494 millones de parametros puede especializarse en una tarea de postprocesado de texto con un coste de inferencia minimo.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) y se ha entrenado con la herramienta Halo 1.3.0 mediante un ajuste fino completo sobre 6.024 ejemplos revisados, durante 2 epocas y 754 pasos. La ventana de contexto de entrenamiento es de 512 tokens, coherente con la naturaleza de las entradas (fragmentos de dictado). Esta pensado para integrarse en un pipeline de voz a texto donde se corrige puntuacion, muletillas y errores de reconocimiento antes de entregar el texto final.

Es relevante ahora porque ejemplifica una tendencia: modelos pequenos y especializados que superan en su nicho a modelos generalistas mucho mayores a una fraccion del coste. Su licencia Apache 2.0 y su formato estandar (safetensors, transformers) facilitan su despliegue en entornos con recursos limitados. No obstante, al ser un checkpoint intermedio, el autor recomienda usar el modelo final con DPO para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de entrenamiento); contexto nativo de Qwen2.5-0.5B no disponible en la informacion |
| Tipos de cuantizacion | no disponible en la informacion (pesos en safetensors, cuantizable a GGUF/AWQ por herramientas externas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de Qwen/Qwen2.5-0.5B-Instruct, revision `7ae5576`. La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con 494 millones de parametros. El entrenamiento se realizo con Halo 1.3.0 en su etapa SFT, sobre 6.024 ejemplos revisados procedentes del dataset hemlo231/halo-dictation-cleanup-data (fichero `sft_train.jsonl` mas 24 filas de `data/seed.jsonl`). La configuracion fue: 2 epocas, batch de 16, tasa de aprendizaje 2e-5, longitud maxima 512, semilla 42 y 754 pasos totales.

La tarea de entrenamiento es la limpieza de dictado: recibir una transcripcion ruidosa y devolver el texto corregido, aplicando correcciones sin introducir ediciones accidentales. El checkpoint publicado sirve ademas como politica inicial y referencia congelada para la etapa DPO del modelo final. No se documentan innovaciones arquitectonicas adicionales (no hay decodificacion especulativa, atencion lineal ni mecanismos hibridos); la contribucion es el dataset y el procedimiento de especializacion.

## Capacidades

- Limpieza y correccion de transcripciones de dictado en ingles: puntuacion, mayusculas, muletillas y errores de reconocimiento.
- Generacion de texto conversacional heredada de Qwen2.5-0.5B-Instruct.
- Aplicacion de correcciones controladas: el entrenamiento mide explicitamente las "ediciones accidentales" para penalizar cambios no solicitados.
- Seguimiento de un system prompt especifico (el de `dictation/corpus.py` en el repositorio de codigo) que define el comportamiento de limpieza.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Postprocesado de dictado por voz: el modelo recibe la salida cruda de un ASR y devuelve el texto limpio con puntuacion y mayusculas corregidas; su ventana de 512 tokens encaja con fragmentos de dictado de uno o dos parrafos.
- Integracion en herramientas de productividad: extensiones de escritura por voz que necesitan corregir el texto antes de insertarlo en un editor, con latencia baja gracias a los 494 millones de parametros.
- Transcripcion de reuniones y notas: limpieza de segmentos transcritos antes de almacenarlos o resumirlos, reduciendo ruido y repeticiones.
- Accesibilidad: sistemas de entrada por voz para usuarios con movilidad reducida, donde la correccion automatica mejora la calidad del texto final.
- Pipeline de subtitulado: normalizacion de segmentos transcritos para generar subtitulos legibles, corrigiendo puntuacion y eliminando muletillas.
- Base para experimentacion con DPO: al ser el checkpoint SFT y la referencia congelada del modelo final, sirve para reproducir la comparacion SFT frente a SFT+DPO en tareas de limpieza de texto.
- Prototipado en local: su tamano permite ejecutarlo en CPU o en GPU de gama baja para validar un pipeline de dictado antes de escalar.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy sobre dos conjuntos de test:

| Conjunto | Casos | Completamente correctos | Correcciones aplicadas | Ediciones accidentales | Errores criticos |
|---|---|---|---|---|---|
| Test 2 | 292 | 212 | 105 de 172 | 13 de 105 | 63 |
| Test 1 | 412 | 349 | 171 de 224 | 4 de 127 | 37 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494 M de parametros) mas overhead de activaciones y cache KV; en la practica, menos de 2 GB.
- En cuantizacion de 8 bits o 4 bits, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeno para ejecutarse tambien en CPU con latencia aceptable para fragmentos cortos.
- Cabe en GPU consumer practicamente en cualquier modelo con 4 GB de VRAM o mas.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara compatibilidad con endpoints), vLLM, llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-dictation-cleanup-qwen2.5-0.5b-sft | 494 M | 512 (entrenamiento) | Limpieza de dictado (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en la informacion | Proposito general | Apache 2.0 | Hugging Face |
| halo-dictation-cleanup-qwen2.5-0.5b (modelo final) | 494 M | no disponible en la informacion | Limpieza de dictado (SFT + DPO) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de limpieza de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor indica que el modelo enviado es el final con DPO y publica este solo para reproducir la comparacion; para produccion conviene usar el modelo final.
- Los resultados muestran errores criticos no despreciables: 63 sobre 292 casos en Test 2 y 37 sobre 412 en Test 1.
- Se producen ediciones accidentales (13 de 105 correcciones en Test 2), es decir, cambios no solicitados en el texto.
- Solo soporta ingles segun la model card; no se garantiza calidad en castellano u otros idiomas.
- Ventana de contexto de 512 tokens: entradas mas largas deben dividirse en fragmentos.
- Requiere el system prompt especifico del repositorio de codigo para funcionar como se espera; sin el, el comportamiento puede degradarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje, aunque la tarea acota la salida al texto de entrada.
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen2.5-0.5B-Instruct, puede heredar sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b-sft
- Modelo final con DPO: https://huggingface.co/hemlo231/halo-dictation-cleanup-qwen2.5-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/hemlo231/halo-dictation-cleanup-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Herramienta Halo: https://github.com/whitecircle/halo
- Codigo del pipeline de dictado: https://github.com/XERO47/halo/tree/dictation/local_dictation
