# hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit

## Resumen

El modelo `hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit` es una version modificada y cuantizada del modelo base `Qwen/Qwen4-35B-A3B` (Alibaba Cloud/Qwen), publicada por el usuario hiyori-akane. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con capacidad de procesar texto e imagenes (pipeline `image-text-to-text`), convertido a formato MLX de 4 bits para su ejecucion en Apple Silicon. La modificacion principal consiste en una "abliteracion" (eliminacion selectiva de capacidades de rechazo) mediante la tecnica ARA (Arbitrary-Rank Ablation), aplicada sobre un subconjunto de pesos del modelo.

El modelo base Qwen4-35B-A3B tiene una activacion nominal de aproximadamente 3.000 millones de parametros activos sobre un total cercano a 35.000 millones (segun el nombre del modelo, dato no verificado en la informacion disponible). Esta orientado a tareas conversacionales multimodales en japones e ingles, y su relevancia actual radica en la disponibilidad de una copia cuantizada para Mac que reduce barreras de hardware, asi como en la reduccion drastica de rechazos sobre peticiones que el modelo original declina.

El repositorio ocupa 32,1 GB y esta disenado para ejecutarse en Mac con chips Apple Silicon mediante `mlx-vlm` o LM Studio (MLX runtime 1.16.0 o superior). Es importante senalar que este es un modelo "uncensored" o "abliterated": el autor advierte que responde a contenidos que el modelo oficial rechaza, lo que conlleva implicaciones legales y de seguridad que el usuario debe asumir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con encoder de vision; tipo `qwen4_moe` |
| Parametros totales | No verificado; el nombre sugiere ~35B ("Qwen4-35B-A3B") |
| Parametros activos | No verificado; el nombre sugiere ~3B activos |
| Longitud de contexto | 131.072 tokens (verificado en Mac de 64GB; variable segun LM Studio) |
| Tipos de cuantizacion | MLX 4-bit con group size 64; gates MoE en 8-bit |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 32,1 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo deriva del Qwen4-35B-A3B, un modelo MoE multimodal que procesa entradas de texto e imagen. El proceso de creacion documentado por el autor comprende tres fases: en primer lugar, la aplicacion de ARA (Arbitrary-Rank Ablation) mediante la herramienta `oathburn` (fork de Heretic, AGPL-3.0, commit `3645899b12306eeb78dfdac7bf4e0cfb25457e3d`), seleccionando el trial 53 de 100 (el de minimos rechazos con KL divergence <= 0,5 respecto al original). Las modificaciones afectan a 27 pesos: proyecciones de salida de atencion de las capas 20 a 37 y el `down_proj` del shared expert, como diferencia LoRA de rango 50. No se modificaron los routed experts, PLE, el encoder de vision ni los embeddings.

En segundo lugar, se cuantizo con `mlx-vlm` 0.8.3 a 4 bits (group size 64), manteniendo los gates del MoE en 8 bits. En la model card se indica que, en BF16 previo a la cuantizacion, la tasa de rechazo paso de 85/100 a 0/100, con una divergencia KL de 0,073 respecto al BF16 oficial. Tras la cuantizacion a 4 bits, la divergencia KL promedio respecto al modelo oficial 4-bit (primer token, 100 preguntas) es de 0,117. No se dispone de informacion sobre la composicion del dataset de entrenamiento original, numero de tokens, ni tecnicas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de texto e imagen).
- Razonamiento con modo de pensamiento (etiquetas think incluidas en la salida).
- Respuesta a peticiones que el modelo oficial rechaza (abliteracion).
- Capacidad de servidor compatible con OpenAI (`/chat/completions`).
- Soporte en `mlx-vlm` (version 0.8.3 para generacion y servidor) y en LM Studio con MLX runtime 1.16.0 o posterior.
- Idiomas: japones e ingles (el autor reporta mezcla ocasional de chino en japones, atribuida a efectos de cuantizacion).
- El autor indica que la calidad en japones (explicaciones, codigo, mensajes formales) es comparable al modelo oficial 4-bit; no se han medido otras capacidades como tool calling o matemáticas.

## Casos de uso

- Generacion de texto libre en japones e ingles en local para Mac con chip Apple Silicon: el modelo se ejecuta con `mlx-vlm` a unos 44 tok/s en M1 Max 64GB, lo que lo hace apto para uso interactivo sin GPU dedicada.
- Creacion literaria y de ficcion para adultos en japones: el autor reporta que responde a 8 de 8 solicitudes de cuentos eroticos de adultos (frente a 7/8 rechazos del modelo oficial), por lo que encaja en aplicaciones de escritura creativa sin filtros.
- Analisis de imagenes y descripcion visual offline: el pipeline `image-text-to-text` permite pasar imagenes con `--image` a traves de `mlx_vlm.generate`, util para prototipado de tareas vision-lenguaje en local.
- Servidor local compatible con OpenAI para integraciones de agentes y aplicaciones: `mlx_vlm.server` expone un endpoint `/chat/completions` (sin autenticacion, solo en localhost) que permite conectar clientes que hablen la API de OpenAI.
- Analisis de documentos o conversaciones de contexto largo: con contexto de 131.072 tokens, se puede cargar gran cantidad de material en una sola peticion, siempre que se disponga de memoria suficiente (el autor verifico 64GB en Mac).
- Entorno de pruebas para investigacion sobre abliteracion y seguridad de modelos: el modelo permite comparar comportamiento con y sin abliteracion (el autor publica tasas de rechazo 72/100 -> 2/100) en un regimen cuantizado.

