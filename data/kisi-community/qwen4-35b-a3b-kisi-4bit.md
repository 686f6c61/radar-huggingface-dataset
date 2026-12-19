# kisi-community/Qwen4-35B-A3B-kisi-4bit

## Resumen

Qwen4-35B-A3B-kisi-4bit es una conversion de formato del checkpoint cuantizado a 4 bits `mlx-community/Qwen4-35B-A3B-4bit`, empaquetado en un unico archivo `.kisi4` (KISI 4.3.3) por el usuario kisi-community. El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales, unos 3.000 millones activos por token, 256 expertos y enrutamiento top-8. La conversion es una copia byte a byte: los 2.604 tensores del checkpoint original (incluidos 333 del torre de vision) son identicos, y el archivo incorpora pesos, tokenizador, plantilla de chat y tokens de fin de turno en un solo contenedor de 32,2 GB.

Su relevancia es practica y acotada: demuestra que el formato KISI puede almacenar un MoE de Qwen4 con sus extensiones especificas (hyper-connections, embeddings n-gram PLE e indexador QSA) sin penalizacion medible de rendimiento. En las pruebas del autor sobre un Apple M1 Max de 64 GB con bihaba-serve 1.9.6, la velocidad de decodificacion mediana fue de 72,5 tok/s frente a 72,9 tok/s del directorio MLX original (−0,5 %), con salidas identicas en 9 de 9 ejecuciones usando los mismos kernels. No obstante, el modelo solo es ejecutable en Apple Silicon con bihaba-serve 1.9.6 o superior, y de momento solo procesa texto: el torre de vision esta en el archivo pero el motor aun no lo ejecuta desde `.kisi4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 256 expertos, top-8; extensiones Qwen4 (hyper-connections, embeddings n-gram PLE, indexador QSA) |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin, grupo 64 (QPACK); router y tablas n-gram segun el checkpoint MLX de origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | KISI 4.3.3 (`.kisi4`), archivo unico de 32,2 GB (30,0 GiB); derivado de safetensors MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y seleccion top-8, lo que activa unos 3.000 millones de parametros por token sobre un total de 35.000 millones. La model card menciona tres extensiones propias de la familia Qwen4 que el perfil KISI 3 debe soportar: hyper-connections, embeddings n-gram PLE (probablemente positional/lexical embeddings) e indexador QSA. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La conversion no modifica pesos: se limita a reempaquetar el checkpoint `mlx-community/Qwen4-35B-A3B-4bit` en un archivo `.kisi4` mediante `kisi-convert` 0.4.0 con las reglas de escritura W03 (semilla n-gram 1234) y W04 (nombres de tensores y formas de la tabla n-gram). El empaquetado excluye la cabeza MTP (carpeta `mtp/` del checkpoint MLX). Una diferencia tecnica relevante es la alineacion: los tensores del `.kisi4` estan alineados a 64 bytes, mientras que cinco tensores del router del checkpoint MLX no estaban en un limite de 16 bytes, lo que hacia que el motor usara un kernel matrix-vector mas antiguo para ellos.

## Capacidades

- Generacion de texto en un unico archivo autocontenido (pesos, tokenizador, plantilla de chat y tokens de fin de turno).
- Razonamiento y generacion de codigo: capacidad heredada del modelo base Qwen4-35B-A3B, no verificada de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el torre de vision esta almacenado en el archivo (333 tensores), pero bihaba-serve no lo ejecuta aun desde `.kisi4`; la entrada de imagen solo funciona desde el directorio MLX.
- Decodificacion especulativa: el checkpoint MLX de origen la soporta y el autor la incluye en sus pruebas (modo "greedy with speculation"), aunque la cabeza MTP no se incluye en el `.kisi4`.
- Verificacion de integridad: `kisi-convert periksa` comprueba reglas de formato, SHA-256 de cada tensor, hash raiz y archivos embebidos.

## Casos de uso

- Inferencia local en Mac con memoria unificada: cargar el modelo en un Mac de 48 GB o mas con bihaba-serve 1.9.6 y servir generacion de texto en el puerto 8090, aprovechando que un unico archivo simplifica la distribucion y el despliegue.
- Despliegue y distribucion de modelos cuantizados: el archivo `.kisi4` con hash SHA-256 y `value_root` verificables facilita la distribucion reproducible de checkpoints de 32 GB entre equipos, con comprobacion de integridad antes de servir.
- Prototipado de aplicaciones de texto en Apple Silicon: usar el MoE de 3B activos por token para tareas de generacion de texto con latencia de ~72 tok/s en M1 Max, adecuado para asistentes locales y resumen de documentos.
- Evaluacion del formato KISI: servir como caso de prueba de un MoE grande con extensiones Qwen4 (hyper-connections, PLE, QSA) para validar el soporte del formato y del motor bihaba-serve.
- Canal de texto de un pipeline multimodal: aunque el torre de vision no se ejecuta desde `.kisi4`, el modelo puede usarse como generador de texto en pipelines donde la vision se procese por otra via o desde el checkpoint MLX.
- Benchmarking de kernels en Apple Silicon: comparar la ruta `.kisi4` (tensores alineados a 64 bytes, cero copias en carga) frente al directorio MLX para medir el efecto de la alineacion en kernels matrix-vector.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max (64 GB) con bihaba-serve 1.9.6, 3 prompts x 3 modos (greedy con especulacion, greedy, muestreo con semilla), 64 tokens:

| Metrica | Directorio MLX | Este `.kisi4` |
|---|---|---|
| Tokens identicos (mismos kernels) | — | 9/9 ejecuciones |
| Decodificacion, mediana | 72,9 tok/s | 72,5 tok/s (−0,5 %) |
| Carga desde cache fria (`sudo purge`) | 5075 ms | 5053 ms |
| Tensores copiados en carga | 5 (router no alineado) | 0 |

Con la configuracion por defecto, 8 de 9 ejecuciones son identicas: los cinco tensores del router no alineados a 16 bytes en el directorio MLX hacen que el motor use un kernel matrix-vector mas antiguo, mientras que en el `.kisi4` todos los tensores estan alineados a 64 bytes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 32,2 GB (30,0 GiB) para el archivo; el autor recomienda un Mac de 48 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada; probado en Apple M1 Max de 64 GB. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo con 24 GB o menos; requiere al menos 48 GB de memoria unificada en Apple Silicon.
- Opciones de despliegue: exclusivamente bihaba-serve 1.9.6 o superior en Apple Silicon. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 72,5 tok/s de decodificacion mediana y 5053 ms de carga desde cache fria en M1 Max de 64 GB.
- Descarga: `hf download kisi-community/Qwen4-35B-A3B-kisi-4bit --local-dir ~/models/Qwen4-35B-A3B-kisi-4bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-kisi-4bit | 35B totales, ~3B activos, MoE top-8 | No disponible | 72,5 tok/s en M1 Max (bihaba-serve) | Apache 2.0 | Archivo `.kisi4` unico, solo Apple Silicon |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales, ~3B activos, MoE top-8 | No disponible | 72,9 tok/s en M1 Max (bihaba-serve) | Apache 2.0 | Directorio MLX, incluye vision y cabeza MTP |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos, MoE top-8 | No disponible | No disponible | Apache 2.0 | Checkpoint original |

