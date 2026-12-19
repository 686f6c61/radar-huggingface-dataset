# kisi-community/Qwen3.8-27B-kisi-4bit

## Resumen

Qwen3.8-27B-kisi-4bit es una conversion de formato del checkpoint cuantizado a 4 bits `mlx-community/Qwen3.8-27B-4bit`, publicado por la comunidad kisi-community. Empaqueta el modelo base Qwen/Qwen3.8-27B (27.000 millones de parametros, arquitectura densa hibrida con capas Gated DeltaNet y atencion) en un unico fichero `.kisi4` de 15,0 GiB, siguiendo la especificacion KISI 4.3.4. Los pesos, escalas y sesgos son byte a byte identicos a los del checkpoint MLX original: 2180 tensores, incluidos los 333 tensores de la torre de vision.

El interes de esta publicacion no es una mejora de calidad, sino de distribucion y portabilidad: un solo fichero contiene pesos, tokenizador, plantilla de chat y tokens de fin de turno, lo que simplifica la descarga, verificacion (SHA-256 por tensor y `value_root`) y despliegue en Apple Silicon. Es relevante ahora porque demuestra un formato alternativo de pesos para inferencia local en Mac, con rendimiento de decodificacion equivalente al del checkpoint MLX del que procede (19,3 frente a 19,1 tokens/s en un M1 Max de 64 GB).

