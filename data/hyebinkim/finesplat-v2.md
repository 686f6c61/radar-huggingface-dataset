# HyebinKim/FineSplat-v2

## Resumen

FineSplat-v2 es un repositorio de checkpoints del modelo MVP (feed-forward 3D Gaussian Splatting) para síntesis de vistas novedosas (novel view synthesis) a partir de un conjunto de imágenes de entrada. Lo publica el usuario HyebinKim en Hugging Face y deriva de la línea de trabajo FineSplat-v1, un modelo pixel-aligned de 224x224. El repositorio contiene varias generaciones de checkpoints entrenados sobre el dataset DL3DV, con grados de libertad esféricos (SH degree) de orden 3.

El modelo no es un LLM ni un modelo de lenguaje: es un sistema de visión por computador que, dada una colección de vistas de una escena, genera una representación 3D en forma de gaussianas y permite renderizar vistas nuevas. La relevancia actual reside en el interés por los modelos feed-forward de 3DGS, que evitan la optimización por escena de la 3DGS clásica y permiten inferencia directa en un solo paso hacia delante.

El repositorio aloja checkpoints en dos resoluciones: 256x448 (entrenados sobre DL3DV-480) y 544x960 (sobre DL3DV-960 undistorted), con dos variantes de atención en la etapa 3 (MVP-full con atención global en las cuatro capas y MVP-OneGlobal con atención por grupos de 8 vistas en las tres primeras). El tamaño del repositorio es de 21,4 GB y la licencia figura como "other".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Feed-forward 3D Gaussian Splatting (MVP), transformer con tokenizer de parches y capas de atención cross-view en etapa 3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (acepta conjuntos de 8, 16, 32, 64 o 128 vistas de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`.pt`) con claves `model`, `ema`, `optimizer`, `lr_scheduler`, `fwdbwd_pass_step`, `param_update_step` |
| Resoluciones de entrada/salida | 256x448 y 544x960 (entrada 540x960 se estira a 544x960) |
| Grado SH | 3 |
| Dataset de entrenamiento | DL3DV (DL3DV-480 y DL3DV-960 undistorted) |

## Arquitectura y entrenamiento

La arquitectura es un modelo feed-forward de 3D Gaussian Splatting denominado MVP. Tokeniza la imagen de entrada en parches (4x4 o 8x8 según la variante) y produce gaussianas por parche (1 GS por parche en las variantes 256x448, y 4 GS por parche de 8x8 en las variantes 544x960, una por celda 4x4). La etapa 3 contiene cuatro capas cross-view cuya configuración de atención distingue las variantes: MVP-full usa atención global en las cuatro, mientras que MVP-OneGlobal usa atención por grupos de 8 vistas en las tres primeras y atención global solo en la última. La etapa 2 usa agrupación de 2 (variantes 256x448) o de 4 (variantes 544x960).

El entrenamiento se realizó íntegramente sobre DL3DV, con pérdida MSE + 0,5 perceptual + 0,01 de regularización de opacidad. La progresión documentada es: FineSplat-v1 pixel-aligned MVP (224x224) → MVP-256x448/MVP-full_120k → MVP-256x448/MVP-OneGlobal_120k (80K + 40K) → conversión sin entrenamiento a 8x8 patches (MVP-540x960/MVP-OneGlobal_p8_init) → MVP-540x960/MVP-OneGlobal_70k → MVP-540x960/MVP-full_70k. Los learning rates van de 2e-4 a 1e-6 con decaimiento coseno y warmup de 1K a 3K pasos según la etapa. El checkpoint de conversión `ckpt_init.pt` no incluye optimizer ni información de pasos.

## Capacidades

