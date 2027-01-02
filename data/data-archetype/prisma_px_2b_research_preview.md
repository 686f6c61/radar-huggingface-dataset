# data-archetype/prisma_px_2b_research_preview

## Resumen

`prisma_px_2b` es un modelo de generacion texto-a-imagen en espacio de pixeles (pixel-space Flow-DiT) de 2.120.893.091 parametros, desarrollado por `data-archetype` y entrenado desde cero en una unica GPU (GH200). A diferencia de los modelos texto-a-imagen habituales, que operan en el espacio latente de un VAE, este modelo genera directamente sobre pixeles, combinando el tronco, la torre de texto y los Block Attention Residuals con modulacion temporal de `prismflow_2b`, junto con un andamiaje semantico co-generado y una cola convolucional SwiGLU de configuracion `[3, 3, 3, 1]`.

La version publicada es un research preview (version 0.06, checkpoint EMA en el paso 412.606) entrenado aproximadamente dos epocas sobre un dataset de unos 26,4 millones de imagenes, con buckets de relacion de aspecto a 256 px y un 10% de lotes a 384 px. Segun la propia model card, el modelo nunca ha visto imagenes mayores que los buckets de 384 px, y su comparativa con la variante latente `prismflow_2b 0.06` en el mismo estadio de entrenamiento indica una estructura global y coherencia algo peores, con textura algo mejor.

