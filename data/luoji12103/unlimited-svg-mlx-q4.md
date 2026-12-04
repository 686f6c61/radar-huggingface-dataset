# luoji12103/Unlimited-SVG-MLX-Q4

## Resumen

Unlimited-SVG-MLX-Q4 es una conversión cuantizada a 4 bits del modelo baidu/Unlimited-SVG, realizada por el usuario luoji12103 y publicada en Hugging Face. El modelo original es un sistema multimodal de tipo image-text-to-text especializado en la generación de gráficos vectoriales SVG a partir de imágenes de entrada, construido sobre una arquitectura DeepSeek-VL2 con mezcla de expertos (MoE). Esta versión concreta está optimizada para Apple Silicon mediante el framework MLX, con cuantización selectiva Q4 de las matrices de expertos enrutados y diversas optimizaciones de memoria e inferencia.

El modelo resuelve el problema de la vectorización automática de imágenes raster a SVG preservando precisión en coordenadas y sintaxis. La versión MLX-Q4 reduce el uso de memoria unificada de 6,98 GiB a 3,81 GiB (−45,5 %) en entrada nativa de 2048×2048, manteniendo una calidad de render casi idéntica al modelo BF16 original (diferencia máxima de SSIM de 0,0034). El repositorio es autocontenido (~3,0 GB) y no requiere descargar el checkpoint BF16 upstream de 6,2 GB.

Con 913.895.680 parámetros totales y licencia MIT, esta ficha documenta una release orientada específicamente a hardware Apple Silicon, con benchmarks verificados en un MacBook Air M4 de 10 núcleos GPU y 24 GiB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL2 (transformer multimodal con MoE), vision tower SAM-B/CLIP-L |
| Parametros totales | 913.895.680 |
| Parametros activos | no disponible (MoE con 64 expertos por capa, top-6 enrutados en 11 capas) |
| Longitud de contexto | no disponible explicitamente; benchmarks a 10.000 tokens de prefijo |
| Tipos de cuantizacion | Q4 (group_size=64, affine) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), incluye routed-experts-q4.safetensors y model.safetensors |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura DeepSeek-VL2 multimodal, que combina una torre de visión (SAM-B y CLIP-L) con un transformer de lenguaje con mezcla de expertos. En concreto, la parte MoE consta de 11 capas con 64 expertos enrutados por capa y 3 proyecciones por experto (2.112 matrices en total), con enrutamiento top-6, `norm_topk_prob=False` y `routed_scaling_factor=1.0`. La atención global del componente SAM se aplica sobre una rejilla de parches de 128×128 (16.384 tokens) para imágenes de 2048×2048.

Esta release MLX-Q4 no reentrena el modelo: aplica cuantización selectiva Q4 (group_size=64, affine) únicamente a las 2.112 matrices de expertos enrutados, manteniendo en BF16 la torre de visión, las puertas del router, los expertos compartidos, las capas de atención, los embeddings y el LM head para preservar la precisión en coordenadas y sintaxis SVG. Además incorpora tres optimizaciones de inferencia: atención global SAM troceada en chunks de 128 queries (reduciendo el tensor de sesgo de ~6 GiB a 48 MiB por chunk), caché KV preasignada en bloques potencia de dos con `slice_update` y decodificación compilada con `mx.compile`. No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de SVG a partir de imágenes (image-to-text), incluyendo iconos, gráficos de interfaz y diagramas.
- Comprensión multimodal de imágenes de alta resolución (hasta 2048×2048 de entrada nativa).
- Preservación de sintaxis XML y coordenadas SVG válidas (verificado con renderizado mediante `resvg`).
- Generación de secuencias largas de SVG (hasta 4096 tokens nuevos en los benchmarks publicados).
- Capacidad de parada limpia en token `eos`.
- Inferencia optimizada en Apple Silicon mediante MLX con memoria unificada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Vectorización de logotipos e iconos: el modelo convierte imágenes raster de iconos en SVG editables con SSIM de 0,9919 frente al original a 256 px, adecuado para pipelines de diseño que necesiten activos vectoriales escalables.
- Reconstrucción de gráficos de interfaz de usuario: a partir de capturas de pantalla de dashboards o charts, genera SVG con coordenadas precisas (SSIM 0,9739 en el caso de UI chart), útil para herramientas de diseño-a-código.
- Automatización de conversión de assets en diseño gráfico: integrado en flujos de trabajo que reciben imágenes y devuelven SVG listos para web, aprovechando la validez XML y el renderizado verificado con `resvg`.
- Prototipado rápido en Mac: gracias a los 3,81 GiB de pico de memoria y a la decodificación a ~65-69 tok/s en un MacBook Air M4, permite iterar localmente sin GPU dedicada.
- Generación de diagramas técnicos vectoriales: para documentación que requiera SVG escalables a partir de bocetos o capturas, con capacidad de contexto de hasta 10.000 tokens de prefijo.
- Herramientas de accesibilidad y regeneración de assets: conversión de imágenes de baja resolución a vectores limpios para su uso en interfaces adaptativas.
- Investigación en modelos multimodales MoE cuantizados: sirve como referencia reproducible de cuantización selectiva Q4 sobre arquitecturas DeepSeek-VL2 en MLX.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en MacBook Air M4 (10-core GPU, 24 GiB), macOS 26.7, MLX 0.32.5, decodificación greedy, prompt `<image> SVG:`, max_new_tokens=4096.

