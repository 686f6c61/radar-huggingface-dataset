# donedynamics/Qwen4-35B-A3B-VL-MLX-bf16

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha que nos ocupa, `donedynamics/Qwen4-35B-A3B-VL-MLX-bf16`, es una conversión a formato MLX en precisión bf16 realizada por el usuario donedynamics, orientada a ejecución en Apple Silicon. Incluye la torre de visión del modelo original, por lo que admite entradas de imagen y texto.

El modelo destaca por su ventana de contexto de 1.048.576 tokens, una arquitectura híbrida de atención lineal y dispersa, y la inclusión de una cabeza de predicción multi-token (MTP) que acelera la decodificación especulativa. La conversión mantiene la torre de visión en bf16 y está empaquetada en el formato de runtime de oMLX, aunque también puede cargarse con una rama específica de `mlx-lm` que da soporte a la arquitectura `qwen4_moe`.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con visión y contexto de un millón de tokens en hardware Apple Silicon de gama alta (por ejemplo, un Mac Studio con M3 Ultra y 512 GB de RAM unificada), algo inviable en GPUs de consumo convencionales por el tamaño del checkpoint (112 GB en disco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal y dispersa (`qwen4_moe`) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); 35B según la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); el autor publica también builds de 4, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card no enumera idiomas; las pruebas de cordura incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Emplea una combinación de atención lineal y atención dispersa (sparse attention), lo que permite sostener una ventana de contexto de 1.048.576 tokens. La model card menciona además "hyper-connection mixers" que mezclan cuatro flujos residuales del modelo; estos módulos son especialmente sensibles a la cuantización y se mantienen en bf16 en las builds cuantizadas del autor.