- Síntesis de vistas novedosas (novel view synthesis) a partir de un conjunto de imágenes de una escena.
- Generación de representaciones 3D Gaussian Splatting en un solo paso feed-forward, sin optimización por escena.
- Renderizado con profundidad en fp32 y grado SH 3.
- Soporte de configuraciones de 8, 16, 32, 64 y 128 vistas de entrada, con selección de vistas por k-means en la evaluación.
- Dos modos de atención (global completa o por grupos de 8) que permiten intercambiar coste y calidad.
- Dos resoluciones de trabajo (256x448 y 544x960).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D de escenas a partir de capturas: dado un conjunto de fotos de un entorno, el modelo genera directamente una representación de gaussianas que puede renderizarse desde ángulos nuevos, útil para fotogrametría rápida sin optimización por escena.
- Generación de contenido para realidad virtual y aumentada: las vistas sintetizadas a 544x960 con 64 o 128 vistas de contexto permiten poblar entornos 3D navegables con calidad PSNR en torno a 25,6.
- Interpolación de trayectorias de cámara en vídeo: a partir de fotogramas clave seleccionados, el modelo permite renderizar vistas intermedias para estabilización o aumento de tasa de fotogramas.
- Previsualización de escenas para pipelines de producción 3D: el modo feed-forward reduce el tiempo frente a la 3DGS clásica, lo que lo hace adecuado para iteración rápida en estudios.
- Investigación en 3DGS feed-forward: los checkpoints intermedios (inicialización por conversión de parches, variantes OneGlobal y full) sirven como puntos de partida para experimentos de ablación sobre atención cross-view.
- Evaluación comparativa de métodos de selección de vistas: el modelo expone resultados con selección k-means, lo que permite reproducir experimentos sobre número de vistas de contexto (16 a 128).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark DL3DV de 140 escenas (PSNR, SSIM y LPIPS):

Índice ReSplat (256x448):

| Modelo | 8 vistas | 16 vistas | 32 vistas |
|---|---|---|---|
| MVP-full 120K | 26,429 / 0,866 / 0,145 | 26,366 / 0,860 / 0,148 | 25,896 / 0,849 / 0,159 |
| MVP-OneGlobal 120K | 27,808 / 0,886 / 0,130 | 27,213 / 0,875 / 0,137 | 26,294 / 0,859 / 0,151 |

Índice MVP (544x960 nativo, profundidad fp32, selección de vistas k-means):

| Modelo | 16 vistas | 32 vistas | 64 vistas | 128 vistas |
|---|---|---|---|---|
| MVP-OneGlobal p8 init (sin entrenamiento) | 18,340 / 0,457 / 0,561 | 19,360 / 0,482 / 0,548 | 20,055 / 0,507 / 0,537 | 19,862 / 0,524 / 0,532 |
| MVP-OneGlobal 70K | 22,676 / 0,761 / 0,298 | 24,061 / 0,799 / 0,257 | 25,010 / 0,826 / 0,228 | 25,295 / 0,842 / 0,214 |
| MVP-full 70K | 23,116 / 0,779 / 0,272 | 24,591 / 0,817 / 0,231 | 25,584 / 0,843 / 0,205 | 25,602 / 0,856 / 0,193 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 21,4 GB, pero el peso de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible. El entrenamiento documentado usó configuraciones de 16 GPU por batch y 1 nodo de 8 GPU, lo que sugiere GPUs de datacenter (A100/H100), pero no se especifica el modelo exacto.
- ¿Cabe en GPU de consumo? no disponible; depende del tamaño del checkpoint concreto, que no se indica.
- Opciones de despliegue: el código de entrenamiento e inferencia está en el repositorio de GitHub `hyebinny/MVP`, rama `resplat_256x448`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. La model card solo compara internamente las variantes MVP-full y MVP-OneGlobal del propio repositorio, además de la inicialización por conversión. No se han publicado comparaciones con otros métodos feed-forward de 3DGS (por ejemplo, pixelSplat, Splatter Image o MVSplat) en la información disponible.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere revisar las condiciones del autor antes de cualquier despliegue en producción.
- El modelo está entrenado exclusivamente sobre DL3DV; su generalización a otras distribuciones de escenas (interiores sintéticos, dominios médicos, satelitales) no está documentada.
- La variante de inicialización por conversión de parches (`MVP-OneGlobal_p8_init`) presenta una calidad muy baja (PSNR 18-20), por lo que no debe usarse para inferencia directa sin el entrenamiento posterior de 70K pasos.
- El checkpoint `MVP-OneGlobal_70k` corresponde a un punto intermedio de una programación de 120K pasos, no a un modelo completamente convergido.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas porque el modelo no procesa lenguaje.
- El repositorio no incluye pipeline declarado en Hugging Face ni demo interactiva, lo que dificulta la reproducción sin clonar el código de GitHub.
- Los checkpoints incluyen optimizer y scheduler, lo que incrementa el tamaño en disco frente a un checkpoint de solo pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyebinKim/FineSplat-v2
- Código de entrenamiento (rama `resplat_256x448`): https://github.com/hyebinny/MVP
- Repositorio previo citado: `HyebinKim/oneglobal-256x448-120k` (checkpoint `oneglobal_256x448_120k.pt`, sha256 `bb871d82...`)
