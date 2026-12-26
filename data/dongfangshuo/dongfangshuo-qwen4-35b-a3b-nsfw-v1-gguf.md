# dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF es la distribucion cuantizada (GGUF y NVFP4) de Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, un ajuste fino en chino simplificado del modelo MoE Qwen4-35B-A3B orientado a narrativa adulta, roleplay y partidas de rol por texto. El autor es dongfangshuo y el trabajo parte de una cadena de modelos derivados: Qwen/Qwen4-35B-A3B, OpenUncensored/Qwen4-35B-A3B-Uncensored, Gryphe/Qwen4-35B-A3B-StyleTune y el modelo base propio. El proposito declarado es eliminar las restricciones de contenido del modelo original y mejorar el estilo de escritura en chino.

La arquitectura es un transformer Mixture-of-Experts con 35B de parametros nominales y 3B activos por token, con soporte multimodal de imagen y texto (pipeline image-text-to-text). Los pesos completos en BF16 residen en un repositorio separado de unos 106,5 GiB; este repositorio agrupa las variantes GGUF de Q3_K_M a Q8_0, el proyector visual mmproj-BF16, la matriz de calibracion imatrix y una coleccion NVFP4 para vLLM en GPUs RTX 50.

Es relevante porque demuestra una tecnica de despliegue en hardware domestico: las tablas PLE (embeddings por capa) ocupan alrededor de la mitad del archivo Q4_K_M y no residen en VRAM, permitiendo ejecutar el modelo con 8 GB de VRAM y 16 GB de RAM mediante el motor Strata, con streaming de expertos y PLE desde SSD. Con 52.306 descargas y 312,3 GB de repositorio, es una de las cuantizaciones mas difundidas de esta familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | Recomendado 32K-64K; maximo declarado 256K |
| Tipos de cuantizacion | GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (con imatrix); NVFP4; BF16 en el repositorio principal |
| Idiomas soportados | Zh (chino simplificado) como idioma de ajuste; respuesta funcional en ingles para preguntas generales y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un shard por variante), mmproj-BF16.gguf, imatrix.dat, NVFP4 en carpeta nvfp4/, BF16 y LoRA en el repo principal |

Detalles adicionales por variante:

| Variante | Tamano | Hardware recomendado por el autor |
|---|---|---|
| Q3_K_M imatrix | 37,1 GiB | Strata (minimo 8 GB VRAM + 16 GB RAM) / llama.cpp |
| Q4_K_M imatrix (recomendada) | 41,3 GiB | Strata (8-32 GB VRAM + 16-64 GB RAM) / Basalt / llama.cpp |
| Q5_K_M imatrix | 44,6 GiB | Strata / llama.cpp (24 GB+ VRAM + 64 GB RAM) |
| Q6_K imatrix | 48,1 GiB | Strata / llama.cpp (32 GB+ VRAM + 64 GB RAM) |
| Q8_0 | 55,9 GiB | 48-64 GB+ VRAM o memoria unificada |
| mmproj-BF16 | 0,84 GiB | Necesario para entrada de imagen |
| imatrix.dat | 0,36 GiB | Matriz de calibracion de importancia |
| NVFP4 | 67,4 GB | RTX 50 + vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B de parametros totales con 3B activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamano equivalente. Segun las notas del autor, la arquitectura emplea tablas PLE que almacenan embeddings por capa fuera del nucleo residente: en Q4_K_M, de 41,3 GiB totales, unos 20,3 GiB corresponden a PLE/PLE consultada desde RAM o disco, 21,0 GiB son la parte no PLE y solo 2,3 GiB constituyen el nucleo residente. El repositorio incluye tambien un proyector visual (mmproj-BF16.gguf) para tareas de imagen-texto y referencias a MTP (multi-token prediction), configurable como `--mtp auto` o `off`.

El ajuste fino es un LoRA en chino simplificado orientado a narrativa adulta, roleplay y partidas de rol, partiendo de Gryphe/Qwen4-35B-A3B-StyleTune y OpenUncensored/Qwen4-35B-A3B-Uncensored. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. La cuantizacion GGUF emplea el metodo imatrix con datos de calibracion incluidos en el repositorio; la variante NVFP4 es un formato de baja precision para GPUs RTX 50.

