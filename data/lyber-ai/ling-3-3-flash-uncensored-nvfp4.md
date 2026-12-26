# lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4

## Resumen

Ling-3.3-flash-UNCENSORED-NVFP4 es una cuantización NVFP4 (4 bits en punto flotante) del modelo multimodal Ling-3.3-flash desarrollado por inclusionAI, publicada por el usuario lyber-ai bajo el nombre de licencia dealignai-community-v0.3. La variante "UNCENSORED" indica una modificación del tuneado de seguridad del modelo base, orientada a eliminar rechazos en dominios sensibles, y se distribuye como un modelo image-text-to-text con capacidad de tool calling y flujos agénticos.

El modelo emplea la arquitectura MoE bailing_moe_v3_vl (Bailing MoE v3 con soporte de visión-lenguaje), presentada con 1M de longitud de contexto y capacidades de razonamiento y decodificación especulativa (dspark). El repositorio ocupa 382,5 GB y se distribuye en formato safetensors con cuantización mixta NVFP4/MXFP8/FP8, pensado para servir con sglang en GPUs Blackwell (por el uso de NVFP4).

Es relevante para desarrolladores que necesitan un modelo multimodal de contexto largo para agentes y tool calling, pero con advertencias importantes: el acceso está restringido (gated), la licencia no es estándar (dealignai-community-v0.3) y la variante está explícitamente desalineada de seguridad, lo que introduce riesgos de cumplimiento en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), con soporte vision-lenguaje; requiere custom_code |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tag 1m-context) |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (cuantizacion mixta de ModelOpt) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | dealignai-community-v0.3 (licencia "other", acceso gated) |
| Formato de pesos | safetensors (8-bit; cuantizacion NVFP4/MXFP8/FP8) |

## Arquitectura y entrenamiento

Se trata de un modelo Mixture-of-Experts multimodal de la familia Bailing MoE v3 (bailing_moe_v3_vl) que acepta entrada de texto e imagen (pipeline image-text-to-text). Incluye atributos para razonamiento, tool calling y operacion agentica, ademas de un mecanismo de decodificacion especulativa etiquetado como "dspark". La longitud de contexto declarada es de 1M tokens, lo que lo posiciona para tareas de contexto muy largo.

La publicación actual no contiene detalles de entrenamiento: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. La modificacion "UNCENSORED" indica que se retiraron o ajustaron sesgos de seguridad del modelo base, pero tampoco hay informacion sobre el metodo (que algoritmo de "abliteration" o desalineacion se aplico). La cuantizacion se realizo con NVIDIA ModelOpt (tags modelopt, nvfp4, mxfp8, fp8) a partir de inclusionAI/Ling-3.3-flash y su variante dspark.

## Capacidades

- Generacion de texto conversacional multi-turno y razonamiento (tag reasoning).
- Vision-lenguaje: entrada de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling (tag tool-calling).
- Capacidades agenticas y razonamiento multi-paso (tag agentic).
- Contexto largo de hasta 1M tokens.
- Habla ingles y chino; no hay datos de otros idiomas.
- Variante "UNCENSORED" orientada a reducir rechazos en temas sensibles.
- Requiere custom_code y el backend sglang para su ejecucion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens, funcionando como base de un asistente con contexto de cliente y politicas corporativas.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite procesar capturas de pantalla, diagramas o formularios junto con texto e integrar tool calling para extraer datos estructurados.
- Agentes con acceso a herramientas: el soporte de tool calling y caracter agentico lo hace adecuado para orquestar APIs en pipelines de automatizacion (busqueda, bases de datos, calculo), ejecutados en sglang.
- Generacion y revision de codigo asistida por imagen: puede interpretar fragmentos de codigo o diagramas de arquitectura en pantallas y responder con texto o llamadas a herramientas.
- Pipelines de investigacion en dominio sensible: la etiqueta UNCENSORED se orienta a entornos de investigacion donde se requiere evaluar respuestas sin filtros de contenido, siempre con supervision y cumplimiento propios.
- Procesos de atencion con contexto masivo: para clasificacion o resumen de expedientes largos (1M de tokens) en un unico paso, sin trocear en fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 382,5 GB en disco; la VRAM de inferencia no puede estimarse de forma fiable porque el numero de parametros no esta disponible.
- La cuantizacion NVFP4 esta orientada a GPU NVIDIA Blackwell; MXFP8/FP8 requiere soporte de FP8 (H100, H200, B200, L40S). No se confirma funcionalidad en GPUs consumer.
- GPU recomendadas: NVIDIA H100/H200/B200 (o superiores) para el formato FP8/NVFP4 y servidor con sglang. No disponible para RTX 4090 ni consumer GPU de forma confirmada.
- Opciones de despliegue: sglang (libreria declarada y backend esperado); no hay indicacion de soporte de llama.cpp, Ollama, TGI o vLLM.
- Rendimiento y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash (inclusionAI) | no disponible | 1M | Si (vision-lenguaje) | no disponible en la informacion | Hugging Face |
| Ling-3.3-flash-UNCENSORED-NVFP4 | no disponible | 1M | Si | dealignai-community-v0.3 (gated) | Hugging Face, gated |
| Ling-3.3-flash-dspark (base especulativo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) ni de otros modelos alternativos de referencia en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la familia Ling-3.3-flash listadas.

## Limitaciones y advertencias

- Sesgos y alineacion: la variante UNCENSORED elimina barreras de seguridad del modelo base; el riesgo de respuestas dañinas o inapropiadas es mayor y exige filtros y revision humana en produccion.
- Riesgo de alucinacion: como todo LLM, puede generar contenido plausible pero incorrecto; no hay evaluaciones publicadas de fiabilidad.
- Idioma: soporte limitado a ingles y chino; no se garantiza castellano ni otros idiomas.
- Contexto: la ventana de 1M tokens es declarada por el tag, sin resultados de calidad en profundidad (needle-in-a-haystack u similares) en la informacion disponible.
- Licencia: dealignai-community-v0.3 es una licencia "other" no estandar; hay que revisar sus terminos antes de uso comercial. El modelo requiere aceptar condiciones (gated) en Hugging Face.
- Formato y compatibilidad: requiere custom_code y sglang; NVFP4 exige GPU Blackwell; el despliegue fuera de ese stack no esta soportado de forma documentada.
- Incertidumbre tecnica: no se han publicado los parametros totales ni activos; el tamano del repo (382,5 GB) no debe usarse para inferir la arquitectura ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Base especulativo: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
