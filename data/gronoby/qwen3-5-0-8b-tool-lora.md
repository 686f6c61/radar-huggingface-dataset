# Gronoby/qwen3.5-0.8b-tool-lora

## Resumen

Gronoby/qwen3.5-0.8b-tool-lora es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Gronoby. Su objetivo es especializar un modelo de 0,8 B parámetros en detección de llamadas a herramientas (*tool calling* / *function calling*): recibe una lista de funciones disponibles y una consulta del usuario, y devuelve un único objeto JSON compacto con la forma `{"calls":[{"name":"...","arguments":{...}}]}` o `{"calls":[]}`.

El adaptador fue entrenado con las 5000 muestras de `train.jsonl` del repositorio de la tarea HW3 más 1250 ejemplos sintéticos sin herramienta (un 20 % adicional) cuya lista de herramientas había sido podada para forzar la respuesta vacía. Emplea 10 223 616 parámetros entrenables con rango 16 sobre las diez proyecciones lineales nombradas del transformer, manteniendo congelados los pesos base.

Es relevante porque demuestra que un ajuste LoRA muy ligero, entrenado en una única T4 de 16 GB en unos 40 minutos, mejora la exactitud de selección de herramientas de 0,33 (zero-shot del base) a 0,81 en el conjunto de desarrollo, con un 100 % de salidas parseables frente al 90,8 % del base zero-shot. El repositorio solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-0.8B) con adaptador LoRA sobre las proyecciones lineales |
| Parametros totales | 0,8 B (modelo base) más 10 223 616 parámetros entrenables del adaptador |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la longitud máxima usada en entrenamiento fue 1152 tokens) |
| Tipos de cuantizacion | no disponible (el entrenamiento usó fp16 con base en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el modelo base no se distribuye en este repo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, aplicado a las diez proyecciones lineales con nombre: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`, `gate_proj`, `up_proj` y `down_proj`. Los pesos del modelo base permanecen congelados. El número total de parámetros entrenables es de 10 223 616.

El entrenamiento consistió en 1 época, 391 pasos de optimizador, tamaño de lote efectivo de 16 (`batch_size=2 × grad_accum=8`), `max_length` de 1152, tasa de aprendizaje de 2e-4 con decaimiento coseno, calentamiento del 3 %, `weight_decay` de 0,01, *gradient checkpointing* y *autocast* en fp16 con `GradScaler` sobre pesos base en fp32. Los lotes se agruparon por longitud. Se ejecutó en una Tesla T4 de 16 GB en aproximadamente 40 minutos, con un pico de unos 10,3 GB asignados y unos 11,9 GB reservados. Los datos incluyen las 5000 muestras de `train.jsonl` más 1250 ejemplos sintéticos sin herramienta (semilla 20261224) construidos eliminando las herramientas invocadas en la respuesta dorada y poniendo `answers=[]`.

El formato de prompt esperado usa la plantilla de chat del base con `enable_thinking=False`, un mensaje de sistema que solicita exclusivamente un objeto JSON compacto `{"calls":[{"name":"...","arguments":{...}}]}` o `{"calls":[]}`, y un mensaje de usuario con la forma `Available functions (JSON):\n<lista JSON compacta>\n\nUser query:\n<consulta>`. La generación debe ser voraz (`do_sample=False`) con `max_new_tokens=512`.

## Capacidades

- *Tool calling* y *function calling*: devuelve un objeto JSON con la herramienta seleccionada y sus argumentos, o una lista vacía cuando no procede ninguna llamada.
- Selección de herramienta con distracción: entrenado con herramientas señuelo en la lista disponible, manteniéndolas incluso en los ejemplos negativos sintéticos.
- Generación de texto subyacente del modelo base Qwen/Qwen3.5-0.8B (no modificada por el adaptador).
- Decodificación en modo JSON parseable: 100 % de las 300 muestras de desarrollo y 100 % de las 500 muestras de test producen salida parseable.
- Modo de razonamiento desactivado de forma explícita en el formato de prompt (`enable_thinking=False`); no se documenta rendimiento con razonamiento activado.
- Multilingüe: no disponible como dato explícito; hereda las capacidades idiomáticas del modelo base, que no se especifican en la model card.
- Multimodalidad, visión, audio, agentes multi-paso persistentes: no disponible.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el adaptador devuelve en cada turno el identificador de la función a invocar y sus argumentos, permitiendo despachar a un backend distinto (calendario, correo, búsqueda) sin un clasificador separado, con una latencia baja al ejecutarse sobre un modelo de 0,8 B.
- Automatización de RPA y agentes de escritorio: dado un catálogo de operaciones disponible en JSON y la instrucción del usuario, el modelo emite la llamada exacta que un orquestador traduce a acciones sobre el sistema.
- Integración en pipelines de CI/CD para clasificación de incidencias: el modelo decide, a partir de una descripción textual y de la lista de acciones de remediación disponibles, si hay que ejecutar alguna (por ejemplo, relanzar un job, abrir un ticket) o ninguna.
- Datos sintéticos etiquetados para entrenar clasificadores de menor calidad o para evaluar detectores de llamadas: ejecutar el adaptador sobre consultas en bloque y obtener JSON con la estructura de anotación `calls`.
- Enrutador de bajo coste en producción *edge* o en dispositivos con Raspberry Pi/GPU de gama de entrada: el adaptador pesa unos 10,2 M parámetros y el base cabe cuantizado en CPU, permitiendo un clasificador de herramientas con huella mínima en lugar de invocar un modelo grande.
- Ejemplos negativos controlados: en aplicaciones donde el modelo debe rehusar llamar a una función cuando ninguna encaja (chat general), el 98,3 % de exactitud en la categoría «sin herramienta» del conjunto de desarrollo lo hace adecuado como filtro previo a un LLM mayor.
- Investigación y reentrenamiento docente: servir de referencia reproducible (semilla, número de pasos, hiperparámetros y métricas) para experimentos de ajuste fino LoRA de bajo presupuesto en una única GPU de 16 GB.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo (300 ejemplos) con generación voraz, comparados con el modelo base en zero-shot y few-shot:

| Metrica | Adaptador LoRA | Base zero-shot | Base 3-shot |
|---|---|---|---|
| Accuracy (seleccion exacta) | 0,8100 | 0,3300 | 0,3800 |
| Name accuracy | 0,9833 | no disponible | no disponible |
| Parse share | 1,0000 | 0,908 | no disponible |
| Accuracy con herramienta | 0,7667 | no disponible | no disponible |
| Accuracy sin herramienta | 0,9833 | no disponible | no disponible |

Conjunto de test: 500 de 500 identificadores presentes, con `parse share` de 1,0000 frente a 0,908 del modelo base zero-shot. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: unos 10,3 GB asignados en entrenamiento (11,9 GB reservados) sobre el modelo base en fp32 con autocast fp16. Para inferencia en fp16 del base (unos 1,6 GB de pesos) más el adaptador (unos 20 MB en fp16), el total rondaría 2 GB de VRAM, aunque el dato no figura en la model card.
- GPUs de referencia: Tesla T4 de 16 GB, única GPU indicada en la model card para el entrenamiento.
- Cabe con holgura en GPUs de consumo con 6-8 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090) si el base se carga en fp16; en cuantización de 4 bits el modelo base ocuparía menos de 1 GB, aunque no se documenta el mecanismo de cuantización probado.
- Opciones de despliegue: `transformers` con PEFT o `peft` como se indica en la model card; se puede convertir el adaptador a GGUF para llama.cpp/Ollama si se fusiona previamente con el base, aunque no está documentado en el repositorio. vLLM y TGI soportan adaptadores LoRA pero no se detalla su funcionamiento con este adaptador.
- Latencia y throughput: no se publican mediciones. Se conoce que el entrenamiento de 391 pasos con lote efectivo 16 completó en unos 40 minutos en T4; la inferencia no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gronoby/qwen3.5-0.8b-tool-lora (este) | 0,8 B + 10,2 M LoRA | no disponible | Acc 0,81 dev (300 muestras) | no disponible | HF, peft |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Acc 0,33 zero-shot / 0,38 3-shot | no disponible | HF |
| Otros adaptadores LoRA de tool calling para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables específicos de tool calling en el rango de 0,8 B en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio ni en la model card; no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen/Qwen3.5-0.8B, tampoco indicada.
- Solo se distribuyen los pesos del adaptador; es obligatorio descargar y cargar el modelo base por separado.
- El formato de prompt es estricto: plantilla de chat con `enable_thinking=False`, mensaje de sistema con la petición exacta de JSON y mensaje de usuario con la plantilla `Available functions (JSON):\n...\n\nUser query:\n...`. Cualquier desviación puede degradar la calidad de la salida; no hay margen documentado.
- El modelo está entrenado para devolver siempre una lista `calls` (posiblemente vacía) y no para generar texto conversacional; se recomienda usar solo como componente de enrutamiento.
- La inferencia debe hacerse con `do_sample=False` y `max_new_tokens=512`; otros ajustes no están validados.
- Riesgo de alucinación: cuando la consulta es ambigua, el adaptador tiende a preferir una herramienta (accuracy con herramienta 0,7667) frente a rehusar; conviene aplicar validación de esquema JSON y de nombres de herramientas en la capa de alrededor.
- Idiomas no documentados; no hay información sobre rendimiento en consultas en castellano ni en otros idiomas distintos del inglés.
- Sesgos no evaluados: no hay estudios de sesgo en la model card.
- En el conjunto de desarrollo la exactitud llega a 0,81 pero la exactitud en la categoría con herramienta es inferior (0,7667); para aplicaciones críticas el adaptador debería usarse solo como primer paso o con verificación humana.
- El contexto máximo de entrenamiento fue de 1152 tokens; catálogos de herramientas o consultas más largas pueden degradar el rendimiento.
- El adaptador se entrenó solo 1 época sobre 6250 ejemplos; no está probado en dominios con esquemas de herramientas sustancialmente distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gronoby/qwen3.5-0.8b-tool-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de la tarea HW3 (referenciado en la model card, sin URL): se menciona el comando `python predict.py --adapter <this-repo-id> --input data/test_inputs.jsonl --output test_answers.jsonl`, pero no se proporciona enlace directo.
