# mradermacher/Clairvoyance-e4b-GGUF

## Resumen

Clairvoyance-e4b-GGUF es la version cuantizada en formato GGUF del modelo Clairvoyance-e4b, un modelo multimodal derivado de la familia Nemotron 3.5 de NVIDIA con arquitectura Gemma 4 y ajuste mediante LoRA. La cuantizacion la publica mradermacher, un conocido generador de quants de la comunidad, a partir del modelo base sumergoconicio/Clairvoyance-e4b.

El modelo esta disenado para tareas conversacionales y multimodales, con soporte para 34 idiomas, incluyendo castellano, y una ventana de contexto que no se detalla en la informacion disponible. Su relevancia radica en que ofrece una distribucion en GGUF lista para ejecutarse en hardware de consumo mediante llama.cpp, Ollama y herramientas compatibles, con cuantizaciones desde Q2_K (4,5 GB) hasta f16 (15,1 GB).

La licencia es OpenMDW 1.1, una licencia abierta de pesos de modelo que permite uso comercial con condiciones. El repositorio ocupa 76,7 GB e incluye tanto los pesos cuantizados como los suplementos multimodales (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4, base nemotron-3.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | 34: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Nemotron 3.5 de NVIDIA y utiliza una arquitectura etiquetada como gemma4, con capacidad multimodal. El ajuste se realizo mediante LoRA sobre el modelo base sumergoconicio/Clairvoyance-e4b. Los datasets referenciados son nvidia/nemotron-post-training-v3 y nvidia/nemotron-pre-training-datasets, lo que sugiere que el entrenamiento incluyo fases de preentrenamiento y postentrenamiento con datos de NVIDIA.

No se dispone de datos concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La presencia de suplementos mmproj (multimodal projection) confirma que el modelo integra un codificador visual proyectado al espacio de representacion del modelo de lenguaje, habilitando entrada de imagenes junto con texto.

## Capacidades

- Generacion de texto conversacional en 34 idiomas, con soporte nativo de castellano.
- Capacidad multimodal: procesamiento de imagenes mediante los ficheros mmproj (Q8_0 y f16).
- Razonamiento y generacion de codigo (capacidad inferida de la familia Nemotron, no verificada en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues amplias: 34 idiomas listados en la model card.
- Formato conversacional (tag `conversational`).

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre 34 idiomas, lo que permite desplegar un asistente conversacional que atienda usuarios en castellano, ingles, aleman, frances, arabe, chino, etc., sin modelos separados por idioma.
- Analisis de imagenes en local: gracias a los suplementos mmproj, se puede ejecutar en un portatil o estacion de trabajo con llama.cpp para tareas de descripcion de imagenes, extraccion de texto (OCR asistido) o respuesta a preguntas sobre capturas, sin enviar datos a la nube.
- Asistente de documentacion tecnica: con cuantizaciones Q4_K_M (5,4 GB) se puede integrar en un IDE o herramienta de escritorio para responder preguntas sobre codigo y documentacion en varios idiomas.
- Prototipado rapido de chatbots: la disponibilidad de GGUF permite desplegar el modelo en Ollama con un solo comando, adecuado para validar ideas de producto antes de invertir en infraestructura GPU.
- Procesamiento de documentos multilingues: clasificacion, resumen y extraccion de informacion de documentos en distintos idiomas usando la ventana de contexto del modelo (longitud no disponible).
- Inferencia en entornos con privacidad estricta: al ejecutarse localmente con llama.cpp, el modelo es adecuado para sectores regulados (sanidad, legal, administracion) donde no se permite enviar datos a APIs externas.
- Educacion y tutoria: generacion de explicaciones y respuestas en el idioma del estudiante, con capacidad de analizar diagramas o imagenes de ejercicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, solo pesos del modelo):
  - Q2_K: ~4,5 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~4,8-5,1 GB
  - IQ4_XS: ~5,2 GB
  - Q4_K_S / Q4_K_M: ~5,3-5,4 GB
  - Q5_K_S / Q5_K_M: ~5,8-5,9 GB
  - Q6_K: ~6,3 GB
  - Q8_0: ~8,1 GB
  - f16: ~15,1 GB
  - Suplemento multimodal mmproj: +0,7 GB (Q8_0) o +1,1 GB (f16)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, las cuantizaciones Q4-Q5 caben en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090); Q8_0 y f16 requieren 12-24 GB o GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q6_K en GPUs de 8 GB o mas; Q8_0 en 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, text-generation-webui). Para el modelo base en safetensors, transformers y vLLM/TGI (no confirmado para esta variante).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Clairvoyance-e4b-GGUF | no disponible | no disponible | si (mmproj) | openmdw-1.1 | GGUF |
| Modelo base Clairvoyance-e4b | no disponible | no disponible | si | openmdw-1.1 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no es posible verificar el rendimiento real frente a alternativas.
- El tamano de parametros no esta disponible; el nombre "e4b" sugiere una variante de aproximadamente 4B, pero no se confirma en la informacion.
- La licencia OpenMDW 1.1 impone condiciones de uso comercial; es necesario revisar el texto completo en https://openmdw.ai/license/1-1/ antes de desplegar en produccion.
- El modelo es una cuantizacion de la comunidad (mradermacher) a partir de un modelo base tambien de la comunidad (sumergoconicio); no es una publicacion oficial de NVIDIA.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- El modelo esta etiquetado como multimodal, pero no se detalla que tipos de entrada visual soporta (imagenes estaticas, video, etc.).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de mitigacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- El repositorio ocupa 76,7 GB, lo que puede ser un problema de almacenamiento si se descargan todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Clairvoyance-e4b-GGUF
- Modelo base: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Clairvoyance-e4b-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Clairvoyance-e4b-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Datasets de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
