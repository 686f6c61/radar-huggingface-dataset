# latentdivergence/epicrealism-cast-npu-8gen2

## Resumen

epicrealism-cast-npu-8gen2 es una compilación precompilada de epiCRealism, un fine-tune de Stable Diffusion 1.5 orientado a fotorrealismo, combinado con IP-Adapter Plus Face (SD 1.5) y el codificador de imagen OpenCLIP ViT-H/14. Lo desarrolla el usuario latentdivergence y su objetivo es la inferencia totalmente local en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Gen 2 (SM8550, Hexagon v73), dentro de la aplicación Android Latent Studio. La particularidad principal es que permite mantener hasta tres rostros de personajes consistentes entre imágenes mediante tres ranuras de identidad con máscaras espaciales independientes.

El paquete no contiene pesos en formato PyTorch ni safetensors: todos los componentes (UNet, codificador de texto CLIP ViT-L/14, codificador de imagen y decodificador VAE) se han exportado a ONNX y compilado con Qualcomm AI Hub Workbench a QNN ONNX precompilado, donde cada `model.onnx` es un envoltorio EPContext y el `model.bin` asociado es el binario de contexto QNN específico para el chip. No hay reentrenamiento, fine-tuning ni merging: es puramente una conversión y compilación de artefactos existentes.

Es relevante porque demuestra un flujo de despliegue de difusión texto-a-imagen con control de identidad sobre hardware móvil de gama alta, sin GPU dedicada ni servicios en la nube, y documenta con precisión la cadena de licencias de cada componente (OpenRAIL-M para el modelo base, Apache-2.0 para IP-Adapter, MIT para OpenCLIP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP ViT-L/14 texto) con IP-Adapter Plus Face; compilado a QNN ONNX |
| Parametros totales | no disponible (repo de 3,6 GB; SD 1.5 UNet ~860 M, VAE ~83 M, text encoder ~123 M, image encoder ViT-H/14 ~632 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen; tokenizer CLIP con limite de 77 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el formato es QNN ONNX precompilado para Hexagon v73 |
| Idiomas soportados | no disponible (prompts en ingles por herencia de CLIP) |
| Licencia | CreativeML OpenRAIL-M con componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP ViT-H/14) |
| Formato de pesos | ONNX (EPContext) + binarios QNN (`model.bin`) por componente; tokenizer en JSON |
| Hardware objetivo | Snapdragon 8 Gen 2 (SM8550), Hexagon v73, `htp_arch.txt`=73, `soc_model.txt`=43 |
| Tamano del repo | 3,6 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

La base es epiCRealism, un fine-tune de Stable Diffusion 1.5 (UNet, VAE y codificador de texto CLIP ViT-L/14) creado por epinikion y distribuido por emilianJR. Sobre esa base se integra IP-Adapter Plus Face para SD 1.5, de Tencent AI Lab, que aporta condicionamiento por imagen de referencia a traves de un proyector (resampler) y pesos de atención cruzada adicionales. El codificador de imagen es OpenCLIP ViT-H/14 de LAION, exportado junto con la proyección del IP-Adapter como un único grafo cuya salida es un tensor [1,16,768].

