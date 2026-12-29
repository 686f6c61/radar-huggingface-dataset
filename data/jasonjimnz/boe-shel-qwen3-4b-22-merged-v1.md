# jasonjimnz/BOE-SHEL-qwen3-4b-22-merged-v1

## Resumen
BOE-SHEL-qwen3-4b-22-merged-v1 es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B, publicado por el usuario jasonjimnz en Hugging Face con licencia MIT. Se trata de un fine-tune mediante LoRA fusionado (`merge_and_unload` con PEFT) orientado a la generacion de texto en ambito legal y en lengua espanola, segun las etiquetas de la model card (`instruct`, `legal`, `es`, `lora-merged`, `boe-shel`).

El modelo no introduce una arquitectura nueva: hereda integramente la arquitectura y el entrenamiento base de Qwen3-4B, y solo anade un ajuste LoRA entrenado con un dataset privado generado en el marco del loop de entrenamiento BOE-SHEL. Es relevante como ejemplo de una cadena de iteraciones de fine-tuning continuo sobre checkpoints fusionados, donde cada iteracion parte del merge de la anterior.

La informacion publicada es muy escasa: no se han registrado evaluaciones, el dataset no se publica y no se detallan hiperparametros de entrenamiento. Por tanto, la ficha refleja los datos verificables del Hub y marca como "no disponible" todo lo no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha del autor; el formato safetensors publicado es compatible con cuantizacion posterior mediante herramientas estandar |
| Idiomas soportados | no disponible (etiqueta `es` en la model card, sin lista oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); repositorio de 8,1 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de la familia Qwen3. Sobre esa base se ha entrenado una LoRA en un entorno descrito como "Nan dedicated GPUs" con datos en formato JSONL de mensajes (`messages`), y posteriormente se ha fusionado con `merge_and_unload` de PEFT en CPU para publicar pesos completos en safetensors.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset (descrito como sub-dataset privado generado para el tema y almacenado en RustFS, no publicado), ni si hubo fases de RLHF, DPO o SFT adicionales. La model card indica que la iteracion pertenece a una cadena (`ckpt-qwen3-4b-22-it1`, tematica `22`, iteracion `2`) en la que cada paso entrena sobre el `merged` de la anterior. No hay innovaciones tecnicas adicionales documentadas: no se mencionan decodificacion especulativa, atencion lineal ni modos de razonamiento especificos; cualquier comportamiento de razonamiento o de "etiquetas think" proviene del modelo base, no se confirma en la model card.

## Capacidades
- Generacion de texto conversacional en formato instruct, segun la etiqueta `instruct`.
- Enfoque tematico legal y en espanol, segun las etiquetas `legal` y `es`.
- Compatible con `text-generation-inference` y con la API de transformers (`AutoModelForCausalLM`, `AutoTokenizer`).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; solo hay etiqueta `es` sin lista de idiomas.
- Capacidades especiales (modo thinking explicito, vision, audio): no disponibles en la documentacion.

## Casos de uso
- Asistencia en consulta legal en espanol: el fine-tune se especializa en tematica legal y puede emplearse como asistente conversacional para resumir o explicar normativa; la ausencia de evaluaciones obliga a validar la calidad con muestras propias antes de un uso productivo.
- Prototipos de extraccion de informacion sobre documentos legales (por ejemplo, identificar articulos, plazos o referencias) dentro de pipelines de transformers con prompts de sistema estrictos.
- Generacion de borradores de comunicaciones administrativas o de contenido basico sobre tematica legal, con revision humana obligatoria.
- Investigacion academica sobre cadenas de fine-tuning LoRA incrementales: el modelo sirve como objeto de estudio de un loop de entrenamiento (`train/chain.py`) que fusiona y publica checkpoints iterativamente.
- Despliegue experimental en infraestructura propia con TGI o vLLM para medir la deriva de calidad respecto a Qwen/Qwen3-4B base en tareas legales.
- Base de partida para nuevos fine-tunes: al publicarse en safetensors completos y con licencia MIT, es facilmente adaptable mediante nuevas LoRA sobre el checkpoint fusionado.
- Evaluacion comparativa de utilidad de un dataset especializado privado frente al modelo base en prompts en espanol de ambito legal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de contexto y activaciones; en la practica se recomiendan 12-16 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 4,5-5 GB de pesos; en 4 bits (GGUF Q4): en torno a 2,5-3 GB.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para despliegue con vLLM/TGI en produccion; NVIDIA RTX 4090 (24 GB) para alto throughput en un solo dispositivo.
- GPUs de consumo compatibles: cabe en tarjetas con 8 GB o mas en cuantizacion 8 bits, y en tarjetas con 6 GB o mas en cuantizacion 4 bits; la propia cadena se entreno sobre hardware descrito como "GB10 dedicated GPUs".
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (requiere conversion previa a GGUF) y text-generation-inference, marcado como compatible en las etiquetas del Hub.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-22-merged-v1 | 4,02B | no disponible | sin benchmarks publicados | MIT | Hugging Face (0 descargas, 0 likes al publicarse) |
| Qwen/Qwen3-4B (base) | ~4B | no disponible en esta ficha | no disponible aqui | MIT (segun modelo base) | Hugging Face; referencia del ajuste |
| Otros fine-tunes legales en espanol de ~4B | no disponible | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de alternativas equivalentes dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Sin evaluaciones publicadas: no hay evidencia cuantitativa sobre la mejora o la degradacion respecto a Qwen/Qwen3-4B en tareas legales o en espanol.
- Dataset privado y no documentado: no es posible auditar la composicion, licencia o calidad de los datos de entrenamiento, lo que agrava el riesgo de sesgos o de alucinaciones en un dominio sensible como el juridico.
- Riesgo de alucinacion especialmente relevante en contenido normativo o legal; cualquier salida debe ser validada por profesionales antes de su uso.
- Licencia MIT: permite uso comercial y modificacion, pero no ofrece garantias sobre los datos de entrenamiento, cuya procedencia no se aclara.
- Idiomas soportados no confirmados: la etiqueta `es` no garantiza un rendimiento uniforme en todas las variantes del espanol ni impide que el modelo responda en otros idiomas.
- Repositorio recien creado (publicado el 29 de diciembre de 2026) sin descargas ni likes, y con la model card generandose automaticamente por el loop de entrenamiento; la documentacion puede ser incompleta o cambiar sin revision manual.
- Longitud de contexto no indicada en la informacion disponible: debe verificarse con la configuracion del tokenizer y del modelo base antes de planificar despliegues con ventanas largas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-22-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
