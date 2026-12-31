# luriel07/argentum-35b

## Resumen

Argentum-35B es un adaptador LoRA publicado por luriel07 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. Su objetivo no es mejorar la capacidad del modelo base, sino forzar que responda por defecto en castellano rioplatense (argentino) con voseo consistente y sin necesidad de un system prompt dialectal.

El adaptador se distribuye unicamente en formato GGUF LoRA cuantizado en `q8_0` (200 tensores, 35,1 MB) para su uso con llama.cpp, lo que lo convierte en una pieza muy ligera de integrar sobre una copia cuantizada del modelo base. Es una primera version experimental: el propio autor indica que cambia el dialecto y no la capacidad, que empata con el base en matematicas y codigo y que pierde 2,0 puntos de media en cuatro benchmarks en castellano.

Su relevancia ahora es metodologica: demuestra que la adaptacion dialectal de un MoE grande puede hacerse con 1.124 conversaciones generadas por autodestilacion del propio modelo base y unas 4 horas de computo en 2x NVIDIA T4, lo que abre la puerta a adaptaciones de bajo coste a variantes regionales del castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atencion, adaptado mediante LoRA sobre las proyecciones de atencion |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de despliegue usa `-c 8192` y el entrenamiento se hizo con 1.024 tokens de longitud maxima |
| Tipos de cuantizacion | Adaptador: GGUF LoRA `q8_0`. Base de entrenamiento y evaluacion: `UD-Q4_K_XL` (36,6 GB). Otras cuantizaciones del base no fueron probadas |
| Idiomas soportados | Espanol (variante rioplatense/argentina) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA); no carga en Transformers ni PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35B totales y 3B activos. El LoRA se entrena sobre el GGUF empaquetado en 4 bits con Unsloth y el `SFTTrainer` de TRL, con rango 16, alpha 16 y dropout 0. Los modulos objetivo son exclusivamente de atencion: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`, lo que da 130 modulos adaptados (260 tensores LoRA, 200 tras la conversion a GGUF que fusiona las proyecciones combinadas). La perdida es entropia cruzada unicamente sobre el turno final del asistente, con AdamW a 1e-4, programacion coseno con 20 pasos de calentamiento, batch 1 con 4 pasos de acumulacion, 1 epoca y 281 pasos, semilla 7. La perdida de entrenamiento bajo de aproximadamente 0,59 a 0,37. La perdida de validacion y las versiones exactas de las librerias no se reportan.

Los datos son 1.124 conversaciones de entrenamiento y 59 de validacion, todas generadas por autodestilacion del propio Qwen4-35B-A3B con un system prompt rioplatense, thinking desactivado (temperatura 0,7, top-p 0,8, top-k 20, hasta 600 tokens). Las instrucciones provienen de dos fuentes: prompts en castellano del dataset `bertin-project/oasst2_es_instruct_hf` y prompts escritos por Qwen4 sobre unos 40 temas cotidianos argentinos, esta segunda fuente limitada al 45% del tamano objetivo. Un pase de normalizacion basado en reglas convierte los verbos a voseo y se descartan las respuestas truncadas, las que contienen formas de *tu*, *usted* o *vosotros*, las que mencionan identidades de modelo o las que caen fuera de 20 a 2.400 caracteres; como maximo el 40% del conjunto puede carecer de formas de segunda persona. Se aplico descontaminacion eliminando prompts y respuestas con cualquier secuencia de 8 palabras compartida con Global-MMLU-Lite, INCLUDE, Belebele o MGSM; en matematicas, codigo y AIME se retiraron los elementos solapados de la evaluacion. La rejilla ARC no se filtro. El autor no distribuye los ejemplos porque la parte de OASST2 contiene mensajes escritos por voluntarios no revisados individualmente, aunque el codigo regenera un conjunto equivalente.

El computo total fue una sesion de Kaggle con 2x NVIDIA T4 de 16 GB durante 4 h 16 min, de las cuales 36 min fueron compilacion de llama.cpp y unos 56 min fueron pasos de optimizador a unos 12 s por paso; el resto se dedico mayoritariamente a la generacion de datos.

## Capacidades

- Generacion de texto conversacional en castellano rioplatense con voseo consistente por defecto, sin system prompt.
- Razonamiento, matematicas y programacion heredados del modelo base; el autor reporta empate con el base en matematicas y codigo (245 aciertos frente a 246 sobre 296 elementos).
- Modo thinking desactivado durante el entrenamiento; la model card documenta el parametro `enable_thinking: false` en el prompt de chat para replicar la configuracion de entrenamiento.
- Soporte de llama.cpp con plantilla Jinja (`--jinja`) y servidor compatible con la API de chat completions de OpenAI.
- Adaptacion dialectal experimental de bajo coste, orientada a investigacion.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Chat y asistencia conversacional en castellano rioplatense: encaja en productos dirigidos a usuarios argentinos que esperan voseo natural sin que el operador tenga que inyectar un prompt dialectal, reduciendo el coste de mantener plantillas por region.
- Evaluacion de tecnicas de adaptacion dialectal de bajo coste: el repositorio de codigo permite regenerar el conjunto de datos y repetir el LoRA sobre otros MoEs cuantizados, sirviendo como referencia metodologica para grupos de investigacion con presupuesto de 2x T4.
- Prototipado rapido con llama.cpp: el adaptador pesa 35,1 MB, por lo que se puede experimentar con distintos system prompts o dialectos sin duplicar los 36,6 GB del modelo base.
- Redaccion y parafraseo de textos con registro argentino: para correccion de estilo o reescritura de material generado en neutro hacia voseo, con la cautela de que el autor excluye cualquier ambito donde un dato inventado pueda causar daño.
- Despliegue en servidor local de integracion continua: al cargar como `--lora` sobre `llama-server` con `--jinja`, se integra en un servicio compatible con la API de chat completions para pruebas de regresion de estilo dialectal.
- Investigacion sobre autodestilacion: el ejemplo de generar respuestas objetivo con system prompt rioplatense a partir del propio modelo base es directamente reutilizable para otras variantes regionales del castellano o incluso para otros idiomas.
- Formacion y demostraciones didacticas: como caso ilustrativo de LoRA de rango 16 sobre un MoE cuantizado, mostrando que las ganancias se concentran en las proyecciones de atencion.
- Generacion asistida en dominios creativos o de marketing con tono argentino: utilizable para borradores de publicaciones o guiones, siempre con revision humana y verificacion factica independiente.

## Benchmarks y rendimiento

| Metrica | Argentum-35B | Qwen4 original | Qwen4 + system prompt |
|---|---:|---:|---:|
| Voseo limpio (40 prompts) | 97,5 | 25,0 | 90,0 |
| Media de cuatro benchmarks en castellano (1.200 elementos) | 84,6 | 86,6 | 86,4 |
| Matematicas, codigo y thinking (296 elementos, aciertos) | 245 | 246 | n/d |

Protocolo: todos los sistemas se ejecutaron el 2026-12-29 sobre 2x T4 con pesos GGUF en 4 bits, llama.cpp y un mismo arnes de evaluacion; cada resultado proviene de una sola ejecucion. Los cuatro benchmarks en castellano incluyen seleccion multiple de Global-MMLU-Lite, INCLUDE, Belebele y MGSM segun la descripcion disponible, aunque la model card queda truncada en la seccion de protocolo, por lo que no se dispone del desglose completo por benchmark ni de otros datos como HumanEval o GSM8K en cifras absolutas.

## Requisitos de hardware

- VRAM y memoria combinada: el autor indica prever aproximadamente 40 GB de suma entre GPU y memoria del sistema con el adaptador sobre `unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL` (36,6 GB de pesos base mas 35,1 MB de adaptador).
- GPU recomendadas: el ejemplo de despliegue usa `-ngl 99` con `-ot per_layer_token_embd=CPU`, es decir, descarga parcial a CPU de los embeddings por capa. En la practica encaja en una A100 80 GB, H100 80 GB o en configuraciones con descarga a CPU en GPUs de 24 GB como una RTX 4090 o en 2x T4 de 16 GB con `-ngl` reducido.
- GPU de consumo: no cabe completo en una GPU de consumo de 24 GB; requiere reducir `-ngl` y apoyarse en memoria del sistema para los modulos no colocados en GPU, lo que degrada la latencia.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora` y `--jinja`) es el unico runtime documento; el archivo no carga en Transformers ni PEFT. No hay informacion sobre vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo. La evaluacion completa se ejecuto el 2026-12-29 en 2x T4, pero sin datos de duracion o rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argentum-35B (LoRA) | 35B totales / 3B activos | No disponible; ejemplo a 8.192 | Voseo limpio 97,5%; media en castellano 84,6 | Apache 2.0 | Hugging Face, formato GGUF LoRA |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Voseo limpio 25,0%; media en castellano 86,6 | Apache 2.0 | Hugging Face, GGUF y pesos originales |
| Qwen4-35B-A3B + system prompt rioplatense | 35B totales / 3B activos | No disponible | Voseo limpio 90,0%; media en castellano 86,4 | Apache 2.0 | Uso mediante prompt, sin adaptador |

