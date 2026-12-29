# joshuaswarren/SelfForge-30B-Dense-MLX-4bit

## Resumen

SelfForge-30B-Dense-MLX-4bit es una cuantizacion en 4 bits (MLX) del modelo SelfForge-30B-Dense, publicada por el usuario joshuaswarren. Se distribuye como un modelo de texto independiente para MLX-LM, orientado a ejecucion en Apple Silicon. La cuantizacion se obtuvo fusionando previamente el adaptador Gen-8.2 sobre el modelo base joshuaswarren/Muse-Glimmer-1.5-30B-Heretic y aplicando despues una cuantizacion afín de 4 bits con grupos de 64.

El modelo se presenta como una variante destilada/ajustada con el adaptador Gen-8.2 sobre una arquitectura base de tipo transformer denso de aproximadamente 30B parametros (segun la nomenclatura del nombre del repositorio). Su interes principal para desarrolladores es ofrecer una opcion de inferencia local en equipos Apple Silicon con cuantizacion MLX, lo que reduce los requisitos de memoria frente a los pesos en precision completa.

La licencia es la Researcher Reciprocity License 1.0, una licencia personalizada que no debe confundirse con licencias permisivas estandar. El repositorio es de reciente creacion (29 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla la arquitectura interna del modelo base; inferido de la nomenclatura "Dense") |
| Parametros totales | No disponible de forma verificada (el nombre indica 30B; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín (MLX), con grupos de 64 |
| Idiomas soportados | Ingles (en) |
| Licencia | Researcher Reciprocity License 1.0 (licencia "other" personalizada) |
| Formato de pesos | Safetensors (MLX); tamano del repo: 15,7 GB |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura del modelo base SelfForge-30B-Dense (tipo de atencion, numero de capas, dimensiones ocultas, etc.). La model card indica que el adaptador Gen-8.2 se fusiona sobre Muse-Glimmer-1.5-30B-Heretic antes de la cuantizacion, lo que sugiere un ajuste fino con adaptadores (posiblemente LoRA o similar) que posteriormente se integran en los pesos base. La cuantizacion emplea una cuantizacion afín de 4 bits con grupos de 64, un esquema tipico de MLX.

No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del modelo.

## Capacidades

- Generacion de texto en ingles.
- Generacion de codigo (etiqueta "code" en los tags del repositorio).
- Modo conversacional (etiqueta "conversational").
- Ejecucion optimizada en Apple Silicon mediante MLX-LM.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Soporte multilingue: unicamente ingles segun los metadatos.

## Casos de uso

- Asistentes de escritura y generacion de texto local en Macs con Apple Silicon: el modelo puede ejecutarse con MLX-LM en memoria unificada del chip, lo que permite prototipar generacion de texto sin depender de una GPU dedicada.
- Generacion y revision de codigo en el puesto de trabajo del desarrollador: la etiqueta "code" indica que el modelo esta orientado parcialmente a tareas de programacion, util para autocompletado o explicacion de fragmentos en editores locales.
- Experimentacion academica con adaptadores y cuantizacion: el repositorio ilustra un flujo completo de fusion de adaptador Gen-8.2 y cuantizacion MLX 4-bit, util para investigadores que quieran replicar o estudiar ese pipeline.
- Prototipado conversacional offline: el modelo puede emplearse en demos de chat con privacidad total al ejecutarse localmente, evitando el envio de datos a APIs externas.
- Evaluacion comparativa de cuantizacion: sirve como punto de partida para medir el impacto de la cuantizacion afín 4-bit frente a los pesos del modelo base SelfForge-30B-Dense.
- Aprendizaje de despliegue MLX: la model card incluye un comando directo (`mlx_lm.generate`) que facilita la integracion en scripts y notebooks para formacion o pruebas de infraestructura.
- Generacion de respuestas en pipelines de procesamiento de texto en ingles donde el requisito de memoria es un factor limitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de pesos: el repositorio ocupa 15,7 GB, coherente con una cuantizacion de 4 bits de un modelo de ~30B (si bien el recuento de parametros no esta verificado y no se debe inferir VRAM exacta a partir del nombre).
- Hardware objetivo: Apple Silicon con MLX (M1, M2, M3, M4 y variantes Pro/Max/Ultra). Se requiere memoria unificada suficiente para los ~15,7 GB de pesos mas el espacio de trabajo (KV cache, buffers), orientativamente 24 GB o mas de memoria unificada.
- GPU dedicadas (NVIDIA/AMD): no es el objetivo declarado; el modelo esta empaquetado en formato MLX, no GGUF ni safetensors convencional para vLLM.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`), y potencialmente herramientas compatibles con MLX; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria: no se dispone de benchmarks, parametros verificados ni contexto del modelo, por lo que no se ofrecen comparaciones con alternativas como Llama, Qwen o Mistral en versiones cuantizadas.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 30B proviene unicamente del nombre del repositorio.
- No hay informacion sobre longitud de contexto, arquitectura interna ni datos de entrenamiento.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia no estandar (Researcher Reciprocity License 1.0): es imprescindible revisar sus terminos antes de cualquier uso comercial o de redistribucion; no puede asumirse uso comercial libre.
- Repositorio nuevo con 0 descargas y 0 likes: sin validacion de la comunidad, puede contener errores no detectados.
- Riesgo de alucinacion no cuantificado ni evaluado.
- El modelo depende del ecosistema MLX; su uso en otros entornos (vLLM, llama.cpp) no esta soportado de forma nativa.
- Al ser una cuantizacion 4-bit, es esperable cierta perdida de calidad frente al modelo base SelfForge-30B-Dense, pero no se han publicado mediciones del degradado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/joshuaswarren/SelfForge-30B-Dense-MLX-4bit)
- [Modelo base SelfForge-30B-Dense](https://huggingface.co/joshuaswarren/SelfForge-30B-Dense)
- [Adaptador Gen-8.2](https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/tree/gen-8.2/gen8.2/mlx)
- [Modelo Muse-Glimmer-1.5-30B-Heretic](https://huggingface.co/joshuaswarren/Muse-Glimmer-1.5-30B-Heretic/tree/fdafc22b83f1f66c0e238e76bdf3e1133d45b666)
- [Licencia Researcher Reciprocity License 1.0](https://huggingface.co/joshuaswarren/SelfForge-30B-Dense/blob/main/researcher-reciprocity-license-1.0.txt)
