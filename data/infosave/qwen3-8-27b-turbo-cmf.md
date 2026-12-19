# infosave/Qwen3.8-27B-Turbo-cmf

## Resumen

Qwen3.8-27B-Turbo-cmf es una cuantizacion en 4 bits (formato q4tp) del modelo Qwen/Qwen3.8-27B, publicada por el usuario infosave dentro de su ecosistema CMF (Cortiq Model Format). No es un modelo entrenado desde cero, sino una conversion de pesos orientada a reducir el consumo de memoria en prompts largos: segun la model card, un prompt de 64 000 tokens ocupa 15-16 GB frente a los 22,8 GB del archivo estandar.

El punto diferencial es el formato: un unico archivo CMF para `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de machine learning. Incluye mecanismos propietarios de atencion de campo lejano (far field) con landmarks por cabeza, filas exactas seleccionadas por puntuacion de capas y decodificacion con draft tokens, lo que permite mantener contexto largo en tarjetas de 16 GB.

Es relevante ahora porque propone una alternativa de despliegue fuera del stack habitual (llama.cpp, vLLM, Ollama) con backend Vulkan, CUDA, DX12 y Metal, y con una API HTTP compatible con OpenAI. El repositorio ocupa 14,3 GB y acumula 1171 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B, no detallada en la model card) |
| Parametros totales | 27B (segun el nombre del modelo base; no se especifica el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 131 072 tokens (`CMF_MAX_SEQ`); 32 768 por defecto en el servidor |
| Tipos de cuantizacion | 4 bits, formato q4tp (unica variante publicada en este repo) |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | CMF (archivo unico `qwen38-27b-turbo.cmf`, 14,3 GB) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la capa de inferencia que introduce el formato CMF sobre los pesos cuantizados a 4 bits.

El mecanismo principal es una atencion de "techo fijo": las primeras 8192 filas del prompt se leen de forma exacta en la GPU (4096 en una tarjeta de 16 GB) y las claves y valores de las filas posteriores salen de la tarjeta hacia RAM o SSD a medida que se leen. Antes de las ultimas 512 filas se construye un campo lejano capa a capa que conserva las primeras 4 filas y las ultimas 1800 exactas, y comprime el resto en 32 landmarks por cabeza, de modo que el coste por token deja de crecer con la longitud del texto. Ademas, cada fila se puntua segun lo que hacen las capas con ella y las 248 mejores se mantienen exactas, lo que segun el autor preserva contrasenas y codigos plantados en 100 000 caracteres (8 aciertos de 8). Los prompts de menos de 8192 tokens usan atencion exacta, igual que el archivo estandar. La model card cita la solicitud de patente No. 19/738,763.

La decodificacion usa draft tokens (`--greedy` en CLI, `temperature: 0` en la API) y divide la atencion en siete etapas pequenas. El servidor expone endpoints OpenAI-compatibles (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/healthz`) y un panel web en el mismo puerto.

## Capacidades

- Generacion de texto con modo de razonamiento conmutable: `--no-think` en CLI o `enable_thinking: false` en la API para respuestas directas.
- Procesamiento de documentos largos: prompts de 64 000 tokens en 15-16 GB y contexto configurable hasta 131 072 tokens con `CMF_MAX_SEQ`.
- Preservacion de datos exactos en textos extensos (contrasenas, codigos) mediante las 248 filas exactas.
- Multilingue en ingles, ruso y chino.
- Servidor HTTP compatible con clientes OpenAI, con streaming de respuestas.
- Ejecucion en GPU via Vulkan, DX12, Metal y CUDA, y opcion de spill a SSD (`--o1-spill`) cuando falta RAM.
- No se documentan tool calling, function calling ni capacidades de agentes en la informacion disponible.

## Casos de uso

