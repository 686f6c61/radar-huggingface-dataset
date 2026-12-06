# latentdivergence/inkpunk-diffusion-onnx

## Resumen

Inkpunk Diffusion es un ajuste fino (fine-tune) de Stable Diffusion 1.5 especializado en un estilo visual de tinta y cómic, desarrollado originalmente por Envvi. Esta ficha concreta corresponde a una exportación a formato ONNX realizada por TheyCallMeHex y re-alojada por Latent Divergence, que mantiene una copia byte a byte idéntica para que las descargas de su aplicación Latent Studio no dependan de la disponibilidad de una cuenta de terceros. No es, por tanto, un modelo nuevo: es el mismo artefacto de difusión, empaquetado para inferencia con ONNX Runtime.

El modelo resuelve generación de imagen a partir de texto (text-to-image) e imagen a imagen (image-to-image) con una estética característica de tinta, línea gruesa y sombreado tipo viñeta. Su base es Stable Diffusion 1.5, una arquitectura de difusión latente con un UNet, un codificador de texto CLIP y un VAE, aquí divididos en cuatro subgrafos ONNX independientes (unet, text_encoder, vae_encoder y vae_decoder). El repositorio ocupa 4,3 GB en precisión fp32.

Su relevancia es acotada pero práctica: sirve para ejecutar el modelo en CPU mediante ONNX Runtime dentro de Latent Studio, sin depender de PyTorch ni de GPU dedicada. La licencia CreativeML Open RAIL-M permite uso comercial y redistribución, con las restricciones de uso de su Anexo A. No hay datos publicados sobre parámetros del modelo en la información disponible más allá de los pesos en disco.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (Stable Diffusion 1.5: UNet + text encoder CLIP + VAE), exportada a ONNX en subgrafos separados |
| Parametros totales | no disponible (el repo contiene 4,3 GB de pesos fp32; el desglose por componente figura en la tabla de ficheros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el límite práctico lo fija el tokenizador CLIP de SD 1.5, 77 tokens por prompt) |
| Tipos de cuantizacion | fp32 (único formato publicado en este repo) |
| Idiomas soportados | no disponible (los prompts se procesan con el tokenizador CLIP de SD 1.5, orientado a inglés) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (`unet/model.onnx` + `unet/model.onnx_data`, `text_encoder/model.onnx`, `vae_encoder/model.onnx`, `vae_decoder/model.onnx`) y tokenizador (`vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.5, un modelo de difusión latente que opera en el espacio comprimido de un VAE. El pipeline consta de un codificador de texto CLIP que proyecta el prompt, un UNet que aplica el proceso de denoising iterativo en el espacio latente y un decodificador VAE que reconstruye la imagen final. En esta exportación cada componente se ha serializado como grafo ONNX independiente, lo que permite cargarlos por separado en ONNX Runtime y ejecutar el pipeline completo en CPU.

No se dispone de información sobre el dataset de entrenamiento del fine-tune, el número de pasos, el uso de RLHF/DPO ni innovaciones técnicas adicionales. La model card del re-host remite explícitamente a la model card original de Envvi/Inkpunk-Diffusion para esos detalles, que no forman parte de la información proporcionada. La conversión a ONNX fue probada con OnnxStack; la revisión upstream de Envvi no quedó registrada por el conversor. El repo incluye sumas de comprobación SHA-256 para cada fichero, verificables con `sha256sum -c checksums.sha256`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con estética de tinta y cómic.
- Generación imagen a imagen (image-to-image), según la model card.
- Ejecución en CPU mediante ONNX Runtime, sin requerir PyTorch ni GPU.
- Integración en la aplicación Latent Studio como entrada de catálogo "Inkpunk Diffusion (Art, Ink)".
- Filtro de contenido en la build Play de Latent Studio, que criba prompts y resultados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; no aplica a un modelo de difusión de imagen.

## Casos de uso

- Generación de ilustraciones con estética de tinta para cómic o fanzine: el modelo está ajustado para producir línea gruesa y sombreado tipo viñeta, lo que lo hace adecuado para bocetos de personajes y viñetas.
- Prototipado de arte conceptual en estudios pequeños: al ejecutarse en CPU con ONNX Runtime, permite iterar prompts en equipos sin GPU dedicada.
- Generación de assets para aplicaciones de escritorio: Latent Studio lo integra como entrada de catálogo, de modo que la app puede ofrecer generación local sin depender de servicios en la nube.
- Imagen a imagen para retocar o estilizar bocetos existentes: el pipeline incluye `vae_encoder`, lo que habilita la ruta img2img sobre una imagen de partida.
- Pruebas de integración de pipelines de difusión en ONNX: sirve como referencia para validar cargas de subgrafos, checksums y ejecución en CPU en entornos CI.
- Docencia y experimentación con Stable Diffusion sin GPU: el formato ONNX fp32 y los checksums publicados facilitan reproducir el pipeline en aulas o laboratorios con hardware modesto.
- Re-alojamiento de artefactos para distribución interna: el patrón de re-host con verificación SHA-256 es replicable para equipos que necesiten servir pesos de forma fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman aproximadamente 4,3 GB en fp32, por lo que la huella en memoria rondará ese orden de magnitud más el overhead de activaciones del UNet.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en CPU con ONNX Runtime según la model card.
- ¿Cabe en GPU de consumo? No hay datos publicados; por tamaño de pesos, en fp32 requeriría una GPU con al menos ~5-6 GB de memoria libre, aunque no se documenta el soporte.
- Opciones de despliegue: ONNX Runtime (probado con OnnxStack); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Contexto / prompt | Disponibilidad |
|---|---|---|---|---|---|
| Inkpunk Diffusion (este repo, ONNX) | SD 1.5 fine-tune | ONNX fp32 | CreativeML Open RAIL-M | 77 tokens (tokenizador CLIP de SD 1.5) | Hugging Face, re-host de Latent Divergence |
| Envvi/Inkpunk-Diffusion (original) | SD 1.5 fine-tune | safetensors / diffusers (no confirmado en la información) | CreativeML Open RAIL-M | 77 tokens | Hugging Face |
| TheyCallMeHex/Inkpunk-Diffusion-ONNX (fuente de la conversión) | SD 1.5 fine-tune | ONNX | CreativeML Open RAIL-M | 77 tokens | Hugging Face |
| Stable Diffusion 1.5 (base) | — | safetensors, ONNX (múltiples exports) | CreativeML Open RAIL-M | 77 tokens | Hugging Face, múltiples mirrors |

No se dispone de datos de rendimiento comparado (FID, CLIP score u otras métricas) en la información proporcionada.

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de Stable Diffusion 1.5 y del fine-tune original; la model card remite a la del modelo original para el detalle.
- Riesgo de alucinación visual y de artefactos propios de SD 1.5, especialmente en composiciones complejas, manos y texto dentro de la imagen.
- Límite práctico de prompt de 77 tokens impuesto por el tokenizador CLIP de SD 1.5; prompts más largos requieren truncado o chunking.
- Idiomas: no se documenta soporte multilingüe; el tokenizador CLIP de SD 1.5 está orientado a inglés.
- Licencia CreativeML Open RAIL-M: permite uso comercial y redistribución, pero las restricciones de uso del Anexo A vinculan a todo usuario y deben transmitirse junto con los pesos.
- Solo se publica fp32; no hay cuantizaciones en este repo, lo que limita el despliegue en hardware con poca memoria.
- Este repositorio es un re-host byte a byte; no debe citarse como trabajo original de Latent Divergence ni como una conversión nueva.
- La revisión upstream de Envvi no quedó registrada por el conversor, lo que dificulta la trazabilidad exacta del fine-tune de origen.
- No hay descargas ni likes registrados, y el pipeline no está declarado en Hugging Face; la integración está pensada para ONNX Runtime, no para `diffusers` directamente.

## Enlaces

- Repositorio de este re-host: https://huggingface.co/latentdivergence/inkpunk-diffusion-onnx
- Conversión ONNX de origen: https://huggingface.co/TheyCallMeHex/Inkpunk-Diffusion-ONNX
- Modelo original de Envvi: https://huggingface.co/Envvi/Inkpunk-Diffusion
- Stable Diffusion (CompVis, Stability AI, Runway): no se proporciona URL en la información disponible
- OnnxStack: no se proporciona URL en la información disponible
- Latent Studio: no se proporciona URL en la información disponible
