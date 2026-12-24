# gizai/Ming-Image-0.2-Design-Text-GizStack

## Resumen

Ming-Image-0.2-Design-Text-GizStack es una conversion cuantizada del codificador de condicionamiento multimodal (text encoder) del modelo inclusionAI/Ming-Image-0.2-Design, publicada por el usuario gizai. No es un modelo generativo autonomo: su funcion es transformar texto e imagenes de referencia en embeddings de condicionamiento que alimentan el pipeline de difusion de Ming-Image 0.2 Design para generacion y edicion de imagenes.

El paquete incluye las capas de expertos enrutados del backbone BailingMoE, los bloques conector multimodales y un vision tower Qwen2.5-VL de 1,4 GB. Frente al codificador BF16 original de aproximadamente 33-39 GB, esta conversion reduce el peso hasta 3,4 veces mediante cuantizacion INT4 e INT8, lo que permite ejecutar el pipeline completo con streaming por capas en GPUs de consumo desde 8 GB de VRAM.

Su relevancia es practica: elimina la necesidad de descargar y convertir el codificador de 33 GB en el dispositivo, reduce el arranque en frio a unos 3 segundos y habilita generacion de imagenes con tipografia, fondos alfa transparentes y edicion multi-referencia en hardware modesto. El repo ocupa 27,3 GB en total y soporta ingles, chino, coreano y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone MoE (BailingMoE, expertos enrutados) con vision tower Qwen2.5-VL; cuantizacion por capas |
| Parametros totales | no disponible (tamano del repo: 27,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (rama principal, 11,58 GB) e INT8 (rama int8, 19,23 GB); expertos enrutados y conector cuantizados, vision tower conservado en 1,4 GB |
| Idiomas soportados | ingles, chino, coreano, japones y multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors con layout pre-dividido por capas para streaming (model-00..19.safetensors, connector-00..27.safetensors); 52 ficheros por rama |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE del tipo BailingMoE utilizada como codificador de condicionamiento multimodal. Esta conversion mantiene las capas de expertos enrutados cuantizadas, los bloques de conexion multimodales y el vision tower Qwen2.5-VL de 1,4 GB sin cuantizar, y reorganiza todo el estado en shards por capa que el runtime Vok carga en streaming desde memoria RAM paginada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni procesos de RLHF o DPO. Tampoco se documenta si el modelo base emplea innovaciones como decodificacion especulativa o atencion lineal. La innovacion principal de esta ficha es de despliegue: el formato de safetensors pre-dividido por capas permite streaming con paginacion y una cache en RAM de embeddings de vision con clave SHA-256 para reutilizarlos entre ediciones repetidas.

## Capacidades

- Codificacion de texto e imagen a embeddings de condicionamiento para generacion y edicion de imagenes mediante Ming-Image 0.2 Design.
- Generacion de imagenes a partir de prompt de texto con tipografia integrada y fondo alfa transparente nativo.
- Edicion de imagenes con hasta cuatro imagenes de referencia, preservando la relacion de aspecto de la primera referencia.
- Soporte multilingue para prompts en ingles, chino, coreano y japones.
- Arranque en frio del codificador en aproximadamente 3 segundos en GPU NVIDIA de 8 GB o mas (Linux CUDA), segun el autor.
- Cache de embeddings de vision en RAM de host entre ediciones repetidas.
- No es un LLM conversacional: no soporta chat, tool calling ni razonamiento multi-paso autonomo.

## Casos de uso

- Diseno de carteles y material grafico: generar posters de 1024x1024 con texto tipografico y fondo transparente mediante el prompt de texto y el codificador servido en local, listo para composicion posterior.
- Edicion de producto con referencias: combinar hasta cuatro imagenes (producto, paleta de color, etc.) para recolocar un articulo en un entorno nuevo con etiquetas de texto, aprovechando el acondicionamiento multimodal del vision tower Qwen2.5-VL.
- Estudio de diseno en GPU de consumo: ejecutar el codificador INT4 con streaming en una GPU de 8 GB como la RTX 4060 Laptop, reduciendo el peso del codificador de 33-39 GB a 11,58 GB.
- Iteracion rapida sobre un mismo asset: repetir variaciones de prompt sobre la misma imagen de referencia se beneficia de la cache SHA-256 en RAM de los embeddings de vision.
- Prompts multilingues para mercados asiaticos: generar material de marketing con texto en chino, coreano o japones directamente en el prompt sin reentrenamiento.
- Servidor de condicionamiento compartido: levantar el codificador con `vok serve` en el puerto 8091 y consumirlo como servicio local para distintos clientes de generacion de imagen.
- Produccion de fondos alfa para composicion: generar recortes con transparencia nativa para flujos de diseno web o video sin postprocesado de mascara.

## Benchmarks y rendimiento

Los datos de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) no aplican a este codificador, y no se publican comparativas de fidelidad frente al BF16 original. El autor solo proporciona mediciones de despliegue:

| Metrica | Hardware | Resultado | Notas |
|---|---|---:|---|
| Arranque en frio del codificador (int4 / int8) | GPU NVIDIA 8 GB+, Linux CUDA | ~3 s | Streaming por capas con memoria paginada; evita descarga de 33 GB y conversion en dispositivo |
| Cache de referencias multi-edicion | Mismo | Cache SHA-256 | Embeddings de vision en RAM de host entre ediciones repetidas |
| Latencia por prompt y generacion de 1024x1024 en 12 pasos | no disponible | no disponible | No tabulado en la ficha del autor |
| Fidelidad INT4 vs INT8 vs BF16 (coseno, PSNR, precision tipografica) | no disponible | no disponible | Comparativa no publicada |

## Requisitos de hardware

- VRAM minima: 8 GB o mas con la rama INT4 (11,58 GB en disco), mas 16 GB de RAM de host para el streaming de capas con memoria paginada.
- Rama INT8: 19,23 GB en disco; requiere hosts de 16-24 GB o mas de VRAM o RAM.
- GPUs verificadas por el autor: NVIDIA Blackwell (RTX 5090) y Ada (RTX 4090, RTX 4080 SUPER, RTX 4070 Ti SUPER, RTX 4060 Laptop).
- Compatibilidad parcial (preview): Hopper, Ampere y Turing, AMD ROCm/HIP, Apple Metal, multi-GPU y fallback en CPU; Intel Arc y Vulkan no soportados.
- Sistemas operativos: Linux x86-64 (glibc 2.27+) verificado; Linux ARM64, Alpine musl, macOS Apple Silicon e Intel y Windows x64 en preview o parcial; Windows ARM64 no soportado.
- Despliegue: solo mediante Vok 0.4.6 o superior con el plugin ai-media; no es cargable directamente en ComfyUI, diffusers, transformers, vLLM ni llama.cpp.
- Latencia y throughput: arranque en frio de aproximadamente 3 segundos; latencias por prompt y throughput de generacion no disponibles.

## Comparativa con modelos similares

No hay modelos equivalentes documentados con datos publicados (no disponible). La referencia directa es el codificador BF16 upstream:

| Modelo | Tamano | Cuantizacion | Hardware minimo | Licencia |
|---|---:|---|---|---|
| Ming-Image-0.2-Design-Text-GizStack (int4) | 11,58 GB | INT4 | 8 GB VRAM, 16 GB RAM | MIT |
| Ming-Image-0.2-Design-Text-GizStack (int8) | 19,23 GB | INT8 | 16-24 GB VRAM/RAM | MIT |
| Codificador upstream BF16 (mllm/, connector/, mlp/) | ~33-39 GB | BF16 | no disponible | MIT (heredada) |
| Otros codificadores de condicionamiento para difusion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo independiente: solo funciona como codificador de ming-image-0.2-design y requiere los pesos de difusion separados del modelo base.
- El formato de streaming pre-dividido por capas no es compatible con cargadores estandar (ComfyUI, diffusers, transformers, vLLM, llama.cpp); obliga a usar el runtime Vok y el plugin ai-media.
- No se ha publicado comparativa cuantitativa de fidelidad INT4 o INT8 frente al BF16 upstream: la precision tipografica y la similitud de embeddings son inciertas, especialmente en INT4.
- Riesgo de alucinacion y sesgos tipicos de modelos de difusion y de sus codificadores: textos mal formados, artefactos en tipografia y sesgos culturales derivados de los datos del modelo base, no documentados por el autor.
- Cobertura idiomatica declarada para cuatro idiomas mas multilingue, sin evaluacion publicada de calidad por idioma.
- Soporte de plataformas limitado: solo Linux x86-64 verificado; Windows, macOS y ARM64 en preview sin pruebas del pipeline completo en este codificador.
- El enlace de la ficha original apunta a vok-sh/Ming-Image-0.2-Design-Text-Vok mientras el ID de este repo es gizai/Ming-Image-0.2-Design-Text-GizStack; conviene verificar que rama y revision se descargan en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-GizStack
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Repositorio referenciado en la model card: https://huggingface.co/vok-sh/Ming-Image-0.2-Design-Text-Vok
- Instalador de Vok: https://vok.sh/install
- Paquetes Vok: https://vok.sh/packages
- Releases de Vok (GitHub): https://github.com/vok-sh/vok/releases/latest
