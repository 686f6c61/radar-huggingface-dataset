# keras/muse_glimmer_30b_assistant

## Resumen

Muse Glimmer 30B es un modelo de lenguaje causal multimodal de 30.000 millones de parámetros publicado por Meta Superintelligence Lab y distribuido en formato KerasHub por el equipo de Keras. Se trata de un destilado de Muse Spark, disenado especificamente para tareas agenticas autonomas en hardware de consumo. El checkpoint concreto de esta ficha, `muse_glimmer_30b_assistant`, no es el modelo principal, sino un drafter de decodificacion especulativa de 2.560 millones de parametros que acompana al modelo de 30B.

El modelo base emplea una arquitectura transformer densa de 52 capas con un patron de atencion repetido [Local, Local, Local, Global] y ventana deslizante de 2048 tokens, atencion GQA con 32 cabezas de consulta y 2 de clave/valor, bloques SwiGLU y RoPE solo en las capas locales. Incorpora un codificador de percepcion ViT-G/14 de aproximadamente 1.800 millones de parametros que permite entrada intercalada de texto e imagenes, con una longitud de contexto de 131.072 tokens o mas.

La relevancia de este checkpoint radica en que implementa aceleracion por diffusion de bloques: propone bloques de 16 tokens por pasada hacia adelante, condicionado por los estados ocultos del modelo objetivo. Con muestreo greedy, la salida es identica a la decodificacion greedy plana, lo que lo convierte en una pieza util para reducir latencia en despliegues locales sin alterar la distribucion de salida. No debe usarse de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (5 capas) para decodificacion especulativa sobre Muse Glimmer 30B |
| Parametros totales | 2,56B (checkpoint assistant); 29,78B en el modelo objetivo `muse_glimmer_30b` |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072+ tokens en el modelo objetivo; el drafter hereda la condicion del objetivo |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | KerasHub (preset `keras-hub`); tamano del repo 5,1 GB |

## Arquitectura y entrenamiento

El checkpoint `muse_glimmer_30b_assistant` es un drafter de diffusion de bloques de 5 capas que propone bloques de 16 tokens por pasada hacia adelante, condicionado por los estados ocultos del modelo objetivo Muse Glimmer 30B. Se integra exclusivamente en el bucle de generacion del modelo principal mediante el argumento `assistant_model` de `generate()` en KerasHub; no funciona de forma independiente. El modelo objetivo es un decoder causal denso de 52 capas con patron de atencion [Local, Local, Local, Global], ventana deslizante de 2048, GQA con 32 cabezas de consulta y 2 de clave/valor, SwiGLU y RoPE restringido a capas locales, mas un encoder ViT-G/14 de ~1,8B para vision.

La model card indica que el modelo base fue destilado de Muse Spark y esta orientado a razonamiento multi-paso, uso de herramientas, codificacion agentica y comprension multimodal en despliegues locales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica destacable es el esquema de decodificacion especulativa con diffusion de bloques: el drafter propone un bloque de 16 tokens denoised por pasada, y con sampler greedy la salida coincide exactamente con la decodificacion greedy del modelo objetivo.

## Capacidades

- Generacion de texto autoregresiva en el modelo objetivo; el checkpoint assistant actua como acelerador de la decodificacion.
- Razonamiento multi-paso y tareas agenticas (uso de herramientas, planificacion, codificacion agentica) segun la model card del modelo base.
- Comprension multimodal de imagenes intercaladas con texto mediante el encoder ViT-G/14; el prompt usa un placeholder `<|patch|>` por imagen.
- Soporte de tool calling / function calling en el modelo objetivo (declarado en la model card).
- Decodificacion especulativa con bloques de 16 tokens por pasada, condicionada por los estados ocultos del modelo objetivo.
- Compatibilidad con samplers personalizados (`greedy`, `TopKSampler(k, temperature)`) en KerasHub.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local del modelo Muse Glimmer 30B: el drafter se pasa como `assistant_model` en `generate()` para reducir el numero de pasadas del modelo grande, manteniendo la salida identica con sampler greedy.
- Despliegue en hardware de consumo: al estar disenado para tareas agenticas en hardware local, el par objetivo + drafter permite servir un modelo de 30B con latencia reducida en equipos con VRAM limitada.
- Generacion de codigo asistida en pipelines de CI/CD: el modelo objetivo soporta tool calling y codificacion agentica, y el drafter acelera la generacion de parches y tests en bucles automatizados.
- Agentes autonomos multi-paso: la ventana de 131.072+ tokens del objetivo permite mantener historiales largos de herramientas y observaciones, mientras el drafter reduce el coste por paso.
- Analisis de imagenes en flujos de trabajo locales: entrada multimodal con `<|patch|>` para describir o razonar sobre imagenes en herramientas de escritorio o notebooks.
- Prototipado en KerasHub: el preset permite experimentar con decodificacion especulativa y diffusion de bloques en JAX, TensorFlow o PyTorch sin salir del ecosistema Keras.
- Evaluacion de tecnicas de speculative decoding: el drafter sirve como caso de estudio reproducible de diffusion de bloques condicionada por estados ocultos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el drafter de 2,56B ocupa aproximadamente 5,1 GB en bfloat16 (tamano del repo); el modelo objetivo de 29,78B requiere ~60 GB en bfloat16, por lo que se necesita cuantizacion o sharding para hardware de consumo.
- GPU recomendadas: A100 80 GB o H100 para el modelo objetivo en bfloat16; RTX 4090 (24 GB) solo con cuantizacion agresiva del objetivo.
- Cabe en GPU de consumo: el drafter si (RTX 4090, 3090, 4080); el objetivo de 30B no en bfloat16.
- Opciones de despliegue: KerasHub (`keras_hub.models.MuseGlimmerCausalLM` y `MuseGlimmerAssistantCausalLM`) sobre backends JAX, TensorFlow o PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo afirma que el drafter acelera la decodificacion y preserva la salida greedy.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de decodificacion especulativa con diffusion de bloques ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El checkpoint `muse_glimmer_30b_assistant` no debe usarse de forma autonoma: esta disenado exclusivamente como drafter dentro del bucle de generacion del modelo objetivo de 30B.
- El modelo objetivo no esta pensado para desplegarse como endpoint por si solo sin guardrails de sistema adicionales, segun la model card.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse antes de produccion.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue.
- Tipos de cuantizacion no documentados; el soporte practico en GPU de consumo depende de conversiones no oficiales.
- Aunque la licencia es Apache 2.0, la model card advierte que el modelo no debe exponerse como endpoint sin protecciones adicionales.
- El preset figura como "checkpoints being uploaded" en la model card, por lo que la disponibilidad y estabilidad del artefacto pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/muse_glimmer_30b_assistant
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Documentacion de la API en Keras: https://keras.io/keras_hub/api/models/muse_glimmer/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Repositorio de KerasHub: https://github.com/keras-team/keras-hub
- Licencia del codigo Keras: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia de pesos: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE
- Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Documentacion de Keras en TensorFlow: https://www.tensorflow.org/guide/keras
- Wikipedia (Keras): https://en.wikipedia.org/wiki/Keras
