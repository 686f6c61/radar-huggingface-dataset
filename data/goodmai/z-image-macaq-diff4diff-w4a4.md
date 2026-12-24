# goodmai/Z-Image-MACaQ-Diff4Diff-W4A4

## Resumen

Z-Image-MACaQ-Diff4Diff-W4A4 es un checkpoint cuantizado en W4A4 del modelo de generacion de imagenes Z-Image de Tongyi-MAI, distribuido por el usuario goodmai como espejo no modificado del repositorio original huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4. Aplica las tecnicas MACaQ y Diff4Diff, ambas desarrolladas por Huawei CSL, para reducir pesos y activaciones a 4 bits con correccion SVD de rango 32 en BF16 sobre el transformer del modelo. El resultado es un unico archivo de pesos de 3,64 GB que se carga con el runtime de diffusers de MACaQ.

El proposito del modelo es acelerar la inferencia text-to-image de Z-Image manteniendo la fidelidad visual respecto a la version BF16: segun el autor, la combinacion MACaQ + SVD + Diff4Diff alcanza un 1,61x de velocidad frente a BF16 con un PSNR de 18,01 dB y un LPIPS de 0,3832 medido sobre 200 imagenes emparejadas. Al bloquear activaciones en 4 bits, el cuello de botella de memoria deja de ser el ancho de banda de pesos y los kernels fusionados en Triton reducen el coste por paso de denoising.

Es relevante para desarrolladores que quieran desplegar generacion de imagenes difusion en GPUs consumer o en Apple Silicon con MLX/Basalt, ya que el checkpoint pesa apenas 3,6 GB frente a los ~13 GB del modelo base en BF16. El modelo soporta prompts positivos y negativos, resoluciones de 1024x1024 y control de pasos (28) y guidance (4) en el ejemplo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) text-to-image, base Tongyi-MAI/Z-Image, con cuantizacion W4A4 y correccion SVD de rango 32 en BF16 |
| Parametros totales | 3.415.568.448 (metadatos del Hub); 3,64 GB de pesos del transformer |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la resolucion de ejemplo es 1024x1024, pasos 28, guidance 4) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones int4/fp4 segun implementacion MACaQ) con correcciones SVD BF16 rango 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB, libreria basalt/macaq-diffusers-v1) |

## Arquitectura y entrenamiento

Es un espejo no modificado del checkpoint original huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4, generado aplicando cuantizacion post-entrenamiento (PTQ) sobre Z-Image. La tecnica MACaQ se presenta en arXiv:2611.10649 como un metodo de calibracion agnostico al modelo para cuantizar pesos y activaciones a baja precision; Diff4Diff (arXiv:2611.36272) aplica cuantizacion diferencial de activaciones especifica para Diffusion Transformers, lo que reduce el error acumulado a lo largo de los pasos de denoising. El checkpoint conserva la estructura completa del transformer de difusion en precision baja y suma proyecciones SVD de rango 32 en BF16 que corrigen el residuo.

No se ha realizado un reentrenamiento adicional: la cuantizacion sustituye los tensores originales. La carga del modelo delega el text encoder, tokenizer, VAE y scheduler al repositorio original Tongyi-MAI/Z-Image, por lo que es necesario disponer de esos artefactos para la generacion. La inferencia utiliza kernels fusionados en Triton (parte del runtime MACaQ) y, segun el autor, Diff4Diff, el SVD y la inferencia fusionada se activan automaticamente al cargar el checkpoint.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural.
- Soporte de prompt negativo para describir contenido no deseado.
- Control de resolucion (ejemplo oficial a 1024x1024), numero de pasos (28 en ejemplo) y guidance scale (4 en ejemplo).
- Inferencia con cuantizacion W4A4 y correccion SVD automatica sobre el transformer.
- Compatibilidad con el runtime diffusers de MACaQ (Triton) y con el ecosistema Basalt/MLX para Apple Silicon.
- No dispone de capacidades de vision, audio, tool calling ni agentes: es un modelo puramente generativo de imagen.
- No se documentan capacidades multilingues especificas; los prompts pueden escribirse en cualquier idioma que entienda el text encoder subyacente, pero no se ha validado.

## Casos de uso

