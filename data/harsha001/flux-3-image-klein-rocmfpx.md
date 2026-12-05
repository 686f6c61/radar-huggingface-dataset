# Harsha001/flux-3-image-klein-ROCmFPX

## Resumen

FLUX.3 Image Klein — ROCmFPX GGUF es una cuantización no oficial del transformer de difusión de `black-forest-labs/flux-3-image-klein`, publicada por el usuario Harsha001. El modelo base es un generador texto-a-imagen de Black Forest Labs con aproximadamente 5.550 millones de parámetros en el transformer de difusión (11,1 GB en BF16), y esta versión redistribuye los pesos en formatos ROCmFPX (FP8, FP6, FP4 y FP3 con escalas de bloque UE4M3) para su uso con `stable-diffusion.cpp`.

El interés de esta ficha es doble. Por un lado, documenta una familia de cuantizaciones orientadas a kernels rápidos en GPUs AMD vía ROCm, con archivos que van de 2,5 GB a 5,5 GB. Por otro, el autor publica métricas de fidelidad (PSNR, SSIM, LPIPS) frente al modelo BF16, lo que permite evaluar con precisión el coste de cada nivel de compresión. Es relevante ahora porque el ecosistema de inferencia de modelos de imagen en hardware AMD sigue siendo minoritario frente a CUDA, y este tipo de trabajos explora esa vía.

Conviene subrayar que no es un lanzamiento oficial de Black Forest Labs y que requiere un fork específico de ggml: ni `stable-diffusion.cpp` estándar ni ComfyUI-GGUF reconocen estos tipos de tensor. Además, el propio autor advierte de que los archivos no se han probado en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base FLUX.3 Image Klein); cuantizacion sobre ggml/ROCmFPX |
| Parametros totales | 5.548.681.984 (transformer de difusion, dato de safetensors) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el texto lo procesa un encoder externo Qwen3-VL-4B) |
| Tipos de cuantizacion | ROCmFPX Q8_0 (FP8, escalas UE4M3), Q6_0 (FP6), ROCmFP4 Q4_0 (4 bits, dos variantes), ROCmI4 Q4_0 (enteros de 4 bits con signo y escala UE4M3), ROCmFP3 Q3_0 (3 bits, formato preview); no se publica Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity-license (uso no comercial; ver LICENSE.md y NOTICE.md del repo) |
| Formato de pesos | GGUF (variantes ROCmFPX/ROCmFP4/ROCmI4); capas de proyeccion de entrada/salida, time embedding, sesgos y normas se mantienen en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para generación de imágenes a partir de texto, con 5.550 millones de parámetros en el transformer (11,1 GB en BF16). La canalización completa requiere tres componentes: el transformer de difusión cuantizado, un encoder de texto (Qwen3-VL-4B-Instruct en GGUF, según el ejemplo de ejecución del autor) y un VAE (`ae.safetensors`, procedente del repositorio original). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la información proporcionada.