No se dispone de informacion sobre otros adaptadores dialectales comparables en la documentacion facilitada.

## Limitaciones y advertencias

- Primer lanzamiento experimental: el autor lo describe explicitamente como experimental y centrado en el dialecto, no en la capacidad.
- Riesgo de alucinacion: la model card advierte de que el modelo sigue fabricando hechos; exige verificacion independiente de cualquier salida factica.
- Perdida de rendimiento: 2,0 puntos menos de media que el base en cuatro benchmarks en castellano (84,6 frente a 86,6).
- Rigidez de dialecto: entrenado solo para rioplatense; las respuestas se filtraron para eliminar formas de *tu*, *usted* y *vosotros*, por lo que su comportamiento en otros registros del castellano no esta caracterizado.
- Formato restringido: el adaptador solo funciona como GGUF LoRA en llama.cpp con una compilacion que soporte Qwen4; no carga en Transformers ni PEFT.
- Sin pensamiento activado: entrenado con thinking desactivado y con longitud maxima de secuencia de 1.024 tokens, aunque el ejemplo de servicio use `-c 8192`.
- Contexto efectivo: no se documenta la ventana nativa del base; emplear contextos mucho mayores que el usado en el ejemplo puede alejarse de las condiciones de entrenamiento.
- Cobertura parcial de cuantizaciones: solo se probo `UD-Q4_K_XL`; otras cuantizaciones del base no fueron validadas.
- Vertientes fuera de alcance: consejo medico, legal o financiero y cualquier escenario donde una invencion factica cause daño.
- Trazabilidad de datos: los ejemplos de entrenamiento no se publican por contener mensajes de voluntarios de OASST2 no revisados individualmente.
- Reproducibilidad: no se reportan perdida de validacion ni versiones exactas de las librerias, y cada resultado de evaluacion proviene de una unica ejecucion sin intervalos de confianza.

## Enlaces

- Modelo: https://huggingface.co/luriel07/argentum-35b
- Autor: https://huggingface.co/luriel07
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base usado para entrenamiento y evaluacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de instrucciones: https://huggingface.co/datasets/bertin-project/oasst2_es_instruct_hf
- Codigo: https://github.com/xuriel07/argentum-35b
- llama.cpp: https://github.com/ggml-org/llama.cpp