## Capacidades

- Generacion de texto en chino simplificado, con calidad declarada superior a la del Qwen4-35B-A3B original en estilo de escritura.
- Escritura creativa larga: el autor situa la zona optima en 4.000 caracteres por salida, con generaciones estables de 8.000 a 12.000 caracteres y hasta cerca de 20.000 con esquema detallado.
- Roleplay y conversacion multi-turno, incluida conversacion adulta explicita ("dirty talk") y narrativa NSFW.
- Partidas de rol con multiples personajes y barras de estado complejas, aunque el autor no lo recomienda como uso principal.
- Entrada de imagen (pipeline image-text-to-text) mediante mmproj-BF16.gguf; requiere motor compatible con proyector visual.
- Modo de razonamiento con etiquetas think: solo en nivel bajo y con presupuesto de 1024 tokens; no se puede desactivar.
- Preguntas y respuestas generales en ingles, programacion y traduccion ingles-chino con rendimiento equivalente al modelo original, no mejorado.
- No se declara soporte explicito de tool calling, function calling ni de flujos de agentes en la informacion disponible.

Parametros de inferencia recomendados por el autor:

| Parametro | Recomendado | Nota |
|---|---|---|
| reasoning_effort / budget | low / 1024 | No desactivar CoT; hasta 1536 en esquemas extensos |
| max_context | 32K-64K | Maximo 256K |
| temperature | 0,72 (0,72-0,75) | Bajar a 0,0-0,4 en codigo y traduccion |
| top_p / top_k / min_p | 0,92 / 40 / 0,05 | Truncado estandar |
| repetition_penalty / last_n | 1,03 / 1024 | No superar 1,05 |
| presence / frequency | 0,05 / 0,00 | Frecuencia a 0 |

## Casos de uso

- Escritura de narrativa adultos en chino: generacion asistida de capitulos con 4.000-12.000 caracteres por pasada, aprovechando el estilo ajustado y la ventana de 32K-64K para mantener personajes y trama.
- Roleplay conversacional en chino: chat multi-turno con personajes persistentes, usando la ventana de 64K y temperature 0,72 para sostener voz y consistencia.
- Partidas de rol por texto con varios personajes y barras de estado: el modelo mantiene personajes simultaneos y estado numerico dentro de 64K, aunque no es el uso que el autor recomienda.
- Generacion de contenido acompanada de imagenes: al soportar entrada de imagen mediante mmproj, puede analizar referencias visuales (ilustraciones de personajes, mapa de partida) y continuar la narracion a partir de ellas.
- Traduccion ingles-chino y chino-ingles en contextos editoriales: el modelo traduce con normalidad segun el autor, con temperature reducida (0,0-0,4) y sin esperar mejora sobre el modelo original.
- Asistencia de programacion en ingles o chino: preguntas tecnicas y generacion de codigo funcionan, pero el ajuste no aporta mejoras frente al Qwen4-35B-A3B base.
- Pruebas de investigacion sobre ajuste NSFW y estilos de escritura: el repositorio publica LoRA y BF16 en el repo principal, lo que permite analisis de deriva estilistica y reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos; las valoraciones de calidad son cualitativas (mejora clara de estilo frente al Qwen4-35B-A3B original, pero por debajo de Flash-Next NSFW en disposicion a escribir contenido explicito).

## Requisitos de hardware