La innovación técnica de esta publicación no está en el entrenamiento sino en la compresión. El autor genera una matriz de importancia (importance matrix) a partir del modelo BF16 usando 16 prompts de calibración distintos de los de test, a 1024×1024 y 16 pasos, y luego convierte con `sd-cli -M convert --type <tipo> --imat-in imatrix.dat`. Las cuantizaciones emplean escalas de bloque UE4M3 en los formatos FP8, FP6, FP4 y FP3. La medición de calidad se hizo en GPU expandiendo cada peso cuantizado a F32 en tiempo de carga, de modo que las cifras reflejan los pesos almacenados y no los kernels nativos del fork (que, según el autor, son incorrectos en NVIDIA). El parche necesario (`sdcpp-rocmfpx.patch`, 29 líneas) se incluye en el repositorio.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 16 pasos de muestreo Euler y `cfg-scale 1.0`, según el ejemplo de ejecución documentado.
- Fidelidad de composición y prompt preservada incluso en cuantizaciones agresivas: el autor indica que las imágenes cuantizadas mantienen el prompt y la composición, aunque difieren en detalle.
- Integración con `stable-diffusion.cpp` mediante fork de ggml (ROCmFPX), con soporte declarado de Vulkan (`-DSD_VULKAN=ON`) además del backend ROCm.
- Encoder de texto multimodal compatible: el ejemplo usa Qwen3-VL-4B-Instruct, lo que sugiere entrada de texto enriquecida (el modelo base podría aceptar condicionamiento visual, aunque no se detalla).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Exploración de inferencia de difusión en GPUs AMD: el propósito declarado de los formatos ROCmFPX es habilitar kernels rápidos en ROCm; un equipo con GPU AMD puede usar estos GGUF para experimentar con FLUX.3 Klein sin depender de CUDA, siempre que compile el fork de ggml.
- Despliegue con presupuesto de VRAM ajustado: la variante Q3_0 (2,5 GB) o Q4_0 ROCmFP4 (2,9–3,1 GB) permite cargar el transformer en GPUs de gama media, a costa de una pérdida de calidad visible (LPIPS 0,175–0,280).
- Prototipado rápido de pipelines texto-a-imagen: con Q8_0 (5,5 GB, PSNR 30,4 dB) se obtiene una fidelidad alta frente a BF16 para maquetas y pruebas de concepto donde no se requiere el máximo detalle.
- Investigación sobre cuantización de modelos de difusión: el repositorio publica métricas PSNR/SSIM/LPIPS por archivo, lo que lo convierte en un banco de pruebas útil para estudiar cómo la compresión afecta a la calidad perceptual en difusión.
- Generación de imágenes de referencia en entornos con licencia comunitaria: al estar bajo FLUX Kommunity License, encaja en proyectos no comerciales, investigación académica y demostraciones internas.
- Evaluación comparativa de formatos de cuantización: permite contrastar ROCmFP4, ROCmI4 y ROCmFPX frente a las cuantizaciones estándar de ggml (Q8_0, Q4_K, Q4_0) usando las mismas semillas y prompts.
- Integración en herramientas de línea de comandos: el ejemplo con `sd-cli` facilita scripting y automatización de lotes de imágenes en pipelines de CI o generación por lotes.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a la imagen BF16 con la misma semilla (8 prompts, 1024×1024, 16 pasos, Euler). PSNR y SSIM más altos indican mayor cercanía; LPIPS más bajo, mayor similitud perceptual. Como referencia, los mismos pesos BF16 ejecutados en matemática BF16 en lugar de F32 ya dan PSNR 42,3, SSIM 0,994 y LPIPS 0,004.

| Archivo | Tamano | PSNR | SSIM | LPIPS | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 5,5 GB | 30,4 | 0,969 | 0,025 | ROCmFPX 8 bits (escalas UE4M3) |
| Q6_K_ROCMFPX | 4,4 GB | 26,2 | 0,922 | 0,070 | ROCmFPX 6 bits (tipo Q6_0, no Q6_K estándar) |
| Q4_0_ROCMFP4 | 3,1 GB | 19,4 | 0,783 | 0,177 | ROCmFP4 4 bits |
| Q4_0_ROCMFP4_FAST | 2,9 GB | 20,2 | 0,794 | 0,175 | 4 bits, una escala por bloque (layout rápido) |
| Q4_0_ROCMI4 | 2,9 GB | 19,6 | 0,777 | 0,188 | Enteros de 4 bits con signo y escala UE4M3 |
| Q3_0_ROCMFPX | 2,5 GB | 17,6 | 0,693 | 0,280 | ROCmFP3 3 bits (preview), pérdida visible |
| Q8_0 (ggml estándar, referencia) | 5,6 GB | 34,6 | 0,984 | 0,011 | Solo baseline |
| Q4_K (ggml estándar, referencia) | 3,1 GB | 20,7 | 0,816 | 0,154 | Solo baseline |
| Q4_0 (ggml estándar, referencia) | 3,1 GB | 19,1 | 0,787 | 0,171 | Solo baseline |

