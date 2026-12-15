# aaaaxiaoxu/Ascend-H3

## Resumen

Ascend-H3 es un conjunto de pesos derivados de MiniMax-H3, publicado por el usuario aaaaxiaoxu, orientado a la generación de vídeo con audio sobre aceleradores Ascend. No es un modelo de lenguaje al uso, sino un pipeline de generación de vídeo en dos etapas: un borrador de baja resolución generado por un MiniMax-H3 reducido y un refinado posterior a resolución completa mediante LTX 2.5.

El repositorio distribuye dos perfiles de inferencia (`third` y `half`) que combinan recortes del transformer de 50 bloques de MiniMax-H3, adaptadores LoRA de destilación (pDMD+GAN) y un adaptador FastH3 VSA. El pipeline completo incluye un upsampler de latentes de vídeo, un módulo Mapper que proyecta al espacio latente de LTX y tres pasos de refinado LTX a 1344 × 768, conservando el audio generado por H3.

Su relevancia radica en que permite ejecutar un pipeline de generación de vídeo de alta resolución con solo 2 o 4 pasos de denoising en la etapa H3, reduciendo el coste computacional frente al modelo base completo. El repositorio ocupa 10,0 GB y acumula 1454 descargas y 7 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion en dos etapas: transformer MiniMax-H3 (50 bloques, variante VSA o densa de 40 bloques) + refinado LTX 2.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoints PyTorch .pt; se mencionan BF16 para componentes LTX) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (componentes LTX bajo LTX 2.x Community License) |
| Formato de pesos | safetensors y PyTorch (.pt) |

## Arquitectura y entrenamiento

Ascend-H3 no entrena un modelo desde cero: compone pesos derivados de MiniMax-H3 y LTX 2.5. La etapa 1 (H3) genera un borrador de vídeo de baja resolución con audio. El perfil `third` usa 40 bloques densos del transformer original (se descartan los bloques con índices cero-based `[6, 7, 8, 9, 13, 15, 16, 22, 23, 26]`), fusiona el LoRA FM entrenado antes del pruning (`fm.pt`) y aplica un LoRA pDMD+GAN de dos pasos (`third.safetensors`), con resolución 448 × 256 y 2 pasos de denoising. El perfil `half` parte del transformer completo de 50 bloques con VSA, fusiona el adaptador oficial FastH3 VSA (`fasth3.safetensors`), aplica actualizaciones de parámetros y gates congelados, y añade un LoRA FM de rango 64 tras continuación pDMD+GAN (`half.pt`), con resolución 672 × 384 y 4 pasos.

