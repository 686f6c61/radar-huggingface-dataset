# 0xzknw/LFM3-VL-2B-EXL3-8bpw

## Resumen

LFM3-VL-2B-EXL3-8bpw es una cuantizacion en formato EXL3 a 8 bits por peso del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario 0xzknw. No se trata de un modelo entrenado desde cero, sino de un checkpoint convertido para su uso con el runtime ExLlamaV3 y con la aplicacion MLXL3 orientada a Apple Silicon. El pipeline declarado es image-text-to-text, por lo que acepta entradas de imagen y texto y genera texto.

El modelo base pertenece a la familia LFM3 de Liquid AI, de la que este checkpoint hereda arquitectura, tokenizador y capacidades. El repositorio contiene 1.354.003.456 parametros reales segun los safetensors, lo que se aproxima a la denominacion comercial de 2B del modelo original. El peso total del repositorio es de 2,7 GB, coherente con una cuantizacion de 8 bits por peso.

La relevancia de esta ficha es practica: permite ejecutar un modelo vision-lenguaje de aproximadamente 1,35 mil millones de parametros en hardware de consumo, incluidos equipos Apple Silicon, mediante un formato de cuantizacion especifico (EXL3 MCG). No es un modelo para produccion a gran escala, sino una opcion para prototipado local, pruebas de concepto y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base LFM3-VL; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.354.003.456 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8 bits por peso (8bpw), con proyecciones de lenguaje y vision calibradas |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors en formato EXL3 (no son pesos BF16 ordinarios); requiere runtime compatible con EXL3 MCG |

## Arquitectura y entrenamiento

El checkpoint es una conversion del modelo LiquidAI/LFM3-VL-2B, por lo que su arquitectura subyacente corresponde a la del modelo base de Liquid AI, un transformer multimodal capaz de procesar imagenes y texto. La informacion proporcionada no detalla el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento original. Tampoco se especifica si el modelo base uso RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica de este repositorio concreto es la cuantizacion EXL3. Segun la model card, se aplicaron proyecciones de lenguaje y vision calibradas a 8 bits. La validacion reportada es limitada: sobre una imagen sintetica reservada y 24 posiciones de texto, la KL multimodal muestreada fue de 0,002094 y la L2 relativa de caracteristicas de 0,010045. El propio autor advierte que son comprobaciones numericas estrechas y no un benchmark general de VQA. Los archivos se copiaron sin modificar desde un repositorio anterior multi-variante ya retirado.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), incluyendo descripcion de imagenes y respuesta a preguntas visuales.
- Conversacion multi-turno, segun la etiqueta "conversational" del repositorio.
- Procesamiento conjunto de lenguaje y vision mediante proyecciones cuantizadas calibradas.
- Compatibilidad con el runtime ExLlamaV3 y con la aplicacion MLXL3, que incluye chat, un agente y un servidor compatible con la API de OpenAI.
- Soporte de tool calling y de agentes: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Prototipado local de asistentes visuales: permite probar flujos de pregunta-respuesta sobre imagenes en un portatil Apple Silicon sin depender de la nube, gracias al formato EXL3 y a MLXL3.
- Descripcion automatica de imagenes en lotes pequenos: util para etiquetar o resumir contenido visual en entornos de desarrollo y pruebas.
- Servidor local compatible con OpenAI: MLXL3 expone una API compatible, lo que permite integrar el modelo en aplicaciones existentes que ya consumen ese formato sin reescribir el cliente.
- Evaluacion de cuantizaciones: sirve como referencia para comparar la perdida de fidelidad de EXL3 a 8bpw frente a los pesos originales en tareas multimodales.
- Educacion e investigacion: modelo de tamano contenido para experimentar con pipelines vision-lenguaje y con tecnicas de cuantizacion en hardware asequible.
- Demos y pruebas de concepto en el borde: al ocupar 2,7 GB en disco y requerir un runtime ligero, encaja en escenarios de demostracion sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia numerica son las metricas de fidelidad de la cuantizacion (KL multimodal de 0,002094 y L2 relativa de 0,010045 sobre una imagen sintetica y 24 posiciones de texto), que no constituyen un benchmark de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB de pesos en disco; el consumo en memoria es del orden de esa cifra mas el overhead del runtime, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; el formato EXL3 y la aplicacion MLXL3 estan orientados a Apple Silicon (Metal).
- Cabe en GPU de consumo: si, por el tamano del checkpoint (2,7 GB); en Apple Silicon se ejecuta mediante MLXL3.
- Opciones de despliegue: ExLlamaV3 y MLXL3 (con servidor compatible con OpenAI). Otros runtimes como llama.cpp, Ollama, vLLM o TGI no estan confirmados para EXL3 MCG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-EXL3-8bpw (este) | 1.354.003.456 | no disponible | EXL3 safetensors | LFM Open License v1.0 | Hugging Face, runtime ExLlamaV3/MLXL3 |
| LiquidAI/LFM3-VL-2B (base) | ~2B (denominacion comercial) | no disponible | BF16 safetensors | LFM Open License v1.0 | Hugging Face |
| Otros modelos vision-lenguaje de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion de la cuantizacion es muy limitada (una imagen sintetica y 24 posiciones de texto); no garantiza un comportamiento equivalente al modelo base en tareas reales de VQA.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este checkpoint.
- Idiomas soportados no documentados; no se puede asumir un buen rendimiento en castellano sin pruebas.
- Longitud de contexto no disponible, lo que dificulta planificar casos de uso con documentos o conversaciones largas.
- La licencia LFM Open License v1.0 impone condiciones especificas; es necesario revisar el archivo LICENSE y el NOTICE antes de cualquier uso comercial.
- El checkpoint esta ligado a runtimes concretos (ExLlamaV3, MLXL3); no es un formato universal y puede no cargar en otras herramientas.
- El repositorio tiene muy poca traccion (95 descargas, 0 likes) y procede de un repositorio multi-variante retirado, por lo que la trazabilidad depende de los archivos de evidencia incluidos.
- No hay informacion sobre sesgos conocidos del modelo base en la documentacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xzknw/LFM3-VL-2B-EXL3-8bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Aplicacion MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/0xzknw
- Model card de origen archivada: SOURCE_MODEL_CARD.md (en el repositorio)
- Documentacion de la variante: UPSTREAM_MODEL_CARD.md (en el repositorio)
- Informes de validacion: source-evidence/validation/ (en el repositorio)
- Manifiesto de origen: source-evidence/manifest.json (en el repositorio)
