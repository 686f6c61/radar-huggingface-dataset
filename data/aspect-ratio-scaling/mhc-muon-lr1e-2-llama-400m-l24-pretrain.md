# aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L24-pretrain

## Resumen

Este repositorio contiene un checkpoint distribuido en bruto (raw checkpoint) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, entrenado con la libreria OLMo-core. El modelo se identifica como una variante de arquitectura tipo Llama con 24 capas (L24) y ha sido entrenado con el optimizador Muon con una tasa de aprendizaje de 1e-2, segun se deduce del identificador del repositorio. El autor es el usuario "aspect-ratio-scaling", presumiblemente vinculado a un experimento de investigacion sobre escalado de proporciones (aspect ratio) en transformers.

La relevancia de este modelo es fundamentalmente experimental: se trata de un artefacto de investigacion publicado para reproducibilidad, no de un modelo listo para produccion. El checkpoint corresponde al paso 7600 de entrenamiento y se distribuye en el formato nativo de OLMo-core, lo que significa que no puede cargarse directamente con `transformers` mediante `from_pretrained()`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, la licencia ni los idiomas soportados. El repositorio ocupa 2,5 GB e incluye 110 ficheros, entre ellos el tokenizador y el estado del modelo en el paso 7600.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (24 capas) |
| Parametros totales | ~400 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, sin versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama con 24 capas, segun indica el identificador `llama-400M-L24`. El nombre del repositorio sugiere que forma parte de un barrido experimental sobre "aspect ratio scaling" (proporcion entre profundidad y anchura del modelo) y que emplea el optimizador Muon con una tasa de aprendizaje de 1e-2. El entrenamiento se realizo con OLMo-core, la infraestructura de entrenamiento del proyecto OLMo de AI2.

El checkpoint publicado corresponde al paso 7600 y se conserva en el formato distribuido original de OLMo-core para garantizar la reproducibilidad. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino supervisado o RLHF/DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso del optimizador Muon.

## Capacidades

- Generacion de texto causal: el modelo es un LM causal entrenado desde cero (pretrain), por lo que su capacidad principal es la prediccion del siguiente token.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se especifican los idiomas del corpus de entrenamiento.
- No se ha documentado modo thinking, vision ni audio.
- Al ser un checkpoint de pretrain sin ajuste de instrucciones, no cabe esperar un comportamiento de asistente conversacional fiable.

## Casos de uso

- Reproduccion de experimentos de investigacion: el checkpoint permite replicar los resultados del estudio sobre aspect ratio scaling y el optimizador Muon, cargandolo con las utilidades de OLMo-core.
- Punto de partida para ajuste fino: al ser un modelo de 400M parametros, puede servir como base para experimentos de fine-tuning en tareas concretas con recursos modestos.
- Estudios de escalado y arquitectura: util para comparar el efecto de distintas proporciones profundidad/anchura en modelos pequenos.
- Analisis del optimizador Muon: permite inspeccionar el estado del modelo y del optimizador tras 7600 pasos para estudiar la dinamica de entrenamiento.
- Investigacion sobre tokenizadores: el repositorio incluye el directorio del tokenizador, util para analizar decisiones de tokenizacion en corpus especificos.
- Desarrollo de pipelines de conversion: sirve como caso de prueba para herramientas que convierten checkpoints de OLMo-core a formatos estandar como safetensors o GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~400M parametros, en precision FP16 se requieren aproximadamente 0,8 GB solo para los pesos; en FP32, unos 1,6 GB. A esto hay que sumar la memoria del estado de activaciones y del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en FP16. Para entrenamiento o fine-tuning se recomienda al menos una A100 o H100 si se busca throughput alto, aunque el modelo cabe en GPUs consumer de gama media.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM para inferencia en FP16.
- Opciones de despliegue: al ser un checkpoint en bruto de OLMo-core, requiere las utilidades de OLMo-core (`load_model_and_optim_state()`) para cargarlo. No hay versiones GGUF ni integracion directa con vLLM, llama.cpp, Ollama o TGI sin una conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mhc-muon-lr1e-2-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint OLMo-core | Hugging Face (raw) |
| OLMo 1B (AI2) | ~1B | 2048 | Apache 2.0 | Safetensors | Hugging Face, transformers |
| TinyLlama 1.1B | ~1.1B | 2048 | Apache 2.0 | Safetensors, GGUF | Hugging Face, amplia integracion |
| Pythia 410M (EleutherAI) | ~410M | 2048 | Apache 2.0 | Safetensors | Hugging Face, transformers |

La comparativa es orientativa: los modelos alternativos son artefactos publicados con licencia clara, formatos estandar e integracion en el ecosistema `transformers`, mientras que este checkpoint es un artefacto de investigacion en formato propietario y sin licencia documentada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint de pretrain en formato distribuido de OLMo-core, no un export compatible con `from_pretrained()`.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas y composicion del dataset desconocidos: riesgo alto de sesgos y de cobertura linguistica limitada.
- Riesgo elevado de alucinacion y de respuestas incoherentes al no haber pasado por ajuste de instrucciones ni RLHF.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Sin benchmarks publicados: imposible evaluar su calidad relativa frente a alternativas.
- Requiere conversion manual para integrarse en stacks estandar (vLLM, llama.cpp, TGI).
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/mhc-muon-lr1e-2-llama-400M-L24-pretrain
- OLMo-core (repositorio de la libreria de entrenamiento): https://github.com/allenai/OLMo-core
- Proyecto OLMo de AI2: https://allenai.org/olmo
