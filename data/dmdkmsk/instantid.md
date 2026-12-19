# Dmdkmsk/InstantID

## Resumen

InstantID es un método de generación de imágenes condicionada por identidad, presentado en el artículo arXiv:2401.07519 ("InstantID: Zero-shot Identity-Preserving Generation in Seconds") por Wang, Bai, Wang, Qin y Chen. No es un modelo de lenguaje, sino un conjunto de adaptadores (un ControlNet denominado IdentityNet y un IP-Adapter) que se acoplan a Stable Diffusion XL para generar retratos que preservan la identidad facial a partir de una única imagen de referencia, sin necesidad de fine-tuning.

La relevancia del enfoque está en que sustituye el entrenamiento por sujeto (LoRA o DreamBooth, que requieren decenas de imágenes y minutos u horas de cómputo) por una inferencia zero-shot en segundos: se extrae un embedding facial con InsightFace (modelo antelopev2) y una malla de puntos clave de la cara, y ambos se inyectan en el pipeline de SDXL mediante el adaptador y el ControlNet. El repositorio de Hugging Face ocupa 4,2 GB y se distribuye en formato diffusers con pesos safetensors, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre Stable Diffusion XL: ControlNet (IdentityNet) + IP-Adapter con encoder facial InsightFace antelopev2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en float16) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ControlNetModel/diffusion_pytorch_model.safetensors) y binario (ip-adapter.bin) |

## Arquitectura y entrenamiento

InstantID se compone de dos módulos acoplados a SDXL. El primero es IdentityNet, un ControlNet que recibe los puntos clave faciales (keypoints) como condición espacial para guiar la estructura del rostro. El segundo es un IP-Adapter que recibe el embedding de identidad extraído por el reconocedor facial InsightFace (paquete antelopev2) y lo inyecta en el proceso de denoising. La combinación de ambos permite preservar la identidad sin reentrenar el modelo base, y el peso relativo de cada módulo se controla en inferencia con `set_ip_adapter_scale` y `controlnet_conditioning_scale`.

La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de difusión). El artículo de referencia describe el método como tuning-free y zero-shot. El pipeline requiere descargar por separado el modelo base `stabilityai/stable-diffusion-xl-base-1.0` y el paquete antelopev2 de InsightFace, que no está incluido en el repositorio.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada por una única foto de referencia facial.
- Preservación de identidad zero-shot, sin fine-tuning por sujeto.
- Control de la similitud facial mediante los pesos de IdentityNet y del adaptador.
- Control de la pose y estructura facial a través de los keypoints de entrada.
- Soporte de prompt negativo para filtrar artefactos (baja calidad, marcas de agua, deformaciones).
- Integración con el ecosistema diffusers mediante una pipeline específica (`StableDiffusionXLInstantIDPipeline`).
- Capacidad multilingüe de prompts: no disponible; la model card solo documenta inglés.
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no aplica a este tipo de modelo.

## Casos de uso

- Generación de avatares personalizados: a partir de una sola foto del usuario se generan retratos en distintos estilos (fotografía analógica, ilustración) manteniendo los rasgos faciales, lo que reduce el coste frente a entrenar un LoRA por cliente.
- Pruebas de vestuario y producto: se condiciona la identidad del modelo y se varía el prompt para simular cómo quedaría una prenda o un complemento, útil en comercio electrónico antes de producir fotografía real.
- Creación de personajes consistentes para narrativa visual: guiones, cómics o storyboards donde el mismo personaje aparece en múltiples escenas con poses controladas por keypoints.
- Prototipado rápido en estudios de diseño: exploración de conceptos de campaña con una cara de referencia aprobada por el cliente, sin sesiones de fotos intermedias.
- Generación de material para videojuegos y animación: retratos de personajes secundarios con identidad estable entre fotogramas o assets.
- Investigación en privacidad y detección de deepfakes: el método sirve como generador de referencia para entrenar o evaluar detectores de imágenes sintéticas con identidad preservada.
- Aplicaciones de accesibilidad o memoria: recreación de retratos familiares a partir de fotografías antiguas de baja calidad, siempre que se cuente con consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el pipeline carga SDXL y el ControlNet en float16, lo que en la práctica exige del orden de 8-12 GB de VRAM según resolución y batch (estimación, no dato del autor).
- GPU recomendadas: no disponible. El ejemplo de la model card usa `pipe.cuda()` con `torch.float16`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el uso de float16 sugiere que es viable en tarjetas de gama alta con suficiente VRAM.
- Opciones de despliegue: pipeline de diffusers (`StableDiffusionXLInstantIDPipeline`), con dependencias `opencv-python`, `transformers`, `accelerate` e `insightface`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput: el artículo describe la generación como "en segundos", pero no se aportan cifras concretas de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Condición de identidad | Fine-tuning | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InstantID | ControlNet + IP-Adapter sobre SDXL | Una imagen + keypoints | No (zero-shot) | Apache 2.0 | Hugging Face (diffusers) |
| IP-Adapter FaceID | IP-Adapter sobre SDXL | Una o varias imágenes | No | No disponible en la información | Hugging Face |
| PhotoMaker | Adaptador sobre SDXL | Varias imágenes | No | No disponible en la información | Hugging Face |
| DreamBooth / LoRA por sujeto | Fine-tuning de SDXL | 10-30 imágenes | Sí | Depende del modelo base | Ecosistema diffusers |

La comparativa se basa en conocimiento general del ecosistema; los datos de licencia y disponibilidad de los modelos alternativos no provienen de la información proporcionada y deben verificarse antes de usarlos en producción.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base SDXL, arrastra los sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de artefactos faciales y de pérdida de similitud cuando el peso del adaptador o de IdentityNet no está bien calibrado.
- Limitaciones de idioma: los prompts están documentados solo en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SDXL y el paquete InsightFace antelopev2 tienen sus propias licencias que deben revisarse por separado.
- Dependencia externa: requiere descargar manualmente antelopev2 desde un enlace de GitHub y el modelo base SDXL, lo que complica la reproducibilidad.
- Uso responsable: la model card incluye un descargo que exige cumplir la legislación local; la generación de rostros reales sin consentimiento plantea riesgos legales y éticos (deepfakes, suplantación).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un espejo o copia, no el repositorio oficial (InstantX/InstantID), por lo que conviene verificar la integridad de los pesos.
- Ajuste de parámetros: la propia model card advierte de que una saturación excesiva o un control de texto deficiente obligan a reducir la fuerza del adaptador o de IdentityNet, lo que implica iteración manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dmdkmsk/InstantID
- Repositorio oficial de referencia: https://huggingface.co/InstantX/InstantID
- Página del proyecto: https://instantid.github.io/
- Artículo (arXiv): https://arxiv.org/abs/2401.07519
- Código en GitHub: https://github.com/InstantID/InstantID
- Demo en Gradio: https://huggingface.co/spaces/InstantX/InstantID
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Descarga de antelopev2 (InsightFace): https://github.com/deepinsight/insightface/issues/1896#issuecomment-1023867304
