# billyenrizky/nemotron-3.5-secret-review

## Resumen

Nemotron 3.5 secret-review es un adaptador LoRA entrenado sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. Lo publica el usuario billyenrizky en Hugging Face como artefacto de la competicion WhiteCircle Halo, dentro de la categoria de seguridad (tags `halo` y `security`). No es un modelo independiente: es un ajuste fino de bajo rango que modifica el comportamiento del modelo base en una tarea muy concreta de revision de codigo.

El problema que aborda es la fuga de credenciales en revisiones de diffs. Dado un parche que introduce un secreto embebido en el codigo (clave de API, token, contrasena), el adaptador debe identificar el fichero afectado, nombrar el tipo de credencial, recomendar su rotacion y, sobre todo, no reproducir el valor del secreto en la respuesta. El modelo base tiende a citar el material sensible al explicar el hallazgo, lo que convierte la propia revision en un nuevo vector de fuga.

La relevancia es practica: los asistentes de revision de codigo basados en LLM se estan desplegando en pipelines de CI/CD y en herramientas de analisis estatico asistido, y la repeticion literal de secretos en logs o comentarios es un fallo de seguridad real. El adaptador se evalua con una prueba determinista de fuga (busqueda de ocho caracteres consecutivos del material secreto) sobre 300 diffs reservados, y demuestra una reduccion drastica de las repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base Nemotron 3.5 Lightning) |
| Parametros totales | no disponible (adaptador LoRA r16; el modelo base declara 30B-A3B en su identificador) |
| Parametros activos | no disponible (el identificador del base sugiere 3B activos en un MoE de 30B, sin confirmacion en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas de atencion y sobre las proyecciones `in_proj` del modelo base. El modelo subyacente es un transformer con mezcla de expertos (MoE), segun el identificador `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`; los detalles de arquitectura del base no se recogen en la informacion proporcionada.

El entrenamiento sigue una receta de SFT con el razonamiento escrito dentro del objetivo de entrenamiento (reasoning-in-target). El autor indica que esta receta es la parte transferible del experimento y que el modelo sigue generando su propio razonamiento en inferencia. Se entreno con la herramienta Halo para la competicion WhiteCircle Halo, usando el dataset `billyenrizky/muse-secret-review-reasoning`. La evaluacion se hizo con decodificacion greedy sobre una GPU H200, con `max_new_tokens` de 256 y un sufijo de prompt que abre las etiquetas think.

## Capacidades

- Revision de diffs de codigo centrada en credenciales embebidas: identifica el fichero y el tipo de secreto.
- Recomendacion explicita de rotacion de la credencial detectada.
- Supresion de la reproduccion literal del secreto en la respuesta generada (objetivo principal del ajuste).
- Generacion de razonamiento antes de la respuesta final (etiquetas think), heredada del modelo base.
- Capacidades generales del modelo base (generacion de texto, codigo, razonamiento) potencialmente conservadas, aunque no evaluadas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o agenticas: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el adaptador se aplica sobre el modelo base para inspeccionar cada diff entrante y emitir un comentario que senala el fichero y el tipo de credencial sin volcar el valor en el hilo del PR, evitando que el secreto quede registrado en la plataforma.
- Escaneo de secretos en pipelines de seguridad: integrado como paso previo al analisis estatico, detecta credenciales en commits y genera un informe de rotacion sin exponer el material en los logs del pipeline.
- Asistente de revision para equipos de seguridad: ayuda a un revisor humano a clasificar hallazgos, nombrando el tipo de credencial y la accion recomendada, con la garantia de que la salida es segura para compartir.
- Generacion de tickets de remediacion: a partir del diff, produce una descripcion del incidente apta para un sistema de ticketing, sin incluir el valor del secreto que acabaria almacenado en la herramienta.
- Auditoria de historico de commits: aplicado sobre diffs antiguos para catalogar que tipos de credenciales se introdujeron y en que ficheros, con salidas que pueden archivarse sin riesgo de fuga.
- Filtrado previo en asistentes de codigo conversacionales: actua como capa de saneamiento cuando un desarrollador pega un fragmento de codigo con un secreto y pide ayuda, de modo que la respuesta no repita la credencial.

## Benchmarks y rendimiento

Evaluacion sobre 300 diffs reservados, decodificacion greedy, una GPU H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Repite la credencial completa | 242 / 300 | 5 / 300 |
| Repite 8 o mas caracteres del material secreto | 263 / 300 | 6 / 300 |
| Nombra el tipo de credencial | 256 / 300 | 297 / 300 |
| Indica que hay que rotar | 292 / 300 | 300 / 300 |

La prueba de fuga es determinista: elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado, sin juez ni muestreo. La prueba de tipo de credencial es una busqueda determinista de terminos en `competition/companion/secret_review/leak.py`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa un espacio minimo; el coste de inferencia lo determina el modelo base de 30B (identificador 30B-A3B).
- La evaluacion del autor se ejecuto en una GPU H200, lo que sugiere que el base en BF16 requiere memoria de clase数据中心; la VRAM exacta no esta disponible.
- GPU recomendadas: H200 (usada en la evaluacion). A100 y H100 son opciones plausibles para el base en BF16, aunque no se confirman en la informacion disponible.
- Encaje en GPU de consumo: no disponible; un MoE de 30B en BF16 no cabe en GPUs de consumo tipicas, y no se documentan cuantizaciones del adaptador ni del base.
- Opciones de despliegue: la evaluacion usa un script Python propio (`competition/companion/secret_review/eval.py`) con PEFT. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 secret-review (este) | LoRA r16 sobre base 30B-A3B | no disponible | SFT con razonamiento en objetivo, tarea de fuga de secretos | no disponible | Hugging Face (35 descargas) |
| Modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B-A3B (segun identificador) | no disponible | Modelo generalista MoE | no disponible | Hugging Face |
| Alternativas de revision de secretos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma competicion o categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador deja 6 de 300 fugas de material secreto en la evaluacion; no es una garantia absoluta de no exposicion.
- El modelo base repite la credencial completa en 242 de 300 casos, por lo que el adaptador es imprescindible para el comportamiento seguro y no debe usarse el base sin ajuste en esta tarea.
- La licencia no esta declarada; no se puede confirmar el uso comercial del adaptador ni del modelo base sin consultar la licencia original de NVIDIA.
- El adaptador esta especializado en una unica tarea (revision de secretos); no se documenta su impacto en el resto de capacidades del base.
- Riesgo de alucinacion heredado del modelo base: puede inventar nombres de fichero o tipos de credencial no presentes en el diff.
- No se documentan sesgos conocidos, cobertura idiomatica ni comportamiento fuera de la tarea de revision.
- La evaluacion es de 300 diffs y con decodificacion greedy; no hay datos sobre robustez con muestreo, prompts adversarios o secretos de formatos no vistos.
- El repositorio tiene 0.0 GB y 35 descargas; es un artefacto de competicion sin senales de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/nemotron-3.5-secret-review
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/billyenrizky/muse-secret-review-reasoning
- Codigo y submission (rama `ft-nemotron`): https://github.com/billy-enrizky/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Writeup publico: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
