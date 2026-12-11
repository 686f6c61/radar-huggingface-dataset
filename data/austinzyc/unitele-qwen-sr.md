# AustinZYC/UniTele-Qwen-SR

## Resumen

UniTele-Qwen-SR es un adaptador LoRA de superresolución para telefoto, publicado por AustinZYC como parte del trabajo de investigación UniTele (arXiv:2610.39617). No se trata de un modelo completo, sino de un adaptador de bajo rango (450,2 MiB en safetensors) que se aplica sobre el bloque DiT del modelo base Qwen-Image-Edit-2511, un modelo de edición de imagen de gran tamaño. Su función es restaurar y ampliar imágenes tomadas con el teleobjetivo de tres smartphones concretos: Huawei, iPhone 17 Pro Max y vivo X300 Ultra.

El adaptador aborda un problema específico de la fotografía móvil: las degradaciones del teleobjetivo (ruido, pérdida de detalle, artefactos) varían según el dispositivo. UniTele propone aprender degradaciones condicionadas por dispositivo para unificar la restauración en un único adaptador que se adapta a cada teléfono mediante un parámetro de entrada. El repositorio solo distribuye los pesos del adaptador, no el backbone Qwen, los generadores de degradación ni las imágenes de benchmark.

Es relevante para desarrolladores que trabajen en pipelines de restauración de imagen móvil y quieran integrar un componente de superresolución generativa sobre una base difusa ya existente, sin reentrenar el modelo completo. El repo tiene 0 descargas y 2 likes en el momento de la consulta, y una licencia Apache-2.0 que cubre únicamente el adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre el bloque DiT de Qwen-Image-Edit-2511 (modelo de difusión para edición de imagen) |
| Parámetros totales | no disponible (el adaptador pesa 450,2 MiB en safetensors; el backbone no se distribuye aquí) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución de salida 1024x768 o 768x1024) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (solo el adaptador; el modelo base conserva su propia licencia) |
| Formato de pesos | safetensors (unitele.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado al DiT (Diffusion Transformer) de Qwen-Image-Edit-2511. Qwen-Image-Edit-2511 es un modelo de difusión para edición de imagen condicionada por texto e imagen; el LoRA modifica sus pesos para especializarlo en restauración de telefoto. El pipeline de inferencia usa DiffSynth-Studio y un script `infer.py` que acepta el tipo de teléfono como parámetro (`huawei`, `iphone`, `vivo`), lo que sugiere que el adaptador incorpora condicionamiento por dispositivo dentro de un único conjunto de pesos.

El entrenamiento combinó capturas reales alineadas de los tres teléfonos con pares sintéticos generados a partir de 500 imágenes digitales externas adicionales. No se especifican en la información disponible el número de pasos, el tamaño del dataset real, la composición exacta ni si hubo etapas de RLHF o DPO (poco habituales en restauración de imagen). La innovación declarada es el aprendizaje de degradaciones condicionadas por dispositivo para unificar la superresolución de telefoto en un solo adaptador. La configuración de inferencia del estudio usa 40 pasos, CFG 4.0, semilla 123 y lienzo orientado a 1024x768 o 768x1024.

## Capacidades

- Superresolución de imágenes de telefoto para Huawei, iPhone 17 Pro Max y vivo X300 Ultra.
- Restauración de imagen: reducción de ruido y recuperación de detalle en capturas degradadas.
- Condicionamiento por dispositivo mediante el parámetro `--phone` en la inferencia.
- Inferencia orientada: soporta lienzos horizontales (1024x768) y verticales (768x1024).
- Ejecución en GPU CUDA y en NPU Ascend con el stack PyTorch NPU correspondiente.
- Carga de adaptador local mediante `--lora-path` para evitar descargas en tiempo de inferencia.
- No soporta tool calling, agentes, texto ni otras modalidades: es exclusivamente image-to-image.

## Casos de uso

- Restauración de fotos de telefoto en apps de galería: el adaptador se aplica sobre capturas de iPhone 17 Pro Max, Huawei o vivo X300 Ultra para recuperar detalle perdido, usando el parámetro de dispositivo para seleccionar el condicionamiento adecuado.
- Procesamiento por lotes en servicios de impresión o revelado digital: se puede integrar en un pipeline que detecte el modelo de teléfono en los metadatos EXIF y aplique el condicionamiento correspondiente antes de la ampliación.
- Mejora de imágenes para redes sociales o prensa: restauración de recortes de teleobjetivo antes de publicación, con lienzo 1024x768 o 768x1024 para mantener la orientación original.
- Investigación en restauración de imagen: el adaptador sirve como componente reproducible para comparar estrategias de degradación condicionada por dispositivo, cargándolo con `--lora-path` sobre el backbone Qwen.
- Despliegue en infraestructura Ascend: el soporte `--device npu` permite integrarlo en entornos con NPU en lugar de GPU CUDA.
- Prototipado de pipelines de superresolución generativa: al ser un LoRA sobre un modelo base público, permite experimentar con distintos backbones o combinarlo con otros adaptadores sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en un benchmark controlado de capturas con tres teléfonos, pero no incluye métricas numéricas (PSNR, SSIM, LPIPS u otras) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card indica que se necesita una máquina con memoria suficiente para el backbone Qwen-Image-Edit-2511, que no se distribuye en este repo.
- GPU recomendadas: no disponibles en la información proporcionada; el ejemplo usa `--device cuda`.
- NPU: soporte para Ascend con el stack PyTorch NPU correspondiente (`--device npu`).
- ¿Cabe en GPU consumer? No disponible; depende del backbone Qwen-Image-Edit-2511, no del adaptador (450,2 MiB).
- Opciones de despliegue: DiffSynth-Studio (usado en `infer.py`), con dependencias en `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de referencia usa 40 pasos de inferencia con CFG 4.0.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de superresolución de telefoto condicionada por dispositivo ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo se distribuye el adaptador LoRA; es imprescindible descargar por separado el backbone Qwen-Image-Edit-2511, sujeto a su propia licencia.
- El repositorio no contiene los generadores de degradación ni las imágenes del benchmark, por lo que la reproducibilidad completa del estudio no está garantizada solo con estos pesos.
- Como todo sistema de superresolución generativa, puede alterar o inventar texturas ambiguas; la nitidez aparente no debe tomarse como prueba de que el detalle coincide con la escena fotografiada.
- El adaptador está entrenado solo para tres dispositivos (Huawei, iPhone 17 Pro Max, vivo X300 Ultra); su comportamiento en otros teléfonos no está documentado.
- No hay información sobre sesgos, idiomas ni cuantizaciones disponibles.
- Licencia Apache-2.0 para el adaptador, pero el uso comercial del conjunto depende también de la licencia del modelo base Qwen.
- Sin descargas registradas y con solo 2 likes, no hay evidencia de comunidad ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AustinZYC/UniTele-Qwen-SR
- Paper (arXiv): https://arxiv.org/abs/2610.39617
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
