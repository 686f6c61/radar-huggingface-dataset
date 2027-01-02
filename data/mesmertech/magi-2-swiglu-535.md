# mesmertech/MAGI-2-SwiGLU-535

## Resumen

MAGI-2-SwiGLU-535 es una cuantizacion no oficial del modelo de generacion de video y audio MAGI-2 de Sand AI, publicada por el usuario mesmertech en Hugging Face. Se trata de un transformer de arquitectura Mixture-of-Experts (MoE) con 270.340.997.484 parametros totales (etiquetado como 482B en la model card, en referencia a la arquitectura base) que resuelve la generacion de video a partir de texto e imagen, incluyendo generacion de audio asociada.

Su relevancia reside en la estrategia de cuantizacion propietaria "SwiGLU-535", que combina asignacion asimetrica de bits en las ramas SwiGLU de los expertos enrutados, rotacion ortogonal Hadamard (ConvRot-256) y codebooks Gaussianos Lloyd-Max universales. El resultado es un checkpoint de 275,73 GB en disco que iguala el tamano de una cuantizacion W4A8 (274,98 GB) pero con mayor relacion senal-ruido en los expertos enrutados y mayor PSNR en el video renderizado.

El checkpoint ocupa 275,7 GB en el repositorio, se distribuye en formato safetensors con pesos cuantizados de 8 bits en el backbone denso y 5+3 bits en los expertos, y se publica bajo la MAGI Model Community License Agreement v1.0, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con SwiGLU7 en expertos enrutados; backbone multimodal denso en INT8 |
| Parametros totales | 270.340.997.484 (metadatos del Hub); la model card cita 482B para la arquitectura base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit INT8 tensorwise (ConvRot-256) en backbone denso; 5+3 bits empaquetados en SwiGLU7 para expertos; BF16 sin perdida en capas L00 y L39; codebooks Gaussianos Lloyd-Max (LUT5/LUT3) |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial; uso comercial requiere licencia escrita de Sand AI) |
| Formato de pesos | safetensors (con model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 de Sand AI es un transformer Mixture-of-Experts multimodal orientado a generacion de video, imagen-a-video y generacion de audio. Los expertos enrutados aplican una variante denominada SwiGLU7 con la formulacion `clamp(gate, max=7) * sigmoid(1.702 * gate) * (clamp(up, -7, 7) + 1)`. La cuantizacion de mesmertech explota esta estructura: coempaqueta `W_gate` en 5 bits y `W_up` en 3 bits en un byte por par (4,0 bpp sin relleno) y asigna 5 bits a `W_down`, concentrando el presupuesto de bits donde la sensibilidad de salida es mayor.

Sobre el entrenamiento del modelo base no se proporciona informacion en la ficha (numero de tokens, composicion del dataset, RLHF/DPO). Respecto a innovaciones tecnicas de la cuantizacion, destacan tres: la rotacion ortogonal Hadamard de 256 elementos (ConvRot-256) que gaussianiza las filas de pesos y permite usar escalas FP32 por fila en lugar de escalas por grupo; los codebooks Gaussianos simetricos universales de 32 bytes (LUT5) y 8 bytes (LUT3); y la proteccion de capas frontera (L00 y L39 en BF16 sin perdida para evitar valores atipicos de 68,5σ y 190,8σ) junto con las capas multimodales internas (L01, L38) y todas las proyecciones densas MoE (`qkv`, `proj`, `split_linear`, `merge_linear`, `shared`, `modality`) en INT8. Los kernels fusionados Radix-4 para SwiGLU-535 dicen ser entre 1,27x y 2,25x mas rapidos que los de W4A8 en GPUs Ada y Blackwell.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video).
- Generacion de imagen a video (image-to-video), con workflows especificos en ComfyUI.
- Generacion de audio junto con el video.
- Arquitectura MoE con enrutamiento Top-8, preservado al 99,36% de acuerdo con el router de referencia tras la cuantizacion.
- Ejecucion en tensor-parallel y streaming Ulysses (segun los benchmarks reportados).
- Carga en streaming mediante el nodo ComfyUI-MAGI2Wrapper.
- Soporte de cuantizacion híbrida por capa con codebooks Gaussianos integrados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode.