La etapa 2 refina el vídeo: el upsampler eleva el latente de vídeo de H3 por ×3 (`third`) o ×2 (`half`), el Mapper lo convierte al espacio latente de LTX y se ejecutan tres pasos de refinado LTX a 1344 × 768. El audio final procede del generado por H3. Los componentes LTX incluyen transformer 2.5 Dev en BF16, LoRA Distilled 450, VAE de audio y de vídeo (Conv BF16) y un text encoder Gemma BF16 con proyección. No se dispone de datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de un pipeline de difusión en dos etapas.
- Generación de borradores de baja resolución (448 × 256 o 672 × 384) con 2 o 4 pasos de denoising según perfil.
- Refinado a resolución completa de 1344 × 768 mediante LTX 2.5.
- Upsampling de latentes de vídeo (×3 o ×2) y proyección entre espacios latentes (H3 a LTX).
- Soporte de adaptadores LoRA fusionados y adjuntos en inferencia.
- Ejecución sobre aceleradores Ascend mediante kernels específicos documentados en el repositorio de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de vídeo corto con audio para prototipado creativo: el perfil `half` produce un borrador a 672 × 384 en 4 pasos y lo refina a 1344 × 768, adecuado para iterar rápido sobre ideas antes de renderizar versiones finales.
- Producción de clips para redes sociales: el pipeline entrega vídeo con audio generado por H3 y refinado LTX, útil para piezas de formato corto sin necesidad de un modelo de vídeo completo de mayor coste.
- Investigación en destilación de modelos de difusión: los perfiles `third` y `half` documentan combinaciones concretas de pruning, LoRA FM y pDMD+GAN que sirven como referencia reproducible para estudiar reducción de pasos de denoising.
- Evaluación de inferencia sobre Ascend: el repositorio incluye kernels y configuración específicos para NPU Ascend, por lo que es un caso práctico para medir rendimiento de pipelines de vídeo en ese hardware.
- Integración en pipelines de postproducción: el upsampler y el Mapper permiten encadenar H3 con LTX 2.5 manteniendo el audio de H3, útil para flujos que separan generación de borrador y refinado.
- Benchmarking de adaptadores VSA y FastH3: el perfil `half` aplica el adaptador oficial FastH3 VSA, lo que permite comparar su efecto frente al perfil `third` denso en tareas de generación de vídeo.
- Despliegue en entornos con aceleradores Ascend: al estar empaquetado con manifiesto de assets, checksums y layout de pesos, facilita la reproducibilidad en clústeres con ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 10,0 GB, pero el pipeline completo requiere además los pesos de MiniMax-H3 y LTX 2.5 no incluidos en la descarga.
- GPU recomendadas: no disponible. El modelo está orientado a aceleradores Ascend, con kernels específicos en el repositorio de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el código de referencia del repositorio `WillWu111/MiniMax-H3-on-Ascend-NPUs`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Se documentan 2 pasos de denoising en H3 para `third` y 4 para `half`, más tres pasos de refinado LTX, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Etapas / pasos | Resolucion final | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascend-H3 (`third`) | Derivado de MiniMax-H3 + LTX 2.5 | H3 40 bloques densos, 2 pasos + 3 LTX | 1344 × 768 | MiniMax H3 Community License | Hugging Face (aaaaxiaoxu/Ascend-H3) |
| Ascend-H3 (`half`) | Derivado de MiniMax-H3 + LTX 2.5 | H3 50 bloques VSA, 4 pasos + 3 LTX | 1344 × 768 | MiniMax H3 Community License | Hugging Face (aaaaxiaoxu/Ascend-H3) |
| MiniMax-H3 | Modelo base de vídeo | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| LTX 2.5 | Modelo de vídeo | no disponible | no disponible | LTX 2.x Community License | Hugging Face (Lightricks/LTX-2.5) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado los pesos de MiniMax-H3 (`h3/`) y de LTX 2.5 (`stage2/ltx/`), además de configurar las rutas en `assets.local.json`.
- Los archivos `.pt` son checkpoints PyTorch y deben provenir de una fuente fiable; se recomienda verificar con `SHA256SUMS` y `MANIFEST.json`.
- La licencia MiniMax H3 Community License impone condiciones de atribución (registradas en `NOTICE`) y puede restringir el uso comercial; los componentes LTX están sujetos a la LTX 2.x Community License.
- Riesgo de alucinación visual y artefactos propios de la generación de vídeo por difusión, especialmente con solo 2 pasos de denoising en el perfil `third`.
- No se documentan idiomas soportados ni evaluación de sesgos.
- La fusión de LoRA debe hacerse una sola vez y en el orden indicado (FastH3 antes de `half.pt`); aplicar el mismo adaptador dos veces produce resultados incorrectos.
- El pipeline está orientado a Ascend; no se documenta soporte para GPU NVIDIA u otras plataformas.
- No hay datos de benchmarks, latencia ni requisitos de memoria publicados.

## Enlaces

- Hugging Face: https://huggingface.co/aaaaxiaoxu/Ascend-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LTX 2.5: https://huggingface.co/Lightricks/LTX-2.5
- Paper: https://arxiv.org/abs/2612.09934
- Project page: https://willwu111.github.io/MiniMax-H3-on-Ascend-NPUs/
- Código de inferencia: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/INFERENCE.md
- Loader y checks de checkpoints: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/h3_release/stage1_weights.py#L263
- Manifiesto de assets de ejemplo: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/blob/main/assets.example.json
- Kernels Ascend: https://github.com/WillWu111/MiniMax-H3-on-Ascend-NPUs/tree/main/kernels
- Adaptador FastH3 VSA: https://huggingface.co/FastVideo/FastVideo-FastH3-4-step-Preview-v1-LoRA/tree/main/vsa-datafree
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
