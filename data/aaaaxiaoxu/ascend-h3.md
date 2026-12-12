# aaaaxiaoxu/Ascend-H3

## Resumen

Ascend-H3 es un conjunto de pesos derivados de MiniMax-H3, publicado por el usuario aaaaxiaoxu, orientado a la generación de vídeo con audio en hardware Ascend NPU. No se trata de un modelo entrenado desde cero, sino de una composición de adaptadores y checkpoints que transforman el transformer base de 50 bloques de MiniMax-H3 en dos perfiles de inferencia optimizados: `third` (borrador a 448 × 256 con 40 bloques densos y 2 pasos de denoising) y `half` (borrador a 672 × 384 con 50 bloques VSA y 4 pasos). Ambos perfiles emplean un upsampler que eleva el latente de vídeo de H3 (×3 o ×2 respectivamente) y un mapper que lo proyecta al espacio latente de LTX 2.5, donde se aplican tres pasos de refinamiento a 1344 × 768. El audio final procede del propio H3.

El interés del proyecto radica en su enfoque de destilación y poda sobre un modelo de vídeo de gran tamaño para hacerlo viable en aceleradores Ascend, combinando LoRA de destilación (pDMD+GAN), un adaptador VSA oficial (FastH3) y un pipeline de dos etapas con un modelo de refinamiento distinto (LTX 2.5). Es relevante para quienes trabajan en generación de vídeo eficiente y en portabilidad de modelos de difusión a stacks no NVIDIA.