Es relevante ahora por dos motivos: explora si la generacion directa en pixeles puede competir con los pipelines latentes a escala de 2B sin VAE externo, y lo hace con pesos abiertos bajo licencia Apache 2.0, paquete de inferencia propio y nodos para ComfyUI, lo que permite a desarrolladores e investigadores reproducir y evaluar el enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-DiT en espacio de pixeles con modulacion temporal de Block Attention Residuals y cola convolucional SwiGLU `[3, 3, 3, 1]` |
| Parametros totales | 2.120.893.091 (denoiser + adaptador de texto, sin VAE externo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16` (unica soportada actualmente; `int8` pendiente de prueba) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 para los pesos del denoiser; el text encoder `google/t5gemma-2-1b-1b` se distribuye bajo Gemma Terms of Use |
| Formato de pesos | `model.safetensors` (bfloat16) + `text_encoder/` (capas 1-18 de `t5gemma-2-1b-1b` en bfloat16) |

## Arquitectura y entrenamiento

El modelo reutiliza de `prismflow_2b_research_preview` el tronco, la torre de texto y los Block Attention Residuals con modulacion temporal, y los combina con el andamiaje semantico co-generado y la cola convolucional de pixeles con activacion SwiGLU de configuracion `[3, 3, 3, 1]` validada a escala de 185M en `pixel_prismflow_185m`. El text encoder son las capas 1 a 18 de `google/t5gemma-2-1b-1b` en `bfloat16`. El denoiser y el adaptador de texto suman 2.120.893.091 parametros y no requieren VAE externo.

El entrenamiento se realizo desde cero en una unica GH200, con aproximadamente dos epocas sobre unos 26,4 millones de imagenes en buckets de relacion de aspecto de 256 px y un 10% de lotes a 384 px. El checkpoint publicado corresponde a la EMA en el paso 412.606. La inferencia utiliza un planificador `dpmpp_2m_sde` con 50 pasos, `custom_beta(0.66, 1.30)`, CFG de 2,5 sobre t en [1.0, 0.25] con dropout de condicionamiento en [1.0, 0.0], y Split-merge shifts en M2-M4 (bias -1.5, v0 congelada, t en [1.0, 0.45]) y M5 (bias -0.4, t en [1.0, 0.35]). No se mencionan datos sobre RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline `text-to-image`), directamente en espacio de pixeles, sin VAE.
- Generacion condicionada por prompts en ingles segun los ejemplos de la model card (no se documentan otros idiomas).
- Resolucion de trabajo por defecto de 288x416 px con el preset `PIXEL_DEFAULT`; entrenado con buckets hasta 384 px.
- Inferencia reutilizable desde Python mediante `PrismFlowPipeline`, wrapper estilo diffusers (`PrismFlowDiffusersPipeline`) y nodos personalizados de ComfyUI (`PrismaPx*`).
- Kernels CUDA/Triton propios para la cola convolucional `ConvUpPathHead` en NHWC (`prisma_px/kernels.py`, `prisma_px/training_kernels.py`, `prisma_px/csrc/`).
- Compatible con `torch.compile` para reducir la latencia de inferencia.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Investigacion sobre difusion en espacio de pixeles: el modelo permite comparar directamente contra la variante latente `prismflow_2b 0.06` con los mismos prompts, tamanos y semillas, segun los 40 pares publicados en la galeria.
- Prototipado de generacion de texturas: la model card indica que la textura es algo mejor que en la version latente al mismo estadio de entrenamiento, lo que lo hace adecuado para experimentos con materiales, superficies y primeros planos.
- Evaluacion de infraestructura de inferencia: al no necesitar VAE y ejecutarse en `bfloat16` con kernels Triton propios, sirve para medir costes de denoising en pixel space frente a pipelines latentes en una misma GPU.
- Integracion en flujos de ComfyUI: los nodos `PrismaPx*` y los workflows `prisma_px_default.json` y `prisma_px_alternate.json` permiten montar pipelines de generacion para pruebas de concepto artisticas.
- Experimentacion academica con Block Attention Residuals y modulacion temporal: el codigo de entrenamiento e inferencia esta incluido en el repositorio, lo que facilita reproducir ablaciones a escala de 2B.
- Generacion de imagenes de baja resolucion para datasets sinteticos de investigacion: el preset por defecto genera 288x416 px en unos 1,6 s por imagen en una RTX 5090 con `torch.compile` y 50 pasos con CFG, lo que permite lotes de prueba a bajo coste.
- Estudio de sesgos y fallos de coherencia global: la model card documenta explicitamente que la estructura global es algo peor que la del modelo latente, lo que convierte este checkpoint en una referencia para analizar el trade-off textura frente a composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica comparativa objetiva documentada es cualitativa: frente a `prismflow_2b 0.06` en el mismo estadio de entrenamiento (unas dos epocas), `prisma_px_2b 0.06` presenta una estructura global y coherencia algo peores y una textura algo mejor.

Metrica de latencia disponible en la model card:

| Escenario | Hardware | Resolucion | Pasos | Tiempo |
|---|---|---|---|---|
| Inferencia con `torch.compile` (tras compilacion inicial de ~17 s) | RTX 5090 | 288x416 | 50 con CFG | ~1,6 s por imagen |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 5,9 GB y los pesos del denoiser y adaptador estan en `bfloat16`.
- GPU recomendadas: la model card reporta pruebas en una RTX 5090 (inferencia) y en una GH200 (entrenamiento). Cualquier GPU CUDA con soporte de `bfloat16` es requisito minimo.
- Compatibilidad con GPU de consumo: si segun la model card la RTX 5090 ejecuta inferencia en ~1,6 s por imagen; no se documenta el comportamiento en GPU de gama inferior.
- Opciones de despliegue: paquete Python `prisma_px` (inferencia directa y wrapper estilo diffusers), nodos personalizados de ComfyUI y workflows JSON de ejemplo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y este es un modelo de difusion).
- Software: Python 3.12+, PyTorch 2.13+ y CUDA con `bfloat16`. Inferencia solo en `bfloat16`; `int8` pendiente de evaluar. Compilacion inicial de ~17 s con `torch.compile`.

## Comparativa con modelos similares

| Modelo | Parametros | Espacio de generacion | Resolucion de entrenamiento | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| `prisma_px_2b 0.06` (este modelo) | 2.120.893.091 | Pixeles, sin VAE | Buckets de 256/384 px | Apache 2.0 (text encoder bajo Gemma Terms of Use) | Hugging Face, paquete Python, nodos ComfyUI | ~1,6 s por imagen 288x416 en RTX 5090; sin benchmarks |
| `prismflow_2b 0.06` | no disponible | Latente | no disponible | no disponible | Hugging Face (`data-archetype/prismflow_2b_research_preview`) | Comparativa cualitativa: estructura global algo mejor, textura algo peor |
| `pixel_prismflow_185m` | 185M (escala de prueba) | Pixeles | no disponible | no disponible | Hugging Face (`data-archetype/pixel_prismflow_185m`) | no disponible |

## Limitaciones y advertencias

- Research preview, version 0.06, en el paso 412.606: la propia model card advierte que no es un modelo listo para usuarios.
- Entrenado aproximadamente dos epocas sobre unos 26,4 millones de imagenes en buckets de 256 px y solo un 10% de lotes a 384 px; nunca ha visto imagenes mayores que los buckets de 384 px, por lo que la generacion a resoluciones superiores no esta soportada.
- Coherencia global y estructura algo peores que la variante latente `prismflow_2b 0.06` en el mismo estadio de entrenamiento.
- Inferencia unicamente en `bfloat16`; `int8` no esta validado. Requiere GPU CUDA con soporte de `bfloat16`.
- Licencia dual en la practica: los pesos del denoiser son Apache 2.0, pero el text encoder procede de `google/t5gemma-2-1b-1b` y queda sujeto a Gemma Terms of Use, con las obligaciones que ello implica para uso comercial.
- La model card no documenta sesgos conocidos, comportamiento multilingue ni tasas de alucinacion o fallo en prompts concretos.
- No hay resultados de benchmarks publicados que permitan comparar de forma cuantitativa con otros modelos texto-a-imagen.
- Riesgo de ilustraciones no deseadas de la version: la galeria compara pares crudos sin seleccion, lo que refleja la variabilidad real del checkpoint.
- El repositorio incluye kernels CUDA/Triton propios; la portabilidad a entornos sin esas extensiones compiladas no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/data-archetype/prisma_px_2b_research_preview
- Paper de Block Attention Residuals: https://arxiv.org/abs/2603.15031
- Modelo hermano latente: https://huggingface.co/data-archetype/prismflow_2b_research_preview
- Galeria comparativa latente: https://huggingface.co/data-archetype/prismflow_2b_research_preview/blob/main/GALLERY_0.06.md
- Modelo de prueba a escala 185M: https://huggingface.co/data-archetype/pixel_prismflow_185m
- Text encoder base: https://huggingface.co/google/t5gemma-2-1b-1b
- Documentacion incluida en el repo: `GALLERY.md`, `TECHNICAL_REPORT.md`, `MANUAL.md`, `RELEASES.md` (rutas relativas al repositorio de Hugging Face)
