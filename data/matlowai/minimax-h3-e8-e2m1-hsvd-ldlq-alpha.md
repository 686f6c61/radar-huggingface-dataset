# MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha

## Resumen

`MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha` es un checkpoint cuantizado a 2 bits del modelo de generación de vídeo MiniMax-H3 (Diffusion Transformer de 20,11B parámetros en BF16, 40,23 GB), publicado por MATLOWAI bajo estado alfa. El objetivo es comprimir el modelo base unas 6,43 veces hasta 6,25 GB (2,45 bits por peso efectivos) sin reentrenamiento ni ajuste fino, empleando una combinación de SVD ponderada por activaciones (H-SVD) y cuantización LDLQ en bloques de 8 dimensiones sobre una retícula `E8 ∩ E2M1` de 18 bits.

La relevancia técnica reside en que, según los datos de la model card, este esquema iguala o supera a una línea base NVFP4 de 11,42 GB en generaciones emparejadas a 20 pasos (SSIM 0,3852 frente a 0,3799; DINOv2 0,7999 frente a 0,7625; CLIP 0,9256 frente a 0,9157), manteniendo un error de casteo a E2M1 nulo en todas las coordenadas decodificadas. El repositorio se encuentra en fase alfa: el código de operadores, el cuantizador y el verificador están publicados, pero los pesos calibrados de 6,25 GB aún no estaban subidos en el momento de la consulta (tamaño del repo: 0,0 GB).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con 50 bloques + 2 bloques token-refiner; cuantización H-SVD + 8D-LDLQ sobre retícula E8 ∩ E2M1 de 18 bits |
| Parametros totales | 20,11B (modelo base); checkpoint cuantizado con 1.156 tensores |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 18-bit E8 ∩ E2M1 (2,25 bpw en bulk), escalas FP16 por grupo de 256, residual Rank-32 BF16, columna vertebral quirúrgica en BF16/FP16/F32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta `other`) |
| Formato de pesos | safetensors (checkpoint `mainodes_e8_e2m1_18b_v1`, pendiente de subida en estado alfa) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un Diffusion Transformer para generación sincronizada de audio y vídeo a partir de imagen y texto (`image-text-to-video`). El checkpoint cuantizado mantiene la arquitectura intacta y aplica cuantización post-entrenamiento (PTQ) sin entrenamiento ni ajuste fino. De los 532 tensores del modelo base, 208 proyecciones de gran volumen (`qkv_proj`, `out_proj`, `fc1`, `fc2`) se cuantizan a 18 bits sobre la retícula `E8 ∩ E2M1`, mientras que el 0,37% restante (324 tensores: `patch_proj`, `condition_proj`, `adaln`, normas, `final_layer`, `rope` y sesgos) permanece en BF16/FP16/F32.

Las innovaciones técnicas declaradas son tres. Primera, la intersección de la retícula E8 con el conjunto de valores FP4 E2M1 de Blackwell SM120: 41 órbitas de permutación con signo dan 257.649 puntos que caben en 18 bits, empaquetando 4 vectores de 18 bits en 9 bytes por cada 32 pesos (2,25 bpw exactos) y permitiendo desempaquetado directo a nibbles E2M1 sin doble cuantización. Segunda, H-SVD ponderada por activaciones: el residual de bajo rango se pondera por el factor de Cholesky `L` del Hessiano de entrada (`min ||(W - Q - U V^T) L||_F`), lo que según la model card eleva DINOv2 de 0,3394 a 0,7781 frente a SVD sin ponderar. Tercera, LDLQ con Cholesky en bloques de 8 dimensiones dentro de coordenadas rotadas RHT-256, que difunde el error de cuantización mediante realimentación triangular superior y aporta +6,27 dB de SQNR ponderado por Hessiano (18,76 dB a 25,03 dB). Los Hessianos se transmiten capa a capa con un pico de 1,05 GiB de VRAM y sin escritura a disco.

## Capacidades

- Generación de vídeo sincronizado con audio a partir de imagen y texto (pipeline `image-text-to-video`).
- Generación de vídeo de 864×480 píxeles y 22 fotogramas en 20 pasos de denoising, según la evaluación publicada.
- Desempaquetado directo a FP4 E2M1 para ejecución en Tensor Cores Blackwell SM120 sin pérdida de doble cuantización.
- Rotación de activaciones en el lado de inferencia mediante RHT-256, matemáticamente equivalente a la desquantización densa.
- Verificación en CPU del checkpoint mediante CLI (`verify_checkpoint.py`).
- Integración con ComfyUI mediante el nodo `MAINodes_H3E8E2M1Loader` (anunciado, pendiente de publicación).
- Soporte de tool calling, agentes, razonamiento multilingüe o modo thinking: no disponible (el modelo es de generación de vídeo, no de texto).

## Casos de uso

