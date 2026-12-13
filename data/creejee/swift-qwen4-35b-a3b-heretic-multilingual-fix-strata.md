# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata es un paquete de pesos en formato propietario `.strata` (v3) derivado de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidades multimodales. Lo publica el usuario CreeJee en Hugging Face y combina varios linajes: la base Swift-Qwen4-35B-A3B, una variante "Heretic" sin censura (refusal-orthogonalized), un ajuste langleak-fix y el Multilingual-Fix v3.2. El resultado es un modelo orientado a investigación de alineamiento y experimentación local controlada, con las negativas de seguridad estándar sustancialmente reducidas o eliminadas.

El modelo declara 20.480.395.008 parámetros en los metadatos del Hub (aunque la nomenclatura "35B-A3B" sugiere un MoE de aproximadamente 35 000 millones de parámetros totales con unos 3000 millones activos por token, dato no confirmado en la información disponible). Incorpora torre de visión, decodificación especulativa mediante un drafter MTP (multi-token prediction) y una tabla de embeddings por capa (PLE) que puede residir en RAM del sistema. El repositorio ocupa 53,5 GB e incluye paquetes compactos y balanceados, además de shards opcionales de visión, MTP y un add-on de bucle de razonamiento en tiempo de inferencia.

Su relevancia es doble: por un lado, documenta un flujo de trabajo de cuantización y empaquetado poco habitual (FWHT-128 con `S8_K` y `BF16` en la Sección 1, verificación SHA-256 en seis secciones); por otro, ejemplifica la práctica de publicar variantes "abliterated" o "uncensored" con fines de estudio. La licencia es Apache 2.0, aunque el propio autor restringe el uso a investigación y experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; empaquetado propietario Strata v3 (FWHT-128 `S8_K` + `BF16`) |
| Parametros totales | 20.480.395.008 (metadatos del Hub); la nomenclatura indica ~35B totales / ~3B activos |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Paquetes `S8_K` + `BF16`; PLE en `Q4` y `Q8_0`; variante GGUF externa (GSQ-RCO-IQ3_XX); variante MLX 4-bit (oQ4e-mtp) |
| Idiomas soportados | no disponible (incluye un ajuste "Multilingual-Fix" y tag `korean`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (v3), `.gguf` (PLE), `.safetensors` (add-on Loop) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con enrutamiento por token, complementado con una torre de visión para entrada image-text-to-text y un módulo de predicción multi-token (MTP) que actúa como drafter para decodificación especulativa. El empaquetado Strata organiza los pesos en seis secciones; la Sección 1 aloja los tensores del tronco y de proyección de expertos compartidos en formato FWHT-128 `S8_K` con respaldo `BF16`. El paquete Heretic modifica 44 tensores de proyección del tronco y expertos compartidos en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados.

Sobre esa base se aplican dos ajustes: el langleak-fix de Baguvics (scale=1.0) y el Multilingual-Fix v3.2 de LPFchan (rank=37, scale=0.80, aplicado en `lm_head`). El proceso de "refusal-orthogonalization" (Heretic v3) reduce las negativas de seguridad integradas. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la base original; tampoco se especifica la innovación de atención más allá del MTP y el bucle de razonamiento opcional.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el shard de visión opcional.
- Decodificación especulativa acelerada con drafter MTP.
- Modo de bucle de razonamiento en tiempo de inferencia mediante add-on opcional (`Loop.safetensors`).
- Capacidades multilingües reforzadas por el ajuste Multilingual-Fix v3.2 (incluye coreano según los tags).
- Comportamiento sin censura: las negativas de seguridad estándar están sustancialmente reducidas o eliminadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el add-on de bucle sugiere razonamiento iterativo.

## Casos de uso

- Investigación de alineamiento y estudio de negativas: el modelo permite analizar cómo la ortogonalización de rechazo afecta al comportamiento en dominios sensibles, comparando con la variante limpia del mismo autor.
- Escritura creativa sin restricciones: útil para generar narrativa adulta o temas que los modelos alineados rechazan, en entornos locales controlados.
- Experimentación con cuantización y empaquetado: sirve como banco de pruebas para el formato Strata v3, la verificación FWHT-128 y las estrategias de residencia KV (`--kv-resident`, `--kv int8`).
- Despliegue multimodal local: con el shard de visión, permite tareas de descripción de imágenes y respuesta a preguntas visuales en hardware de consumo.
- Evaluación de decodificación especulativa: el drafter MTP facilita medir ganancias de throughput en pipelines de inferencia.
- Estudio multilingüe comparado: el ajuste Multilingual-Fix permite evaluar mejoras en idiomas distintos del inglés, incluido el coreano.
- Pruebas de robustez y red-teaming: al carecer de negativas estándar, es útil para generar casos adversarios y evaluar filtros externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de integridad: cosenos T1 FWHT-128 entre 0.997063 y 0.999448, `min_s8k_weight_cos = 0.9999821` y validación SHA-256 en las seis secciones (6/6 PASS) para ambos paquetes.

## Requisitos de hardware

- VRAM para inferencia: 8-12 GB con el paquete Compact (14,21 GiB) y KV en int8; 24 GB con el paquete Balanced (23,16 GiB).
- RAM del sistema: 16+ GB para Compact, 32+ GB para Balanced; 64+ GB si se usa PLE en `Q8_0` (20,27 GiB).
- GPU recomendadas: RTX 4090 (24 GB) para el paquete Balanced; GPUs de 16 GB para Compact con residencia KV reducida; A100/H100 para despliegues de mayor concurrencia (no confirmado).
- Cabe en GPU de consumo: sí, en tarjetas de 12, 16 y 24 GB según paquete y estrategia KV.
- Opciones de despliegue: motor Strata 0.2.26+/0.2.29+, llama.cpp, Unsloth, LM Studio, Ollama y MLX/Splash en Apple Silicon (variantes externas del mismo autor).
- Latencia y throughput: no disponibles; el drafter MTP está pensado para acelerar la decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata | ~20,5B en metadatos (nomenclatura 35B-A3B) | no disponible | Apache 2.0 | `.strata`, `.gguf`, `.safetensors` | Variante sin censura con visión y MTP |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | mismo linaje | no disponible | Apache 2.0 | `.strata` | Versión limpia (sin Heretic) con Ultra y PLE-Q8_0 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | mismo linaje | no disponible | no disponible | no disponible | Base Heretic original |
| ukisai/Swift-Qwen4-35B-A3B | mismo linaje | no disponible | no disponible | no disponible | Base Swift sin ajustes |

## Limitaciones y advertencias

- Modelo sin censura: las negativas de seguridad están reducidas o eliminadas, lo que implica riesgo de generar contenido dañino, ilegal o sexualmente explícito.
- El autor restringe explícitamente el uso a investigación, estudio de alineamiento, escritura creativa y experimentación local controlada, pese a la licencia Apache 2.0.
- Riesgo elevado de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de salvaguardas.
- Sesgos conocidos: no documentados en la información disponible; la base Qwen puede arrastrar sesgos de sus datos de entrenamiento.
- Longitud de contexto no especificada; el despliegue en 8-12 GB requiere streaming de expertos desde RAM, con impacto en latencia.
- Formato propietario `.strata`: requiere el motor Strata y limita la portabilidad frente a GGUF o safetensors estándar.
- El paquete depende de archivos auxiliares (PLE, MTP, tokenizer) que deben descargarse por separado; una descarga incompleta impide la ejecución.
- Idiomas soportados no documentados formalmente; el ajuste multilingüe no garantiza calidad uniforme en todas las lenguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-Strata
- Variante limpia del mismo autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante MLX 4-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Variante GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Ajuste langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Ajuste Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