| Precision | Caso | Tokens salida | TTFT (s) | Decode (tok/s) | End-to-end (s) | MLX Peak (MiB) | SSIM 256px | PSNR 256px |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | Icon | 413 | 5,48 | 50,14 | 16,43 | 7.147 | 0,9895 | 35,26 dB |
| BF16 | UI Chart | 576 | 5,13 | 62,60 | 16,82 | 7.147 | 0,9663 | 24,44 dB |
| Q4 (este repo) | Icon | 412 | 4,92 | 69,02 | 12,36 | 3.899 | 0,9919 | 35,58 dB |
| Q4 (este repo) | UI Chart | 573 | 5,18 | 65,10 | 15,57 | 3.899 | 0,9739 | 26,34 dB |
| Q8 (descartado) | UI Chart | 543 | 4,50 | 64,02 | 14,84 | 4.982 | 0,9063 | 13,07 dB |

Calidad a resolución nativa 2048×2048:

| Precision | Icon SSIM | Icon PSNR | UI SSIM | UI PSNR | Max caida SSIM vs BF16 | Error L2 rel. dequant |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 0,9890 | 30,31 dB | 0,9829 | 22,74 dB | — | 0 % |
| Q4 (este repo) | 0,9867 | 29,55 dB | 0,9795 | 23,62 dB | ≤ 0,0034 | 9,169 % |
| Q8 (descartado) | 0,9892 | 30,38 dB | 0,9363 | 12,90 dB | 0,0465 | 0,838 % |

Rendimiento en contexto largo (10.000 tokens de prefijo, Q4):

| Estrategia KV cache | mx.compile | Velocidad mediana (tok/s) | Latencia mediana (ms) | Aceleracion | Paridad top-1 |
|---|---|---:|---:|---:|---|
| Concat por paso | Off | 28,99 | 34,49 | 1,00× | Baseline |
| Concat por paso | On | 29,69 | 33,68 | 1,02× | 32/32 exacto |
| Bloques preasignados | Off | 50,70 | 19,73 | 1,75× | 32/32 exacto |
| Bloques preasignados | On | 51,71 | 19,34 | 1,78× | 32/32 exacto |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (M1/M2/M3/M4) con macOS; requiere MLX 0.32.5 o compatible y Python 3.12.
- Memoria unificada: pico de 3.899 MiB (~3,81 GiB) en entrada 2048×2048 con Q4; se recomienda al menos 8 GB de memoria unificada, aunque 16-24 GiB es lo verificado en los benchmarks.
- No está pensado para GPU NVIDIA/AMD ni CUDA; el despliegue vía vLLM, TGI o llama.cpp no está soportado por esta release MLX.
- Despliegue mediante MLX (librería `mlx`), con `uv` como gestor de entorno recomendado.
- Throughput medido: 65-69 tok/s de decodificación en MacBook Air M4; 51,71 tok/s a 10.000 tokens de contexto con caché KV preasignada.
- TTFT de ~4,9-5,2 s para entrada 2048×2048 en el hardware de referencia.
- El repositorio ocupa ~3,0 GB en disco (model.safetensors 1,83 GB + routed-experts-q4.safetensors 1,36 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Memoria pico (2048×2048) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Unlimited-SVG-MLX-Q4 (este) | 913,9 M | Q4 expertos + BF16 resto | hasta 10.000 tokens probados | 3.899 MiB | MIT | MLX / Apple Silicon |
| baidu/Unlimited-SVG (BF16) | 913,9 M | BF16 | no disponible | 7.147 MiB | MIT | Transformers / CUDA |
| Variante Q8 (descartada) | 913,9 M | Q8 expertos | no disponible | 4.982 MiB | MIT | MLX |

No se dispone de información sobre otros modelos comparables de vectorización imagen-a-SVG en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización Q4 es con pérdida: error L2 relativo medio de 9,17 % en los pesos de expertos enrutados; ilustraciones de alta densidad o SVG muy largos (>4096 tokens) no se han evaluado exhaustivamente y pueden mostrar deriva de coordenadas frente a BF16.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni a despliegues estándar de Transformers sin reconversión.
- El modelo está especializado en generación de SVG a partir de imágenes; no se documentan capacidades generales de texto, código, matemáticas, tool calling ni agentes.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingüe.
- Riesgo de alucinación en coordenadas y estructuras SVG no verificadas fuera de los casos de benchmark (Icon y UI chart).
- La variante Q8, pese a menor error de pesos, presentó un artefacto determinista de truncamiento de panel (y=825, −9,84 dB PSNR) en el caso UI, por lo que no se recomienda como alternativa.
- Licencia MIT permite uso comercial, pero el modelo base upstream debe verificarse por separado.
- No hay datos publicados sobre sesgos del modelo ni sobre composición del dataset de entrenamiento original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luoji12103/Unlimited-SVG-MLX-Q4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Documentación de MLX: https://mlx-framework.org/
- Utilidad `uv`: https://docs.astral.sh/uv/
- Renderizador `resvg`: https://github.com/linebender/resvg