- Generacion rapida de ilustraciones y mockups en prototipado web: el checkpoint de 3,6 GB permite iterar dentro de una GPU consumer o un Mac con Apple Silicon, generando imagenes 1024x1024 en 28 pasos.
- Pipelines de marketing y newsletters: generacion automatizada de banners y fondos con control de contenido no deseado mediante prompt negativo, usando la inferencia W4A4 para reducir costes de produccion diaria.
- Generacion de assets para videojuegos indie: creacion de conceptos de personaje, texturas y elementos de UI con un modelo de 3,4B parametros cuantizado que cabe en la VRAM de una RTX 4070.
- Investigacion sobre cuantizacion de Diffusion Transformers: el modelo sirve como referencia reproducible para comparar MACaQ + Diff4Diff frente a SVDQuant con las metricas PSNR y LPIPS publicadas por el autor.
- Inferencia local en Apple Silicon: el soporte nativo de Basalt (Swift 6.4 / MLX) permite servir el modelo con `basalt serve` en un Mac, util para artistas y estudios sin acceso a GPUs de datacenter.
- Experimentacion docente: el tamano reducido y la licencia Apache 2.0 lo hacen apto para talleres de cuantizacion y despliegue en universidades, con una unica descarga de 3,6 GB.

## Benchmarks y rendimiento

| Metodo | Velocidad relativa a BF16 | PSNR (dB) | LPIPS |
|---|---|---|---|
| SVDQuant | 1,21x | 17,91 | 0,3945 |
| MACaQ + SVD + Diff4Diff | 1,61x | 18,01 | 0,3832 |

Ambas filas usan SVD de rango 32; SVDQuant recurre a kernels W4A4 nativos con proyecciones SVD BF16 separadas, mientras que MACaQ utiliza su runtime Triton fusionado. Las metricas PSNR y LPIPS se miden frente a BF16 sobre 200 imagenes emparejadas. No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa aproximadamente 3,6 GB en pesos; sumando el VAE, text encoder y activaciones en BF16, se requiere del orden de 8 a 12 GB en funcion de la resolucion (estimacion, no publicada por el autor).
- GPUs recomendadas: NVIDIA con soporte Triton y kernels W4A4 (A100, H100) para servidores; RTX 4090 o RTX 4080 para uso en single-GPU con cuantizacion 4-bit.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 12 GB o mas de VRAM; en Apple Silicon a traves de Basalt/MLX.
- Opciones de despliegue: diffusers CLI del repositorio MACaQ (`python diffusers/cli.py run`), servidor local Basalt (`basalt serve --model goodmai/Z-Image-MACaQ-Diff4Diff-W4A4 --rest`), y descarga con `hf download` o `basalt models pull`. No se documenta compatibilidad con vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput: el autor solo publica el factor 1,61x de aceleracion frente a BF16 en la configuracion de ejemplo; no se dan tiempos absolutos ni throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image (original) | ~3,4B | 1024x1024 en ejemplo | vector de referencia BF16 | Apache 2.0 | Tongyi-MAI/Z-Image |
| Z-Image + SVDQuant | ~3,4B | 1024x1024 en ejemplo | 1,21x, PSNR 17,91, LPIPS 0,3945 | Apache 2.0 | no disponible en la busqueda |
| Z-Image-MACaQ-Diff4Diff-W4A4 | 3,42B | 1024x1024 en ejemplo | 1,61x, PSNR 18,01, LPIPS 0,3832 | Apache 2.0 | Hugging Face (upstream y mirror) |

No se dispone en la informacion proporcionada de comparativas con otros modelos text-to-image de la misma categoria (por ejemplo SDXL o Flux) cuantizados en W4A4.

## Limitaciones y advertencias

- La cuantizacion W4A4 introduce perdida de fidelidad medida en 18,01 dB de PSNR y LPIPS 0,3832 frente a BF16; en produccion conviene evaluar la salida con el dataset de prompts propio.
- Es un espejo no modificado del modelo huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4: las actualizaciones o correcciones dependen del repositorio upstream, no de goodmai.
- Al ser un checkpoint parcial, requiere el text encoder, tokenizer, VAE y scheduler de Tongyi-MAI/Z-Image; no funciona de forma aislada sin descargar el modelo base.
- No se documentan idiomas soportados ni evaluaciones multilingues; el comportamiento con prompts en castellano no esta validado.
- Riesgo de sesgos heredados del modelo base; no se proporciona informacion sobre composicion del dataset de entrenamiento ni sobre mitigaciones.
- Licencia Apache 2.0, por tanto uso comercial permitido; cada artefacto depende, no obstante, de los terminos del modelo base.
- Depende de kernels Triton y del runtime diffusers de MACaQ; la portabilidad a otros frameworks (vLLM, ComfyUI estándar, etc.) no esta documentada.
- El repo muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Z-Image-MACaQ-Diff4Diff-W4A4
- Repositorio upstream: https://huggingface.co/huawei-csl/Z-Image-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Codigo MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Z-Image con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#z-image-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index de Basalt: https://bas-alt.vercel.app/llms.txt
- ModelScope de Basalt: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
