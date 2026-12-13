# latentdivergence/epicrealism-cast-npu-8elitegen5

## Resumen

epicrealism-cast-npu-8elitegen5 es un build compilado de epiCRealism, un fine-tune de Stable Diffusion 1.5 orientado a fotorrealismo, combinado con IP-Adapter Plus Face (SD 1.5) y el codificador de imagen OpenCLIP ViT-H/14. Lo desarrolla el usuario latentdivergence y su proposito es ejecutar generacion texto-a-imagen con consistencia facial de hasta tres personajes directamente en la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), dentro de la aplicacion Android Latent Studio. No es un modelo de lenguaje: es un pipeline de difusion compilado para inferencia en dispositivo.

El interes tecnico reside en el proceso de despliegue: los componentes (UNet, text encoder CLIP ViT-L/14, image encoder, VAE decoder y encoder) se exportaron de PyTorch a ONNX y se compilaron con Qualcomm AI Hub Workbench a QNN ONNX precompilado, donde cada model.onnx es un envoltorio EPContext y el model.bin asociado contiene el binario de contexto QNN especifico del chip. La atencion cruzada del UNet se reescribio para aceptar tres slots de identidad con mascara espacial propia, lo que permite mantener rostros coherentes entre imagenes.

El repositorio ocupa 3,6 GB y no incluye ninguna libreria de runtime de Qualcomm. Es un artefacto muy especifico de hardware: solo funciona en el SoC objetivo (Hexagon v81, soc_model 87). No se ha publicado informacion sobre volumen de entrenamiento, benchmarks ni idiomas, y el modelo acumula cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE + CLIP ViT-L/14 text encoder) con IP-Adapter Plus Face; compilado a QNN ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto CLIP, limite estandar de 77 tokens) |
| Tipos de cuantizacion | no disponible (build precompilado QNN; no se documenta el esquema de cuantizacion) |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizer CLIP de SD 1.5, predominantemente ingles) |
| Licencia | CreativeML OpenRAIL-M con componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP ViT-H/14) |
| Formato de pesos | ONNX (EPContext) + binarios de contexto QNN (.bin); tokenizer en JSON |
| Hardware objetivo | Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), Hexagon v81, soc_model 87 |
| Tamano del repositorio | 3,6 GB |
| Pipeline | text-to-image |
| Entrada IP-Adapter | ip_emb [1,3,16,768] e ip_mask [1,3,64,64] (tres slots de identidad) |
| Salida image encoder | [1,16,768] |

## Arquitectura y entrenamiento

La base es epiCRealism, un fine-tune de Stable Diffusion 1.5 creado por epinikion y distribuido en Civitai, del que se toman UNet, VAE, text encoder CLIP y tokenizer. Sobre ese UNet se integra IP-Adapter Plus Face (SD 1.5) de Tencent AI Lab, con la atencion cruzada modificada para aceptar tres slots de identidad independientes, cada uno con su propia mascara espacial. El codificador de imagen es OpenCLIP ViT-H/14 de LAION, exportado junto con la proyeccion (resampler) del IP-Adapter como un unico modulo que produce una salida [1,16,768]. El VAE encoder es byte a byte identico al de latentdivergence/dreamshaper-8-int8-onnx, derivado de Lykon/dreamshaper-8.

No hubo reentrenamiento, fine-tuning ni merging: el autor lo declara explicitamente. El trabajo consiste en exportacion a ONNX y compilacion con Qualcomm AI Hub Workbench (version aihub-2026.12.03.0, registrada en cada model.onnx) para generar binarios de contexto QNN especificos del chip. La innovacion destacable es la reescritura de la atencion cruzada para soportar identidades multiples con mascaras regionales, lo que habilita consistencia facial de varios personajes en una misma imagen y entre imagenes. No se documentan datos de entrenamiento adicionales, procesos de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica fotorrealista, heredada del fine-tune epiCRealism.
- Consistencia facial de hasta tres personajes mediante IP-Adapter Plus Face con tres slots de identidad y mascaras espaciales independientes.
- Control regional de identidad: cada slot puede aplicarse a una zona concreta de la imagen mediante ip_mask.
- Extraccion de embeddings de identidad a partir de imagenes de referencia mediante el image encoder OpenCLIP ViT-H/14 combinado con la proyeccion del IP-Adapter.
- Inferencia en dispositivo sobre la NPU Hexagon, sin dependencia de servidores en la nube.
- Integracion con la aplicacion Android Latent Studio, que lee los ficheros de configuracion kind.txt, htp_arch.txt, soc_model.txt y category.txt.
- No soporta tool calling, agentes, razonamiento multi-step ni generacion de texto; no es un modelo de lenguaje.
- Capacidades multilingues: no documentadas; el tokenizer CLIP de SD 1.5 esta optimizado para ingles.

## Casos de uso

