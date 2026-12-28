# Luzifed/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de generacion de imagenes texto-a-imagen de 6.154.908.736 parametros (aproximadamente 6B) desarrollado dentro del proyecto Z-Image (Tongyi-MAI). Se trata de un Diffusion Transformer de flujo unico (single-stream diffusion transformer) orientado a la generacion eficiente de imagenes fotorrealistas con solo 8 evaluaciones de funcion (NFEs) y sin classifier-free guidance (CFG).

La ficha publicada bajo el identificador Luzifed/Z-Image-Turbo es un espejo del checkpoint Z-Image-Turbo de Tongyi-MAI. Su relevancia radica en que consigue latencias sub-segundo en GPU H800 y cabe en GPUs de consumo con 16 GB de VRAM gracias a su proceso de destilacion, manteniendo un rendimiento que la model card describe como igual o superior al de los principales competidores.

El modelo destaca por el renderizado de texto bilingue (ingles y chino), la adherencia a instrucciones y la generacion fotorrealista. La model card oficial enumera cuatro variantes del proyecto (Z-Image-Turbo, Z-Image, Z-Image-Omni-Base y Z-Image-Edit), aunque esta ficha se centra en la variante Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo unico (single-stream diffusion transformer) |
| Parametros totales | 6.154.908.736 (aproximadamente 6B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (la model card menciona renderizado de texto bilingue ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca diffusers, pipeline ZImagePipeline) |

## Arquitectura y entrenamiento

Z-Image-Turbo es un Diffusion Transformer de flujo unico de 6B parametros. Segun la model card oficial, es una version destilada del modelo base Z-Image, que a su vez fue pre-entrenado y refinado mediante SFT. La variante Turbo anade una fase de aprendizaje por refuerzo (RL) sobre la base pre-entrenada y con SFT, lo que permite reducir el muestreo a 8 NFEs (evaluaciones de funcion) y eliminar el uso de classifier-free guidance (CFG).

La tabla comparativa de la model card indica que Z-Image-Turbo emplea pre-entrenamiento, SFT y RL, con 8 pasos de inferencia y CFG desactivado, y se clasifica como una variante de generacion de imagen con calidad visual "Very High", diversidad "Low" y "Fine-Tunability N/A". La model card menciona asimismo el numero 10 (probablemente tamano de cribado o batch interno durante el proceso de destilacion), si bien no se proporcionan mas detalles sobre composicion del dataset ni numero total de tokens de entrenamiento.

## Capacidades

- Generacion de imagenes texto-a-imagen con calidad fotorrealista.
- Renderizado de texto bilingue (ingles y chino) dentro de las imagenes.
- Adherencia robusta a instrucciones (instruction adherence).
- Inferencia de 8 pasos sin CFG, lo que reduce coste computacional.
- Aptitud para fine-tuning no aplicable segun la model card (categoria N/A).
- No se documentan capacidades de vision, audio ni tool calling (modelo puramente text-to-image).

## Casos de uso

- Generacion rapida de imagenes publicitarias: con solo 8 NFEs y latencias sub-segundo en H800, el modelo permite iterar creatividades en ciclos de diseño casi en tiempo real.
- Creacion de imagenes de producto fotorrealistas: la calidad visual "Very High" descrita en la model card encaja con catalogos de e-commerce donde se exige fotorrealismo sin coste elevado por imagen.
- Renderizado de texto en imagen para carteles en ingles o chino: el soporte bilingue declarado permite generar banners, packaging o mockups con tipografia legible sin post-procesado.
- Despliegue en GPU de consumo: su encaje en 16 GB de VRAM abre la generacion local en talleres de diseño, estudios pequenos o prototipado interno sin depender de la nube.
- Generacion masiva de imagenes para aumentos de datos sinteticos: al ser una variante Turbo de bajo coste por paso, puede producir lotes grandes de imagenes sinteticas para entrenar otros modelos.
- Prototipado de videojuegos o apps moviles: la model card incluye un demo movil, lo que indica viabilidad de uso en entornos con recursos limitados para generar assets de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, FID ni similares para esta variante; unicamente afirma que "matches or exceeds leading competitors" con 8 NFEs y ofrece latencia sub-segundo en H800 y ajuste en 16 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en GPU de consumo segun la model card (no se detalla cuantizacion concreta).
- GPUs de empresa recomendadas: H800 (referencia oficial con latencia sub-segundo).
- GPUs de consumo compatibles: cualquier GPU con al menos 16 GB de VRAM (la model card indica "16G VRAM consumer devices"; no se enumeran modelos concretos).
- Opciones de despliegue: pipeline `ZImagePipeline` de `diffusers`; no se citan integraciones con vLLM, TGI, llama.cpp u Ollama (son frameworks para LLM, no para diffusion).
- Latencia y throughput estimados: sub-segundo por imagen en H800; no se proporcionan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo (esta ficha) | aprox. 6B | 8 pasos, sin CFG | Apache 2.0 | Hugging Face (Luzifed/Z-Image-Turbo) |
| Z-Image (base) | aprox. 6B | 50 pasos, con CFG | Apache 2.0 (segundo la model card) | Hugging Face (Tongyi-MAI/Z-Image) |
| Z-Image-Omni-Base | aprox. 6B | 50 pasos, con CFG | Apache 2.0 (segun la model card) | "To be released" |
| Z-Image-Edit | no disponible | 50 pasos, con CFG | Apache 2.0 (segun la model card) | "To be released" |

No se proporcionan datos de modelos externos comparables (por ejemplo, variantes de SDXL, Flux u otros diffusion transformers) en la informacion disponible, por lo que no se puede establecer comparativa numerica fiable.

## Limitaciones y advertencias

- Diversidad baja: la propia model card clasifica esta variante como diversidad "Low", lo que puede traducirse en menor variabilidad de identidades, poses y composiciones en generacion masiva.
- Fine-tuning no recomendado: la model card marca "Fine-Tunability N/A" para la variante Turbo; para personalizacion se indica usar Z-Image o Z-Image-Omni-Base.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al igual que otros modelos de difusion entrenados con datos web, es probable que herede sesgos de representacion.
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede producir contenido fiel a la instruccion pero inconsistente en detalles, texto pequeno o manos; no se documentan tasas concretas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del proyecto Tongyi-MAI y las notas de la model card original.
- Cobertura de idiomas: el campo `language` de la model card solo indica `en`; el renderizado de texto bilingue mencionado es en ingles y chino, no se documentan otros idiomas.
- Espejos no oficiales: este repositorio (Luzifed/Z-Image-Turbo) replica el checkpoint de Tongyi-MAI; conviene consultar el repositorio original para versiones actualizadas y licencias vigentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Luzifed/Z-Image-Turbo
- Checkpoint oficial: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- GitHub del proyecto: https://github.com/Tongyi-MAI/Z-Image
- Sitio oficial: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo movil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- Checkpoint en ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Demo en ModelScope: https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO
- Galeria de arte (PDF): assets/Z-Image-Gallery.pdf
- Galeria web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
- Informe tecnico: https://arxiv.org/abs/2511.22699
- Papers adicionales citados en los metadatos: https://arxiv.org/abs/2511.22677 y https://arxiv.org/abs/2511.13649
