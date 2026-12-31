# ExclusiveMovies/stable-diffusion-xl-base-1.0-corrected-20261213

## Resumen

`ExclusiveMovies/stable-diffusion-xl-base-1.0-corrected-20261213` es una copia derivada de SDXL 1.0-base publicada por EXCLUSIVE MOVIES LTD el 13 de diciembre de 2026. Segun la propia model card, los 18 ficheros de pesos son byte a byte identicos al upstream `stabilityai/stable-diffusion-xl-base-1.0` en la revision `46216598`; las unicas diferencias son de metadatos: los cuatro descriptores de grafo `openvino_model.xml` (text_encoder, text_encoder_2, vae_decoder, vae_encoder), el README y `.gitattributes`, mas una imagen `comparison.png`.

El modelo subyacente es SDXL, un modelo de difusion latente para generacion texto-a-imagen que combina dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L). La arquitectura es un ensemble of experts en dos etapas: el modelo base genera latentes ruidosos y, opcionalmente, un refiner especializado completa los pasos finales de denoising; el base tambien funciona de forma autonoma.

Su relevancia practica es limitada pero concreta: se trata de un espejo redistribuido de SDXL 1.0-base con grafos OpenVINO reexportados, orientado a despliegue en inferencia con OpenVINO y con pesos en safetensors y ONNX. El repositorio ocupa 76,9 GB y registra 174 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion-based text-to-image (Latent Diffusion Model); ensemble of experts en dos etapas (base + refiner opcional) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se infiere del tamano de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repo contiene pesos safetensors y graficos OpenVINO; se menciona un tag `base_model:quantized` sin detalle de esquema) |
| Idiomas soportados | No disponibles |
| Licencia | CreativeML Open RAIL++-M para los pesos upstream (con restricciones de uso del Attachment A); licencia propietaria de EXCLUSIVE MOVIES LTD solo sobre sus anadidos: los cuatro descriptores de grafo y el texto de la card |
| Formato de pesos | Safetensors, ONNX y graficos OpenVINO (`openvino_model.xml` + `.bin`) |

## Arquitectura y entrenamiento

SDXL es un modelo de difusion latente que usa dos codificadores de texto pretraining fijos: OpenCLIP-ViT/G y CLIP-ViT/L. El pipeline base genera latentes a partir del prompt; opcionalmente, un refiner especializado (publicado por separado como `stabilityai/stable-diffusion-xl-refiner-1.0`) procesa los pasos finales de denoising. La variante de dos etapas descrita en la card usa SDEdit (img2img) sobre los latentes del primer paso con el mismo prompt, a coste de mas evaluaciones de funcion. El modelo base puede usarse de forma independiente.

Sobre los datos de entrenamiento no hay informacion en la card: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra etapa de postentrenamiento. Tampoco se documenta decodificacion especulativa ni atencion lineal. La innovacion tecnica documentada por el autor de esta derivada es unicamente de empaquetado: los cuatro grafos `openvino_model.xml` reexportados, con pesos identicos a upstream, pensados para ejecucion con OpenVINO. La comparacion de preferencia de usuarios que aparece en la card (SDXL con y sin refiner frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1) es la del modelo base original, no un benchmark propio de esta copia.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) mediante difusion latente.
- Modificacion de imagenes mediante SDEdit/img2img en el pipeline de dos etapas con refiner.
- Funciona como modulo autonomo (solo base) o como ensemble of experts con refiner.
- Compatible con `diffusers` desde la version 0.19.0 (`StableDiffusionXLPipeline`).
- Exportacion a ONNX y a grafos OpenVINO para inferencia sobre runtime de Intel.
- Marca de agua invisible integrada en el flujo de diffusers (`invisible_watermark`).
- Aceleracion de inferencia con `torch.compile` (mejora de 20-30% citada en la card) y `xformers` en versiones de torch anteriores a 2.0.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modalidad de audio; no es un modelo de lenguaje.

## Casos de uso

