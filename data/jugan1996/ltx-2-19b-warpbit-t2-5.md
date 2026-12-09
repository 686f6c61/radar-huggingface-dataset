# Jugan1996/LTX-2-19B-WarpBit-T2.5

## Resumen

LTX-2-19B-WarpBit-T2.5 es una cuantización extrema del modelo LTX-2 19B, un DiT (Diffusion Transformer) conjunto de audio y vídeo desarrollado originalmente por Lightricks. Esta variante, publicada por el usuario Jugan1996, aplica la técnica de cuantización WarpBit en su configuración T2.5 (2,625 bits por peso) para reducir el peso del transformer de 37,76 GiB en BF16 a tan solo 6,26 GiB, un factor de compresión de 6,0×. El objetivo es permitir la inferencia de un modelo de generación de vídeo con audio nativo en GPUs de consumo de 8-12 GB de VRAM sin necesidad de offload por bloque a CPU.

La relevancia de esta ficha radica en que democratiza el acceso a un modelo de generación audiovisual de 19 000 millones de parámetros en hardware asequible. La cuantización preserva de forma lossless 2 160 tensores sensibles (protección de trayectoria), lo que según el autor mantiene la calidad de generación pese a la agresiva reducción de precisión en las capas lineales (98,35 % de ellas cuantizadas a 2,849 bits efectivos). El modelo se distribuye bajo licencia Apache-2.0, aunque el runtime de inferencia WarpBit necesario para ejecutarlo tiene licencia dual AGPL-3.0 + comercial.

No se dispone de información sobre el pipeline de Hugging Face, los idiomas soportados ni el número exacto de parámetros activos (no es un modelo MoE según la información disponible). La model card se centra en los aspectos de cuantización y despliegue, no en los detalles arquitectónicos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) conjunto de audio y vídeo |
| Parametros totales | 19 000 millones (19B) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit-T2.5 (2,625 bits), WarpBit-H4 (4,125 bits), BF16 original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); runtime WarpBit: AGPL-3.0 + comercial |
| Formato de pesos | no disponible (repo con carpeta `transformer`) |

## Arquitectura y entrenamiento

El modelo base LTX-2 es un Diffusion Transformer (DiT) que genera vídeo y audio de forma conjunta en un único proceso de difusión. Esta variante cuantizada no modifica la arquitectura, sino que aplica la técnica WarpBit sobre los pesos del transformer: 2 160 tensores considerados sensibles se mantienen lossless (sin pérdida), mientras que el 98,35 % de las capas lineales se cuantizan a 2,849 bits efectivos (2,625 bits nominales). El resultado es un footprint de 6,26 GiB frente a los 37,76 GiB del BF16 original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que la model card se centra exclusivamente en el proceso de cuantización y el despliegue. La innovación técnica destacable es la propia cuantización WarpBit, que incluye kernels CUDA nativos para Linux/WSL2 y un fallback PyTorch bit-exacto para Windows sin compilación, lo que permite ejecutar el modelo en GPUs de consumo sin offload por bloque a CPU.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación conjunta de audio y vídeo (audio-video-generation) en un único paso de difusión.
- Integración con ComfyUI y Diffusers para flujos de trabajo de generación.
- Ejecución en GPUs de consumo de 8-12 GB de VRAM sin offload por bloque a CPU.
- Compatibilidad con kernels CUDA nativos en Linux/WSL2 y fallback PyTorch en Windows.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de vídeo con audio para prototipado rápido: el modelo permite crear clips audiovisuales en una GPU de 8 GB, lo que facilita iterar sobre ideas creativas sin acceso a hardware de datacenter.
- Producción de contenido para redes sociales: un creador con una RTX de portátil puede generar vídeos cortos con audio sincronizado usando ComfyUI, gracias al footprint de 6,26 GiB que cabe en VRAM consumer.
- Investigación en generación audiovisual: el modelo cuantizado permite experimentar con un DiT de 19B en entornos académicos con GPUs limitadas, manteniendo la protección lossless de tensores sensibles.
- Pruebas de concepto en estaciones de trabajo Windows: el fallback PyTorch bit-exacto sin compilación permite desplegar el modelo en Windows sin configurar toolchains CUDA.
- Integración en pipelines de Diffusers: el script de ejemplo `run_ltx2_19b_12gb.py` facilita la incorporación del modelo en flujos de generación automatizados.
- Evaluación comparativa de cuantizaciones: investigadores pueden comparar la calidad de WarpBit-T2.5 frente a WarpBit-H4 y BF16 usando el mismo modelo base, con métricas de shrink y BPW efectivo documentadas.
- Despliegue en entornos con VRAM restringida: el modelo cabe en GPUs de 8 GB, lo que permite ejecutarlo en instancias cloud de gama baja o en equipos de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo proporciona métricas de compresión y footprint:

| Metrica | BF16 oficial | WarpBit-H4 (4,125 bits) | WarpBit-T2.5 (esta repo) |
|---|---|---|---|
| Footprint del transformer | 37,76 GiB | 9,50 GiB (4,0×) | 6,26 GiB (6,0×) |
| BPW efectivo / cuantizado | 16,0 bits | 4,324 bits (98,35 %) | 2,849 bits (98,35 % de lineales) |
| Protección de trayectoria | — | 2 160 tensores lossless | 2 160 tensores lossless |
| VRAM mínima | 48 GB+ | 12 GB (una GPU) | 8 GB (GPU / portátil RTX) |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB mínimo según el autor (GPU de consumo o portátil RTX); 12 GB para la variante WarpBit-H4.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona GPUs de consumo de 8-12 GB y portátiles RTX. Para BF16 se requieren 48 GB+ (A100, H100, etc.).
- Cabe en GPU consumer: sí, en GPUs de 8 GB o más (por ejemplo, RTX 3060 8 GB, RTX 4060, RTX 4070, etc., aunque no se confirman modelos exactos).
- Opciones de despliegue: WarpBit runtime (kernels CUDA nativos en Linux/WSL2, fallback PyTorch en Windows), Diffusers (script de ejemplo), ComfyUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Footprint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2-19B-WarpBit-T2.5 (esta repo) | 19B | no disponible | 6,26 GiB | Apache-2.0 (pesos) | Hugging Face |
| LTX-2 19B BF16 (oficial) | 19B | no disponible | 37,76 GiB | Apache-2.0 | Hugging Face |
| LTX-2-19B-WarpBit-H4 | 19B | no disponible | 9,50 GiB | Apache-2.0 (pesos) | Hugging Face |

No se dispone de información sobre otros modelos comparables de generación conjunta de audio y vídeo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,625 bits puede degradar la calidad de generación frente al BF16 original, aunque el autor afirma que la protección lossless de 2 160 tensores sensibles mitiga este efecto; no se aportan métricas de calidad objetivas.
- El runtime WarpBit necesario para ejecutar el modelo tiene licencia dual AGPL-3.0 + comercial, lo que puede imponer restricciones adicionales para uso comercial en producción, a pesar de que los pesos sean Apache-2.0.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- El modelo se publicó el 2026-12-09 y no tiene descargas ni likes, por lo que no hay evidencia comunitaria de su funcionamiento en producción.
- La model card no documenta el pipeline de Hugging Face ni los formatos de pesos exactos, lo que puede complicar la integración.
- El fallback PyTorch para Windows es bit-exacto pero presumiblemente más lento que los kernels CUDA nativos; no se aportan datos de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/LTX-2-19B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Contacto de licencia comercial: founder@lishudijun.com
