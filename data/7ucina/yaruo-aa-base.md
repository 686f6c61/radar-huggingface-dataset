# 7ucina/yaruo-aa-base

## Resumen

yaruo-aa-base es un repositorio de pesos preentrenados con dos modelos de lenguaje a nivel de carácter (`yaruo-aa-195m` y `yaruo-aa-63m`) entrenados desde cero por el autor 7ucina para generar arte ASCII japones en codificación Shift_JIS (conocido como AA, y concretamente el estilo del personaje Yaruo). El problema que resuelve es muy específico: la generación de arte ASCII japonés auténtico, que depende de métricas de fuente proporcional (MS PGothic a 16 px / 18 px) y no de fuentes monoespaciadas. Para ello emplea una variante de RoPE bidimensional (`2d_mspgothic`) que codifica por separado el índice de fila y el avance horizontal en píxeles, medido directamente desde la fuente Saitamaar.

Ambos modelos se entrenaron sobre el conjunto `1anon8anon1/yaruo-mlt-aa` (1,66 mil millones de caracteres repartidos en 2,38 millones de piezas de AA). El modelo grande tiene 195,1 millones de parámetros totales (184,1 millones sin embeddings) y alcanza 1,3187 BPC en validación; el pequeño tiene 62,9 millones de parámetros totales (55,6 millones sin embeddings) y obtiene 1,3946 BPC. Es relevante ahora porque demuestra que un transformer denso con RoPE 2D a nivel de carácter puede aprenderse en apenas unas horas en una sola GPU (H100 o A100) y alcanzar calidad de renderizado fiel con una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso a nivel de caracter con RoPE 2D (`2d_mspgothic` en el 195M, `2d_eaw` en el 63M), Block Attention Residuals (`S_depth = 2`), QK-Norm por cabeza y FFN SwiGLU |
| Parametros totales | 195,1 M (`yaruo-aa-195m`) / 62,9 M (`yaruo-aa-63m`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (la evaluación usa ventanas de validación de 1.048.576 tokens en 512 ventanas no solapadas) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; el repositorio no documenta variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`library_name: pytorch`); el repositorio ocupa 0,5 GB |

Dimensiones del transformer:

| Modelo | `d_model` | Cabezas (`H`) | Capas (`L`) | `d_ff` | Params (no-Emb) | Val BPC | Char PPL | Art-Only BPC |
|---|---|---|---|---|---|---|---|---|
| `yaruo-aa-195m` | 768 | 12 | 24 | 2048 | 184,1 M | 1,3187 | 2,494 | 1,3526 |
| `yaruo-aa-63m` | 512 | 8 | 16 | 1408 | 55,6 M | 1,3946 | 2,629 | 1,4320 |

## Arquitectura y entrenamiento

Ambos modelos son transformers densos a nivel de carácter (tokenizador de caracteres, no BPE) entrenados desde cero. La innovación principal es el **RoPE 2D proporcional (`2d_mspgothic`)** en el modelo de 195M: las dimensiones rotatorias se reparten 50/50 entre el índice de fila vertical `r` y el avance horizontal `c` en píxeles, medido directamente desde la fuente `Saitamaar.ttf` con la escala `1 / 5.5` de MS PGothic, de forma que un espacio de medio ancho equivale a 1,0 y un espacio de ancho completo a 2,0. Sustituye el esquema más grueso de East Asian Width (`2d_eaw`) usado en el 63M y reduce el BPC de validación en 0,015. A esto se suman Block Attention Residuals (`DepthMix`, `S_depth = 2`) con gating sigmoide de atención por cabeza, FFN SwiGLU, QK-Norm por cabeza y enmascarado de documento mixto (`p = 0,25`): el 75 % del tiempo se mantienen poses consecutivas de AA en contexto y el 25 % se imponen fronteras estrictas con etiqueta BOS.

