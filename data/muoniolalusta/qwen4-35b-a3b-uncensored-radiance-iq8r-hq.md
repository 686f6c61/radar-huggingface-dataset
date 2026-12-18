# Muoniolalusta/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ es un paquete de contenedores de inferencia en formato propietario Radiance RAD2, derivado del checkpoint sin censura AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (que a su vez es un ajuste del Qwen/Qwen4-35B-A3B con un merge de eliminación de rechazos a escala 1.8). Lo publica el usuario Muoniolalusta y no es un modelo entrenado desde cero, sino una recuantización y empaquetado de precisión mixta IQ8R-HQ orientado a ejecución sobre dos AMD Radeon AI PRO R9700 (gfx1201, 64 GiB de VRAM en total) con hosts Xeon AVX-512.

El modelo subyacente es un transformer MoE con 35B de parámetros totales y 3B activos, con capacidad de visión (pipeline image-text-to-text), atención híbrida con componentes GDN y un cabezal MTP nativo, además de una tabla de n-gramas PLE de gran tamaño. El contexto entrenado es de 1.048.576 tokens, aunque los contenedores sirven 524.288 tokens.

Su relevancia es acotada pero específica: demuestra un flujo de cuantización muy cuidado (escala E4M3 ajustada al absmax real de la tabla PLE, rotación Hadamard para int8, decodificación especulativa con DFlash2 y MTP) para hardware AMD RDNA4, un nicho poco cubierto por los formatos habituales (GGUF, safetensors). El repositorio ocupa 116,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes GDN (atención híbrida), cabezal MTP nativo y tabla PLE de n-gramas; tower de visión incluido |
| Parametros totales | 35B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens entrenados; 524.288 tokens servidos en estos contenedores |
| Tipos de cuantizacion | IQ8R-HQ (precisión mixta): int8 simétrico con rotación Hadamard (grupo 128, escalas BF16), FP8 E4M3 para la tabla PLE y mezcladores de hiperconexión, BF16 para vision tower, embeddings, RMSNorms, routers, indexador QSA y otros; u2/f16-u8 para el draft_head MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores Radiance RAD2 (`.rad`, little-endian, 21.685 tensores); el checkpoint BF16 de referencia está en safetensors (33 shards) en el repo upstream |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token, que incorpora componentes GDN (atención lineal/SSM), un indexador QSA, mezcladores de hiperconexión y un cabezal MTP (multi-token prediction) en `blk.40`. El checkpoint sin censura de AtomicChat aplica un merge de eliminación de rechazos a escala 1.8 sobre los pesos originales de Qwen. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

El trabajo de este repositorio es de cuantización y empaquetado: 20.673 tensores en int8 simétrico rotado con Hadamard (32,03 GiB, 59,1%), la tabla `blk.1.ple_ngram.weight` en FP8 E4M3 con escala global ajustada al absmax real (19,07 GiB, 35,2%), 844 tensores en BF16 (2,17 GiB, 4,0%) y el `lm_head` en int8 (492,58 MiB). Incluye dos contenedores de decodificación especulativa: uno con el drafter DFlash2 (54,23 GiB) y otro con el cabezal MTP nativo con draft_head en u2 y rerank top-8 (54,55 GiB). El motor asociado es un fork en Rust de Radiance (v3.0.0) con optimizaciones específicas para gfx1201, y el wire de tensor-parallel es bit-exacto hasta 63 filas de decodificación con `--tp-wire wht6 --tp-wire-min-kb 256`.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B totales con 3B activos.
- Capacidad de visión: pipeline image-text-to-text con tower de visión completo en BF16 (333 tensores).
- Decodificación especulativa: drafter DFlash2 (block-diffusion) y cabezal MTP nativo con rerank top-8.
- Contexto largo: hasta 524.288 tokens servidos en estos contenedores (1.048.576 entrenados).
- Modelo sin censura (abliterated): eliminación de rechazos mediante merge a escala 1.8.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de contexto largo en estaciones de trabajo AMD: el contenedor permite servir sesiones de hasta 524.288 tokens con KV cache en int8 (10,73 GiB por tarjeta) sobre dos R9700, adecuado para análisis de documentos extensos o repositorios completos.
- Procesamiento de documentos con imágenes: al incluir el tower de visión, puede usarse para extracción y descripción de contenido visual en pipelines de digitalización.
- Investigación sobre cuantización de precisión mixta: el repositorio documenta la receta exacta (escala E4M3 ajustada al absmax, rotación Hadamard, reparto de tensores) y sirve como referencia reproducible para estudiar el impacto de IQ8R frente a BF16 (KLD medido sobre 1.157 posiciones en 6 dominios).
- Evaluación de decodificación especulativa: los dos contenedores (DFlash2 y MTP) permiten comparar ganancias de throughput (+13,9% en c4 y +5,7% en c1 para DFlash2 frente a MTP a profundidad d=3, según el autor).
- Despliegue en entornos con hardware AMD RDNA4: el fork del motor y la imagen Docker en GHCR facilitan ejecutar el modelo sin depender de CUDA.
- Generación de texto sin restricciones de contenido: el ajuste abliterated está orientado a casos donde los rechazos del modelo original resultan indeseados, con las advertencias legales y éticas correspondientes.
- Benchmarking de motores de inferencia: el wire bit-exacto y las métricas KLD/PPL publicadas permiten validar implementaciones alternativas contra una referencia.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización frente a la referencia BF16 (106 GiB), medidas con `radiance --kld-ref` sobre 1.157 posiciones en 6 dominios. La tabla de la model card está truncada en la información disponible, por lo que solo se recogen los datos completos:

| Configuracion | Mean KLD | Median KLD | p99 KLD | Top-1 Agreement | PPL (ref. BF16 3,7463) |
|---|---|---|---|---|---|
| IQ8R-HQ + KV cache i8 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

Datos adicionales del autor: DFlash2 obtiene +13,9% en c4 y +5,7% en c1 frente a MTP a profundidad óptima d=3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 17,98 GiB por tarjeta para el trunk y los expertos enrutados (100% en VRAM) más 10,73 GiB por tarjeta de KV cache en int8, sobre dos Radeon AI PRO R9700 de 32 GiB (64 GiB totales). La tabla PLE (19,07 GiB) reside en RAM del host (NUMA Node 0, páginas de 2 MiB).
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (gfx1201, RDNA4). No hay datos de funcionamiento en otras GPU.
- GPU de consumo: no cabe en una GPU consumer; el diseño requiere 64 GiB de VRAM repartidos en dos tarjetas más 19 GiB de RAM de host.
- Despliegue: motor Radiance (fork `drwolfen/qwen4-35b-a3b-r9700-radiance` v3.0.0) e imagen Docker `ghcr.io/drwolfen/qwen4-35b-a3b-r9700-radiance:v3.0.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo las ganancias relativas de DFlash2 frente a MTP citadas arriba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ8R-HQ RAD2) | 35B totales / 3B activos | 524.288 servidos (1.048.576 entrenados) | Radiance RAD2 | Apache 2.0 | Cuantización mixta int8/FP8/BF16 para 2x R9700; sin censura |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (bf16) | 35B totales / 3B activos | 1.048.576 (según base) | safetensors BF16 (113,65 GB) | Apache 2.0 | Checkpoint fuente sin cuantizar; requiere ~106-114 GB |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 (según base) | safetensors | Apache 2.0 (según este repo) | Modelo original con censura |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo complementario, no alternativa completa |

## Limitaciones y advertencias

- El ajuste abliterated elimina los rechazos del modelo; puede generar contenido inapropiado y traslada al operador la responsabilidad sobre filtros y cumplimiento normativo.
- La cuantización int8/FP8 introduce degradación frente a BF16; el autor publica métricas KLD, pero la tabla está incompleta en la información disponible.
- El contexto servido (524.288 tokens) es la mitad del entrenado (1.048.576), lo que limita tareas que requieran la ventana completa.
- El formato RAD2 es propietario y solo lo soporta el motor Radiance (y su fork); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que ata el despliegue a un ecosistema concreto.
- El hardware objetivo es exclusivamente AMD RDNA4 (gfx1201); no hay evidencia de funcionamiento en NVIDIA u otras arquitecturas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es posterior a la de los modelos base citados; conviene verificar la procedencia y reproducibilidad de los pesos antes de usarlo en producción.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni evaluación estándar (MMLU, HumanEval, GSM8K).
- La licencia Apache 2.0 se indica en el repo, pero el modelo base y el ajuste intermedio deberían verificarse por separado para uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muoniolalusta/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ
- Modelo base (GGUF sin censura): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor (GitHub): https://github.com/drwolfen/qwen4-35b-a3b-r9700-radiance
- Release del motor: https://github.com/drwolfen/qwen4-35b-a3b-r9700-radiance/releases/tag/r9700-v3.0.0
- Motor Radiance original (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Imagen Docker: `ghcr.io/drwolfen/qwen4-35b-a3b-r9700-radiance:v3.0.0`
