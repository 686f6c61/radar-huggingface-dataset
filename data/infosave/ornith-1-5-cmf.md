# infosave/Ornith-1.5-cmf

## Resumen

Ornith-1.5-cmf es un repositorio de cuantización que empaqueta los modelos de texto de la familia Ornith 1.5 (desarrollados por ornith-ai) en el formato CMF (Cortiq Model Format), un contenedor de archivo único mapeado en memoria y consumido por `cortiq`, un binario en Rust sin framework de machine learning por debajo. El paquete incluye dos variantes: un modelo denso de 9B y un modelo de mezcla de expertos (MoE) de 35B con 3B de parámetros activos por token, ambos derivados de checkpoints bf16 originales.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una distribución cuantizada a 4 bits (`q4tp`, con escalas en escalera) de los modelos base, pensada para ejecución local sin Python: el binario `cortiq` ofrece backend GPU vía Vulkan, Metal, DX12 y CUDA, con alternativa en CPU. El modelo base pertenece a la familia Qwen3.5 y emplea una arquitectura híbrida con capas de atención lineal mayoritarias y atención completa cada cuarta capa.

Las variantes incluidas son: 9B denso (32 capas: 8 de atención y 24 lineales) y 35B-A3B MoE (40 capas: 10 de atención y 30 lineales, 256 expertos con 8 activos por token más un experto compartido). Conviene señalar que los repositorios originales son visión-lenguaje, pero estos contenedores solo portan la torre de texto: no admiten entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal mayoritaria, atención completa cada 4 capas); variante MoE en 35B-A3B |
| Parametros totales | 9B (variante densa) / 35B (variante MoE) |
| Parametros activos | 3B (solo variante 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits tiled con escalas en escalera (`q4tp`) |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (Cortiq Model Format), archivo único mapeado en memoria; incluye cabeza de borrador MTP |

## Arquitectura y entrenamiento

Los modelos base Ornith 1.5 son de la familia Qwen3.5 y presentan una arquitectura híbrida: la mayoría de capas usan atención lineal y cada cuarta capa emplea atención completa. La variante densa de 9B tiene 32 capas (8 de atención completa, 24 lineales). La variante MoE de 35B-A3B tiene 40 capas (10 de atención completa, 30 lineales) con 256 expertos, de los que se activan 8 por token más un experto compartido, resultando en 3B de parámetros activos por token.

La cuantización se realizó directamente desde los checkpoints bf16 originales a 4 bits con escalas en escalera (`q4tp`). Los contenedores incluyen una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en los modelos base.

## Capacidades

- Generación de texto en inglés y ruso.
- Razonamiento y respuesta a instrucciones (modelo de propósito general de la familia Qwen3.5).
- Decodificación especulativa mediante cabeza de borrador MTP incluida en el contenedor.
- Ejecución de grafos completos por token (estado de atención lineal, enrutamiento de expertos y cabeza de borrador) en un único grafo enviado al backend.
- Servidor compatible con la API de OpenAI mediante `cortiq serve`.
- No incluye capacidades de visión: los repositorios originales son visión-lenguaje, pero estos contenedores solo portan la torre de texto.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local sin Python en estaciones de trabajo: el binario `cortiq` permite ejecutar el modelo con un solo archivo CMF mapeado en memoria, útil en entornos donde no se quiere desplegar un stack de ML completo.
- Despliegue en GPU de consumo con CUDA: la variante 35B-A3B decodifica a 143.7–145.8 tok/s en una RTX A5000 (24 GB), lo que la hace viable para asistentes interactivos en hardware de gama profesional.
- Servicio de API compatible con OpenAI: `cortiq serve` expone el modelo en un puerto local, permitiendo sustituir endpoints de OpenAI en aplicaciones existentes sin cambiar el código cliente.
- Procesamiento de prompts largos en GPU: con `cortiq 0.8.92` y CUDA, un prompt de 4096 tokens se lee a 3058 tok/s con primer token en 1.3 s en una RTX A5000, adecuado para tareas de resumen o análisis de documentos.
- Ejecución en Apple Silicon: la variante 9B alcanza 20 tok/s en un Apple M4 vía Metal, apta para asistentes de escritorio en macOS.
- Evaluación y benchmarking de cuantizaciones: el formato CMF con checksums `.sha256` por archivo facilita la verificación de integridad y la comparación de rendimiento entre backends (Vulkan frente a CUDA) sobre el mismo modelo.
- Desarrollo de aplicaciones en Rust: al integrarse con `cortiq-core` (crate publicado en crates.io), permite incrustar inferencia de texto en aplicaciones Rust nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de velocidad de inferencia:

| Escenario | 9B | 35B-A3B |
|---|---:|---:|
| A100 80GB (Vulkan), decodificación en régimen estable | 73 tok/s | 65 tok/s (primer token con carga inicial de expertos de ~10 s) |
| Apple M4 (Metal), decodificación | 20 tok/s | no disponible |
| RTX A5000 24GB (CUDA), decodificación | no disponible | 143.7–145.8 tok/s |
| RTX A5000 24GB (Vulkan), decodificación | no disponible | 102.7–102.9 tok/s |
| RTX A5000 24GB (CUDA), lectura de prompt de 4096 tokens | no disponible | 3058 tok/s, primer token en 1.3 s |
| RTX A5000 24GB (Vulkan), lectura de prompt de 4096 tokens | no disponible | 1101 tok/s, primer token en 3.7 s |

El autor indica que este stack decodifica archivos de esta clase a ~55–65% de la tasa de una RTX 5090.

## Requisitos de hardware

- VRAM estimada: 4.37 GB para el archivo `ornith-1.5-9b-q4tp.cmf` y 17.4 GB para `ornith-1.5-35b-a3b-q4tp.cmf` (tamaños de archivo en disco; el mapeo en memoria requiere al menos esa cantidad de memoria disponible).
- GPU recomendadas: A100 80GB (Vulkan) para ambas variantes; RTX A5000 24GB con CUDA para la variante 35B-A3B; Apple M4 con Metal para la variante 9B.
- Cabe en GPU de consumo: la variante 9B (4.37 GB) cabe en GPUs de consumo con 8 GB o más; la variante 35B-A3B (17.4 GB) requiere al menos 24 GB de VRAM.
- Opciones de despliegue: `cortiq-cli` (instalable con `cargo install cortiq-cli`, con feature `cuda` para backend CUDA), backends Vulkan, Metal, DX12 y fallback en CPU; servidor compatible con OpenAI vía `cortiq serve`.
- Latencia y throughput: ver tabla de benchmarks. El primer token de la variante 35B-A3B en A100 paga una carga única de expertos de ~10 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento con modelos alternativos. La comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-cmf (9B) | 9B denso | no disponible | Apache 2.0 | CMF (q4tp) | Hugging Face, vía cortiq |
| Ornith-1.5-cmf (35B-A3B) | 35B total, 3B activos | no disponible | Apache 2.0 | CMF (q4tp) | Hugging Face, vía cortiq |
| Ornith-1.5-9B (base) | 9B denso | no disponible | no disponible | bf16 | Hugging Face (ornith-ai) |
| Ornith-1.5-35B-A3B (base) | 35B total, 3B activos | no disponible | no disponible | bf16 | Hugging Face (ornith-ai) |

No se han identificado en la información proporcionada modelos de terceros comparables con datos verificables.

## Limitaciones y advertencias

- Solo torre de texto: aunque los repositorios base son visión-lenguaje, estos contenedores no aceptan entrada de imagen.
- Idiomas limitados a inglés y ruso; no hay soporte declarado para castellano.
- La cuantización a 4 bits (`q4tp`) introduce pérdida de precisión respecto a los checkpoints bf16 originales; no se han publicado evaluaciones de la degradación de calidad.
- La variante 35B-A3B requiere al menos 24 GB de VRAM y paga una carga inicial de expertos de ~10 s en el primer token en A100.
- El formato CMF es específico de `cortiq`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad del despliegue.
- El backend CUDA requiere compilar `cortiq-cli` con la feature `cuda` y disponer del driver NVIDIA y las librerías CUDA 12.x.
- El repositorio ocupa 264.4 GB, aunque los archivos individuales son de 4.37 GB y 17.4 GB.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y aviso de cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/Ornith-1.5-cmf
- Organización ornith-ai en Hugging Face: https://huggingface.co/ornith-ai
- Repositorio CMF en GitHub: https://github.com/infosave2007/cmf
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
