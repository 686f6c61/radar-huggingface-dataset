# latentdivergence/mo-di-diffusion-onnx

## Resumen

Mo-Di Diffusion (ONNX, re-hosted) es una exportación a formato ONNX del modelo de difusión texto-a-imagen Mo-Di Diffusion, un fine-tune de Stable Diffusion 1.5 desarrollado originalmente por Nitrosocke. El repositorio analizado, publicado por latentdivergence, no contiene un modelo nuevo ni un entrenamiento propio: es una copia byte a byte del export ONNX de TheyCallMeHex (OnnxStack), rehospedada para que las descargas de la aplicacion Latent Studio no dependan de que una cuenta de terceros permanezca activa.

El modelo base es Stable Diffusion 1.5, una arquitectura de difusion latente con un UNet, un text encoder CLIP y un VAE, especializada en generacion de imagenes con un estilo artistico concreto (la model card lo cataloga como "Art, Animated"). El export incluye los grafos ONNX del UNet, el text encoder, el VAE encoder y el VAE decoder, en precision fp32 y con un tamano total de repositorio de 4,3 GB.

Su relevancia es operativa mas que tecnica: permite ejecutar generacion texto-a-imagen e imagen-a-imagen en CPU mediante ONNX Runtime, sin GPU y sin depender de frameworks de PyTorch, lo que facilita el despliegue en entornos con hardware limitado o en aplicaciones de escritorio. No aporta mejoras de arquitectura ni de calidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + text encoder CLIP + VAE), exportada a ONNX |
| Parametros totales | no disponible (el repositorio no publica el recuento; el UNet en fp32 ocupa aproximadamente 3,44 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el tokenizador CLIP limita la longitud del prompt a 77 tokens, limite heredado de SD 1.5; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (los pesos incluidos son fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizador CLIP de SD 1.5; el ingles es el idioma de referencia, no confirmado explicitamente) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (grafos separados para UNet, text encoder, VAE encoder y VAE decoder; tokenizador en vocab.json y merges.txt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.5: un modelo de difusion latente que opera en el espacio comprimido de un VAE, con un UNet como red de denoising y un text encoder CLIP que proyecta el prompt a embeddings de condicionamiento. El export ONNX descompone el pipeline en cuatro grafos independientes (unet/model.onnx con sus datos externos, text_encoder, vae_encoder y vae_decoder), lo que permite ejecutar cada etapa por separado en ONNX Runtime.

No se dispone de informacion sobre el entrenamiento del fine-tune Mo-Di Diffusion en la documentacion proporcionada: no se detallan el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (habitualmente no aplicables a modelos de difusion de esta generacion). La model card remite a la model card original de nitrosocke/mo-di-diffusion para esos detalles. La unica innovacion tecnica documentada es la conversion a ONNX para inferencia en CPU, sin cambios en los pesos.

## Capacidades

- Generacion texto-a-imagen (text-to-image) con estilo artistico, segun la model card ("Art, Animated").
- Generacion imagen-a-imagen (image-to-image), gracias a la inclusion del VAE encoder en el export.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecucion por etapas: los grafos separados permiten orquestar el pipeline desde aplicaciones externas (Latent Studio en este caso).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de vision, audio ni multilingues mas alla del procesamiento de prompts por CLIP.

## Casos de uso

- Generacion de ilustraciones en aplicaciones de escritorio: Latent Studio integra este modelo como entrada de catalogo y ejecuta el pipeline en CPU con ONNX Runtime, lo que permite ofrecer generacion de imagenes sin requerir GPU en el equipo del usuario.
- Prototipado de pipelines de difusion sin PyTorch: los cuatro grafos ONNX permiten construir y depurar un pipeline completo (text encoder, UNet, VAE) en entornos donde instalar PyTorch no es viable, por ejemplo contenedores ligeros o sistemas embebidos.
- Servicios de generacion de imagenes con hardware modesto: al correr en CPU, se puede desplegar en servidores sin acelerador grafico para cargas de baja concurrencia o generacion por lotes no urgente.
- Variaciones de imagen existentes: el VAE encoder incluido habilita flujos de image-to-image para retocar o reestilizar imagenes con el estilo del fine-tune.
- Verificacion de integridad en despliegues: el repositorio incluye checksums SHA-256 de cada archivo, lo que permite validar los pesos antes de cargarlos en produccion mediante `sha256sum -c checksums.sha256`.
- Base para experimentacion con exportaciones ONNX: sirve como referencia de un export funcional de SD 1.5 para comparar herramientas de conversion o medir rendimiento de ONNX Runtime frente a otros runtimes.
- Generacion de contenido artistico con filtrado previo: en la build Play de Latent Studio, cada prompt y resultado pasa por un filtro de contenido, un patron reutilizable en aplicaciones que necesiten moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU, los pesos fp32 suman aproximadamente 4,3 GB, por lo que se necesita al menos ese espacio mas el overhead de activaciones del UNet.
- GPU recomendadas: no disponibles en la documentacion; al ser un export ONNX, puede ejecutarse en GPU mediante los execution providers de ONNX Runtime (CUDA, DirectML), pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, en terminos de memoria, cualquier GPU con 6 GB o mas deberia alojar los pesos fp32; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), OnnxStack (herramienta con la que se genero el export) y Latent Studio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mo-Di Diffusion (ONNX, re-hosted) | no disponible (UNet fp32 de 3,44 GB) | prompt de texto (limite CLIP de SD 1.5, no confirmado) | ONNX fp32 | CreativeML Open RAIL-M | Hugging Face, rehost |
| nitrosocke/mo-di-diffusion (original) | no disponible | prompt de texto (limite CLIP de SD 1.5) | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face |
| TheyCallMeHex/Mo-Di-Diffusion-ONNX (export fuente) | no disponible | prompt de texto | ONNX | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 (base) | aproximadamente 860 M en el UNet | prompt de texto (77 tokens) | safetensors, ONNX, GGUF | CreativeML Open RAIL-M | Hugging Face, multiple |

La comparativa se limita a variantes del mismo modelo y a su base, ya que la informacion disponible no permite contrastar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Stable Diffusion 1.5 y del fine-tune original; la model card remite explicitamente a la model card original para consultarlos.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion de esta generacion, especialmente en composiciones complejas, texto dentro de la imagen y rostros.
- El export es fp32 y ocupa 4,3 GB; no se ofrecen variantes cuantizadas, lo que limita su uso en dispositivos con poco almacenamiento o memoria.
- La licencia CreativeML Open RAIL-M permite uso comercial y redistribucion, pero impone las restricciones de uso del Anexo A, que vinculan a todo usuario y deben transmitirse junto con los pesos.
- El repositorio es un rehost: no lo mantiene el autor original ni el conversor, y la revision upstream no quedo registrada por el conversor, por lo que la trazabilidad exacta respecto al modelo original no esta garantizada.
- La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que es un artefacto reciente y sin validacion comunitaria.
- No se documentan idiomas soportados ni limites de contexto; el comportamiento multilingue del tokenizador CLIP no esta confirmado en esta ficha.

## Enlaces

- Repositorio analizado: https://huggingface.co/latentdivergence/mo-di-diffusion-onnx
- Export ONNX de origen: https://huggingface.co/TheyCallMeHex/Mo-Di-Diffusion-ONNX
- Modelo original (fine-tune): https://huggingface.co/nitrosocke/mo-di-diffusion
- Revision del export de origen: `d899508e92325f9406bcf732f22eaf6296acd70e`
- Revision upstream auditada: `e3106d24aa8c37bf856257daea2ae789eabc4d70`
- Licencia CreativeML Open RAIL-M: archivo `LICENSE` incluido en el repositorio