La modificación técnica clave respecto al IP-Adapter estándar es la reescritura de la atención cruzada del UNet para aceptar tres ranuras de identidad simultáneas, cada una con su propia máscara espacial: las entradas del UNet son `ip_emb` [1,3,16,768] e `ip_mask` [1,3,64,64]. Esto permite asignar cada rostro de referencia a una región concreta de la imagen. La exportación se hizo de PyTorch a ONNX y despues se compiló con Qualcomm AI Hub Workbench (versión aihub-2026.12.03.0) a QNN ONNX para la NPU Hexagon. No hubo entrenamiento adicional: el modelo no incorpora datos de entrenamiento propios ni RLHF/DPO; hereda el comportamiento del fine-tune original.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas a partir de prompts, con calidad heredada de epiCRealism (SD 1.5).
- Control de identidad facial mediante IP-Adapter Plus Face con hasta tres personajes simultaneos.
- Enmascaramiento espacial por ranura de identidad (`ip_mask`), lo que permite ubicar cada rostro en una zona de la composicion.
- Consistencia de personajes entre multiples imagenes, orientada a ilustracion narrativa, cómic o retrato.
- Inferencia totalmente local en la NPU Hexagon del Snapdragon 8 Gen 2, sin conexion a servicios externos.
- Integracion en la aplicacion Android Latent Studio mediante ficheros de configuracion de una linea (`kind.txt`, `htp_arch.txt`, `soc_model.txt`, `category.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de lenguaje: es exclusivamente un modelo de difusion.

## Casos de uso

- Retrato de personajes consistentes en apps moviles: el modelo permite fijar hasta tres rostros de referencia y generar variaciones del mismo personaje en distintas escenas, gracias a las tres ranuras de identidad con mascara espacial.
- Ilustracion narrativa y comic en dispositivo: un autor puede mantener el diseno de varios personajes a lo largo de una serie de viñetas sin salir del telefono, usando la NPU para evitar latencia de red.
- Generacion de avatares y retratos personalizados: a partir de una foto de referencia, IP-Adapter Plus Face condiciona la salida para preservar rasgos faciales, util en apps de perfil o redes sociales.
- Prototipado de concept art offline: fotógrafos, disenadores o ilustradores pueden iterar en campo, sin cobertura, aprovechando que todo el pipeline corre en el Snapdragon 8 Gen 2.
- Demos y pruebas de concepto de IA on-device: sirve como referencia tecnica para evaluar el rendimiento de difusion SD 1.5 sobre Hexagon v73 y para comparar con alternativas en CPU/GPU movil.
- Ficción interactiva y juegos con retratos: el control multi-identidad permite generar retratos de personajes coherentes dentro de una app de novela visual o RPG, manteniendo la estetica fotorrealista de epiCRealism.
- Investigacion en compilacion QNN: el repo documenta el flujo AI Hub Workbench a EPContext y sirve para estudiar la portabilidad de difusion a NPUs moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo unico: Snapdragon 8 Gen 2 (SM8550) con NPU Hexagon v73. Los binarios QNN estan compilados para `htp_arch` 73 y `soc_model` 43, por lo que no son portables a otros SoC sin recompilar.
- VRAM/almacenamiento: el repo ocupa 3,6 GB; el consumo de memoria en dispositivo no esta documentado, pero al ejecutarse sobre NPU depende de la memoria compartida del SoC y del runtime QNN, no de VRAM dedicada.
- GPU: no aplica; no se incluye runtime Qualcomm en el repositorio ni se documenta ejecucion en GPU/CPU.
- No cabe en GPU de consumidor en el sentido habitual: no hay pesos en safetensors/GGUF para llama.cpp, Ollama, vLLM ni TGI; solo ONNX/QNN para Hexagon.
- Opciones de despliegue: aplicacion Android Latent Studio con los ficheros `kind.txt`, `htp_arch.txt`, `soc_model.txt` y `category.txt`; el ONNX plano del VAE encoder (`vae_encoder/model.onnx`) podria ejecutarse con un runtime ONNX generico, pero el resto requiere QNN.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| epicrealism-cast-npu-8gen2 | SD 1.5 + IP-Adapter Plus Face | no disponible (repo 3,6 GB) | no aplica | ONNX + QNN | OpenRAIL-M + Apache-2.0 + MIT | Hugging Face, compilado solo para Snapdragon 8 Gen 2 |
| epiCRealism (emilianJR) | SD 1.5 | ~1,1 GB UNet+VAE+CLIP | no aplica | safetensors/diffusers | CreativeML OpenRAIL-M | Hugging Face, multiplataforma |
| dreamshaper-8-int8-onnx (latentdivergence) | SD 1.5 | no disponible | no aplica | ONNX int8 | CreativeML OpenRAIL-M | Hugging Face, orientado a ONNX |
| IP-Adapter Plus Face (h94) | adaptador para SD 1.5 | no disponible | no aplica | bin/safetensors | Apache-2.0 | Hugging Face, requiere modelo base SD 1.5 |

## Limitaciones y advertencias

- Portabilidad nula: los binarios QNN estan compilados para Hexagon v73 y SoC 43 (Snapdragon 8 Gen 2); en cualquier otro chip hay que recompilar con Qualcomm AI Hub Workbench.
- No hay pesos en safetensors ni GGUF, por lo que no se puede usar con diffusers, ComfyUI, Automatic1111, llama.cpp ni vLLM directamente.
- Licencia CreativeML OpenRAIL-M con restricciones de uso (Attachment A): prohibido uso ilegal, explotacion de menores, desinformacion verificable, difusion de datos personales identificables, difamacion y decisiones automatizadas lesivas. Estas restricciones deben transmitirse a terceros.
- Los componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP) conservan sus propias licencias y avisos; el conjunto se distribuye como OpenRAIL-M.
- Riesgo de alucinacion visual y artefactos propios de SD 1.5: manos, texto en imagen y composiciones complejas pueden fallar.
- Sesgos heredados del dataset de entrenamiento de Stable Diffusion 1.5 y del fine-tune epiCRealism, no evaluados en esta ficha.
- El control de identidad facial con IP-Adapter Plus Face puede generar imagenes de personas reales; su uso para suplantacion o generacion de contenido no consentido esta restringido por la licencia y por normativa aplicable.
- Limite de 77 tokens del tokenizer CLIP para el prompt de texto.
- Sin datos publicados de latencia, consumo energetico ni calidad medida en dispositivo.
- El repositorio no incluye runtime Qualcomm; el usuario debe disponer de la app Latent Studio y del entorno QNN adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/latentdivergence/epicrealism-cast-npu-8gen2
- Modelo base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- epiCRealism en Civitai: https://civitai.com/models/25694/epicrealism
- IP-Adapter (h94): https://huggingface.co/h94/IP-Adapter
- OpenCLIP ViT-H/14 (LAION): https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- VAE encoder de referencia: https://huggingface.co/latentdivergence/dreamshaper-8-int8-onnx
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT: https://opensource.org/license/mit