- Generación de vídeo corto en hardware con VRAM limitada: el checkpoint de 6,25 GB permite cargar un DiT de 20,11B parámetros en GPUs de consumo con 8-12 GB de VRAM, algo inviable con el modelo BF16 de 40,23 GB.
- Prototipado de pipelines image-text-to-video en estaciones de trabajo: la reducción de 6,43 veces en tamaño acelera la iteración sobre prompts y semillas sin necesidad de infraestructura multigpu.
- Investigación en cuantización extrema de modelos de difusión: el repositorio publica operadores (`e8_e2m1_ops.py`), cuantizador (`quantize_hsvd_ldlq.py`) y verificador, útiles como referencia reproducible para PTQ a 2 bits.
- Despliegue en Tensor Cores Blackwell SM120: el empaquetado en nibbles E2M1 permite ejecutar directamente sobre FP4 Tensor Cores sin conversión intermedia, reduciendo latencia en inferencia de vídeo.
- Evaluación comparativa de métodos de cuantización: la hoja de comparación de cuatro dominios con generaciones emparejadas a 20 pasos sirve como banco de pruebas para contrastar H-SVD + LDLQ frente a NVFP4 y SVD sin ponderar.
- Integración en flujos ComfyUI: el nodo `MAINodes_H3E8E2M1Loader` está pensado para cargar el checkpoint dentro de grafos de ComfyUI, facilitando su uso en pipelines de creación de contenido.

## Benchmarks y rendimiento

Evaluación cuantitativa sobre 3 escenas (864×480, 22 fotogramas, 20 pasos de denoising, semillas emparejadas) frente a la referencia BF16 de 40,23 GB:

| Metodo | Tamano (GB) | bpw | H-SQNR (dB) | Pixel MSE | SSIM | DINOv2 | CLIP | max abs E2M1 cast err |
|---|---|---|---|---|---|---|---|---|
| BF16 Reference | 40,23 | 16,00 | — | 0,000000 | 1,0000 | 1,0000 | 1,0000 | 0,00000000 |
| NVFP4 (1×16 baseline) | 11,42 | 4,50 | — | 0,053404 | 0,3799 | 0,7625 | 0,9157 | 0,00000000 |
| Plain SVD + E8 ∩ E2M1 | 6,25 | 2,45 | — | 0,084136 | 0,1865 | no disponible | no disponible | no disponible |
| H-SVD + 8D-LDLQ (este modelo) | 6,25 | 2,45 | 25,03 | no disponible | 0,3852 | 0,7999 | 0,9256 | 0,00000000 |

La fila de H-SVD + 8D-LDLQ aparece parcialmente truncada en la información proporcionada; los valores de Pixel MSE no están disponibles. Los datos de la model card indican que el método iguala o supera a NVFP4 en SSIM, DINOv2 y CLIP con menos de la mitad de tamaño.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 6,25 GB (5,82 GiB) en disco; la VRAM total dependerá de las activaciones y del pipeline de generación de vídeo, no disponible en la información proporcionada.
- VRAM durante la cuantización: pico de 1,05 GiB de Hessianos en `mlp.fc2 [5376, 14336]`, sin escritura a disco.
- GPUs recomendadas: Blackwell SM120 (RTX 50xx, B200) para aprovechar el desempaquetado directo a FP4 E2M1 en Tensor Cores; GPUs con al menos 8-12 GB de VRAM para cargar los pesos.
- Cabe en GPU de consumo: sí, el tamaño de 6,25 GB es compatible con GPUs de 8 GB o superiores, aunque el margen para activaciones y caché KV puede ser ajustado.
- Opciones de despliegue: PyTorch standalone sin ComfyUI (operadores `e8_e2m1_ops.py`), nodo ComfyUI `MAINodes_H3E8E2M1Loader` (anunciado), CLI de verificación en CPU (`verify_checkpoint.py`). vLLM, llama.cpp, Ollama y TGI no están mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | bpw | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| MiniMax-H3 BF16 (base) | 20,11B | 40,23 GB | 16,00 | no disponible | minimax-h3-community-license-agreement | disponible |
| MiniMax-H3 NVFP4 | 20,11B | 11,42 GB | 4,50 | no disponible | minimax-h3-community-license-agreement | disponible |
| Este modelo (E8 ∩ E2M1 18b) | 20,11B | 6,25 GB | 2,45 | no disponible | minimax-h3-community-license-agreement | alfa (pesos pendientes) |

Frente a NVFP4, este checkpoint es 1,83 veces más pequeño y obtiene mejores métricas perceptuales (DINOv2 0,7999 frente a 0,7625; CLIP 0,9256 frente a 0,9157) en la evaluación publicada. Frente a SVD sin ponderar a igual tamaño, H-SVD + LDLQ eleva DINOv2 de 0,3394 a 0,7999.

## Limitaciones y advertencias

- Estado alfa: los pesos calibrados de 6,25 GB (`mainodes_e8_e2m1_18b_v1`) no estaban subidos en el momento de la consulta; el repositorio tiene 0,0 GB. Solo están publicados operadores, cuantizador, verificador y benchmarks visuales.
- La validación out-of-distribution de cuatro dominios estaba en curso según la model card; los resultados pueden variar.
- Riesgo de degradación perceptual en escenas no cubiertas por la evaluación de 3 escenas a 864×480 y 22 fotogramas; el SSIM de 0,3852 frente a la referencia BF16 indica una fidelidad estructural limitada.
- Licencia `minimax-h3-community-license-agreement`: es necesario revisar sus términos antes de uso comercial; la etiqueta de Hugging Face es `other` y el texto completo está en el archivo LICENSE del repositorio.
- La retícula E8 ∩ E2M1 está diseñada para Tensor Cores FP4 de Blackwell SM120; en GPUs sin soporte nativo FP4 el desempaquetado directo a nibbles requerirá conversión adicional.
- Sesgos conocidos, riesgo de alucinación y cobertura idiomática: no disponibles en la información proporcionada.
- El checkpoint hereda las limitaciones del modelo base MiniMax-H3, no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-e8-e2m1-hsvd-ldlq-alpha
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: archivo LICENSE en el repositorio de Hugging Face (minimax-h3-community-license-agreement)
