# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-32B-GGUF es una cuantizacion en formato GGUF (Q4_K_M, 4 bits por peso) del modelo DeepSeek-R1-Distill-Qwen-32B, publicado por el usuario ExclusiveMoviesOfficial en Hugging Face. No es un modelo nuevo: se trata de los mismos pesos re-codificados para reducir el espacio en disco de unos 65,5 GB (safetensors en BF16) a 19,85 GB, de modo que pueda ejecutarse en equipos con menos memoria mediante llama.cpp.

El modelo base es un destilado de DeepSeek-R1 sobre arquitectura Qwen (32.763.876.352 parametros, unos 32,8 mil millones), orientado a generacion de texto y razonamiento en ingles. La ficha es relevante sobre todo como caso de estudio de integridad de artefactos: la propia model card documenta que el repositorio fuente del que se convirtio este GGUF contiene un tensor corrupto (`model.layers.61.mlp.up_proj.weight`), por lo que la cuantizacion no es fiel al modelo canonico y no deberia usarse en produccion sin re-derivarla desde una fuente verificada.

La licencia declarada es MIT (heredada del upstream), el repo ocupa 19,9 GB y acumula 2.326 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, destilado de DeepSeek-R1); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 32.763.876.352 (32,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso); no se listan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha describe exclusivamente el proceso de cuantizacion, no el entrenamiento del modelo base. Segun la model card, el GGUF se genero con el conversor de llama.cpp (commit `307ffd87481d64aea413003ac9e798669f06d4ce`) mediante `convert_hf_to_gguf.py` con `--outtype f16` y `CHUNK_TENSORS=1`, y despues se cuantizo con `llama-quantize --max-buffer-size 256 ... Q4_K_M`. El resultado f16 pesa 65.535.969.280 B y el Q4_K_M final 19.851.335.680 B, con sha256 `10cb4a4f91ed7631f248421426e0ec722a28d3b1179095832f0b795950c8db35`.

La conversion se ejecuto en una maquina de 1 vCPU con 1.993 MB de RAM y sin swap, lo que obligo a usar `--max-buffer-size 256` para limitar las filas mantenidas en memoria durante la cuantizacion. La memoria anonima se mantuvo en 227.696 kB durante todo el proceso (771 tensores), lo que indica que el cuantizador trabajo en streaming. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO, porque este repositorio solo contiene el artefacto cuantizado.

Defecto de integridad documentado: el shard `model-00008-of-000008.safetensors` del repositorio fuente (4.073.821.536 B) no coincide con el sha256 registrado (`1a6b6f41...` frente a `edd785e4...`). La comparacion byte a byte localizo 28.879.938 bytes distintos, todos dentro del tensor `model.layers.61.mlp.up_proj.weight` (BF16, 27648 x 5120), con la primera diferencia en el offset 48.000.000 (no alineada a fila). Los otros 29 tensores de ese shard y los siete shards restantes son identicos al upstream canonico (`deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`).

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolucion de problemas: el modelo base es un destilado de DeepSeek-R1, orientado a tareas de razonamiento; la model card no detalla capacidades especificas.
- Soporte de etiquetas think: el modelo base R1-Distill emplea etiquetas think para separar el razonamiento de la respuesta final, aunque la model card de este GGUF no lo documenta explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluacion de integridad de artefactos en un registro de modelos: este repositorio sirve como ejemplo de como auditar un GGUF comparando hashes contra el upstream y detectando discrepancias en tensores concretos antes de distribuirlo.
- Pruebas locales de llama.cpp en maquinas con poca memoria: el formato Q4_K_M de 19,85 GB permite cargar el modelo en equipos con 24 GB de RAM/VRAM, aunque solo para validar el pipeline, no para resultados fiables.
- Reproduccion del proceso de cuantizacion: la model card incluye los comandos exactos (`convert_hf_to_gguf.py`, `llama-quantize`), utiles para equipos que quieran re-derivar el GGUF desde una fuente verificada.
- Investigacion sobre corrupcion silenciosa en almacenamiento: el caso documenta un patron de "resume splice" o escritura parcial en un limite de megabyte decimal, relevante para disenar pipelines de ingesta con verificacion.
- Generacion de texto en ingles con razonamiento, una vez re-derivado desde el upstream canonico: chat, resumen y preguntas y respuestas de un solo turno o multi-turno segun el contexto que soporte el modelo base.
- Base para fine-tuning o destilados posteriores sobre Qwen-32B: como punto de partida para experimentos academicos, siempre que se sustituya el tensor defectuoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el archivo no se ha ejecutado ("It has not been run"), porque 19,85 GB no cabian en la memoria disponible en la maquina que lo genero.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20-24 GB para el Q4_K_M de 19,85 GB, dependiendo de la longitud de contexto y del overhead de llama.cpp.
- GPU recomendadas: no hay datos especificos en la informacion proporcionada; por tamano, encaja en A100 40GB, H100, RTX 3090/4090 (24 GB) y similares.
- GPU de consumo: si cabe en RTX 3090 y RTX 4090 (24 GB) en Q4_K_M; no cabe en GPUs de 16 GB o menos sin cuantizaciones mas agresivas (no disponibles en este repo).
- Opciones de despliegue: llama.cpp (formato nativo), y teoricamente cualquier runtime compatible con GGUF (Ollama, por ejemplo), aunque no se documenta compatibilidad explicita.
- Latencia y throughput: no disponibles.
- Nota de memoria del proceso de cuantizacion: VmHWM 1.728.492 kB, VmRSS entre 282.600 y 460.792 kB, memoria anonima plana en 227.696 kB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-GGUF (este repo) | 32,8 B | No disponible | GGUF Q4_K_M, 19,85 GB | MIT | Hugging Face, 2.326 descargas | Contiene un tensor defectuoso frente al upstream |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (upstream canonico) | 32,8 B | No disponible | safetensors BF16, ~65,5 GB | MIT | Hugging Face | Version de referencia, integridad verificada |
| ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B (copia fuente) | 32,8 B | No disponible | safetensors BF16, ~65,5 GB | MIT | Hugging Face | Repositorio fuente con el shard 8 defectuoso |

## Limitaciones y advertencias

- Integridad comprometida: un tensor del modelo (`model.layers.61.mlp.up_proj.weight`) contiene valores incorrectos, por lo que el GGUF no es una cuantizacion fiel del modelo canonico y no deberia usarse en produccion.
- No verificado: el archivo nunca se ha ejecutado; no existe ninguna salida observada que confirme su funcionamiento.
- Riesgo de alucinacion: no evaluado; al ser un destilado de razonamiento, el modelo base puede generar cadenas de razonamiento plausibles pero incorrectas.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud maxima de contexto no se especifica en la ficha.
- Licencia MIT heredada del upstream; no se detallan restricciones adicionales, pero conviene revisar la licencia original de DeepSeek por si existieran condiciones no reflejadas en el mirror.
- Repositorio de un tercero (ExclusiveMoviesOfficial): no es una publicacion oficial de DeepSeek ni de Qwen.
- La model card reconoce que la ingesta acepto un archivo cuyo sha256 no coincidia con el registrado, lo que indica un fallo de proceso en el control de calidad del repositorio fuente.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Repositorio base: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Upstream canonico: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- llama.cpp: https://github.com/ggml-org/llama.cpp