## Casos de uso

- Generacion de clips de video a partir de texto: el modelo produce video a 25 fps con 16 pasos de muestreo; su cuantizacion a 5+3 bits permite ejecutar la generacion en configuraciones multi-GPU con menos de 275 GB de VRAM total.
- Animacion de imagenes fijas (image-to-video): el workflow i2v del wrapper de ComfyUI permite convertir fotografias o ilustraciones en clips animados, util en produccion de storyboards y previsualizacion publicitaria.
- Post-produccion con audio sincronizado: al generar video y audio conjuntamente, sirve para crear piezas cortas con sonido sin pipeline separado ni herramientas de sincronizacion.
- Prototipado en investigacion de generacion de video: la disponibilidad de cuantizaciones con distinto perfil de precision (INT8, W4A8, NVFP4, SwiGLU-535) permite comparar el impacto de la cuantizacion en calidad de video con la misma arquitectura de referencia.
- Evaluacion comparativa de metodos de cuantizacion: los datos de PSNR y SNR por capa y por etapa permiten usar el checkpoint como referencia para estudiar cuantizacion de modelos MoE grandes.
- Renderizado en nodos de computo en la nube con GPU Blackwell: el ejemplo documentado con 8x RTX PRO 6000 en un nodo spot (`$11.04/hr`) produce un clip 480p de 15,1 s en 4m 18s, un coste asequible para pruebas puntuales.
- Integracion en ComfyUI para flujos artisticos: los nodos de streaming permiten cargar los shards en una GPU con menos de 275 GB totales sin descargar todo el checkpoint a memoria a la vez.

## Benchmarks y rendimiento

Calidad de cuantizacion (medido sobre pesos reales de capa 2 de MAGI-2 en BF16 y renders R2V de 16 pasos con `seed=42`, frente a la referencia INT8-ConvRot):

| Checkpoint | Tamano en disco | SNR E2E de expertos enrutados | Coincidencia Top-8 del router | PSNR S1 480p | PSNR S2k 480p | PSNR S1 720p |
|---|---:|---:|---:|---:|---:|---:|
| SwiGLU-535 (este) | 275,73 GB (256,79 GiB) | ~20,4–22,5 dB | 99,36% | 20,81 dB (MAE 12,2) | 28,06 dB (MAE 6,4) | 20,42 dB (MAE 13,2) |
| INT8 ConvRot | 485,84 GB (452,48 GiB) | Referencia (~8 bits) | Referencia | Referencia | Referencia | Referencia |
| W4A8 ConvRot | 274,98 GB (256,09 GiB) | ~14,7–15,6 dB | 95,1% | 16,95 dB (MAE 20,8) | 23,15 dB (MAE 11,1) | 18,78 dB (MAE 15,7) |
| NVFP4 | 272,25 GB (253,55 GiB) | ~12,4–13,5 dB | 93,4% | 14,08 dB (MAE 31,2) | 18,57 dB (MAE 19,7) | no disponible |

Renderizado end-to-end de Take Forty R2V (25 fps, 16 pasos, `seed=42`) con tensor-parallel y kernels Radix-4 SwiGLU-535 en INT8:

