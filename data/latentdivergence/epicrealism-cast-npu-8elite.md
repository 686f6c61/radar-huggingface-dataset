# latentdivergence/epicrealism-cast-npu-8elite

## Resumen

epicrealism-cast-npu-8elite es una compilación del modelo de difusión epiCRealism (un ajuste fino de Stable Diffusion 1.5 orientado a fotorrealismo) junto con IP-Adapter Plus Face para SD 1.5 y el codificador de imágenes OpenCLIP ViT-H/14. Lo publica el usuario latentdivergence y está empaquetado específicamente para ejecutarse en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite (SM8750, Hexagon v79), dentro de la aplicación Android Latent Studio. No es un modelo nuevo: es el mismo conjunto de pesos exportado de PyTorch a ONNX y precompilado con Qualcomm AI Hub Workbench a binarios de contexto QNN.

El objetivo es la generación de imágenes texto-a-imagen en el dispositivo, con la particularidad de que el UNet ha sido reescrito para aceptar tres ranuras de identidad simultáneas, cada una con su propia máscara espacial. Esto permite mantener hasta tres rostros de personajes consistentes a lo largo de varias imágenes, una funcionalidad típica de los flujos con IP-Adapter que aquí se traslada a inferencia local en un teléfono.

Su relevancia es de nicho pero concreta: demuestra que una pipeline completa de SD 1.5 con IP-Adapter facial puede compilarse a la NPU de un móvil de gama alta, evitando la nube. La licencia es CreativeML OpenRAIL-M con componentes Apache-2.0 y MIT, lo que impone restricciones de uso basadas en el contenido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP ViT-L/14 text encoder) con IP-Adapter Plus Face y OpenCLIP ViT-H/14 como image encoder; compilado a QNN ONNX |
| Parámetros totales | no disponible (repo de 3,6 GB; pesos en formato compilado, no se indica recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantización | no disponible (compilación QNN de precisión no especificada en la model card) |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizer CLIP de SD 1.5, orientado a inglés) |
| Licencia | CreativeML OpenRAIL-M, con componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP ViT-H/14) |
| Formato de pesos | ONNX (EPContext wrapper) + binarios de contexto QNN (`model.bin`); tokenizer CLIP en JSON |

## Arquitectura y entrenamiento

La base es epiCRealism, un ajuste fino de Stable Diffusion 1.5 (UNet, VAE y codificador de texto CLIP ViT-L/14). Sobre el UNet se integran los pesos de IP-Adapter Plus Face: la atención cruzada del UNet fue reescrita para aceptar tres ranuras de identidad, con entradas `ip_emb` de forma [1,3,16,768] e `ip_mask` de forma [1,3,64,64]. El codificador de imágenes OpenCLIP ViT-H/14 y la proyección (resampler) del IP-Adapter se exportaron juntos como un único image encoder con salida [1,16,768].

No hubo reentrenamiento, ajuste fino ni mezcla de pesos: el autor indica explícitamente que solo se realizó exportación de PyTorch a ONNX y compilación. El text encoder, el image encoder, el UNet y el decodificador VAE se compilaron con Qualcomm AI Hub Workbench (versión `aihub-2026.12.03.0`, registrada en cada `model.onnx`) a QNN ONNX precompilado, donde cada `model.onnx` es un pequeño wrapper EPContext y el `model.bin` asociado es el binario de contexto QNN para el chip objetivo. El VAE encoder se incluye como ONNX plano y es idéntico byte a byte al de `latentdivergence/dreamshaper-8-int8-onnx`. El repositorio no incluye ninguna biblioteca de runtime de Qualcomm.

## Capacidades

