# kisi-community/Qwen3.8-27B-kisi-4bit

## Resumen

Qwen3.8-27B-kisi-4bit es una conversión de formato de Qwen/Qwen3.8-27B (modelo denso de 27.000 millones de parámetros con arquitectura híbrida de capas Gated DeltaNet y atención, desarrollado por Qwen/Alibaba) empaquetado en un único archivo KISI 4.3.4 (`.kisi4`, KISI 4.3.4). La conversión la publica la comunidad kisi-community y es una copia byte a byte del checkpoint MLX de 4 bits `mlx-community/Qwen3.8-27B-4bit`: los 2180 tensores de origen (incluidos 333 tensores de la torre de visión) son idénticos byte a byte. El archivo, de 15,0 GiB y 16,1 GB de tamaño de repositorio, contiene pesos, tokenizador, plantilla de chat y tokens de fin de turno.

El formato KISI 4.3.4 está pensado para Apple Silicon: el archivo se ejecuta con `bihaba-serve` 1.9.7 o superior (versiones anteriores lo rechazan por la regla H06). Está orientado al pipeline `image-text-to-text`, por lo que admite entrada de imágenes además de texto.

Su relevancia es práctica: condensa en un solo archivo una cuantización de 4 bits de un modelo multimodal de 27B que, de otro modo, requeriría un directorio con múltiples ficheros, y mantiene el rendimiento del checkpoint MLX original (19,3 tok/s frente a 19,1 tok/s en Apple M1 Max de 64 GB), con salidas idénticas en 9 de 9 ejecuciones. Licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: capas Gated DeltaNet y capas de atención (perfil KISI familia 1, familia Qwen3.5 híbrida); `dim` 5120, 24 cabezas de atención de 256 |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín, grupo 64 (QPACK), equivalente al checkpoint MLX de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kisi4` (KISI 4.3.4), archivo único de 15,0 GiB; 2180 tensores de origen idénticos byte a byte, incluidos 333 de visión |
| Pipeline | image-text-to-text (admite imágenes) |
| Libreria | bihaba-serve |
| Modelo base | Qwen/Qwen3.8-27B |
| SHA-256 del archivo | 19379388e1a72ea5dbe943dabac556134b63ac38bab200f4ee5e83b0c2076434 |
| `value_root` | fd5e80692b13f3ded12522456c726f818363aed75764652617298d5a0dd44b62 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un modelo denso de 27B parámetros con arquitectura híbrida: combina capas Gated DeltaNet (una variante de estado lineal con compuerta) con capas de atención clásicas. La estructura expuesta en el archivo KISI se corresponde con el perfil de familia 1 ("Qwen3.5 hybrid: gated DeltaNet and gated attention"), con dimensión de modelo de 5120 y 24 cabezas de atención de 256 dimensiones. Incluye torre de visión para entrada de imágenes.

Esta publicación no es un entrenamiento nuevo, sino una conversión de formato: kisi-convert 0.4.1 transpone el checkpoint MLX de 4 bits (grupo 64, cuantización afín QPACK) a un único archivo `.kisi4` que embebe pesos, tokenizador, plantilla de chat, tokens de fin de turno y la torre de visión. No hay información en la model card sobre número de tokens de entrenamiento, composición del dataset ni método de alineación (RLHF/DPO) del modelo original; para ello debe consultarse la ficha de Qwen/Qwen3.8-27B.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`, con plantilla de chat y tokens de fin de turno embebidos).
- Comprensión de imágenes: la torre de visión (333 tensores) está incluida en el archivo; con la misma imagen y prompt produce los mismos 48 tokens que el checkpoint MLX original.
- Generación de código: no confirmado explícitamente en la información disponible; debe verificarse contra la ficha del modelo base.
- Multilingüismo: no disponible (los idiomas no están declarados en la ficha de esta conversión).
- Modo de razonamiento con etiquetas think: no confirmado en la información proporcionada.
- Ejecución en Apple Silicon mediante bihaba-serve 1.9.7 o superior.
- Decodificación especulativa: disponible en bihaba-serve (se usó junto con modo greedy y muestreo con semilla en las mediciones).

## Casos de uso

- Asistente local de imágenes en Mac: usar el archivo en `bihaba-serve` sobre un Mac con Apple Silicon para describir, etiquetar o responder preguntas sobre imágenes en local, sin subir datos a la nube, aprovechando que el archivo único incluye la torre de visión.
- Distribución y despliegue simplificados: al ser un único fichero de 15,0 GiB con tokenizador y plantilla de chat embebidos, se descarga y copia con un solo `hf download` y se arranca con `bihaba-serve serve --model ... --port 8090`, lo que reduce errores de configuración frente a un directorio MLX de varios archivos.
- Entornos sin conectividad o con requisitos de soberanía de datos: un modelo de 27B multimodal ejecutado íntegramente en hardware Apple local es adecuado para tareas internas donde no se permite enviar contenido a API externas.
- Aplicaciones de escritorio y prototipado en macOS: al no depender de CUDA, permite probar un modelo de 27B multimodal en un Mac de 32 GB o más, útil para demos interactivas y validación de producto.
- Verificación e integridad de artefactos: el modelo incluye hashes verificables (`value_root` y SHA-256 del archivo) que `kisi-convert periksa` comprueba tensor a tensor, útil en pipelines de distribución de modelos con control de integridad.
- Evaluación de formatos alternativos: sirve como referencia para comparar rendimiento y fidelidad del formato KISI frente al checkpoint MLX equivalente (mismas salidas y velocidad dentro del ruido de medición en M1 Max).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las únicas mediciones aportadas son de velocidad e igualdad de salidas frente al checkpoint MLX, en Apple M1 Max (64 GB), 3 prompts × 3 modos (greedy con especulación, greedy y muestreo con semilla), 64 tokens y ajustes por defecto:

| Metrica | MLX folder (original) | `.kisi4` |
|---|---|---|
| Tokens generados | — | idénticos en 9/9 ejecuciones |
| Decodificación, mediana | 19,1 tok/s | 19,3 tok/s (+1,0 %) |
| Latencia de torre de visión (ViT) | 179 ms | 185 ms |

## Requisitos de hardware

- VRAM/memoria estimada: el archivo ocupa 15,0 GiB en disco; la model card indica que hace falta memoria para un modelo de 16 GB, es decir, un Mac con 32 GB o más.
- GPU recomendadas: Apple Silicon (medido en Apple M1 Max de 64 GB). No se ha probado en otras plataformas.
- Cabida en GPU de consumo: no disponible para GPU NVIDIA o AMD; el Runtime es `bihaba-serve`, orientado a Apple Silicon.
- Opciones de despliegue: `bihaba-serve` 1.9.7 o superior (lector KISI 4.3.4); conversión y verificación con `kisi-convert` 0.4.1 o superior (`kisi-convert periksa`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI en esta ficha.
- Throughput y latencia: 19,3 tok/s de mediana en decodificación y 185 ms para el ViT en M1 Max de 64 GB, con el modelo de 4 bits.
- Repositorio y decisión de cómputo: 16,1 GB de tamaño de repositorio, librería `bihaba-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-kisi-4bit | 27B denso | no disponible | `.kisi4` único, `bihaba-serve` | Apache 2.0 | 4 bits afín grupo 64; incluye visión; 19,3 tok/s en M1 Max |
| mlx-community/Qwen3.8-27B-4bit | 27B denso | no disponible | Directorio MLX, `mlx-lm` | Apache 2.0 | Mismo contenido tensor a tensor; 19,1 tok/s en la misma prueba |
| Qwen/Qwen3.8-27B | 27B denso | no disponible | safetensors / formato original | Apache 2.0 | Modelo base sin cuantizar; no incluye el empaquetado de archivo único |
| Otros modelos de 27B multimodales | — | — | — | — | no disponible |

La diferencia entre el checkpoint de kisi-community y el MLX está solo en el formato: pesos, escalas y sesgos son idénticos. Frente al modelo base sin cuantizar, el `.kisi4` ocupa 15,0 GiB y está orientado a memoria de 16 GB.

## Limitaciones y advertencias

- Sesgos: no hay información específica en la ficha; deben consultarse los sesgos declarados en Qwen/Qwen3.8-27B.
- Riesgo de alucinación: no se aportan datos de evaluación; el modelo es de propósito general y puede generar contenido incorrecto, pero no hay mediciones publicadas en esta ficha.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados. No asumir cotas sin consultar la ficha del modelo base.
- Restricciones de licencia: Apache 2.0, igual que el modelo original; la conversión no cambia los términos. Uso comercial permitido con las obligaciones estándar de Apache 2.0.
- Dependencia del runtime: requiere `bihaba-serve` 1.9.7 o posterior en Apple Silicon; versiones anteriores del lector KISI rechazan el archivo por la regla H06 (el bloque de atención se escribe con `dim` 5120 y 24 cabezas de 256).
- Cuantización de 4 bits: la calidad puede degradarse respecto al modelo sin cuantizar; no hay comparativa de calidad frente al checkpoint original.
- Sin benchmarks publicados ni verificaciones fuera de Apple M1 Max: no hay datos de otras GPU ni de servidores.
- Ficha con pocas señales de uso (0 descargas y 0 likes): conviene validar el artefacto ejecutando `kisi-convert periksa` y comparando `value_root` y SHA-256 con los valores publicados antes de producción.
- La conversión se realizó el 19 de diciembre de 2026 en un Apple M1 Max (64 GB); la fecha es relevante para versiones de dependencias.

## Enlaces

- Hugging Face: https://huggingface.co/kisi-community/Qwen3.8-27B-kisi-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Runtime bihaba-serve: https://github.com/boybarley/bihaba-serve
- Conversor kisi-convert: https://github.com/boybarley/kisi-convert
- DOI de kisi-convert: https://doi.org/10.5281/zenodo.25401309
- Especificación KISI 4.3.4: https://github.com/boybarley/kisi-format
- DOI de la especificación KISI: https://doi.org/10.5281/zenodo.25401295
