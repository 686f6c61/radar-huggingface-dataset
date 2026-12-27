# hammershock/MV4D

## Resumen

MV4D es un conjunto de adaptadores LoRA desarrollado por el usuario hanmershock (hammershock) que extiende el modelo Pixal3D-MV de TencentARC al dominio del vídeo, habilitando generación 4D (vídeo a 3D/4D) a partir de secuencias de 16 fotogramas. El modelo base, Pixal3D-MV, emplea una DiT de aproximadamente 1,3B de parámetros que alterna atención intra-fotograma y atención entre fotogramas, procesando 5 vistas por instante temporal. En inferencia monocular, la vista original proviene del vídeo y las otras 4 vistas pueden sintetizarse con SV4D 2.0 de Stability AI.

El repositorio publica tres pares de pesos LoRA en formato safetensors, uno por etapa del pipeline: SS64 (etapa de estructura), Geometry512 (geometría) y Material512 (materiales). Cada archivo contiene 60 tensores LoRA en FP32, con 4.423.680 parámetros y rank/alpha de 32, restringidos a los bloques de atención entre fotogramas.

Su relevancia radica en que demuestra que es posible adaptar mediante LoRA un modelo de generación 3D multivista estático a generación temporal consistente, sin reentrenar las 1,3B de parámetros del modelo base, lo que reduce drásticamente el coste computacional de experimentar con 4D. No obstante, el repositorio está recién creado (diciembre de 2026), con 0 descargas y 0 likes, sin licencia declarada y sin datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) del base Pixal3D-MV, con LoRA sobre bloques de atención entre fotogramas |
| Parametros totales | 4.423.680 parámetros por archivo LoRA (60 tensores FP32); base no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana temporal de 16 fotogramas; resolución espacial 512 (Geometry512) / 1024 base para Material512 (procesado a 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de visión/generación 3D, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (LoRA adapter, FP32) |

## Arquitectura y entrenamiento

MV4D no es un modelo independiente, sino un conjunto de adaptadores de bajo rango sobre Pixal3D-MV. El base es una DiT con dos bloques de atención alternados: atención intra-fotograma (por vista) y atención entre fotogramas, que introduce consistencia temporal sobre la ventana de 16 frames y 5 vistas por instante. Los LoRA tienen rank 32, alpha 32 y se aplican únicamente a las proyecciones QKV y de salida (output projection) de los 15 bloques de atención entre fotogramas, dejando el resto de parámetros del base congelados.

Los pesos proceden de checkpoints en el paso 1.500 de entrenamiento de cada etapa, exportados y verificados bit a bit. El entrenamiento emplea ruido IID, frecuencia de fotogramas mezclada y condicionamiento con primer fotograma limpio. Los datos son secuencias multivista renderizadas de objetos reales. Cada etapa corresponde a un base de Pixal3D-MV concreto: SS64 usa `ss_flow_img_dit_1_3B_64_bf16_mv`, Geometry512 usa `slat_flow_img2shape_dit_1_3B_512_bf16_mv` y Material512 usa `slat_flow_imgshape2tex_dit_1_3B_1024_bf16_mv` (a resolución 512). El repositorio no incluye datos de entrenamiento ni estado del optimizador.

## Capacidades

- Generación de geometría 4D: a partir de una secuencia de 16 frames de un objeto, produce una secuencia temporal de geometría consistente entre fotogramas.
- Generación de materiales: etapa Material512 que texturiza la geometría temporal generada.
- Generación multivista: el base procesa 5 vistas por instante; con SV4D 2.0 se pueden sintetizar 4 vistas auxiliares a partir de un vídeo monocular.
- Soporte de inferencia por etapas: el pipeline permite ejecutar hasta geometría (`--until geometry`) o continuar hasta materiales.
- Condicionamiento temporal: entrenamiento con primer fotograma limpio y frecuencia de fotogramas mixta.
- No soporta tool calling, function calling, agentes ni capacidades de lenguaje: no es un modelo de texto.

## Casos de uso

- Reconstrucción 4D de objetos en movimiento: a partir de un vídeo monocular de 16 frames de un objeto centrado y pre-segmentado, sintetizar vistas auxiliares con SV4D 2.0 y generar una malla/textura temporal consistente, útil en pipelines de captura de producto o inspección.
- Prototipado en estudio de VFX: generar geometría y materiales de un objeto que se mueve o gira ligeramente (16 frames) para previsualización de planos, reduciendo el tiempo frente a reconstrucción manual.
- Generación de assets para simulación robótica: crear secuencias 4D de objetos manipulados para ampliar datasets de entrenamiento en entornos simulados.
- Investigación en generación 4D: base de experimentación en adaptación LoRA de modelos 3D estáticos a dominio temporal, sin reentrenar el base (4,4M parámetros por etapa).
- Aumento de datos para visión por computador: multiplicar vídeos multivista coherentes de un objeto a partir de una sola toma, para entrenar modelos de reconstrucción o seguimiento.
- Evaluación de calidad de reconstrucción 4D: comparar la salida de la etapa Geometry frente a Material para medir consistencia geométrica y textural en benchmarks internos de generación temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al ser LoRA sobre DiT de 1,3B en bf16, el peso base ronda los 2,6-3 GB en bf16, pero no se indica VRAM mínima oficial ni ocupación en inferencia.
- GPU recomendadas: no disponible. Se recomienda una GPU con soporte bf16 (RTX 30/40, A100, H100) por el uso de base en bf16, pero es una inferencia y no un dato oficial.
- Capacidad en GPU de consumo: no disponible oficialmente; por tamaño del base (1,3B) es probable que quepa en GPUs consumer con ≥12-16 GB, pero debe verificarse.
- Despliegue: no se indica backend concreto (vLLM, TGI, etc.) en la información; el repo indica que debe usarse con el código de inferencia de MV4D (`inference.py`), la base Pixal3D-MV, el extractor de características, el decodificador y SV4D 2.0 para vistas auxiliares.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|
| MV4D (LoRA) | 4,4M por etapa sobre base 1,3B | 16 fotogramas, 5 vistas | no disponible | Repo HF recién creado, 0 descargas |
| Pixal3D-MV (base) | ~1,3B (DiT) | fotograma único, multivista | no disponible | TencentARC/Pixal3D en HF |
| SV4D 2.0 | no disponible | vídeo multivista | no disponible | stabilityai/sv4d2.0 en HF |

## Limitaciones y advertencias

- Orientado a objetos centrados y ya segmentados (pre-cropped) en vídeos de 16 frames; no cubre escenas generales ni vídeos largos.
- Los errores geométricos o texturales en las vistas sintéticas (SV4D 2.0) pueden propagar inconsistencias entre fotogramas.
- Los LoRA no son cargables con PEFT genérico: requieren el código de MV4D y coincidencia exacta con el base (versión y SHA-256) por etapa.
- No incluye datos de entrenamiento ni estado del optimizador, lo que limita reproducibilidad y ajuste fino adicional.
- Licencia no declarada: riesgo en uso comercial; debe contactarse con el autor o verificar la licencia del base TencentARC/Pixal3D y SV4D 2.0.
- Repo con 0 descargas y 0 likes y creado en diciembre de 2026: madurez y mantenimiento no verificados.
- Riesgo de alucinación geométrica/temporal inherente a modelos generativos: no hay métricas publicadas de precisión ni benchmarks que cuantifiquen calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hammershock/MV4D
- Archivos del repo: https://huggingface.co/hammershock/MV4D/tree/main
- Modelo base: https://huggingface.co/TencentARC/Pixal3D
- Vistas auxiliares (SV4D 2.0): https://huggingface.co/stabilityai/sv4d2.0