- Generación de imágenes texto-a-imagen con estética fotorrealista (herencia de epiCRealism).
- Consistencia facial de hasta tres personajes simultáneos mediante IP-Adapter Plus Face con ranuras de identidad y máscaras espaciales independientes.
- Codificación de imágenes de referencia con OpenCLIP ViT-H/14 para condicionar la generación.
- Inferencia local en la NPU Hexagon del Snapdragon 8 Elite, sin conexión a servicios en la nube.
- Integración en la aplicación Android Latent Studio mediante ficheros de configuración (`kind.txt`, `htp_arch.txt`, `soc_model.txt`, `category.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de audio: es un modelo puramente generativo de imagen.
- Capacidad multilingüe limitada por el tokenizer CLIP de SD 1.5, orientado a inglés.

## Casos de uso

- Retratos de personajes consistentes en apps móviles: el modelo permite generar varias imágenes del mismo personaje manteniendo el rostro gracias a las tres ranuras de identidad del IP-Adapter, todo en el dispositivo.
- Ilustración de ficción serializada: escritores o creadores pueden mantener el aspecto de hasta tres protagonistas a lo largo de capítulos sin depender de la nube.
- Generación de avatares y perfiles: a partir de una foto de referencia, producir variaciones fotorrealistas de retrato con la NPU del teléfono.
- Prototipado de arte conceptual en movilidad: diseñadores que trabajan en campo pueden iterar prompts y referencias sin conexión.
- Aplicaciones de privacidad estricta: al ejecutarse localmente, las imágenes de referencia (rostros) no salen del dispositivo, lo que encaja con casos donde no se permite enviar datos biométricos a servidores.
- Demostraciones técnicas de inferencia en NPU: sirve para evaluar el rendimiento de SD 1.5 con IP-Adapter compilado en Hexagon v79 dentro de pipelines Android.
- Fines educativos: estudio de la exportación ONNX y compilación QNN de una pipeline de difusión completa con adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon 8 Elite (SM8750), NPU Hexagon v79 (`htp_arch.txt` = 79, `soc_model.txt` = 69).
- No está pensado para GPU de escritorio ni para ejecución en CPU: los binarios son contextos QNN específicos del chip.
- VRAM estimada: no disponible; el despliegue es en memoria del SoC móvil, no en VRAM de GPU.
- GPU recomendadas: no aplica (compilación exclusiva para NPU Hexagon).
- ¿Cabe en GPU consumer? No, en el sentido de que el artefacto no es portable a CUDA; requiere el runtime QNN y el hardware objetivo.
- Opciones de despliegue: aplicación Android Latent Studio con runtime QNN de Qualcomm; no se contemplan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Contexto / resolución | Adaptador facial | Licencia | Despliegue |
|---|---|---|---|---|---|
| epicrealism-cast-npu-8elite | SD 1.5 (epiCRealism) | 512x512 (SD 1.5) | IP-Adapter Plus Face, 3 ranuras | CreativeML OpenRAIL-M + Apache-2.0/MIT | NPU Hexagon Snapdragon 8 Elite |
| epiCRealism (original) | SD 1.5 | 512x512 | No incluido | CreativeML OpenRAIL-M | PyTorch/diffusers en GPU |
| SD 1.5 + IP-Adapter Plus Face (h94) | SD 1.5 | 512x512 | IP-Adapter Plus Face, 1 ranura estándar | CreativeML OpenRAIL-M + Apache-2.0 | PyTorch/diffusers en GPU |

La diferencia clave frente a los originales no es de calidad sino de empaquetado: el modelo aquí descrito está precompilado para un SoC concreto y añade la variante regional de tres identidades, mientras que los upstream se ejecutan en GPU con PyTorch.

## Limitaciones y advertencias

- Es un artefacto específico de hardware: solo funciona en Snapdragon 8 Elite con el runtime QNN adecuado; no es portable a otras GPU o NPU.
- Sin reentrenamiento: hereda los sesgos de epiCRealism y de Stable Diffusion 1.5, incluidos sesgos de representación en rostros y estética.
- Riesgo de alucinación visual y artefactos propios de SD 1.5, especialmente en manos, texto y composiciones complejas.
- Resolución nativa de 512x512; no se documentan mejoras de resolución.
- El prompt se procesa con el tokenizer CLIP de SD 1.5, con soporte limitado fuera del inglés.
- Licencia CreativeML OpenRAIL-M: las restricciones de uso del anexo A se aplican y deben transmitirse a terceros; prohíbe usos como generación de información falsa verificable, datos personales identificables con fin de daño, difamación o acoso, entre otros.
- Los componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP) conservan sus propias licencias y avisos.
- El uso de rostros de referencia plantea consideraciones de consentimiento y privacidad biométrica, aunque la inferencia sea local.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni métricas de calidad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/epicrealism-cast-npu-8elite
- Modelo base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- epiCRealism en Civitai: https://civitai.com/models/25694/epicrealism
- IP-Adapter (h94): https://huggingface.co/h94/IP-Adapter
- OpenCLIP ViT-H/14 (LAION): https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32-b79K
- Repositorio relacionado dreamshaper-8-int8-onnx: https://huggingface.co/latentdivergence/dreamshaper-8-int8-onnx
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT: https://opensource.org/license/mit
