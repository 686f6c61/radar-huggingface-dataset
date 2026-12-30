# acronjob/MAGI-2-NVFP4-TP4-FLARE

## Resumen

MAGI-2-NVFP4-TP4-FLARE es un núcleo de ejecución precompilado del runtime NVIDIA Hyperflare (`flare`) para el modelo de generación de vídeo y audio MAGI-2, en su variante cuantizada NVFP4 publicada por mesmertech. Lo ha empaquetado el usuario acronjob y está orientado a servir el modelo de forma nativa (sin Python, PyTorch, `b12x` ni `flashinfer`) sobre cuatro GPU NVIDIA Blackwell GB202/SM120 de 96 GiB, como la RTX PRO 6000 Blackwell, con tensor parallelism `tp=4`.

El paquete incluye 299,0 GiB de pesos, cubins compilados para SM120, 500 grafos CUDA (125 por GPU), tokenizador, plantilla de chat y `publisher.json`. La relevancia inmediata es que consolida en un único despliegue las 96 variantes oficiales de salida de MAGI-2 (12 resoluciones, 4 duraciones, 2 tasas de fotogramas) junto con audio estéreo sincronizado y acondicionamiento multimodal de referencia de hasta 60 segundos.

El repositorio tiene 321,2 GB y fue creado el 29 de diciembre de 2026; no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAGI-2 multimodal (vídeo + audio): ViT Qwen3.5-27B (BF16, TP=4) con 46 capas Gated DeltaNet, MoE de 36 capas, VAE Wan2.2 Rank-1 causal 3D en streaming, EAR-VAE para audio |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de tokens de referencia multimodal: 7.680 tokens de ViT + 8.192 de Qwen3.5 + 344.064 de VAE Wan2.2; grafos de denoise de hasta 460.800 filas |
| Tipos de cuantizacion | NVFP4 (4 bits) con compresión de escalas NVFP4-CSF sin pérdida; etiquetado en HF como 8-bit |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 321,2 GB; pesos de 299,0 GiB), más cubins, 500 grafos CUDA y `publisher.json` |
| Tamaño del repo | 321,2 GB |
| Modelo base | mesmertech/MAGI-2-NVFP4 |
| Pipeline | No disponible |
| Hardware objetivo | 4× GB202/SM120 con ≥96 GiB (p. ej. 4× RTX PRO 6000 Blackwell), `tp=4` |
| Huella de VRAM | 90,5–92,8 GiB por GPU (1,6–3,8 GiB libres por GPU) |

## Arquitectura y entrenamiento

El modelo es una pila de difusión condicionada para generación de vídeo y audio sincronizado. La rama de visión que procesa las referencias es Qwen3.5-27B en BF16, con 46 capas Gated DeltaNet; el transformador tiene 36 capas MoE cuantizadas a NVFP4; el odenoising del vídeo usa el VAE Wan2.2 rank-1 causal 3D en streaming y el audio se genera con EAR-VAE a 44,1 kHz estéreo en FLAC. La inferencia avanza a doble tasa: el ViT a 2,0 fps (hasta 120 fotogramas) y el VAE a 12,5 fps (hasta 750 fotogramas, es decir, 60 s).

Las innovaciones técnicas documentadas en el núcleo son: escalas NVFP4-CSF comprimidas sin pérdida en las 36 capas MoE (0 discrepancias de escala, 12,6 GiB menos en disco y VRAM), MoE NVFP4 nativo vía FlashInfer CuTe-DSL (3,24× más rápido que Triton W4A16), `chunk_gated_delta_rule` de FlashInfer en las capas Gated DeltaNet (coseno de 0,999992 y 648 ms para un prefill de 8.192 tokens), SageFP8 FlashAttention con K-smoothing y attention sinks aprendidos (2,02× más rápido que BF16 SDPA) y colectivos PCIe DMA de `b12x` capturados en grafos CUDA. El despacho de denoise es jerárquico en tres niveles: Tier 0 (≤8.192 tokens de referencia), Tier 1 (≤195.328 tokens totales) y Tier 2 (≤459.520 tokens totales, hasta 344.064 de referencia).