- Generacion de ilustraciones y assets visuales en produccion: el pipeline base sintetiza imagenes desde prompt de texto y puede combinarse con el refiner para mejorar detalle en la fase final de denoising.
- Despliegue en entornos Intel con OpenVINO: los cuatro grafos `openvino_model.xml` reexportados permiten cargar text encoders, VAE encoder y VAE decoder en runtime de OpenVINO, util en servidores sin GPU NVIDIA.
- Servicios de img2img y retoque guiado: el pipeline de dos etapas con SDEdit permite partir de una imagen existente y aplicar el mismo prompt para refinarla, manteniendo la estructura original.
- Prototipado rapido de aplicaciones de imagen generativa con `diffusers`: el pipeline `StableDiffusionXLPipeline` de la libreria oficial reduce el codigo de integracion y hace viable un MVP en pocas lineas.
- Generacion de variaciones de diseno grafico (banners, fondos, mockups): el modelo responde a prompts descriptivos y se apoya en dos codificadores de texto, OpenCLIP-ViT/G y CLIP-ViT/L, para interpretar prompts compuestos y estilisticos.
- Pipeline de inferencia exportado a ONNX: el repo incluye artefactos ONNX, lo que facilita empaquetar la inferencia en stacks basados en ONNX Runtime en lugar de PyTorch.
- Evaluacion y replicabilidad de artefactos derivados: al ser los pesos byte a byte identicos a upstream, sirve como caso de estudio de trazabilidad de derivadas (metadatos frente a pesos) en auditorias de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card incluye una comparacion de preferencia de usuarios frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, pero sin cifras numericas y referida al modelo upstream, no a esta derivada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada (la card no documenta requisitos de VRAM ni cuantizaciones).
- GPU recomendadas: no disponibles. El modelo upstream SDXL se ejecuta tipicamente en GPU NVIDIA con CUDA, pero la card no especifica modelos concretos.
- Cabe en consumer GPU: no disponible (no se indica).
- Opciones de despliegue: `diffusers` (a partir de 0.19.0) con `torch.float16`, `safetensors`, `accelerate` e `invisible_watermark`; `xformers` para versiones de torch anteriores a 2.0; `torch.compile` para torch >= 2.0 (mejora de 20-30% segun la card); ONNX Runtime; OpenVINO (grafos `openvino_model.xml` incluidos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | tipo | contexto | rendimiento | licencia | disponibilidad |
|---|---|---|---|---|---|
| `ExclusiveMovies/stable-diffusion-xl-base-1.0-corrected-20261213` | Text-to-image (Lightning Diffusion, SDXL base + grafos OpenVINO reexportados) | No aplica | Pesos identicos a SDXL 1.0-base; sin benchmarks propios publicados | CreativeML Open RAIL++-M (pesos) + propietaria (metadatos) | Hugging Face, 174 descargas, 0 likes |
| `stabilityai/stable-diffusion-xl-base-1.0` | Text-to-image (SDXL 1.0-base) | No aplica | Referencia upstream del modelo | CreativeML Open RAIL++-M | Hugging Face, repo oficial |
| `stabilityai/stable-diffusion-xl-refiner-1.0` | Text-to-image (refiner de SDXL) | No aplica | Complemento del base en el pipeline de dos etapas | CreativeML Open RAIL++-M | Hugging Face, repo oficial |

## Limitaciones y advertencias

- Alucinacion y artefactos visuales: como todo modelo de difusion texto-a-imagen, puede generar contenido incoherente o anatomicamente incorrecto; no hay evaluacion cuantitativa en la card.
- Sesgos: no se documentan evaluaciones de sesgo de genero, etnia o cultural en la card.
- Restricciones de licencia: los pesos heredan la CreativeML Open RAIL++-M y sus restricciones de uso del Attachment A aplican a cualquier usuario; la licencia propietaria de EXCLUSIVE MOVIES LTD cubre solo los grafos OpenVINO y el texto de la card. Cualquier uso comercial debe revisar ambas.
- Idiomas: no disponibles; no hay documentacion de soporte por idioma del prompt.
- Contexto: no aplica; no es un modelo de lenguaje y no sirve para tareas de texto, codigo o razonamiento.
- Advertencia sobre artefactos derivados: el repo pesa 76,9 GB y contiene pesos identicos a upstream; la utilidad propia es el reempaquetado OpenVINO, no una mejora de calidad.
- Verificacion de procedencia: la card afirma que la comparacion se hizo el 2026-12-20 frente a la revision `46216598` de upstream; no se documenta un proceso de firma criptografica de esa verificacion.
- Cuidado con las cuantizaciones: existe un tag `base_model:quantized` sin detallar el esquema; no asumir un formato de cuantizacion concreto sin inspeccionar los ficheros.
- No se documenta el uso del watermark invisible: si se necesita trazabilidad forense de imagenes, instalar `invisible_watermark` y validar el flujo.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/stable-diffusion-xl-base-1.0-corrected-20261213
- Upstream SDXL base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Upstream SDXL refiner: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio Generative Models: https://github.com/Stability-AI/generative-models
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper Ensemble of Experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- Demo Clipdrop: https://clipdrop.co/stable-diffusion
- OpenCLIP-ViT/G: https://github.com/mlfoundations/open_clip
- CLIP-ViT/L: https://github.com/openai/CLIP/tree/main