El propio autor reconoce que, en este modelo, Q8_0_ROCMFPX queda por debajo del Q8_0 estándar de tamaño similar, y Q4_0_ROCMFP4 por debajo del Q4_K estándar. No se han publicado mediciones de velocidad en AMD.

## Requisitos de hardware

- VRAM estimada para el transformer: entre 2,5 GB (Q3_0) y 5,5 GB (Q8_0) para los pesos, más el encoder de texto (Qwen3-VL-4B-Instruct en Q8_0, varios GB) y el VAE. En la práctica, un despliegue completo requiere bastante más que el tamaño del GGUF del transformer.
- GPU recomendadas: el propósito del formato es ROCm en GPUs AMD; el autor indica que los archivos no se han probado en hardware AMD. En NVIDIA se pueden cargar expandiendo los pesos a F32, pero los kernels nativos del fork son incorrectos en esa plataforma.
- GPU de consumo: las variantes de 2,5–3,1 GB caben en GPUs de consumo con 8 GB o más, siempre que se sume el encoder y el VAE; las de 5,5 GB requieren al menos 12 GB en total para el pipeline.
- Opciones de despliegue: `stable-diffusion.cpp` compilado contra el fork ROCmFPX de ggml (commit `fb08d7c`) con el parche incluido, sobre `sd.cpp` en `b13a482`. ComfyUI-GGUF y otros runners no reconocen estos tipos.
- Latencia y throughput: no disponibles; el autor señala explícitamente que la velocidad de los formatos ROCmFPX en modelos de imagen sobre AMD no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FLUX.3 Image Klein ROCmFPX (esta ficha) | 5.550 M (transformer) | 1024×1024 en el ejemplo | flux-kommunity-license | GGUF en HF, requiere fork | Cuantizaciones ROCmFPX/FP4/I4 |
| FLUX.3 Image Klein BF16 (original) | 5.550 M (11,1 GB BF16) | 1024×1024 | flux-kommunity-license | Pesos originales en HF | Referencia de calidad; PSNR 42,3 frente a si mismo en F32 |
| Cuantizaciones ggml estándar de FLUX.3 Klein (Q8_0, Q4_K, Q4_0) | 5.550 M | 1024×1024 | flux-kommunity-license | GGUF estándar | Compatibles con sd.cpp y ComfyUI-GGUF; mejor fidelidad que ROCmFPX en este modelo según el autor |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Black Forest Labs; el autor lo indica expresamente.
- Licencia flux-kommunity-license: uso no comercial. Cualquier despliegue comercial requiere revisar LICENSE.md y NOTICE.md del repositorio y, en su caso, negociar con el titular de los derechos del modelo base.
- Requiere un fork específico de ggml y un parche de 29 líneas; no funciona con `stable-diffusion.cpp` estándar, ComfyUI-GGUF ni otros runners convencionales.
- Los archivos no se han probado en hardware AMD, que es precisamente el objetivo declarado del formato; el comportamiento de los kernels nativos en ROCm es incierto.
- Los kernels nativos del fork son incorrectos en NVIDIA; las mediciones de calidad se hicieron expandiendo pesos a F32, no con los kernels del formato.
- Calidad inferior a las cuantizaciones ggml estándar de tamaño comparable en este modelo concreto (Q8_0_ROCMFPX frente a Q8_0; Q4_0_ROCMFP4 frente a Q4_K).
- La cuantización a 3 bits (Q3_0) presenta pérdida de calidad visible (LPIPS 0,280) y la variante Q2_0 no se publica porque las imágenes dejan de seguir la referencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base y de su dataset de entrenamiento, del que no se aportan detalles.
- El pipeline completo exige encoder de texto y VAE adicionales, con su propio consumo de VRAM y requisitos de versiones.
- El repositorio tiene 312 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flux-3-image-klein-ROCmFPX
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Fork ROCmFPX de ggml: https://github.com/charlie12345/ROCmFPX
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Encoder de texto Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