La comparativa se limita al propio linaje del modelo: no se dispone de datos de benchmarks ni de contexto de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el torre de vision esta almacenado pero bihaba-serve no lo ejecuta desde `.kisi4`; la entrada de imagen requiere el directorio MLX.
- Exclusivo de Apple Silicon: requiere bihaba-serve 1.9.6 o superior; no hay soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Memoria: necesita un Mac de 48 GB o mas; no cabe en equipos de 32 GB.
- Cabeza MTP excluida: la carpeta `mtp/` del checkpoint MLX no se incluye, lo que puede afectar a la decodificacion especulativa con esa cabeza.
- Ligera diferencia de salida con configuracion por defecto: 8 de 9 ejecuciones identicas frente al directorio MLX por la alineacion de los tensores del router.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos completos del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta, con autor comunitario (`kisi-community`); la integridad debe verificarse con `kisi-convert periksa` y `shasum -a 256` antes de usar en produccion.
- Idiomas y longitud de contexto no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kisi-community/Qwen4-35B-A3B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Motor bihaba-serve: https://github.com/boybarley/bihaba-serve
- Herramienta kisi-convert: https://github.com/boybarley/kisi-convert (doi:10.5281/zenodo.25386188)
- Especificacion KISI: https://github.com/boybarley/kisi-format (doi:10.5281/zenodo.25385822)