| Hardware | Clip | Paso en caliente | Split atencion / MLP | Tiempo total |
|---|---|---:|---:|---:|
| 8x RTX PRO 6000 Blackwell (spot `uk-south2`, `$11.04/hr`, `sage_cuda_fp4`, 100% en VRAM) | 480p, 15,1 s (S1) | 13,03 s | 7,58 s / 5,20 s | 4m 18s (S1 en frio: 44,4 s) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 100% residente en VRAM en una configuracion de 8x RTX PRO 6000 Blackwell (192 GB de VRAM cada una, 1536 GB totales) segun el benchmark citado; el checkpoint pesa 275,7 GB, por lo que no cabe en una sola GPU de 80 GB sin streaming.
- GPU recomendadas: 8x RTX PRO 6000 Blackwell (configuracion validada); GPUs Ada (por ejemplo L40S) cuentan como referencia en las metricas INT8; no se documenta requisito minimo exacto.
- Consumer GPU: no cabe en modelos de consumo (RTX 4090 con 24 GB) salvo con carga en streaming por shards y split tensor-parallel muy agresivo; no se proporciona configuracion validada.
- Opciones de despliegue: nodo ComfyUI-MAGI2Wrapper con loader en streaming; workflows t2v e i2v; kernels Radix-4 SwiGLU-535 INT8 Tensor Core; sin soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,03 s por paso en caliente en 8x RTX PRO 6000; carga inicial S1 en frio de 44,4 s; coste estimado de `$11.04/hr` en nodo spot.
- Almacenamiento: 275,7 GB de repo mas espacio para cache de carga; shards MoE de ~7,43 GB cada uno.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Calidad (PSNR S1 480p) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| MAGI-2-SwiGLU-535 | 270,3B (etiquetado 482B en la card) | 275,73 GB | no disponible | 20,81 dB | Comunidad MAGI (no comercial) | Hugging Face, ComfyUI wrapper |
| MAGI-2-W4A8-ConvRot (mesmertech) | mismo modelo base | 274,98 GB | no disponible | 16,95 dB | Comunidad MAGI | Hugging Face |
| MAGI-2-INT8-ConvRot (mesmertech) | mismo modelo base | 485,84 GB | no disponible | Referencia | Comunidad MAGI | Hugging Face |
| MAGI-2-NVFP4 (mesmertech) | mismo modelo base | 272,25 GB | no disponible | 14,08 dB | Comunidad MAGI | Hugging Face |

Frente a W4A8 y NVFP4 del mismo autor, SwiGLU-535 ofrece +3,86 dB y +6,73 dB de PSNR en S1 480p respectivamente, con 99,36% de coincidencia en el router (frente a 95,1% y 93,4%), a costa practicamente del mismo tamano en disco.

## Limitaciones y advertencias

- La licencia MAGI Model Community License Agreement v1.0 prohibe el uso comercial del modelo o de sus salidas, incluso por organizaciones con animo de lucro, y tambien el hosting de inferencia gratuito; se requiere licencia escrita de Sand AI.
- La seccion V.2 prohibe usar el modelo o sus salidas para desarrollar o mejorar otros modelos de IA sin autorizacion previa; solo admite derivados no comerciales basados en pesos de MAGI-2.
- La redistribucion solo se permite bajo la seccion IV: mantener licencia, notice y atribucion, identificar modificaciones e informar a los receptores de las mismas restricciones.
- Es una modificacion no oficial de MAGI-2 (`sand-ai/MAGI-2`, commit `b2622a9d...`); las referencias a Sand AI no implican respaldo.
- Al ser una cuantizacion, hay perdida de precision frente al BF16 original; la propia card documenta valores atipicos extremos (68,5σ y 190,8σ) en capas frontera que obligan a mantener L00 y L39 en BF16.
- Riesgo de alucinacion y artefactos visuales no cuantificado en la informacion disponible; los datos de calidad disponibles son PSNR/SNR y no evaluaciones perceptuales humanas.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingue ni cobertura de prompts en castellano.
- Requisitos de hardware muy altos (multi-GPU en la nube) para uso real; sin configuracion validada para GPUs de consumo.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.
- El repositorio se publico el 2026-12-30 (mas de 100 descargas y 3 likes en el momento de la consulta); el mantenimiento futuro no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/mesmertech/MAGI-2-SwiGLU-535
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Commit del modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- W4A8 ConvRot: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot
- INT8 ConvRot: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- NVFP4: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Ejemplos en MesmerTools: https://mesmer.tools/blog/magi-2
- Nodo ComfyUI en streaming: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Workflow text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Workflow image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Contacto de licencia comercial: opensource@sand.ai
