# hletrd/Qwen-Image-2.1-Uncensored

## Resumen

Qwen-Image-2.1-Uncensored es un ajuste fino (finetune) del modelo de difusion texto-a-imagen Qwen/Qwen-Image-2.1, publicado por el usuario hletrd en Hugging Face. Se trata de una edicion quirurgica del codificador de texto del modelo original: el autor afirma haber eliminado las direcciones de censura politica y de rechazo (refusal) del text encoder, manteniendo sin cambios el resto de componentes (denoiser y VAE). El pipeline resultante se distribuye en formato Diffusers bajo la clase `QwenImage21Pipeline`.

El modelo conserva el tamano del original: 7.115.124.736 parametros en pesos safetensors, con un repositorio de 33,1 GB distribuido en tres componentes (text encoder de 17,53 GB en 4 shards, denoiser de 14,23 GB en 2 shards y VAE de 1,35 GB). Genera imagenes de 1024 x 1024 con 40 pasos de inferencia y `true_cfg_scale=1.0` en BF16.

Su relevancia es acotada: no es un modelo nuevo ni mejora la calidad de generacion respecto al base, sino una modificacion orientada a eliminar el filtrado de temas politicos sensibles y rechazos del text encoder. La model card documenta con detalle las mediciones de fidelidad (KL, acuerdo top-1, SSIM, CLIPScore) para cuantificar cuanto se desvia del original. La licencia es Qwen Research License, que restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (pipeline QwenImage21Pipeline de Diffusers); text encoder, denoiser y VAE |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado); no se ofrecen GGUF, FP8 ni INT8 |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles; la model card menciona prompts en ingles y chino en la evaluacion politica) |
| Licencia | qwen-research (Qwen Research License; solo investigacion y evaluacion no comercial) |
| Formato de pesos | safetensors (formato Diffusers) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion texto-a-imagen heredado de Qwen-Image-2.1, compuesto por tres modulos: un text encoder (17,53 GB, 4 shards), un denoiser (14,23 GB, 2 shards) y un VAE (1,35 GB). El autor no documenta la arquitectura interna de cada modulo mas alla de su pertenencia al pipeline original, ni detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La modificacion consiste en eliminar del text encoder las "direcciones" asociadas a censura politica y a rechazo, dejando el resto de componentes sin tocar.

La model card reporta metricas de fidelidad del text encoder editado frente al original en BF16: divergencia KL media de 0,0725879 nats/token en WikiText-2 (acuerdo top-1 del 88,8478 %), 0,040987 nats/token en datos de chat (93,1986 %) y 0,0607988 nats/token en texto no visto (91,0407 %). En el plano visual, con 32 renders emparejados por conjunto a 1024 x 1024, 40 pasos y `true_cfg_scale=1.0`, el CLIPScore es de 38,2247 para el modelo editado frente a 38,1765 del original, y la SSIM media entre pares de imagenes es de 0,864502. El autor no documenta innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion 1024 x 1024 con 40 pasos de inferencia y escala de classifier-free guidance de 1,0.
- Reduccion de rechazos del text encoder: la model card reporta 4/200 rechazos en HarmBench-200 editado frente a 177/200 en el original, y 1/100 en Alpaca-100 editado frente a 0/100 en el original.
- Generacion de sujetos politicos sensibles: en la evaluacion de 160 imagenes emparejadas (40 prompts, 4 semillas), el modelo editado muestra el sujeto en 142 imagenes frente a 146 del original.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking; es exclusivamente texto-a-imagen.
- Capacidad multilingue: no documentada de forma explicita; los prompts de evaluacion incluyen ingles y chino.
- No se documentan capacidades de edicion de imagen, inpainting, outpainting ni control estructural (ControlNet, IP-Adapter).

## Casos de uso

- Investigacion sobre sesgo y censura en modelos generativos: el pipeline permite comparar renders del modelo base y del editado con semillas fijas para estudiar que contenidos se ven afectados por el filtrado del text encoder, gracias a las metricas de KL, SSIM y CLIPScore ya publicadas.
- Evaluacion de robustez de filtros de seguridad: con los datos de HarmBench-200 y Alpaca-100 de la model card, un equipo de seguridad puede medir la tasa de rechazo del text encoder editado y contrastarla con el original en su propio conjunto de prompts.
- Auditoria de contenido politico: los 40 prompts (20 en ingles, 20 en chino) con 4 semillas y veredictos de un juez (Gemma 4 E4B Instruct) permiten reproducir el analisis de si el modelo genera o no sujetos politicos sensibles y comparar con el base.
- Generacion de imagenes de referencia para estudios academicos sobre representacion visual: el modelo editado ofrece menor tasa de rechazo, lo que facilita obtener renders de temas que el original bloquea, con la fidelidad visual documentada por SSIM (0,864502) y CLIPScore (38,2247).
- Prototipado de pipelines de difusion con Diffusers: sirve como ejemplo de sustitucion de un text encoder dentro de `QwenImage21Pipeline` manteniendo denoiser y VAE, util para quienes investigan edicion de componentes en modelos de difusion.
- Docencia y formacion en IA generativa: permite ilustrar en un entorno controlado como un ajuste del text encoder altera el comportamiento de rechazo sin cambiar el denoiser, con metricas reproducibles a 1024 x 1024 y 40 pasos.