La información disponible es limitada: la model card se centra en la composición de pesos y el layout de ficheros, sin detallar arquitectura interna, datos de entrenamiento ni benchmarks. El repositorio ocupa 10 GB y acumula 297 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (derivado de MiniMax-H3) con refinamiento LTX 2.5; perfil `third` con 40 bloques densos, perfil `half` con 50 bloques VSA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoints PyTorch `.pt`; LTX transformer en BF16) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (componentes LTX 2.5 bajo LTX 2.x Community License) |
| Formato de pesos | safetensors y `.pt` (PyTorch), mas `config.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

Ascend-H3 no define una arquitectura nueva: reutiliza el transformer de 50 bloques de MiniMax-H3 y lo reconfigura mediante tres operaciones descritas en la model card. Para el perfil `third`, `R40` selecciona 40 bloques del base (descartando los IDs `[6, 7, 8, 9, 13, 15, 16, 22, 23, 26]` en indexación cero) y conserva los tensores compartidos; `merge` fusiona el LoRA FM (`fm.pt`) entrenado antes de la poda; y `attach` aplica en inferencia el LoRA pDMD+GAN de dos pasos (`third.safetensors`). Para el perfil `half`, `apply_fast_h3` fusiona el adaptador VSA oficial FastH3 en el base de 50 bloques, aplica sus actualizaciones de parámetros y carga sus puertas congeladas; sobre esa base se adjunta `half.pt`, un LoRA FM de rango 64 tras continuación pDMD+GAN, para inferencia en cuatro pasos.

El pipeline de generación es de dos etapas. En la etapa 1, el borrador H3 genera un latente de vídeo a baja resolución (448 × 256 o 672 × 384 según perfil) junto con audio. En la etapa 2, el upsampler eleva el latente (×3 o ×2), el mapper lo convierte al espacio latente de LTX y se aplican tres pasos de refinamiento a 1344 × 768 con el transformer LTX 2.5 Dev BF16 y el LoRA Distilled 450. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución final de 1344 × 768.
- Generación de audio asociada al vídeo, producida por el módulo de audio de H3.
- Dos perfiles de inferencia con distinto compromiso calidad/coste: `third` (2 pasos, 448 × 256, 40 bloques) y `half` (4 pasos, 672 × 384, 50 bloques VSA).
- Refinamiento mediante un modelo distinto (LTX 2.5) a través de un mapper de latentes.
- Ejecución sobre Ascend NPU mediante kernels específicos publicados en el repositorio de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de vídeo corto para prototipado rápido: el perfil `third` con 2 pasos y borrador a 448 × 256 permite iterar sobre prompts con un coste computacional bajo antes de lanzar el refinamiento a 1344 × 768.
- Producción de clips con audio integrado: el pipeline devuelve vídeo y audio generados por H3, útil para piezas cortas de marketing o contenido para redes sin postproducción de sonido.
- Evaluación de modelos de vídeo en infraestructura Ascend: sirve como referencia para medir el rendimiento de un pipeline de difusión de dos etapas sobre NPU con los kernels publicados.
- Investigación en destilación y poda: los perfiles `third` y `half` ejemplifican la combinación de poda de bloques, LoRA FM y pDMD+GAN, y pueden usarse como base para experimentos de compresión.
- Integración en pipelines de generación por lotes: el layout de pesos y el manifiesto `assets.local.json` permiten automatizar la carga de perfiles en entornos de servidor.
- Estudio de transferencia entre espacios latentes: el mapper H3→LTX 2.5 es un caso concreto para investigar la compatibilidad entre modelos de difusión de vídeo distintos.
- Demostraciones y teasers: el repositorio incluye un vídeo de muestra (`teaser-mosaic.mp4`) que puede servir para validar la instalación antes de ejecutar inferencias propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Ascend NPU, con kernels específicos en el repositorio de inferencia (`kernels/`). No se documenta soporte para GPU NVIDIA en la información disponible.
- VRAM/NPU estimada: no disponible. El repositorio completo ocupa 10 GB, pero requiere además los pesos de MiniMax-H3 (`h3/`) y de LTX 2.5 (`stage2/ltx/`), que no se incluyen en la descarga alojada.
- GPU recomendadas: no disponible; el proyecto está orientado a Ascend.
- ¿Cabe en GPU de consumo? No disponible; no se indica.
- Opciones de despliegue: código de inferencia propio en el repositorio `WillWu111/MiniMax-H3-on-Ascend-NPUs`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de vídeo de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascend-H3 (este) | Derivado de difusión vídeo+audio, 2 perfiles | no disponible | no disponible | MiniMax H3 Community License | Hugging Face, 10 GB |
| MiniMax-H3 (base) | Difusión vídeo+audio, 50 bloques | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| LTX 2.5 (etapa 2) | Difusión vídeo, transformer BF16 | no disponible | no disponible | LTX 2.x Community License | Hugging Face |
| FastH3 VSA adapter | Adaptador LoRA de 4 pasos | no disponible | no disponible | según FastVideo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni evaluación cualitativa; no hay garantías de calidad más allá del vídeo de muestra.
- El modelo depende de pesos externos (MiniMax-H3 y LTX 2.5) que deben descargarse por separado y respetar sus licencias respectivas.
- Los ficheros `.pt` son checkpoints PyTorch y la propia model card advierte que deben provenir de una fuente de confianza; conviene verificar `SHA256SUMS` y `MANIFEST.json`.
- La licencia MiniMax H3 Community License puede imponer restricciones al uso comercial; debe revisarse el texto completo antes de desplegar en producción.
- Los componentes LTX 2.5 están sujetos a la LTX 2.x Community License, con condiciones adicionales.
- El soporte está limitado a Ascend NPU según la documentación disponible; no se describe un camino para GPU.
- No se especifican idiomas soportados, longitud de contexto ni requisitos mínimos de memoria, lo que dificulta el dimensionamiento de despliegues.
- El proyecto tiene pocas descargas y likes, y fue actualizado por última vez en diciembre de 2026; el mantenimiento futuro no está garantizado.
- El pipeline de dos etapas con mapper entre espacios latentes añade puntos de fallo (compatibilidad de configuraciones, versiones de kernels) que deben validarse en cada actualización.

## Enlaces

- Hugging Face: https://huggingface.co/aaaaxiaoxu/Ascend-H3
- Paper: https://arxiv.org/abs/2612.09934
- Project page: https://willwu111.github.io/MiniMax-H3-on-Ascend-NPUs/
- Código de inferencia: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/INFERENCE.md
- Repositorio principal: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs
- Loader y checks de checkpoints: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/h3_release/stage1_weights.py#L263
- Manifiesto de assets: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/assets.example.json
- Kernels Ascend: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/tree/main/kernels
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LTX 2.5: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX 2.x: https://huggingface.co/Lightricks/LTX-2.5
- FastH3 VSA adapter: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-LoRA/tree/main/vsa-datafree
