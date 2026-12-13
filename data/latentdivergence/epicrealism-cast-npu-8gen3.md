# latentdivergence/epicrealism-cast-npu-8gen3

## Resumen

epicrealism-cast-npu-8gen3 es una compilación del modelo de difusión epiCRealism (un fine-tune de Stable Diffusion 1.5 orientado a fotorrealismo) combinado con IP-Adapter Plus Face para SD 1.5 y el codificador de imagen OpenCLIP ViT-H/14. Lo publica el usuario latentdivergence como un paquete listo para ejecutarse en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Gen 3 (SM8650, Hexagon v75), dentro de la aplicación Android Latent Studio. Su función concreta es mantener hasta tres rostros de personajes consistentes entre distintas imágenes generadas, mediante tres ranuras de identidad con máscaras espaciales independientes.

El modelo no introduce ningún entrenamiento nuevo: los pesos proceden de epiCRealism (UNet, VAE y codificador de texto CLIP ViT-L/14), del adaptador de caras de Tencent AI Lab y del codificador visual de LAION. El trabajo del autor consiste en exportar a ONNX, reescribir la atención cruzada del UNet para aceptar tres identidades y compilar cada subgrafo con Qualcomm AI Hub Workbench a formato QNN ONNX con contexto binario específico para el chip.

Es relevante porque demuestra un flujo completo de despliegue de difusión en NPU móvil: cada `model.onnx` es un envoltorio EPContext y su `model.bin` asociado es el binario de contexto QNN. El repositorio ocupa 3,6 GB y está pensado exclusivamente para ese SoC, por lo que no es un modelo de propósito general sino un artefacto de despliegue empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP ViT-L/14 text encoder) con IP-Adapter Plus Face; compilado a QNN ONNX para NPU Hexagon |
| Parametros totales | no disponible (pesos del pipeline SD 1.5, tamano de repo 3,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image); tokenizer CLIP con limite estandar de 77 tokens |
| Tipos de cuantizacion | no disponible (compilado a QNN; el autor no detalla precision por subgrafo) |
| Idiomas soportados | no disponible (el prompt text se procesa con el tokenizer CLIP de SD 1.5, predominantemente ingles) |
| Licencia | CreativeML OpenRAIL-M, con componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP ViT-H/14) |
| Formato de pesos | ONNX (envoltorio EPContext) + binarios de contexto QNN (`model.bin`) + tokenizer CLIP en JSON |

## Arquitectura y entrenamiento

La base es Stable Diffusion 1.5: UNet con atención cruzada, VAE y codificador de texto CLIP ViT-L/14, sobre el fine-tune epiCRealism de epinikion. Sobre el UNet se integra IP-Adapter Plus Face, que inyecta embeddings de identidad facial en la atención cruzada. La modificación clave del autor es reescribir esa atención para aceptar tres ranuras de identidad simultáneas, con entradas `ip_emb` de forma [1,3,16,768] e `ip_mask` de forma [1,3,64,64], de modo que cada personaje puede enmascararse espacialmente. El codificador de imagen y la proyección del IP-Adapter se exportan juntos como un único encoder con salida [1,16,768], usando OpenCLIP ViT-H/14 como extractor visual.

No hubo reentrenamiento, fine-tuning ni merging. El proceso es puramente de exportación y compilación: exportación de PyTorch a ONNX y compilación con Qualcomm AI Hub Workbench (versión aihub-2026.12.03.0, registrada en cada `model.onnx`) a QNN ONNX precompilado. Cada `model.onnx` es un envoltorio EPContext y el `model.bin` correspondiente contiene el contexto QNN para Hexagon v75 (archivo `htp_arch.txt` = 75, `soc_model.txt` = 57). No se incluye ninguna biblioteca de runtime de Qualcomm en el repositorio.

## Capacidades

