# mradermacher/DarkLily-12B-i1-GGUF

## Resumen

DarkLily-12B-i1-GGUF es la version cuantizada en formato GGUF del modelo DarkLily-12B, un modelo de lenguaje de 12.247.782.400 parametros desarrollado originalmente por el usuario yamatazen y cuantizado por mradermacher mediante la herramienta de cuantizacion con matrices de importancia (imatrix). Se trata de un modelo resultante de una fusion (merge) de otros modelos, generada con mergekit usando el metodo SLERP, orientado a tareas conversacionales en ingles y japones.

La relevancia de esta publicacion radica en que ofrece una amplia gama de cuantizaciones (desde IQ1_S de 3,1 GB hasta Q6_K de 10,2 GB) que permiten ejecutar un modelo de 12B parametros en hardware de consumo, desde GPUs con 4-6 GB de VRAM hasta estaciones de trabajo con 12 GB o mas. El repositorio incluye tambien el fichero imatrix original, util para generar cuantizaciones personalizadas.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y modificacion, y esta etiquetado como compatible con endpoints de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fusion SLERP via mergekit del modelo base DarkLily-12B) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (formato i1 con imatrix) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

DarkLily-12B es un modelo de arquitectura transformer de 12.247.782.400 parametros obtenido mediante una fusion de modelos (model merge) realizada con mergekit empleando el metodo SLERP (Spherical Linear Interpolation). Este tipo de fusion combina los pesos de dos o mas modelos base interpolandolos esfericamente, lo que permite heredar capacidades de los modelos originales sin necesidad de un entrenamiento adicional desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. El proceso de cuantizacion realizado por mradermacher utiliza matrices de importancia (imatrix) calculadas sobre el modelo original, lo que mejora la calidad de las cuantizaciones de baja precision (especialmente las familias IQ) en comparacion con las cuantizaciones estaticas. El autor indica que las cuantizaciones i1 con imatrix ofrecen mejor calidad que las cuantizaciones estaticas equivalentes en tamano.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Modelo orientado a casos de uso conversacionales (etiqueta "conversational").
- Capacidad de ejecucion local mediante llama.cpp y derivados gracias al formato GGUF.
- Compatible con endpoints de inferencia estandar (etiqueta "endpoints_compatible").
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modos de pensamiento.

## Casos de uso

- Asistente conversacional local en japones e ingles: el modelo puede desplegarse en un portatil o estacion de trabajo con una cuantizacion Q4_K_M (7,6 GB) para mantener conversaciones multi-turno sin depender de la nube, gracias a su tamano de 12B parametros que cabe en GPUs de consumo.
- Prototipado rapido de aplicaciones de chat: con la cuantizacion IQ3_M (5,8 GB) se puede integrar en un backend basado en llama.cpp u Ollama para desarrollar y probar interfaces conversacionales antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos limitados: las cuantizaciones IQ2_M (4,5 GB) o Q3_K_M (6,2 GB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM, util para demos en equipos modestos.
- Fine-tuning ligero y adaptacion: al estar bajo licencia Apache 2.0 y disponible el modelo base en formato transformers, se puede partir del modelo original para ajuste fino con LoRA en tareas especificas de dominio en ingles o japones.
- Investigacion sobre fusion de modelos: el modelo sirve como caso de estudio de los efectos de la fusion SLERP en modelos de 12B parametros, permitiendo comparar el comportamiento del modelo fusionado frente a sus componentes originales.
- Despliegue en servidores de inferencia autoalojados: las cuantizaciones Q5_K_M (8,8 GB) y Q6_K (10,2 GB) ofrecen una calidad cercana al modelo original para servicios de generacion de texto en produccion con requisitos de privacidad de datos.
- Generacion de contenido multilingue ingles-japones: util para traduccion asistida, redaccion bilingue o atencion al cliente en japones con un modelo ejecutable localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - IQ1_S (3,1 GB): ~4 GB de VRAM.
  - IQ2_M (4,5 GB): ~5-6 GB de VRAM.
  - Q3_K_M (6,2 GB): ~7-8 GB de VRAM.
  - Q4_K_M (7,6 GB): ~9-10 GB de VRAM (recomendada por el autor como rapida y de calidad equilibrada).
  - Q5_K_M (8,8 GB): ~10-11 GB de VRAM.
  - Q6_K (10,2 GB): ~12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080, RTX 4090, A100, H100 para las cuantizaciones de mayor calidad; RTX 3060 6 GB o GTX 1660 para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: si, desde GPUs de 6 GB con cuantizaciones IQ2/IQ3 hasta GPUs de 12 GB con Q5/Q6.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base puede ejecutarse con transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DarkLily-12B-i1-GGUF | 12,25B | No disponible | Apache 2.0 | GGUF (i1 imatrix) | Fusion SLERP, ingles y japones |
| DarkLily-12B-GGUF (estatico) | 12,25B | No disponible | Apache 2.0 | GGUF estatico | Mismo modelo, cuantizaciones sin imatrix |
| yamatazen/DarkLily-12B | 12,25B | No disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar |

No se dispone de informacion sobre modelos comparables de otros autores en la misma categoria (fusiones de 12B en ingles/japones) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una fusion SLERP, el modelo puede heredar sesgos y limitaciones de los modelos originales que lo componen; no se detalla cuales son.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- Solo se declaran soporte para ingles y japones; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no esta especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los modelos fusionados pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card del modelo original.
- No hay informacion sobre tool calling, function calling ni capacidades de agente, por lo que no se recomienda su uso en pipelines que dependan de estas funciones sin validacion previa.
- El repositorio ocupa 141,9 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DarkLily-12B-i1-GGUF
- Modelo base: https://huggingface.co/yamatazen/DarkLily-12B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/DarkLily-12B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#DarkLily-12B-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