No obstante, el ecosistema de ejecucion es muy restringido: solo funciona con bihaba-serve (version del 19 de diciembre de 2026 o posterior) en Apple Silicon, y la entrada de imagen no esta soportada todavia desde `.kisi4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: capas Gated DeltaNet y capas de atencion con compuerta (perfil KISI familia 1, Qwen3.5 hybrid) |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afino (affine), grupo 64 (QPACK), identico al checkpoint MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | KISI 4.3.4, fichero unico `.kisi4` (15,0 GiB); derivado de safetensors MLX |

Datos adicionales del fichero: `dim` 5120 con 24 cabezas de atencion de 256 dimensiones; `value_root` `fd5e80692b13f3ded12522456c726f818363aed75764652617298d5a0dd44b62`; SHA-256 del fichero `19379388e1a72ea5dbe943dabac556134b63ac38bab200f4ee5e83b0c2076434`; 2180 tensores, de los cuales 333 pertenecen a la torre de vision.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parametros con una arquitectura hibrida que combina capas Gated DeltaNet (un mecanismo de estado lineal con compuerta, orientado a reducir el coste de atencion en secuencias largas) y capas de atencion con compuerta. La dimension del modelo es 5120 con 24 cabezas de atencion de 256 dimensiones, y el checkpoint incluye una torre de vision, lo que indica capacidad multimodal en el modelo original.

Esta publicacion concreta no entrena ni afina el modelo: es una conversion de formato. El proceso, realizado el 19 de diciembre de 2026 en un Apple M1 Max de 64 GB con kisi-convert 0.4.1, copia byte a byte el checkpoint `mlx-community/Qwen3.8-27B-4bit` y lo reempaqueta en KISI 4.3.4 (regla H06 para la representacion de `dim` 5120 y 24 cabezas de 256). No hay datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo original uso RLHF o DPO.

La innovacion tecnica destacable es el propio formato KISI: un contenedor unico con pesos, tokenizador, plantilla de chat y tokens de fin de turno, con verificacion criptografica por tensor y un hash raiz (`value_root`) que permite comprobar la integridad del fichero completo con `kisi-convert periksa`.

## Capacidades

- Generacion de texto en modo autoregresivo (pipeline `text-generation`).
- Razonamiento y codigo: heredados del modelo base Qwen3.8-27B, aunque no hay evaluaciones publicadas en esta ficha.
- Capacidad multimodal (vision) presente en los pesos: los 333 tensores de la torre de vision estan en el fichero, pero bihaba-serve todavia no la ejecuta desde `.kisi4`; la entrada de imagen solo funciona desde la carpeta MLX.
- Decodificacion especulativa soportada por el motor bihaba-serve (modo "greedy with speculation" usado en las mediciones).
- Muestreo con semilla y decodificacion greedy.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con un solo fichero: descargar 15,0 GiB y lanzar `bihaba-serve serve --model ...kisi-4bit.kisi4 --port 8090` sin gestionar carpetas de safetensors, tokenizador ni plantilla de chat por separado. Adecuado para equipos con Apple Silicon de 32 GB o mas que quieran un despliegue reproducible.
- Verificacion de integridad en cadena de suministro: `kisi-convert periksa` comprueba las reglas del formato, el SHA-256 de cada tensor, el hash raiz y los ficheros embebidos, lo que permite auditar que un modelo descargado no ha sido alterado antes de usarlo en produccion.
- Prototipado de asistentes de texto en local: con 19,3 tokens/s de decodificacion en un M1 Max, es viable para pruebas interactivas de chat, generacion de borradores y resumenes en un portatil, no para cargas de alta concurrencia.
- Distribucion de modelos cuantizados en entornos con espacio limitado: un unico fichero de 15,0 GiB frente a una carpeta con multiples shards simplifica el almacenamiento en cache, la copia a unidades externas y la versionado de artefactos.
- Evaluacion de formatos alternativos de pesos: util para investigadores que comparan KISI con MLX o GGUF en terminos de velocidad de decodificacion y fidelidad numerica (en las pruebas, salida identica en 9 de 9 ejecuciones y +1,0 % de velocidad).
- Base para pipelines de generacion de texto en macOS: al exponer un servidor HTTP en el puerto 8090, se puede integrar como backend de texto en herramientas locales, siempre que no se requiera vision ni tool calling.
- Referencia para conversiones propias: el flujo documentado (`kisi-convert ~/models/qwen3.8-27b salida.kisi4 --visi bawa --uji-engine`) sirve de plantilla para empaquetar otros checkpoints MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia:

| Metrica | MLX folder (original) | Este `.kisi4` |
|---|---|---|
| Tokens generados | — | Identicos en 9/9 ejecuciones |
| Decodificacion, mediana | 19,1 tok/s | 19,3 tok/s (+1,0 %) |

Condiciones de la medicion: Apple M1 Max de 64 GB, motor bihaba-serve, 3 prompts x 3 modos (greedy con especulacion, greedy y muestreo con semilla), 64 tokens, ajustes por defecto.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero pesa 15,0 GiB; el autor indica que se necesita memoria para un modelo de 16 GB, es decir, un Mac de 32 GB o superior.
- GPU recomendadas: Apple Silicon exclusivamente (el motor bihaba-serve solo corre en Apple Silicon). Las mediciones se hicieron en un Apple M1 Max de 64 GB.
- GPU consumer NVIDIA: no soportadas por este formato ni por el motor indicado.
- Opciones de despliegue: bihaba-serve (version del 19 de diciembre de 2026 o posterior, con lector KISI 4.3.4; versiones anteriores rechazan el fichero por la regla H06). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Herramientas auxiliares: kisi-convert 0.4.1 o posterior para verificacion con `periksa`.
- Latencia y throughput: 19,3 tokens/s de decodificacion (mediana) en M1 Max de 64 GB con 64 tokens generados. No hay datos de prefill ni de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| Qwen3.8-27B-kisi-4bit | 27B (denso) | No disponible | `.kisi4` unico, 4-bit | Apache 2.0 | bihaba-serve en Apple Silicon |
| mlx-community/Qwen3.8-27B-4bit | 27B (denso) | No disponible | Carpeta MLX, 4-bit | Apache 2.0 | MLX en Apple Silicon (incluye vision) |
| Qwen/Qwen3.8-27B | 27B (denso) | No disponible | Safetensors (precisions sin especificar) | Apache 2.0 | Multiples motores (no detallados) |

La diferencia entre las tres variantes es exclusivamente de formato y empaquetado: los pesos cuantizados de esta publicacion son identicos a los del checkpoint MLX, y ambos derivan del modelo base de Qwen. El `.kisi4` gana en simplicidad de distribucion y verificacion, pero pierde en soporte de motores y en acceso a la torre de vision desde el propio fichero.

## Limitaciones y advertencias

- Dependencia de un motor muy especifico: solo bihaba-serve en Apple Silicon, y en version del 19 de diciembre de 2026 o posterior. Un lector KISI anterior rechaza el fichero por la regla H06.
- Vision no operativa: la torre de vision esta en los pesos, pero bihaba-serve no la ejecuta desde `.kisi4`; para entrada de imagen hay que usar la carpeta MLX.
- Cuantizacion de 4 bits: hereda la perdida de precision del checkpoint MLX, no evaluada en esta ficha con benchmarks de calidad.
- Sin datos de contexto maximo, idiomas soportados, tool calling ni sesgos conocidos en la informacion disponible; no se deben asumir capacidades no documentadas.
- Uso comercial permitido por la licencia Apache 2.0, con las obligaciones habituales de atribucion y aviso de licencia del modelo base Qwen/Qwen3.8-27B.
- Riesgo de alucinacion: no cuantificado en esta publicacion; aplican las limitaciones generales de un modelo de lenguaje de 27B sin evaluacion publicada aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte comunitario.
- Los resultados de busqueda web encontrados corresponden a una empresa de control de accesos llamada Kisi, sin relacion con este formato de pesos; no aportan informacion tecnica sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kisi-community/Qwen3.8-27B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Motor de inferencia bihaba-serve: https://github.com/boybarley/bihaba-serve
- Herramienta de conversion kisi-convert: https://github.com/boybarley/kisi-convert (DOI: https://doi.org/10.5281/zenodo.25401309)
- Especificacion KISI 4.3.4: https://github.com/boybarley/kisi-format (DOI: https://doi.org/10.5281/zenodo.25401295)
