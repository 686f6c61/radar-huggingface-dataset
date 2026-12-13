# goodmai/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4

## Resumen

Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 es una version cuantizada del modelo de generacion de video texto-a-video Wan2.2-TI2V-5B de Alibaba, publicada originalmente por el equipo huawei-csl y replicada aqui por el usuario goodmai como espejo sin modificaciones. El modelo aplica las tecnicas MACaQ (cuantizacion calibrada de pesos y activaciones) y Diff4Diff (cuantizacion diferencial de activaciones para diffusion transformers) para reducir el transformer de difusion a precision W4A4, manteniendo una correccion de bajo rango en BF16 de rango 16.

El problema que resuelve es el coste computacional y de memoria de los modelos de difusion para video: al cuantizar pesos y activaciones a 4 bits, el transformer ocupa solo 2,90 GB, lo que permite ejecutar generacion de video en hardware mas modesto sin repetir el proceso de cuantizacion, ya que el checkpoint incluye los pesos cuantizados listos para cargar. El checkpoint contiene unicamente el transformer cuantizado; el text encoder, tokenizer, VAE y scheduler se cargan del modelo base original.

Es relevante ahora porque demuestra que las tecnicas de cuantizacion agresiva (W4A4) son viables en diffusion transformers para video, un dominio tradicionalmente limitado por requisitos de VRAM elevados. El modelo base Wan2.2-TI2V-5B tiene 5.000 millones de parametros nominales, aunque el checkpoint cuantizado contiene 2.741.607.616 parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para texto-a-video, basada en Wan2.2-TI2V-5B |
| Parametros totales | 2.741.607.616 (checkpoint cuantizado); modelo base nominal de 5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits) con correccion SVD de rango 16 en BF16; el repo incluye tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MACaQ macaq-diffusers-v1, Diff4Diff W4A4) |

## Arquitectura y entrenamiento

El modelo se basa en Wan2.2-TI2V-5B, un diffusion transformer para generacion de video a partir de texto. Sobre esa base, se aplica la cuantizacion MACaQ, un metodo de cuantizacion calibrada y agnostica al modelo que reduce pesos y activaciones a 4 bits (W4A4). Para compensar la perdida de precision, se anade una correccion de bajo rango (SVD) de rango 16 en BF16, que se restaura automaticamente desde el checkpoint. Adicionalmente, se aplica Diff4Diff, una tecnica de cuantizacion diferencial de activaciones especifica para diffusion transformers, que aprovecha la estructura de los pasos de denoising.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo es una cuantizacion de un modelo base preentrenado y la model card no detalla el proceso de entrenamiento original. La innovacion tecnica principal es la combinacion de MACaQ y Diff4Diff para lograr inferencia en 4 bits con correccion de bajo rango, sin necesidad de recalibrar en cada ejecucion: el checkpoint incluye los pesos cuantizados y las correcciones, de modo que la generacion comienza directamente. La inferencia fusionada esta habilitada por defecto.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante el adaptador MACaQ.
- Control de resolucion (por ejemplo, 512x896), numero de frames (por ejemplo, 49), pasos de denoising, guidance scale, semilla y FPS.
- Carga automatica del text encoder, tokenizer, VAE y scheduler desde el modelo base original.
- Restauracion automatica de Diff4Diff y la correccion SVD desde el checkpoint.
- Inferencia fusionada habilitada por defecto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking, ya que es un modelo generativo de video.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Generacion de clips de video cortos para prototipado creativo: el modelo permite generar videos de 49 frames a 512x896 con 30 pasos y guidance 5, adecuado para pruebas rapidas de conceptos visuales sin infraestructura de gran escala.
- Produccion de video en hardware de gama media: gracias a la cuantizacion W4A4 y al transformer de 2,90 GB, se puede desplegar en GPUs con VRAM limitada, reduciendo el coste frente al modelo base en BF16.
- Iteracion rapida de prompts en estudios de animacion: la generacion con semilla y FPS configurables permite explorar variaciones de una escena (por ejemplo, "A fox walks through a snowy forest at sunrise") de forma reproducible.
- Investigacion en cuantizacion de diffusion transformers: sirve como referencia para evaluar la calidad de MACaQ y Diff4Diff en W4A4 frente al modelo base, ya que el checkpoint esta listo para cargar sin recalibrar.
- Integracion en pipelines de generacion de contenido automatizado: el CLI de Diffusers permite invocar el modelo desde scripts, lo que facilita la generacion por lotes de clips para redes sociales o demostraciones.
- Educacion y demostraciones de texto-a-video: al reducir los requisitos de hardware, permite que estudiantes e investigadores experimenten con generacion de video en entornos con recursos acotados.
- Evaluacion comparativa de tecnicas de cuantizacion: el formato MACaQ macaq-diffusers-v1 y la correccion SVD de rango 16 permiten medir el impacto de la cuantizacion en la fidelidad del video generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el transformer cuantizado ocupa 2,90 GB en disco, pero la VRAM real depende de la resolucion, numero de frames y del text encoder, VAE y scheduler cargados del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la reduccion a W4A4 sugiere que podria caber en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: runtime Diffusers de huawei-csl/MACaQ (CLI `diffusers/cli.py`), con soporte de Basalt (`basalt models pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4 (este) | 2.741.607.616 (checkpoint cuantizado) | no disponible | W4A4 + SVD rango 16 | Apache 2.0 | Hugging Face (goodmai y huawei-csl) |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | 5B nominales | no disponible | BF16 (sin cuantizar) | Apache 2.0 | Hugging Face |
| Otros modelos texto-a-video de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 puede introducir degradacion en la calidad visual del video frente al modelo base en BF16; no se han publicado metricas que cuantifiquen esta perdida.
- El checkpoint contiene solo el transformer cuantizado; requiere cargar text encoder, tokenizer, VAE y scheduler del modelo base Wan-AI/Wan2.2-TI2V-5B-Diffusers, lo que anade dependencias y peso adicional en disco y VRAM.
- No se especifican idiomas soportados, por lo que el comportamiento multilingue de los prompts no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni limitaciones de contexto.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se deriva del proyecto Wan2.2 y se debe conservar el texto de licencia original.
- El modelo esta pensado para texto-a-video; no soporta otras modalidades ni tool calling.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y es un espejo no oficial del original de huawei-csl, por lo que se recomienda verificar la integridad frente al repositorio upstream.
- No se documentan requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/goodmai/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Hugging Face (original upstream): https://huggingface.co/huawei-csl/Wan2.2-TI2V-5B-MACaQ-Diff4Diff-W4A4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Guia Wan con Diff4Diff: https://github.com/huawei-csl/MACaQ/tree/main/diffusers#wan-with-diff4diff
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Paper Diff4Diff: https://arxiv.org/abs/2611.36272
- Proyecto oficial Wan2.2: https://github.com/Wan-Video/Wan2.2
