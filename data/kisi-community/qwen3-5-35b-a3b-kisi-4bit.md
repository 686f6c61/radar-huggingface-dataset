# kisi-community/Qwen3.5-35B-A3B-kisi-4bit

## Resumen

Qwen3.5-35B-A3B-kisi-4bit es una redistribución en formato KISI (`.kisi4`, version 4.3.2) del checkpoint cuantizado en 4 bits de Qwen/Qwen3.5-35B-A3B publicada por la comunidad kisi-community. El modelo base es un mixture of experts de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, 256 expertos y enrutado top-8, con torre de visión incluida. El archivo `.kisi4` pesa 20,4 GB y es una copia byte a byte del checkpoint MLX `mlx-community/Qwen3.5-35B-A3B-4bit` (los 2090 tensores de origen son idénticos, incluidos los 333 tensores de visión).

Su relevancia es eminentemente de despliegue: empaqueta pesos, escalas, sesgos, tokenizador, plantilla de chat, tokens de fin de turno y torre de visión en un único archivo, con cada tensor alineado a un límite de 64 bytes. Eso permite a bihaba-serve mapear el fichero directamente en memoria de GPU en Apple Silicon, reduciendo la carga de 3,0-30,6 s (carpeta MLX sin alinear) a 0,24-0,30 s, con 0 tensores copiados en carga frente a 1244 de la carpeta MLX. No es un modelo nuevo ni un reentrenamiento: es el mismo modelo con otro contenedor de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (transformer) con torre de visión; 256 expertos, top-8 |
| Parametros totales | 35B (modelo base); el repositorio indica 35B y ~3B activos |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupo 64 (QPACK), heredado del checkpoint MLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | KISI 4.3.2 (`.kisi4`), archivo único de 20,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un mixture of experts con 256 expertos y selección top-8, con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Incluye una torre de visión, por lo que la pipeline declarada es `image-text-to-text`: acepta texto e imágenes como entrada. Esta publicación concreta no añade entrenamiento: es una conversión de formato desde `mlx-community/Qwen3.5-35B-A3B-4bit`, realizada con `kisi-convert` 0.3.2 el 18 de diciembre de 2026 en un Apple M1 Max de 64 GB, con los flags `--visi bawa --uji-engine`.

La innovación es de empaquetado y eficiencia de carga, no de arquitectura: todos los tensores del fichero están alineados a 64 bytes, lo que permite mapear el archivo en la memoria de la GPU sin copias intermedias. Los 2090 tensores de origen se mantienen byte a byte idénticos, incluidos los 333 de la torre de visión, y la cuantización 4-bit affine con grupo 64 es exactamente la del checkpoint MLX. El archivo incluye el tokenizador, la plantilla de chat y los tokens de fin de turno, y no contiene estados de system prompt ni autotest embebidos.

## Capacidades

- Generación de texto y razonamiento con un modelo de clase 35B y ~3B parámetros activos por token.
- Comprensión de imágenes: la torre de visión está incluida en el archivo `.kisi4` (333 tensores) y requiere bihaba-serve 1.9.7 o superior.
- Conversión multimodal imagen-texto según la pipeline declarada (`image-text-to-text`).
- Ejecución en Apple Silicon mediante bihaba-serve 1.9.5 o superior (1.9.7+ para entrada de imágenes).
- Decodificación especulativa soportada por el motor, usada en las mediciones del autor (modo greedy con especulación).
- Carga desde archivo único con mapeo directo a memoria de GPU y cero copias de tensores.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes y reasoning multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local multimodal en Apple Silicon: cargar el `.kisi4` con bihaba-serve para ejecutar un MoE de 35B con visión en un equipo de 64 GB de memoria unificada, evitando las copias de 1244 tensores en cada carga de la carpeta MLX sin alinear.
- Distribución de modelos sin dependencias externas: al empaquetar pesos, tokenizador, plantilla de chat, tokens de fin de turno y torre de visión en un solo fichero, se simplifica la distribución y la verificación de integridad (hash de raíz y SHA-256 de cada tensor mediante `kisi-convert periksa`).
- Arranque rápido de servidores de inferencia: los tiempos de carga medidos de 0,24-0,30 s frente a 3,0-30,6 s permiten reinicios y reescalados frecuentes del endpoint con un `bihaba-serve serve` en el puerto 8090.
- Evaluación reproducible de modelos cuantizados: la igualdad de tokens en 9/9 ejecuciones frente al checkpoint MLX permite comparar resultados de cuantización sin ruido derivado del formato de archivo.
- Inferencia sobre imágenes con el mismo archivo que el texto: al incluir los 333 tensores de visión, un único artefacto cubre flujos texto-image-to-text sin gestionar un segundo repositorio.
- Benchmarking de motores de inferencia: sirve como referencia para medir throughput de decodificación (95,2 tok/s de mediana en un M1 Max de 64 GB frente a 91,7 tok/s de la carpeta MLX) y comparar motores como MLX y bihaba-serve.
- Archivo y auditoría de modelos en producción: la exigencia de que el SHA-256 del fichero coincida con el publicado (`387d152e...b4b64`) y la verificación tensor a tensor facilitan controles de integridad en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (tampoco MMLU, HumanEval ni GSM8K). Las únicas mediciones publicadas son de velocidad y fidelidad de carga/inferencia en un Apple M1 Max de 64 GB, con bihaba-serve 1.9.6.dev1, 3 prompts y 3 modos (greedy con especulación, greedy y muestreo con semilla), 64 tokens generados:

| Metrica | Carpeta MLX (descargada) | Archivo `.kisi4` |
|---|---|---|
| Tokens generados | — | Identicos en 9/9 ejecuciones |
| Tensores copiados en carga | 1244 | 0 |
| Tiempo de carga | 3,0-30,6 s | 0,24-0,30 s |
| Decodificacion (mediana) | 91,7 tok/s | 95,2 tok/s |

## Requisitos de hardware

- Memoria: el autor indica que se necesita espacio para un modelo de 20 GB; medido en Apple M1 Max con 64 GB de memoria unificada.
- Plataforma soportada: Apple Silicon con bihaba-serve 1.9.5 o superior; la entrada de imágenes exige bihaba-serve 1.9.7 o superior.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible en la información proporcionada; el motor declarado es específico de Apple Silicon.
- VRAM estimada: no disponible; el tamaño del archivo es de 20,4 GB.
- Despliegue: bihaba-serve (servidor en el puerto 8090); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido: 95,2 tok/s de mediana en decodificación (M1 Max, 64 GB, 64 tokens generados, media de 3 prompts × 3 modos).
- Latencia de carga: 0,24-0,30 s por mapeo directo del archivo en memoria de GPU.
- Herramientas de verificación: `kisi-convert periksa` (chequeo de formato, SHA-256 por tensor, hash de raíz y ficheros embebidos) y `bihaba-serve align`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Contexto | Licencia | Carga e inferencia |
|---|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-kisi-4bit | 35B totales, ~3B activos (256 expertos, top-8) | Archivo unico `.kisi4` (KISI 4.3.2) | 4-bit affine, grupo 64 | no disponible | apache-2.0 | 0,24-0,30 s de carga, 0 tensores copiados, 95,2 tok/s en M1 Max 64 GB |
| mlx-community/Qwen3.5-35B-A3B-4bit | 35B totales, ~3B activos | Carpeta MLX | 4-bit affine, grupo 64 | no disponible | apache-2.0 | 3,0-30,6 s de carga, 1244 tensores copiados, 91,7 tok/s en M1 Max 64 GB |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales, ~3B activos | Pesos originales | no especificada en la informacion | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos, escalas y sesgos son byte a byte los del checkpoint `mlx-community/Qwen3.5-35B-A3B-4bit`, incluidos los 333 tensores de visión; cualquier mejora o defecto del modelo base se hereda íntegramente.
- Plataforma muy restringida: requiere bihaba-serve 1.9.5 o superior en Apple Silicon; no se documenta soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- La ruta de imágenes no se comparó con la carpeta MLX de origen para este modelo concreto: el autor indica que la verificación de igualdad de tokens con imagen se hizo sobre Qwen4-35B-A3B y Qwen3.8-27B de la misma organización, no sobre este checkpoint.
- El autotest embebido no existe y el autotest del conversor solo cubre Qwen3.5 denso hasta 4B parámetros, por lo que la validación de este MoE cuantizado se apoya en la comparación de tokens y en `kisi-convert periksa`.
- La cuantización 4-bit affine con grupo 64 implica las pérdidas habituales de precisión respecto al modelo original de 35B; no hay benchmarks publicados que cuantifiquen esa degradación.
- Idiomas soportados, longitud de contexto, tool calling y rendimiento en tareas estándar no están documentados en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 18 de diciembre de 2026; la validación por parte de terceros es nula.
- Riesgo de alucinación y sesgos propios del modelo base no están caracterizados en la información proporcionada.
- La licencia Apache 2.0 la hereda del modelo original; los términos completos remiten a Qwen/Qwen3.5-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kisi-community/Qwen3.5-35B-A3B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen3.5-35B-A3B-4bit
- Motor de inferencia bihaba-serve: https://github.com/boybarley/bihaba-serve
- Herramienta de conversion kisi-convert: https://github.com/boybarley/kisi-convert