El entrenamiento usa el optimizador Moonlight Muon (actualizaciones ortogonalizadas con Newton-Schulz sobre pesos ocultos 2D) junto con AdamW para embeddings, LM head y normas, con un schedule Warmup-Stable-Decay (`1 - sqrt`) en `bfloat16`. Se procesaron 1,51 mil millones de tokens (0,91 épocas) en el caso de 195M y 1,44 mil millones (0,87 épocas) en el de 63M, sobre el dataset `1anon8anon1/yaruo-mlt-aa`. Los tiempos de entrenamiento fueron de 3,86 h en una H100 SXM5 y 3,23 h en una A100 PCIe 80 GB, respectivamente. No se documenta RLHF ni DPO en la model card.

## Capacidades

- Generación a nivel de carácter de arte ASCII japonés (Shift_JIS) en estilo Yaruo, con métricas de fuente proporcional MS PGothic.
- Condicionamiento por prompt jerárquico de catalogación (por ejemplo, `2ch/モナー派生/クマー | クマー04（その他派生）`) para reproducir poses o personajes concretos.
- Generación no condicional: el modelo de 63M admite muestreo sin prompt.
- Control fino de la decodificación mediante temperatura, `min_p` y `top_p`; la model card recomienda `T=1.03, min_p=0.03` (ajuste general) y `T=0.97, min_p=0.018` (retratos calmados) para evitar bucles de espacios horizontales y copia vertical de filas.
- Renderizado fiel a PNG con la fuente Saitamaar (16 px / 18 px) incluida en el repositorio.
- Generación de galerías (modo showcase y galerías personalizadas con semilla fijable).
- Soporte de tool calling, function calling, agentes y capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Generación de arte ASCII en foros y comunidades 2ch/5ch: el modelo produce piezas de AA en Shift_JIS listas para publicar, con la métrica correcta para que al pegarse en un foro japonés se alineen como se diseñaron.
- Reproducción condicionada de personajes concretos: usando el prompt de ruta de catalogación (`... | クマー04（その他派生）`) se puede pedir al modelo una pose específica de un personaje, útil para archivos o galerías temáticas.
- Herramienta de generación aleatoria de poses: con generación no condicional (63M) y una semilla fijable, sirve para ampliar catálogos de AA con variaciones nuevas a partir de los datos de entrenamiento.
- Renderizado y conversión de Shift_JIS AA a PNG: el módulo `render.py` y la fuente `Saitamaar.ttf` permiten convertir la salida del modelo en imágenes con alineación exacta, por ejemplo para bots de redes sociales o archivos visuales.
- Investigación en tokenización a nivel de carácter y RoPE 2D: la implementación (`src/model.py`, `src/optimizer.py`) sirve de base reproducible para experimentos con posiciones bidimensionales y optimizadores Muon en modelos pequeños.
- Entrenamiento reproducible desde cero en un único acelerador: los scripts `train_195m.sh` y `train_63m.sh` permiten reproducir el pipeline completo (descarga y tokenización del dataset incluida) en 3-4 horas, útil para docencia o experimentación académica.
- Detección de bucles de generación en AA: la documentación de estrategias de decodificación (`T`, `min_p`, `top_p`) ofrece un caso práctico de ajuste de hiperparámetros de muestreo para dominios con grandes márgenes de espacios.

## Benchmarks y rendimiento

Evaluación sobre 512 ventanas de validación no solapadas de `1.048.576` tokens en total:

| Modelo | Val BPC (512-win) | Char PPL | Art-Only BPC | Hardware y tiempo de entrenamiento |
|---|---|---|---|---|
| `yaruo-aa-195m` | 1,3187 | 2,494 | 1,3526 | 1x H100 SXM5, 3,86 h |
| `yaruo-aa-63m` | 1,3946 | 2,629 | 1,4320 | 1x A100 PCIe, 3,23 h |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita en la model card. Por tamaño de pesos (195M parámetros ≈ 390 MB en `bfloat16`/`fp16`; 63M ≈ 126 MB), ambos caben holgadamente en cualquier GPU de consumo.
- VRAM de entrenamiento: unos 70 GB de pico para `yaruo-aa-195m` (1x H100 80 GB SXM5) y unos 20 GB de pico para `yaruo-aa-63m` (1x A100 80 GB PCIe); se ofrece `--grad-ckpt` para GPUs más pequeñas.
- GPUs recomendadas: el 195M se entrenó en H100 SXM5 y el 63M en A100 PCIe 80 GB; para inferencia cualquier GPU con al menos ~1 GB libre es suficiente.
- Opciones de despliegue documentadas: scripts propios en PyTorch (`sample.py` con caché KV por lotes y `generate_gallery.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada: los modelos públicos de generación de arte ASCII japonés con tokenización a nivel de carácter y RoPE 2D son escasos, y la model card no ofrece comparativas con alternativas. Los dos únicos puntos de comparación disponibles son los propios modelos del repositorio:

| Aspecto | `yaruo-aa-195m` | `yaruo-aa-63m` |
|---|---|---|
| Parámetros totales | 195,1 M (184,1 M sin embeddings) | 62,9 M (55,6 M sin embeddings) |
| Dimensiones | 768 / 12 / 24 / 2048 | 512 / 8 / 16 / 1408 |
| RoPE 2D | `2d_mspgothic` (px/5.5) | `2d_eaw` (1/2) |
| QK-Norm | Sí | No |
| Doc-Mask | `p = 0.25` | 0,0 |
| Tokens (épocas) | 1,51 B (0,91) | 1,44 B (0,87) |
| Val BPC | 1,3187 | 1,3946 |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- Modelo muy especializado: solo está entrenado para AA japonés en Shift_JIS; fuera de ese dominio no se espera funcionamiento útil (no hay datos de evaluación en otras tareas).
- Riesgo de bucles degenerados: la propia model card advierte que temperaturas bajas (`T <= 0.93`) o `top_p <= 0.92` pueden provocar bucles de espacios horizontales; recomienda `T=1.03, min_p=0.03` o `T=0.97, min_p=0.018` para evitarlos.
- Dependencia de la fuente: la alineación correcta requiere MS PGothic o, en su defecto, la fuente proporcionada `Saitamaar.ttf` con 16 px / 18 px; con fuentes monoespaciadas el resultado no será fiel.
- Punto de control no condicional: la model card indica generación no condicional para el modelo de 63M; el 195M muestra ejemplos condicionados por prompt.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de origen (`1anon8anon1/yaruo-mlt-aa`) es de terceros y conviene revisar sus condiciones antes de productos comerciales; la model card no detalla términos del dataset.
- Datos de contexto y cuantización no disponibles: no se documenta la longitud máxima de contexto ni formatos cuantizados, por lo que hay que revisar el código (`src/model.py`, `src/data.py`) antes de desplegar en producción.
- Repositorio recién creado (0 descargas, 0 likes en el momento de la consulta) y sin validación independiente fuera de las pruebas del autor.
- Descargas: no se incluyen resultados de evaluaciones externas ni de calidad subjetiva del AA más allá de las galerías de muestra del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/7ucina/yaruo-aa-base
- Dataset de entrenamiento: https://huggingface.co/datasets/1anon8anon1/yaruo-mlt-aa
- Documentación y scripts incluidos en el repositorio: `train.py`, `sample.py`, `generate_gallery.py`, `scripts/train_195m.sh`, `scripts/train_63m.sh`, `src/model.py`, `src/optimizer.py`, `src/data.py`, `src/render.py`
- Fuente `Saitamaar.ttf` incluida en el repositorio (`fonts/Saitamaar.ttf`)
- Galerías de muestra incluidas en el repositorio: `assets/showcase_195m.png`, `assets/showcase_63m.png`
