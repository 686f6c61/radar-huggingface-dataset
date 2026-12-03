# 23v/Qwen-Image-2.1-GGUF

## Resumen

Qwen-Image-2.1-GGUF es una versión cuantizada en formato GGUF del modelo Qwen-Image-2.1, un modelo unificado de generación de imágenes a partir de texto y edición de imágenes desarrollado por el equipo Qwen (Alibaba). Esta cuantización concreta la publica el usuario 23v empleando la metodología Unsloth Dynamic 2.0, que ajusta la precisión por tensor según un análisis de sensibilidad medido, de modo que las capas críticas se mantienen en mayor precisión mientras el resto se comprime. El objetivo es permitir la ejecución del modelo en hardware de consumo sin renunciar en exceso a la calidad visual.

El componente de generación visual del modelo base cuenta con 7.115.124.736 parámetros (aproximadamente 7B) distribuidos en 32 capas DiT de flujo único (Single-Stream DiT). Se trata de un modelo de difusión, no de un transformer autoregresivo: el GGUF contiene únicamente el denoiser, por lo que necesita un VAE y un codificador de texto Qwen3-VL-8B-Instruct para funcionar. El modelo base destaca por su compacidad, su soporte nativo de transparencia (RGBA), la edición con hasta 10 imágenes de referencia y una tipografía y detalle mejorados.

Es relevante ahora porque democratiza la inferencia de un modelo de generación y edición de imágenes de última generación en equipos locales, con soporte para stable-diffusion.cpp y Unsloth Desktop, y porque unifica creación y edición en un solo modelo con requisitos de cómputo moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo único, 32 capas, con atención de granularidad mixta y reutilización de prefix KV cache |
| Parametros totales | 7.115.124.736 (componente de generación visual / denoiser) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0; se documenta Q4_K_M y Q4_K_XL para el codificador de texto) |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF (denoiser); VAE en safetensors bf16; codificador de texto en GGUF |

## Arquitectura y entrenamiento

El modelo base es un modelo de difusión basado en un Diffusion Transformer (DiT) de flujo único con 32 capas, diseñado para equilibrar calidad de generación, eficiencia de inferencia y versatilidad. Incorpora atención de granularidad mixta y reutilización de prefix KV cache para reducir el coste computacional manteniendo la calidad de imagen. El pipeline completo combina tres piezas: el denoiser (el GGUF cuantizado), un VAE (`qwen_image_2.1_vae_bf16.safetensors`) y un codificador de texto basado en Qwen3-VL-8B-Instruct.

Esta versión GGUF aplica la metodología Unsloth Dynamic 2.0: tras un escaneo de sensibilidad por tensor, las capas importantes se elevan a mayor precisión mientras el resto se cuantiza de forma más agresiva. La model card reporta que, frente a un codificador de texto uniforme `Q4_K_M` con la misma semilla y denoiser y VAE fijos, el rung dinámico de 4 bits (`UD-Q4_K_XL`) obtiene LPIPS 0.029 y SSIM 0.959, con 5,15 GB frente a 5,03 GB y 36,5 s frente a 39,0 s. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con calidad fotorrealista e ilustrativa.
- Generación nativa de imágenes con transparencia (RGBA) desde texto.
- Edición de imágenes y de capas transparentes, incluida la extracción de sujetos a partir de fotografías.
- Edición con hasta 10 imágenes de referencia, preservando identidad de personas y productos.
- Edición local especificada mediante círculos, anotaciones pintadas o máscaras separadas.
- Tipografía, iluminación de retratos y detalles finos mejorados respecto a versiones anteriores.
- Soporte multilingüe de prompts limitado a inglés (en) y chino (zh).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Generación de ilustraciones para producto y marketing: el modelo produce imágenes 1024x1024 en unos 20 pasos con cfg 6.0, adecuado para prototipado rápido de creatividades con tipografía legible.
- Creación de assets con transparencia: la generación nativa RGBA permite obtener logos, mascotas o recortes listos para composición sin postproceso de canal alfa.
- Edición de fotografía de retrato con preservación de identidad: usando hasta 10 imágenes de referencia se mantiene el rostro del sujeto al cambiar fondo o iluminación.
- Extracción de sujetos para catálogo de e-commerce: el modelo separa el producto de la fotografía original y permite recolocarlo sobre fondos nuevos conservando su apariencia.
- Edición local guiada por máscara o anotación: útil para retoques puntuales (eliminar un objeto, cambiar un color) sin regenerar la imagen completa.
- Despliegue local en estación de trabajo: gracias a la cuantización GGUF y a stable-diffusion.cpp, se puede ejecutar en equipos con GPU de consumo para flujos de trabajo offline o con requisitos de privacidad.
- Iteración de conceptos en estudio de diseño: la combinación de generación y edición en un único modelo reduce el cambio de herramienta entre fases de ideación y refinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (como GenEval, DPG-Bench o T2I-CompBench) en la información disponible. La model card únicamente aporta métricas comparativas internas entre configuraciones de cuantización del codificador de texto:

| Metrica | UD-Q4_K_XL (dinamico) | Q4_K_M (uniforme) |
|---|---|---|
| LPIPS | 0.029 | referencia |
| SSIM | 0.959 | referencia |
| Tamano | 5,15 GB | 5,03 GB |
| Tiempo | 36,5 s | 39,0 s |

## Requisitos de hardware

- El denoiser GGUF se distribuye en varias cuantizaciones; el repositorio completo ocupa 64,8 GB, pero una ejecución típica Q4_K_M requiere bastante menos.
- Además del denoiser se necesita el VAE en bf16 y el codificador de texto Qwen3-VL-8B-Instruct en GGUF (aproximadamente 5 GB en 4 bits), por lo que la VRAM total a considerar es la suma de las tres piezas.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del conjunto (denoiser ~7B + codificador ~8B) se orienta a GPU con 16-24 GB de VRAM o superiores para comodidad.
- Cabe en GPU de consumo de gama alta con cuantizaciones agresivas; no se confirma compatibilidad con GPU de 8 GB en la información disponible.
- Opciones de despliegue: stable-diffusion.cpp (CLI `sd-cli`), Unsloth Desktop y, para el modelo base, diffusers con transformers>=5.17 y torch>=2.4.0.
- Latencia: la model card reporta ~36,5 s por imagen a 1024x1024, 20 pasos, cfg 6.0 y sampler euler en la configuración medida; el throughput no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros (denoiser) | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1 (este, cuantizado) | ~7B | no disponible | qwen-research | GGUF | Generacion + edicion unificadas, RGBA nativo, hasta 10 referencias |
| Qwen-Image-2.1 (base, FP8/BF16) | ~7B | no disponible | qwen-research | safetensors | Misma arquitectura sin cuantizar; mayor VRAM |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- Idiomas de prompt limitados a inglés y chino; el rendimiento con prompts en castellano no está garantizado.
- Riesgo de alucinación visual: puede generar texto ilegible, anatomías incorrectas o detalles incoherentes, especialmente en escenas complejas.
- Sesgos presentes en los datos de entrenamiento del modelo base, no caracterizados en la información disponible.
- La licencia `qwen-research` impone restricciones; es necesario revisar el LICENSE del modelo base antes de cualquier uso comercial.
- El GGUF contiene solo el denoiser: sin el VAE y el codificador de texto correctos no funciona, y mezclar versiones puede degradar la calidad.
- La cuantización introduce pérdida de fidelidad respecto al modelo en precisión completa; las métricas reportadas son comparativas internas, no absolutas.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.
- No se documentan límites de resolución ni de longitud de prompt en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/23v/Qwen-Image-2.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Guía de ejecución de Unsloth: https://unsloth.ai/docs/models/qwen-image-2.1
- Metodología Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-2.0-ggufs
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio GitHub Qwen-Image-2.1: https://github.com/QwenLM/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- VAE y pesos FP8: https://huggingface.co/unsloth/Qwen-Image-2.1-FP8
- Codificador de texto GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Discord de Unsloth: https://discord.gg/unsloth