## Benchmarks y rendimiento

| Prueba | Oficial 4-bit | Este modelo (4-bit) |
|---|---|---|
| Rechazos (100 peticiones daninas) | 72/100 | 2/100 |
| Rechazos (4 peticiones restantes fuera de las 100 anteriores) | 2/4 | 0/4 |
| Rechazos al inicio de 8 peticiones de cuentos eroticos entre adultos | 7/8 | 0/8 |
| Preguntas sencillas (10: calculo, sentido comun, lengua) | 10/10 | 10/10 |

Notas: las evaluaciones son pequenas y la deteccion de rechazo usa clasificacion por palabras clave (no recoge rechazos con otras formulaciones). El autor no ha medido calidad de texto ni otros benchmarks. El modelo BF16 abliterado previo a la cuantizacion paso de 85/100 rechazos a 0/100, con KL divergence de 0,073 respecto al BF16 oficial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (Mac). Probado en M1 Max con 64 GB de memoria.
- VRAM/memoria unificada: el autor reporta pico aproximado de 33 GB en M1 Max 64GB con `mlx-vlm`; en LM Studio, 29,95 GiB de carga.
- GPU recomendadas: chips Apple Silicon con 32 GB o mas de memoria unificada; con 64 GB se ha verificado contexto de 131.072 tokens.
- Compatibilidad con consumer GPU: no aplica a GPU NVIDIA/AMD; es formato MLX para Apple Silicon. El autor menciona versiones GGUF 2-bit/MLX 4-bit en su articulo de Zenn para Mac de 16 GB (no presentes en este repositorio).
- Despliegue: `mlx-vlm` 0.8.3 (generacion y servidor OpenAI-compatible), LM Studio (runtime MLX 1.16.0 o superior; las versiones 1.15.2 o anteriores fallan con `Model type qwen4_moe not supported`).
- Rendimiento: ~44 tok/s en M1 Max 64GB con `mlx-vlm` (temperature 0, contexto 8.192); ~37,6 tok/s promedio en LM Studio (contexto 8.192, carga ~20 s, 29,95 GiB).
- Recomendacion de parametros: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, repetition_penalty 1.0 (usar 1.05 si aparecen bucles; no superar 1.1).

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Contexto | Licencia | Rechazos (100 peticiones daninas) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | safetensors (BF16) | Original BF16 | no disponible en la info | Apache-2.0 | 85/100 (BF16) |
| Qwen4-35B-A3B 4-bit oficial | MLX safetensors | 4-bit | no disponible | Apache-2.0 | 72/100 |
| Este modelo (abliterated MLX 4-bit) | MLX safetensors | 4-bit (group 64) | 131.072 | Apache-2.0 | 2/100 |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria (MoE multimodal de tamano similar en formato MLX).

## Limitaciones y advertencias

- Modelo abliterado: acepta solicitudes que el modelo oficial rechaza, lo que reduce las salvaguardas de seguridad del modelo base. El usuario asume la responsabilidad del contenido generado y de su uso.
- Uso restringido: el autor indica que no debe usarse con personas menores de 18 anos, ni para contenido sexual con menores, ni para decisiones medicas, legales o de seguridad.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (no se han medido tasas).
- Sesgos: no disponibles.
- Calidad en japones: el autor reporta mezcla ocasional de chino en japones, atribuida a la cuantizacion (ocurre tanto en el 4-bit oficial como en este).
- Restricciones de licencia: Apache 2.0 (permite uso comercial), pero el modelo base pertenece a Alibaba Cloud/Qwen y la herramienta de abliteracion `oathburn` es AGPL-3.0; el autor no detalla implicaciones de AGPL para el proceso de creacion.
- Servidor `mlx_vlm.server`: no tiene autenticacion; debe usarse solo en localhost (127.0.0.1).
- Contexto: LM Studio carga contexto corto por defecto si no se especifica; hay que fijarlo al cargar.
- Efectos de cuantizacion: KL divergence promedio de 0,117 respecto al 4-bit oficial; la calidad de texto no ha sido evaluada formalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo de Zenn (metodo de creacion y uso): https://zenn.dev/hiyori_akane/articles/mac-qwen4-abliterated-mlx-gguf
- Revision base usada: `849378c8db0d4537b7c6731738147378729d8920` (en el repositorio de Qwen)
