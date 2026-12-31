# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen
Este repositorio es una republicación sin modificaciones de los pesos de `stabilityai/stable-diffusion-xl-base-1.0` (revisión `462165984030d82259a11f4367a4eed129e94a7b`), publicada por el usuario ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD). Según la propia model card, los 55 archivos compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 el 2026-12-09) y la organización no ha entrenado, ajustado ni evaluado el modelo. Se trata, por tanto, de un espejo de SDXL 1.0-base.

SDXL es un modelo de difusión latente texto-a-imagen desarrollado por Stability AI que combina dos codificadores de texto preentrenados y fijos (OpenCLIP-ViT/G y CLIP-ViT/L) y un pipeline de "ensemble of experts" en el que el modelo base genera latentes ruidosos y, opcionalmente, un modelo refinador completa los pasos finales de denoising. El modelo base puede usarse de forma autónoma para generación de imágenes a partir de descripciones textuales.

Es relevante por su calidad de generación frente a Stable Diffusion 1.5 y 2.1 (según la comparativa de preferencia de usuario publicada por Stability AI) y por su amplia integración en el ecosistema: librería `diffusers` (>= 0.19.0), formatos safetensors y ONNX, y compatibilidad con endpoints. El tamaño del repositorio es de 96,2 GB e incluye, además de los pesos, ficheros ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (Latent Diffusion Model) con pipeline de ensemble of experts; dos codificadores de texto fijos (OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parámetros totales | no disponible (el recuento de parámetros del repositorio figura sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto a definir) |
| Tipos de cuantización | no disponible como cuantización declarada; se distribuyen pesos en safetensors (incluida variante fp16 en el original) y ficheros ONNX |
| Idiomas soportados | no disponibles (prompts en inglés usados en los ejemplos de la model card) |
| Licencia | CreativeML Open RAIL++-M (el campo `license` del repo es `other` con `license_name: proprietary-exclusive-movies-ltd`, pero la model card declara `openrail++` como licencia del modelo fuente) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
SDXL es un modelo de difusión latente organizado como pipeline de ensemble of experts: el modelo base genera latentes ruidosos de la resolución deseada y, de forma opcional, un modelo refinador especializado (`stabilityai/stable-diffusion-xl-refiner-1.0`) procesa los pasos finales de denoising. El acondicionamiento textual se realiza mediante dos codificadores de texto preentrenados y congelados, OpenCLIP-ViT/G y CLIP-ViT/L. Alternativamente puede aplicarse un esquema de dos etapas usando SDEdit (img2img) sobre los latentes del modelo base con el mismo prompt, técnica algo más lenta por requerir más evaluaciones de función.

La model card referencia el informe de SDXL en arXiv (2307.01952), el artículo de ensemble of experts (2211.01324), SDEdit (2108.01073) y Latent Diffusion (2112.10752). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset del modelo de difusión ni si hubo RLHF o DPO. El repositorio en sí no incorpora entrenamiento ni ajuste adicional: es una copia byte-idéntica de los pesos originales de Stability AI.

## Capacidades
- Generación de imágenes a partir de prompts de texto (text-to-image) mediante pipeline de difusión.
- Modificación de imágenes existentes mediante SDEdit (img2img) y la variante con refinador.
- Pipeline de dos etapas base + refinador como ensemble of experts, con control de la fracción de pasos de alto ruido (por ejemplo, reparto 80/20 y 40 pasos).
- Generación a tamaño de salida configurable, usando el modelo base como módulo autónomo.
- Integración con la librería `diffusers` (>= 0.19.0) y con `torch.compile` (mejora de entre 20 y 30 % de velocidad con torch >= 2.0).
- Compatibilidad con endpoints (`endpoints_compatible`) y distribución en formatos safetensors y ONNX.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas: es exclusivamente un modelo imagen.

## Casos de uso
- Generación de ilustraciones conceptuales para prototipado de producto: escribir un prompt descriptivo y obtener una imagen a tamaño objetivo con el pipeline base, útil porque el modelo base funciona de forma autónoma sin el refinador.
- Creación de material gráfico para landing pages y redes sociales: ejecutar SDXL vía `diffusers` en un servicio interno y servir las imágenes generadas, con opción de refinado para mayor fidelidad.
- Flujos de trabajo img2img con SDEdit: tomar una imagen base del usuario y regenerarla con un prompt distinto, aprovechando la técnica SDEdit documentada en la model card.
- Enriquecimiento de contenidos para catálogos: generar variantes visuales con distintos prompts a partir de un mismo esquema, usando reparto 80/20 entre modelo base y refinador para mejorar detalle final.
- Integración en aplicaciones Python existentes: el pipeline se carga con `DiffusionPipeline.from_pretrained` en fp16 y puede compilarse con `torch.compile` para reducir la latencia en producción.
- Investigación y experimentación con modelos de difusión: al ser un espejo de pesos sin modificar, sirve como referencia base para comparar pipelines, cuantizaciones o refinadores sin riesgo de divergir del original.
- Despliegue de modelos ONNX en entornos con restricciones de framework: el repositorio distribuye ficheros ONNX que permiten ejecutar la inferencia fuera del ecosistema PyTorch.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una comparativa gráfica de preferencia de usuario en la que se indica que el modelo base de SDXL supera de forma significativa a SDXL 0.9, Stable Diffusion 1.5 y 2.1, y que la combinación base + refinador obtiene el mejor resultado global, pero no se aportan valores numéricos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma fiable; el recuento de parámetros del repositorio figura sin verificar y no debe inferirse el tamaño a partir de él.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `diffusers` >= 0.19.0 con `transformers`, `safetensors` y `accelerate`, además de `invisible_watermark`; ejecución opcional mediante `torch.compile` (requiere torch >= 2.0) y `enable_model_cpu_offload` para limitaciones de VRAM; el repositorio incluye ficheros ONNX y es compatible con endpoints.
- Latencia y throughput: no disponibles; la model card menciona una mejora de entre 20 y 30 % de velocidad con `torch.compile` en torch >= 2.0, y advierte de que la variante img2img de dos etapas es algo más lenta que la de un solo paso por necesitar más evaluaciones de función.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas de comparativa |
|---|---|---|---|---|
| SDXL 1.0-base (espejo ExclusiveMoviesOfficial) | Difusión latente texto-a-imagen | OpenRAIL++-M (declarada en la model card) | Hugging Face, 96,2 GB, safetensors y ONNX | Copia byte-idéntica del original, sin entrenamiento ni evaluación adicional por parte de la organización |
| Stable Diffusion 1.5 y 2.1 | Difusión latente texto-a-imagen | no disponible en la información proporcionada | no disponible | La model card de SDXL afirma que el modelo base supera significativamente a ambos en preferencia de usuario |
| SDXL 0.9 | Difusión latente texto-a-imagen | no disponible en la información proporcionada | no disponible | Versión previa de SDXL; el modelo base de SDXL 1.0 la supera en la comparativa de la model card |
| SDXL 1.0-refiner | Modelo de refinado (segunda etapa) | no disponible en la información proporcionada | Hugging Face | Complementa al modelo base en el pipeline ensemble of experts; combinado con el base obtiene la mejor valoración |

## Limitaciones y advertencias
- Este repositorio no ha sido entrenado, ajustado ni evaluado por ExclusiveMoviesOfficial; las afirmaciones de entrenamiento, evaluación y benchmarks proceden de Stability AI y deben verificarse en el repositorio original.
- El campo `license` del repositorio indica `other` y `license_name: proprietary-exclusive-movies-ltd`, mientras que la model card declara la licencia CreativeML Open RAIL++-M del modelo fuente. Esta discrepancia conviene resolverse antes de un uso comercial.
- La licencia OpenRAIL++-M impone restricciones de uso a nivel de aplicación (uso aceptable); conviene revisar el texto completo de la licencia antes de desplegar el modelo.
- No se dispone de información sobre sesgos, calidad multilingüe ni riesgos de alucinación visual en la información proporcionada.
- La model card no documenta tipos de cuantización ni idiomas soportados; los ejemplos usan prompts en inglés.
- No se dispone de datos de VRAM, latencia ni throughput; cualquier estimación de despliegue debe hacerse a partir de mediciones propias.
- Es una copia de pesos, por lo que no aporta mejoras, correcciones ni ajustes respecto al modelo original de Stability AI; cualquier problema del modelo fuente se reproduce aquí.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Modelo original: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refinador: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio de código: https://github.com/Stability-AI/generative-models
- Demo de Stability AI: https://clipdrop.co/stable-diffusion
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Artículo SDXL: https://arxiv.org/abs/2307.01952
- Artículo ensemble of experts: https://arxiv.org/abs/2211.01324
- Artículo SDEdit: https://arxiv.org/abs/2108.01073
- Artículo Latent Diffusion: https://arxiv.org/abs/2112.10752
- Repositorio OpenCLIP: https://github.com/mlfoundations/open_clip
- Repositorio CLIP: https://github.com/openai/CLIP/tree/main