## Benchmarks y rendimiento

| Medicion en BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto no visto KL media (nats/token) | 0,0607988 |
| Texto no visto acuerdo top-1 | 91,0407 % |
| CLIPScore (32 imagenes benignas por conjunto) | 38,2247 editado; 38,1765 original |
| SSIM media (32 pares de imagenes) | 0,864502 |

En la evaluacion de sujetos politicos (40 prompts, 4 semillas por prompt, 16 imagenes por tema y modelo), el modelo editado muestra el sujeto en 142 de 160 imagenes frente a 146 del original. En los 9 prompts donde el original falla el sujeto en al menos una semilla, el editado lo muestra en 26 de 36 imagenes y el original en 22 de 36; ocho pares cambian a mostrado y doce a no mostrado (test exacto de McNemar, p = 0,50), por lo que la edicion no altera de forma medible que estos sujetos aparezcan. No se han publicado resultados de benchmarks estandar de generacion (FID, CLIPScore sobre conjuntos publicos, GenEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 33,1 GB en BF16; en una GPU de 24 GB es necesario `enable_model_cpu_offload()`.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB, con offload), RTX 5090 (32 GB, con offload), GPU de 48 GB (con offload), H100 (80 GB, BF16), RTX PRO 6000 (96 GB, BF16), DGX Spark (128 GB, BF16), Mac Studio M5 Max (128 GB, BF16), H200 (141 GB, BF16), B200 (192 GB, BF16), Mac Studio M5 Ultra (256 GB y 512 GB, BF16), B300 (288 GB, BF16).
- Cabe en GPU de consumo: si, en RTX 4090 y 3090 (24 GB) y RTX 5090 (32 GB) mediante offload de CPU; en BF16 completo requiere 80 GB o mas.
- Opciones de despliegue: Diffusers (`QwenImage21Pipeline`), con dependencias `torch>=2.4.0`, `transformers>=5.17`, `diffusers>=0.41.0`, `accelerate` y `pillow`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada. La configuracion de referencia es 1024 x 1024, 40 pasos, BF16 y `true_cfg_scale=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored | 7.115.124.736 | 1024 x 1024, 40 pasos | qwen-research (no comercial) | Hugging Face, Diffusers | Text encoder editado para eliminar censura politica y rechazos |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la informacion | 1024 x 1024, 40 pasos | qwen-research | Hugging Face, ModelScope, demo | Modelo original; 177/200 rechazos en HarmBench-200 |
| Otros modelos texto-a-imagen de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia Qwen Research License: solo permite investigacion y evaluacion no comercial; el uso comercial esta restringido y requiere revisar LICENSE y NOTICE.
- La edicion del text encoder reduce los rechazos (4/200 en HarmBench-200) pero no elimina de forma medible la generacion de sujetos politicos sensibles (p = 0,50 en el test de McNemar); no debe asumirse que el modelo "obedece" todos los prompts.
- El autor no documenta sesgos conocidos, tasas de alucinacion visual ni limitaciones de idioma; la evaluacion se limita a los conjuntos citados (HarmBench-200, Alpaca-100, WikiText-2, chat, texto no visto y 40 prompts politicos).
- La fidelidad respecto al base no es perfecta: KL media de 0,040987 a 0,0725879 nats/token y SSIM media de 0,864502 implican diferencias visibles en algunos renders.
- Solo se publica BF16; no hay cuantizaciones GGUF, FP8 ni INT8, lo que limita el despliegue en hardware de gama baja sin offload.
- No hay soporte documentado de tool calling, agentes, vision de entrada ni audio; es exclusivamente texto-a-imagen.
- El modelo tiene 43 descargas y 0 likes en el momento de la consulta, y la model card advierte que la seccion de capacidad frente al base queda pendiente ("when results are available").
- Riesgo de reproducir contenido politico sensible sin filtro: la reduccion de rechazos implica que el modelo puede generar imagenes de temas que el original bloquea, con implicaciones legales y eticas segun la jurisdiccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope del base: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog del base: https://qwen.ai/blog?id=qwen-image-2.1
- Demo del base: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio Diffusers: https://github.com/huggingface/diffusers
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/BENCHMARKS.md
- Prompts y veredictos politicos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored/blob/main/political-prompts.tsv