- Retrato fotorrealista en dispositivo: generar imagenes de personas con acabado fotografico usando el fine-tune epiCRealism, sin enviar datos a un servidor, adecuado para apps de privacidad estricta.
- Consistencia de personajes en narrativa visual: mantener el rostro de hasta tres personajes a lo largo de una serie de ilustraciones o capitulos usando los tres slots de identidad del IP-Adapter.
- Aplicaciones de avatares personalizados: extraer el embedding facial de una foto de referencia con el image encoder y generar variaciones del mismo rostro en distintos escenarios.
- Edicion y composicion regional: aplicar cada identidad a una region concreta mediante ip_mask, util para escenas con varios sujetos donde cada uno debe conservar su rostro.
- Generacion offline en movil: crear imagenes en un telefono con Snapdragon 8 Elite Gen 5 sin conectividad, apropiado para demos, prototipos y apps de campo.
- Pruebas de concepto de inferencia en NPU: servir como referencia para desarrolladores que quieran compilar sus propios pipelines de difusion con Qualcomm AI Hub y validar el flujo EPContext + binario QNN.
- Fotorrealismo para contenido editorial o de marketing: generar imagenes de producto o lifestyle con estetica fotografica en un flujo local, siempre respetando las restricciones de uso de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan metricas de latencia, throughput ni consumo energetico en la NPU objetivo.

## Requisitos de hardware

- Hardware objetivo unico: Qualcomm Snapdragon 8 Elite Gen 5 (SM8850) con Hexagon v81 y soc_model 87. Los binarios QNN estan compilados para ese chip y no son portables a otros SoC.
- VRAM: no aplica; la inferencia se ejecuta en la NPU Hexagon y en la memoria compartida del SoC. No se documenta el consumo de memoria.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este build; los binarios QNN no se ejecutan en GPU de escritorio.
- Consumer GPU: no aplica; el artefacto esta pensado para movil.
- Opciones de despliegue: aplicacion Android Latent Studio con runtime QNN de Qualcomm (no incluido en el repositorio). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| epicrealism-cast-npu-8elitegen5 | SD 1.5 + IP-Adapter Plus Face | no disponible | prompt CLIP 77 tokens | Snapdragon 8 Elite Gen 5 (NPU Hexagon) | CreativeML OpenRAIL-M + Apache-2.0 + MIT | Hugging Face, 0 descargas |
| emilianJR/epiCRealism | SD 1.5 fine-tune | no disponible | prompt CLIP 77 tokens | GPU generica (PyTorch/diffusers) | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| Stable Diffusion 1.5 (runwayml) | SD 1.5 | no disponible | prompt CLIP 77 tokens | GPU generica | CreativeML OpenRAIL-M | Hugging Face |
| IP-Adapter Plus Face (h94) | adaptador sobre SD 1.5 | no disponible | no aplica | GPU generica | Apache-2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el despliegue en NPU movil con binarios precompilados y soporte de tres identidades regionales; en contrapartida, pierde portabilidad total y no puede ejecutarse fuera del SoC objetivo.

## Limitaciones y advertencias

- Dependencia absoluta de hardware: los binarios QNN solo funcionan en Snapdragon 8 Elite Gen 5; no hay version para GPU, CPU de escritorio ni otros SoC.
- El runtime de Qualcomm no se incluye en el repositorio; el usuario debe obtenerlo por su cuenta para ejecutar el modelo.
- Licencia CreativeML OpenRAIL-M con restricciones de uso (Attachment A): prohibido uso ilegal, explotacion de menores, desinformacion verificable, difusion de informacion personal identificable danina, difamacion y acoso, entre otras.
- Las restricciones de uso deben transmitirse a cualquier redistribucion como provision exigible.
- Los componentes Apache-2.0 (IP-Adapter) y MIT (OpenCLIP) conservan sus propias licencias y avisos.
- Riesgo de alucinacion visual y artefactos propios de SD 1.5: manos deformes, texto ilegible y coherencia limitada en escenas complejas.
- Sesgos conocidos de SD 1.5 en representacion demografica y estetica, no evaluados en esta ficha.
- Ventana de prompt limitada al tokenizer CLIP de SD 1.5 (77 tokens); no soporta prompts largos.
- Idiomas no documentados; el rendimiento en castellano probablemente sea inferior al ingles.
- Cero descargas y cero likes: sin validacion comunitaria ni evidencia de robustez en produccion.
- No se documentan esquema de cuantizacion, precision numerica ni perdidas de calidad respecto al modelo original en PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/latentdivergence/epicrealism-cast-npu-8elitegen5
- Modelo base epiCRealism: https://huggingface.co/emilianJR/epiCRealism
- epiCRealism en Civitai: https://civitai.com/models/25694/epicrealism
- IP-Adapter (h94): https://huggingface.co/h94/IP-Adapter
- OpenCLIP ViT-H/14 (LAION): https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- VAE encoder de referencia: https://huggingface.co/latentdivergence/dreamshaper-8-int8-onnx
- DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia MIT: https://opensource.org/license/mit
