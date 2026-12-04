# IFM/PAN2

## Resumen

PAN 2 es un modelo de mundo generativo desarrollado por el Institute of Foundation Models (IFM) de la Universidad MBZUAI. Su funcion es simular como evolucionara una escena a partir de una observacion (una imagen opcional mas texto) y de acciones descritas en lenguaje natural, produciendo como salida un video de hasta 20 segundos. El modelo esta pensado para razonamiento simulado: un agente puede imaginar el resultado de sus acciones candidatas antes de elegir, simulando cada plan y actuando segun el desenlace simulado mas favorable.

Tecnicamente, PAN 2 sigue la arquitectura Generative Latent Prediction (GLP) y combina razonamiento conceptual mediante un modelo de lenguaje con razonamiento perceptual mediante un modelo de difusion latente. El backbone perceptual es un MMDiT de 29.201.996.992 parametros entrenado desde cero sobre cientos de millones de videos anotados, que genera latentes de video decodificados por el VAE de Wan 2.2 a 704x1248 y 24 fps. El backbone conceptual es un LLM congelado (Qwen3.5-9B) que escribe el siguiente estado del mundo como descripcion estructurada.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y soporte en Diffusers y vLLM. Es relevante porque plantea un enfoque de world model acoplado a un LLM que produce descripciones temporales estructuradas, lo que permite verificar cada prediccion contra metraje real y encadenar simulaciones en bucles de planificacion de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generative Latent Prediction (GLP): LLM conceptual (Qwen3.5-9B, congelado) + MMDiT perceptual de difusion latente |
| Parametros totales | 29.201.996.992 (backbone de difusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout diffusers, `PAN2Transformer3DModel`); conversion a formato nativo DCP/`model_state.pt` |
| Resolucion de salida | 704x1248 a 24 fps |
| Duracion maxima de video | hasta 20 segundos |
| Tareas soportadas | text-to-video (t2v), image-to-video (i2v), image-text-to-video |
| Componentes congelados | Text encoder Qwen3.5-9B, VAE Wan 2.2 |
| Tamano del repositorio | 86.2 GB |

## Arquitectura y entrenamiento

PAN 2 implementa la arquitectura Generative Latent Prediction formalizada en el paper "Critique of World Models". El sistema separa dos funciones: un backbone de razonamiento conceptual, el LLM Qwen3.5-9B congelado, que recibe la observacion y las acciones solicitadas y escribe el siguiente estado del mundo como una descripcion estructurada y anclada temporalmente (eventos, acciones con marca temporal ligadas a actores y movimiento de camara). Un text encoder congelado proyecta esa descripcion a las features de condicionamiento.