- Resumen de informes extensos en equipos con poca VRAM: con `--prompt-file report.txt` y `--no-think`, el modelo procesa documentos de decenas de miles de tokens en una tarjeta de 16 GB, donde el archivo estandar de 22,8 GB no cabria.
- Extraccion de credenciales y codigos de registros largos: la seleccion de 248 filas exactas hace viable recuperar contrasenas o codigos plantados en textos de 100 000 caracteres sin que la compresion del campo lejano los degrade.
- Despliegue local con API compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions` y cualquier cliente OpenAI apunta a `http://127.0.0.1:8080/v1`, lo que permite integrarlo en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento por lotes en estaciones de trabajo sin Python: al ser un binario Rust instalable con `cargo install cortiq-cli`, encaja en entornos donde no se quiere mantener un stack de ML.
- Ejecucion en hardware no NVIDIA: los backends Vulkan, DX12 y Metal permiten usar el modelo en GPUs AMD, Intel o Apple, con el rendimiento documentado de una RTX 5090 por Vulkan (177 s hasta el primer token con 64 000 tokens, 92 tok/s).
- Servidores con RAM limitada y SSD rapido: la opcion `--o1-spill /mnt/ssd/cortiq` traslada el exceso de memoria a disco, util para maquinas que no cumplen los 16 GB de VRAM.
- Chat multi-turno con contexto largo: el servidor reutiliza el estado en turnos que continuan la conversacion y solo relee lo nuevo, aunque pasado el sello de un documento largo un turno nuevo vuelve a leer toda la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si aporta mediciones de inferencia:

| Medicion | Valor |
|---|---|
| Prompt de 64 000 tokens, memoria | 15-16 GB (frente a 22,8 GB del archivo estandar) |
| RTX 2000 Ada (16 GB) por CUDA, 64 000 tokens hasta primer token | 175 s |
| RTX 5090 por Vulkan, 64 000 tokens hasta primer token | 177 s |
| RTX 2000 Ada por CUDA, generacion | 94 tok/s |
| RTX 5090 por Vulkan, generacion | 92 tok/s |
| RTX 3090 por CUDA, resumen de 100 000 caracteres | 80 tok/s |
| Recuperacion de datos plantados en 100 000 caracteres | 8 de 8 |

## Requisitos de hardware

- VRAM: 15-16 GB para un prompt de 64 000 tokens; 4096 filas exactas en tarjeta de 16 GB (8192 en tarjetas mayores). El archivo pesa 14,3 GB en disco.
- GPU recomendadas: RTX 2000 Ada (16 GB) por CUDA, RTX 3090 por CUDA, RTX 5090 por Vulkan; tambien cualquier GPU con Vulkan, DX12 o Metal.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas; con menos memoria puede combinarse con `--o1-spill` a SSD.
- Despliegue: `cortiq-cli` (Rust, `cargo install cortiq-cli`, version 0.8.59 o superior; 0.8.71 o superior para CUDA, que requiere `libnvrtc` y `libcublas` 12.x). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 175-177 s hasta el primer token con 64 000 tokens y 80-94 tok/s de generacion segun la GPU citada arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| infosave/Qwen3.8-27B-Turbo-cmf | 27B | 131 072 | 4 bits q4tp | apache-2.0 | cortiq (Rust) |
| infosave/Qwen3.8-27B-cmf | 27B | no disponible | CMF | apache-2.0 | cortiq (Rust) |
| Qwen/Qwen3.8-27B | 27B | no disponible | pesos originales | no disponible | cualquier runtime compatible |

La diferencia frente al archivo CMF estandar es el ahorro de memoria en prompts largos (15-16 GB frente a 22,8 GB a 64 000 tokens); frente al modelo base, la cuantizacion a 4 bits y el formato propietario. No hay datos de rendimiento de los modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo se publica cuantizacion de 4 bits; no hay versiones en 8 bits, fp16 ni bf16 en este repositorio.
- Idiomas limitados a ingles, ruso y chino; no se declara soporte de castellano.
- El formato CMF solo es legible por `cortiq`, un motor joven sin el ecosistema de llama.cpp o vLLM; no se documenta compatibilidad con GGUF ni safetensors.
- La atencion de campo lejano comprime la mayor parte del contexto en 32 landmarks por cabeza; la model card solo garantiza exactitud en las 248 filas seleccionadas y en las primeras 4 y ultimas 1800 filas.
- El servidor no comprueba API key y por defecto escucha en todas las interfaces; hay que fijar `--host 127.0.0.1` para uso local.
- `CMF_MAX_SEQ` debe fijarse por encima del documento mas largo: pasado el sello, la memoria del archivo no crece y un turno nuevo relee toda la conversacion.
- El mecanismo de campo lejano esta sujeto a solicitud de patente (No. 19/738,763); conviene revisar implicaciones antes de uso comercial pese a la licencia apache-2.0.
- Riesgo de alucinacion y sesgos: no hay informacion disponible en la model card.
- El autor no documenta el entrenamiento ni evaluaciones de calidad del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-Turbo-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Archivo CMF estandar: https://huggingface.co/infosave/Qwen3.8-27B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