- Generación de imágenes text-to-image con estética fotorrealista, heredada de epiCRealism.
- Consistencia de identidad facial para hasta tres personajes mediante IP-Adapter Plus Face con tres ranuras y máscaras espaciales.
- Control regional: cada identidad puede restringirse a una zona de la imagen mediante `ip_mask`.
- Extracción de embeddings de identidad a partir de imágenes de referencia con OpenCLIP ViT-H/14.
- Ejecución en dispositivo en la NPU Hexagon del Snapdragon 8 Gen 3, sin dependencia de servidores.
- Integración con la app Android Latent Studio mediante archivos de configuración de una línea (`kind.txt`, `htp_arch.txt`, `soc_model.txt`, `category.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni entrada de audio; es un pipeline de difusión puro.

## Casos de uso

- Retratos consistentes de personajes en apps móviles: el modelo permite generar varias imágenes del mismo personaje manteniendo el rostro gracias a las tres ranuras de identidad del IP-Adapter, con la inferencia ejecutada en la NPU del teléfono.
- Creación de avatares y ficción serializada: un usuario puede fijar hasta tres personajes y producir escenas donde cada uno aparece con su identidad y en la región de imagen asignada por la máscara.
- Ilustración de narrativa visual en dispositivo: escritores o dibujantes pueden generar viñetas con personajes recurrentes sin subir material sensible a la nube, ya que todo se ejecuta localmente en el Snapdragon 8 Gen 3.
- Generación de imágenes para apps de edición fotográfica: el pipeline permite combinar un prompt de escena con referencias faciales del usuario para producir retratos estilizados de forma privada.
- Prototipado de experiencias de IA generativa en Android: desarrolladores pueden validar flujos de difusión en NPU usando este paquete como referencia de compilación QNN y estructura de archivos.
- Demostración de inferencia privada: al no requerir servidor, encaja en escenarios donde la imagen de referencia facial no debe salir del dispositivo, como aplicaciones de salud o documentación personal.
- Investigación sobre IP-Adapter regional: las entradas `ip_emb` e `ip_mask` documentadas permiten experimentar con enmascaramiento espacial de identidades en un entorno de despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), latencia ni throughput en el Snapdragon 8 Gen 3.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon v75 del Snapdragon 8 Gen 3 (SM8650); los binarios QNN están compilados específicamente para `htp_arch` 75 y `soc_model` 57.
- No es ejecutable en GPU de escritorio, A100, H100 ni RTX 4090: los binarios de contexto QNN no son portables a otro hardware.
- No cabe en consumer GPU por diseño; el artefacto está atado a la NPU móvil.
- Despliegue: aplicación Android Latent Studio, que lee `kind.txt`, `htp_arch.txt`, `soc_model.txt` y `category.txt`; requiere el runtime QNN del dispositivo, que no se distribuye en el repositorio.
- El repositorio ocupa 3,6 GB, por lo que el almacenamiento del dispositivo debe acomodar los binarios de contexto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Identidad facial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| epicrealism-cast-npu-8gen3 | SD 1.5 (epiCRealism) | no disponible | 77 tokens CLIP | IP-Adapter Plus Face, 3 ranuras | CreativeML OpenRAIL-M + Apache-2.0 + MIT | Solo Snapdragon 8 Gen 3 |
| emilianJR/epiCRealism | SD 1.5 | no disponible | 77 tokens CLIP | No nativa | CreativeML OpenRAIL-M | PyTorch/diffusers, multiplataforma |
| h94/IP-Adapter (Plus Face) | SD 1.5 | no disponible | 77 tokens CLIP | Una identidad por adaptador | Apache-2.0 | PyTorch, multiplataforma |
| latentdivergence/dreamshaper-8-int8-onnx | SD 1.5 (DreamShaper 8) | no disponible | 77 tokens CLIP | No | CreativeML OpenRAIL-M | ONNX int8, orientado a despliegue |

La diferencia principal frente a los originales es el empaquetado QNN para NPU móvil y la extensión a tres identidades; frente a otros paquetes ONNX del mismo autor, este está atado al silicio y no es portable.

## Limitaciones y advertencias

- Atado al hardware: los binarios QNN solo funcionan en Snapdragon 8 Gen 3; no hay versión para otras NPU, GPU ni CPU.
- Sin datos de calidad ni latencia: no hay benchmarks que permitan estimar el rendimiento real en el dispositivo.
- Idiomas: el tokenizer CLIP de SD 1.5 está orientado al inglés; el rendimiento con prompts en castellano no está documentado.
- Riesgo de alucinación visual y artefactos propios de SD 1.5, especialmente en manos, texto y escenas complejas.
- Sesgos: al derivar de epiCRealism y de los datos de entrenamiento de Stable Diffusion 1.5, puede reproducir sesgos demográficos y estéticos; no se documentan mitigaciones.
- Restricciones de licencia: CreativeML OpenRAIL-M impone restricciones de uso (no dañar a menores, no difundir desinformación verificable, no generar información personal identificable dañina, no difamar, no usar para decisiones automatizadas perjudiciales) que deben transmitirse a cualquier redistribución; los componentes Apache-2.0 y MIT conservan sus avisos.
- Uso comercial: permitido bajo OpenRAIL-M con las restricciones de uso adjuntas, pero la licencia no es OSI y exige propagar las condiciones.
- Dependencia de la app: sin Latent Studio y el runtime QNN del dispositivo, los archivos no son utilizables.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/epicrealism-cast-npu-8gen3
- Modelo base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- epiCRealism en Civitai: https://civitai.com/models/25694/epicrealism
- IP-Adapter (Tencent AI Lab): https://huggingface.co/h94/IP-Adapter
- OpenCLIP ViT-H/14 (LAION): https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- VAE encoder de referencia: https://huggingface.co/latentdivergence/dreamshaper-8-int8-onnx
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT: https://opensource.org/license/mit