El backbone perceptual es un MMDiT de 29B parametros entrenado desde cero sobre cientos de millones de videos anotados en ese mismo formato estructurado. Predice los detalles perceptuales que la descripcion deja abiertos, es decir, los latentes de video que materializan el estado, condicionados por la descripcion y por el latente VAE de la imagen inicial. El decoder VAE de Wan 2.2 renderiza esos latentes como la siguiente observacion, lo que permite que cada prediccion sea visible y contrastable con metraje real. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Simulacion de mundo: predice la evolucion de una escena ante acciones descritas en texto.
- Generacion de video text-to-video (t2v) e image-to-video (i2v) desde una condicion estructurada de estado del mundo.
- Razonamiento simulado para agentes: permite imaginar y comparar los resultados de acciones candidatas antes de decidir.
- Generacion de descripciones estructuradas de estado del mundo con eventos, acciones con marca temporal y movimiento de camara.
- Salida de video de hasta 20 segundos a 704x1248 y 24 fps.
- Integracion en pipelines de Diffusers y despliegue con vLLM.
- Soporte de prompts negativos estructurados en los ejemplos de inferencia.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Planificacion de agentes roboticos: un agente puede simular con PAN 2 el resultado de varias politicas de movimiento y elegir la que produce el desenlace simulado mas deseable, usando el video generado como proxy de la realidad.
- Entrenamiento de agentes por imaginacion: generar trayectorias sinteticas de video para aumentar los datos de entrenamiento de politicas de control o navegacion.
- Validacion de guiones y previsualizacion: convertir una descripcion textual de acciones y camara en un clip de hasta 20 segundos para previsualizar una escena antes de rodarla.
- Investigacion en world models: servir como banco de pruebas reproducible para estudiar la fidelidad de la simulacion comparando predicciones con metraje real.
- Prototipado de video generativo en producto: integrar el modelo via Diffusers o vLLM en herramientas de generacion de video condicionada por imagen y texto.
- Simulacion de entornos para evaluacion: generar escenarios contrafactuales de una observacion dada para probar la robustez de sistemas de percepcion.
- Analisis de movimiento de camara: producir variantes de una escena con movimientos de camara especificos para estudiar efectos visuales o cinematograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El backbone de difusion tiene 29.201.996.992 parametros en BF16, lo que supone aproximadamente 58 GB solo para los pesos, sin contar el text encoder Qwen3.5-9B ni el VAE de Wan 2.2.
- El repositorio completo ocupa 86.2 GB, por lo que se recomienda almacenamiento local amplio y cache de Hugging Face configurada via `HF_HOME`.
- No cabe en GPU de consumo convencional en BF16; se requieren GPUs de datacenter con memoria suficiente, como A100 de 80 GB o H100.
- El script de inferencia `inference/inference.sh` lanza un worker de `generate.py` por GPU, y cada worker mantiene el modelo completo de 29B, por lo que el paralelismo es por replicas y no por tensor parallelism.
- Entorno recomendado: Python 3.14, PyTorch 2.12.1 con CUDA 13.2, flash-attn-4 4.0.0b29 y quack-kernels 0.6.4.
- Opciones de despliegue: Diffusers (`PAN2Transformer3DModel`), vLLM y el `generate.py` propio del repositorio.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAN 2 (IFM) | 29B (backbone de difusion) + LLM 9B congelado | videos de hasta 20 s | 704x1248 a 24 fps | Apache 2.0 | Hugging Face, Diffusers, vLLM |
| Wan 2.2 (usado como VAE) | no disponible | no disponible | video | no disponible | Hugging Face |
| Alternativas de world models | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; los prompts en otros idiomas pueden degradar la calidad de la simulacion.
- La duracion maxima de video es de 20 segundos, lo que limita la simulacion de horizontes temporales largos.
- Al ser un modelo generativo, puede producir contenido plausible pero incorrecto (alucinacion visual) que no se corresponda con la fisica real de la escena.
- La calidad depende fuertemente de la descripcion estructurada del estado del mundo generada por el LLM; descripciones pobres o ambiguas degradan el resultado.
- No se documentan sesgos especificos en la informacion disponible, pero el entrenamiento sobre videos anotados puede reflejar sesgos de los datos de origen.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo LICENSE del repositorio y las licencias de los componentes congelados (Qwen3.5-9B y Wan 2.2) antes de un uso comercial.
- El despliegue requiere hardware de datacenter y un proceso de conversion de checkpoint previo a la inferencia con `generate.py`.

## Enlaces

- Hugging Face: https://huggingface.co/IFM/PAN2
- Paper (Critique of World Models): https://arxiv.org/abs/2507.05169
- Paper (arXiv 2611.38268): https://arxiv.org/abs/2611.38268
- GitHub: https://github.com/ifm-ai/PAN2
- Documentacion Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/pan2
- Receta vLLM: https://recipes.vllm.ai/IFM/PAN2
- Documentacion del repositorio: https://github.com/ifm-ai/PAN2/blob/main/README.md
- Licencia: https://github.com/ifm-ai/PAN2/blob/main/LICENSE
- Entorno de instalacion: https://github.com/ifm-ai/PAN2/blob/main/docs/environment.md
- Text encoder Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- VAE Wan 2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