- VRAM minima: 8 GB de VRAM con 16 GB de RAM y SSD NVMe (unos 70 GB de espacio) usando Q3_K_M o Q4_K_M con el motor Strata v0.2.26 o superior, que descarga expertos y tablas PLE a RAM o SSD.
- Reparto de memoria en Q4_K_M: 41,3 GiB totales; 20,3 GiB de tablas PLE fuera de VRAM, 21,0 GiB de parte no PLE y 2,3 GiB de nucleo residente.
- Configuracion fluida: 12-24 GB de VRAM con 32-64 GB de RAM.
- Velocidad maxima: 32 GB de VRAM, o 64 GB+ de memoria unificada en Mac, con todos los expertos residentes.
- GPUs compatibles segun el autor: NVIDIA, AMD y Apple Silicon mediante Strata; Intel Arc no soportado por el momento. NVFP4 requiere RTX 50 y vLLM.
- Motores de despliegue: Strata (recomendado), Basalt, llama.cpp, vLLM para NVFP4. No se mencionan Ollama ni TGI en la informacion disponible.
- Opciones de arranque declaradas: `--context 32k` o `64k`, `--kv q4_0` o `int8`, `--effort low`, `--vision cpu` o `gpu`, `--mtp auto` u `off`.
- Latencia y throughput: no disponibles. El autor indica que con 16 GB de RAM la ejecucion es lenta y que con 32-64 GB resulta notablemente mas fluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B MoE (3B activos) | 32K-64K recomendado, max 256K | Apache 2.0 | GGUF, NVFP4, BF16, LoRA | Ajuste en chino, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | No disponible en la informacion | Apache 2.0 | Pesos originales | Modelo base sin ajuste NSFW; menor calidad de estilo en chino segun el autor |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B MoE (3B activos) | No disponible en la informacion | Apache 2.0 | Repositorio Hugging Face | Ajuste de estilo; recomendado por el autor para roleplay en ingles |
| dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated | 35B MoE (3B activos) | No disponible en la informacion | Apache 2.0 | GGUF | Alternativa para escritura en ingles, segun el autor |
| Flash-Next NSFW y modelos de 27B citados | No disponible | No disponible | No disponible | No disponible | El autor indica que escriben contenido explicito con mas iniciativa, sin datos de parametros |

## Limitaciones y advertencias

- Sesgo de idioma marcado: el ajuste es solo en chino simplificado. La narrativa y el roleplay en ingles se degradan con aparicion de caracteres chinos, repeticiones y cortes prematuros.
- Contenido para adultos: el modelo esta afinado para generar material NSFW explicito. Su uso en produccion requiere filtros y politicas de contenido propias.
- Riesgo de alucinacion en contextos largos: por encima de 64K el estilo aguanta pero el modelo confunde valores numericos y contrasenas; el autor recomienda no pasar de 256K.
- Dependencia de parametros fragiles: desactivar el modo de razonamiento o ampliar su presupuesto produce fragmentacion de frases; una repetition_penalty superior a 1,05 provoca perdida de puntuacion y errores en nombres.
- Licencia Apache 2.0: permite uso comercial segun la licencia, pero el contenido generado y la responsabilidad sobre el NSFW recaen en el operador. No hay clausulas adicionales declaradas.
- Hardware: el peso de los archivos (37,1 a 55,9 GiB) exige almacenamiento rapido; en configuraciones con 16 GB de RAM la latencia puede ser alta por el streaming de expertos y PLE.
- Cobertura de tooling: no se acredita soporte de tool calling ni agentes, por lo que no es adecuado para pipelines de funcionamiento con herramientas.
- Autor no verificado: es un ajuste comunitario sobre Qwen4 con cadena de derivacion de cuatro modelos; la trazabilidad del dataset de ajuste no esta documentada.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF
- Repositorio principal BF16 y LoRA: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Variante Q4_K_M recomendada: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf
- Variante Q3_K_M: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q3_K_M-imatrix.gguf
- Variante Q5_K_M: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q5_K_M-imatrix.gguf
- Variante Q6_K: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q6_K-imatrix.gguf
- Variante Q8_0: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q8_0.gguf
- Proyector visual mmproj-BF16: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/mmproj-BF16.gguf
- Imatrix: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/blob/main/imatrix.dat
- Carpeta NVFP4: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-GGUF/tree/main/nvfp4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ajuste de estilo Gryphe: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- OpenUncensored/Qwen4-35B-A3B-Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Alternativa en ingles Uncensored-Abliterated: https://huggingface.co/dongfangshuo/Qwen4-35B-A3B-Uncensored-Abliterated-GGUF
- Motor Strata: https://github.com/Niko1221/Strata/releases/latest