No hay información en el repositorio sobre el dataset de entrenamiento, el número de tokens vistos, las fases de RLHF o DPO, ni sobre el proceso de cuantización original de mesmertech.

## Capacidades

- Generación de vídeo condicionada por texto (T2V) en 12 resoluciones: 540p (896×512, 512×896, 832×624, 624×832, 720×720, 1120×480) y 720p (1280×720 por defecto, 720×1280, 1120×832, 832×1120, 960×960, 1472×640).
- Duraciones de 3 s, 5 s, 10 s (por defecto) y 15 s.
- Dos tasas de fotogramas: 25 fps nativos y 12,5 fps rápidos (2,0–2,6× más rápidos, con duplicación de fotogramas en kernel hasta MP4 H.264 BT.709 a 25 fps estándar).
- Audio estéreo sincronizado a 44,1 kHz en FLAC mediante EAR-VAE.
- Acondicionamiento multimodal por `/v1/videos`: hasta 60 s de vídeo de referencia, en un solo clip o varios (`video_1..video_K`), por `video_reference`, `reference_videos`, `video` o por detección automática de MP4 en `input_reference`.
- Múltiples imágenes (`figure_1..figure_N`) y vídeos (`video_1..video_K`) con presupuesto compartido de tokens.
- Image-to-Video con `first_frame`: fijación limpia del fotograma 0 en todos los pasos de Euler, combinable con imágenes y vídeos de referencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otras modalidades fuera de vídeo y audio.

## Casos de uso

- Generación de clips comerciales T2V a 720p: el modelo cubre las 12 resoluciones, incluido 21:9 (1472×640) y formatos verticales 9:16 (720×1280), lo que permite producir piezas listas para publicar en web y redes sin recomponer.
- Vídeo con audio sincronizado: al generar audio estéreo a 44,1 kHz mediante EAR-VAE en el mismo proceso, se elimina el paso separado de doblaje o de sincronización para vídeos de 3 a 15 s.
- Continuidad con vídeo de referencia de hasta 60 s: el despacho Tier 2 admite hasta 344.064 tokens de referencia (60 s a 896×512 y 12,5 fps), por lo que es adecuado para extender un plano existente manteniendo personajes, vestuario o iluminación.
- Image-to-Video con `first_frame`: la fijación del fotograma 0 permite animar una fotografía de producto o un storyboard y controlar el arranque del plano.
- Prototipado con referencias mixtas: al admitir `figure_1..figure_N` y `video_1..video_K` bajo un presupuesto compartido, se puede construir un guion visual con metraje de archivo e imágenes de personajes como condicionamiento.
- Servicio HTTP multimodal: el núcleo expone `/v1/videos` como endpoint, lo que permite integrarlo en un backend que reciba peticiones con metraje e imágenes y devuelva MP4 con audio.
- Investigación sobre cuantización NVFP4 en difusión: el repositorio incluye una implementación de referencia independiente en PyTorch (`pytorch/`) y un recetario de exportación, útil para comparar calidad y rendimiento frente al núcleo Hyperflare.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta cifras de rendimiento interno del núcleo, sin comparación frente a modelos consolidados:

| Metrica | Valor |
|---|---|
| MoE NVFP4 FlashInfer CuTe-DSL vs. Triton W4A16 | 3,24× más rápido |
| `chunk_gated_delta_rule` en las 46 capas Gated DeltaNet | coseno 0,999992; 648 ms para prefill de 8.192 tokens |
| SageFP8 FlashAttention vs. BF16 SDPA | 2,02× más rápido |
| Tasa rápida a 12,5 fps (frente a 25 fps nativos) | 2,0–2,6× más rápida |
| Escalas NVFP4-CSF en 36 capas MoE | 0 discrepancias; 12,6 GiB menos de disco y VRAM |
| Grafos CUDA compilados | 500 en total (125 por GPU) |
| Timeout por grafo | 600 s |

## Requisitos de hardware