La conversión a MLX en bf16 conserva la torre de visión del modelo original, de modo que el checkpoint soporta la tarea `image-text-to-text`. Incluye también la cabeza de predicción multi-token (MTP) de Qwen4-35B-A3B (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07), almacenada en el layout de runtime de oMLX. La rama fijada de `mlx-lm` lee ese layout pero ignora la cabeza MTP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline `image-text-to-text`): la torre de visión se mantiene en bf16. En una prueba sintética con un círculo rojo, un cuadrado azul, un triángulo verde y el texto "MLX 2026", la build acertó 4 de 4 elementos.
- Modo de razonamiento ("thinking mode") activado por defecto en la plantilla de chat; puede desactivarse con `enable_thinking=False` para respuestas directas.
- Decodificación especulativa mediante la cabeza MTP: borrador de varios tokens verificados en una sola pasada del modelo completo.
- Capacidades multilingües parcialmente verificadas: las pruebas de cordura incluyen aritmética, turco, ruso, código, JSON e instrucciones (6/6 superadas).
- No se menciona soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a su contexto de 1.048.576 tokens y a la torre de visión, el modelo puede procesar informes largos con figuras, tablas o capturas integradas en una sola pasada, sin trocear el contenido.
- Asistente local en Apple Silicon: un desarrollador con un Mac Studio de 512 GB puede ejecutar el modelo en bf16 (112 GB en disco, 114,4 GB de pico a 16K de contexto) para tareas de razonamiento y visión sin depender de la nube.
- Generación de código y JSON en flujos de trabajo locales: las pruebas de cordura confirman respuestas correctas en código y JSON; puede integrarse en scripts de automatización que requieran salidas estructuradas.
- Razonamiento multi-paso con modo thinking: para problemas que exigen cadena de razonamiento, el modelo razona por defecto antes de responder; útil en análisis técnico o matemático, aunque consume más tokens.
- Procesamiento de imágenes con descripción textual: la build identifica formas geométricas y texto en imágenes sintéticas (4/4 en la prueba del autor), lo que la hace apta para tareas de OCR básico o verificación visual.
- Evaluación comparativa de cuantizaciones: el autor publica builds de 4, 6 y 8 bits con métricas de perplejidad, velocidad y memoria, lo que permite elegir el equilibrio calidad/rendimiento en un mismo hardware.
- Aceleración mediante MTP: en un M3 Ultra con oMLX, la decodificación pasa de 58,7 tok/s a 118,0 tok/s con MTP activado (prompt de 4K, thinking desactivado), útil para aplicaciones interactivas sensibles a la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas propias de la conversión MLX medidas en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y `mlx` 0.32.5:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La perplejidad de referencia en bf16 es 8,913 ± 0,151 (64 muestras fijas × 512 tokens, misma semilla). El autor advierte que una cuantización uniforme a 4 bits con `mlx_lm.convert -q` degrada la perplejidad a 11,945; su receta (mixers de hyper-conexión en bf16, embeddings y `lm_head` a 8 bits, group size 32) la mantiene en 8,926.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 114,4 GB de pico a 16K de contexto en bf16; 112 GB en disco. Las builds cuantizadas reducen el requisito a 39,2 GB (4 bits), 48,7 GB (6 bits) y 62,5 GB (8 bits) de memoria pico.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada abundante (el autor midió en un Mac Studio con M3 Ultra y 512 GB). No está pensado para GPUs NVIDIA; el formato es MLX.
- No cabe en GPUs de consumo convencionales en bf16; la build de 4 bits (36,6 GB) podría caber en GPUs con 48 GB o más, pero requeriría conversión a otro formato.
- Opciones de despliegue: `mlx-lm` (rama `qwen4-moe-vision` de jundot, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, con `trust_remote_code`) y oMLX (instalable vía `brew install jundot/omlx`).
- Latencia y throughput medidos en M3 Ultra: 46,6 tok/s en decodificación bf16 (58,7 tok/s con MTP según la tabla "At a glance", 118,0 tok/s con MTP en oMLX); prefill de 2606,6 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Sí (en la variante VL) | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-VL-MLX-bf16 (esta build) | 35B totales / 3B activos | 1.048.576 | Sí | apache-2.0 | Hugging Face (donedynamics) |
| Qwen4-35B-A3B-VL-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Sí | apache-2.0 | Hugging Face (donedynamics) |
| Qwen4-35B-A3B-VL-MLX-6bit | 35B totales / 3B activos | 1.048.576 | Sí | apache-2.0 | Hugging Face (donedynamics) |
| Qwen4-35B-A3B-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Sí | apache-2.0 | Hugging Face (donedynamics) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La versión publicada de `mlx-lm` (0.32.2 en el momento de escribir la model card) no reconoce la arquitectura `qwen4_moe`; es necesario instalar la rama `qwen4-moe-vision` de jundot o usar oMLX.
- El tokenizador es código remoto: hay que pasar `trust_remote_code`, lo que implica ejecutar código no auditado.
- El modo thinking está activado por defecto en la plantilla de chat; con `max_tokens` pequeño puede devolver solo razonamiento y ninguna respuesta. Hay que pasar `enable_thinking=False` para respuestas directas.
- La cuantización uniforme a 4 bits degrada gravemente la perplejidad (de 8,913 a 11,945); solo la receta específica del autor mantiene la calidad.
- Las métricas de rendimiento provienen de una única máquina (M3 Ultra, 512 GB) y de ejecuciones únicas; el propio autor las describe como orientativas, no como suite de benchmarks.
- La model card no enumera los idiomas soportados; solo se verifican turco y ruso en pruebas de cordura.
- No se documenta soporte de tool calling ni de agentes; no asumirlo en producción.
- La cabeza MTP está en el layout de oMLX; la rama de `mlx-lm` la ignora, por lo que la aceleración especulativa solo está disponible en oMLX.
- El tamaño del repositorio (225,6 GB) y del checkpoint bf16 (112 GB) hacen inviable su despliegue en hardware sin memoria unificada muy alta.
- Riesgo de alucinación y sesgos: no se aporta información específica en la model card; aplican las advertencias habituales de los modelos de lenguaje.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluación: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: `brew install jundot/omlx`