- VRAM: 90,5–92,8 GiB por GPU, con entre 1,6 y 3,8 GiB libres por GPU; el repositorio ocupa 321,2 GB en disco (pesos de 299,0 GiB).
- GPU: 4× NVIDIA GB202/SM120 con ≥96 GiB de VRAM, por ejemplo 4× RTX PRO 6000 Blackwell. No cabe en GPU de consumo: el requisito mínimo por GPU es de 96 GiB y el núcleo está compilado para SM120.
- Tensor parallelism: `tp=4` fijo; no se documentan modos de menor número de GPU.
- Software: binario `flare` compilado desde la rama `magi2-nvfp4` de `acronjob/flare-local-inference`; el `flare` original de `NVIDIA/hyperflare-inference` no puede cargar este núcleo por las extensiones personalizadas de MAGI-2. No requiere Python, PyTorch, `b12x` ni `flashinfer`.
- Ajuste del sistema: ejecutar `ulimit -Sn 8192` antes de lanzar `flare run`, porque cargar los cuatro rangos abre más de 1.300 descriptores de fichero.
- Despliegue: el procedimiento documentado es `flare run ./MAGI-2-NVFP4-TP4-FLARE --publisher-keys ...` con el `publisher.json` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye además una implementación de referencia en PyTorch dentro de `pytorch/` para comparaciones de calidad y rendimiento.
- Latencia y throughput: no se publican cifras de latencia ni de throughput por vídeo generado; solo se indican los tiempos de prefill de deltas gated (648 ms para 8.192 tokens) y la ganancia relativa de 12,5 fps frente a 25 fps.

## Comparativa con modelos similares

No disponible. La información aportada no incluye datos de modelos comparables de vídeo-audio de la misma categoría. El único punto de referencia mencionado es el paquete cuantizado original de mesmertech (MAGI-2-NVFP4) y el runtime no modificado `NVIDIA/hyperflare-inference`, sin valores numéricos de comparación entre ambos:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-NVFP4-TP4-FLARE (acronjob) | No disponible | 344.064 tokens de referencia VAE; grafos de 460.800 filas | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| MAGI-2-NVFP4 (mesmertech) | No disponible | No disponible | No disponible | No disponible | Hugging Face (base del anterior) |
| NVIDIA/hyperflare-inference (runtime) | No aplica (runtime) | No aplica | No disponible | No disponible | GitHub; no puede cargar este núcleo sin el parche |

## Limitaciones y advertencias

- Requiere obligatoriamente el binario `flare` de la rama `magi2-nvfp4`; el runtime público de NVIDIA no carga este núcleo. Las suplicas de actualización hacia esa rama son responsabilidad del usuario.
- Hardware muy restringido: solo GB202/SM120 con ≥96 GiB y configuración `tp=4`; no es desplegable en GPU de consumo ni en A100/H100.
- El margen de VRAM es muy estrecho (1,6–3,8 GiB libres por GPU), por lo que cualquier sobrecarga del sistema o cambio en los grafos puede provocar fallos de memoria.
- Licencia no declarada en el repositorio ni en la información disponible: no hay base para asumir uso comercial.
- El alcance del recuento de parámetros no está verificado y no existe información sobre sesgos, idiomas soportados ni calidad de alucinación.
- Sin benchmarks externos: el rendimiento solo está respaldado por mediciones del propio empaquetador.
- La ventana de referencia multimodal está acotada: el Tier 2 (60 s de vídeo a 896×512 y 12,5 fps) consume prácticamente todo el presupuesto de 344.064 tokens, lo que reduce la capacidad para combinar referencias largas con muchas imágenes.
- El repositorio se publicó el 29 y se actualizó el 30 de diciembre de 2026, con cero descargas: es un artefacto reciente y poco validado por terceros.
- No se documenta el pipeline de HF ni la plantilla de chat en detalle, por lo que las integraciones dependen del esquema de `/v1/videos` del runtime `flare`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acronjob/MAGI-2-NVFP4-TP4-FLARE
- Modelo base: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Runtime `flare` parcheado: https://github.com/acronjob/flare-local-inference/tree/magi2-nvfp4
- Recetario de exportación: https://github.com/acronjob/hyperflare-diffusion-recipes/tree/magi2-nvfp4
- Implementación de referencia en PyTorch: carpeta `pytorch/` dentro del repositorio del modelo
