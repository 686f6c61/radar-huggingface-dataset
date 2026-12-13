# AceVikings/system-one-qwen3.5-9b-ocr-layout-refined-fp8

## Resumen

System One OCR Layout Refined FP8 es un modelo de texto derivado de Qwen/Qwen3.5-9B, publicado por el usuario AceVikings, especializado en la extraccion de JSON estructurado a partir de documentos ya convertidos a texto (OCR, correos electronicos y transcripciones). No procesa imagenes: recibe un contexto, una tarea y un esquema de salida en el mensaje de usuario, y devuelve un JSON que debe ajustarse a dicho esquema. El modelo conserva el tokenizador, la plantilla de chat y la licencia Apache 2.0 del modelo base.

Tecnicamente, el autor partio del adaptador de lenguaje "OCR Layout", lo entreno durante 160 actualizaciones adicionales, lo fusiono en el checkpoint de Qwen3.5-9B (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y exporto el backbone de texto junto con la cabeza de salida, con 8.953.803.264 parametros. Los pesos de proyeccion se cuantizaron a FP8 E4M3 con escalas FP32 compartidas en 152 grupos de capas lineales fusionadas (248 matrices), mientras que las activaciones usan escalado dinamico.

Su relevancia es practica: ofrece un modelo de 9B en FP8 listo para servir con vLLM 0.35.0, orientado a pipelines de extraccion documental con salida estructurada y temperatura 0. Es un artefacto muy reciente (creado el 13 de diciembre de 2026) sin descargas ni likes, por lo que su validacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B (tag `qwen3_5_text`), backbone de texto y cabeza de salida exportados |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 en 248 matrices de proyeccion con escalas FP32 compartidas en 152 grupos de capas lineales fusionadas; activaciones con escalado dinamico; embeddings, cabeza de salida y pesos no de proyeccion en precision original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,0 GB), libreria vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9B parametros heredado de Qwen3.5-9B. El autor continuo el entrenamiento del adaptador de lenguaje "OCR Layout" durante 160 actualizaciones, lo fusiono en el checkpoint base indicado y exporto unicamente el backbone de texto y la cabeza de salida. No se detalla la composicion del dataset, el numero de tokens ni si hubo fases de RLHF o DPO; la model card solo indica el ajuste orientado a extraccion de JSON desde texto.

La innovacion principal es la cuantizacion: 248 matrices de proyeccion se convirtieron a FP8 E4M3 con escalas FP32 compartidas dentro de cada uno de los 152 grupos de lineales fusionadas, y las activaciones emplean escalado dinamico. El resto de pesos mantiene su precision de origen. La configuracion del repositorio selecciona automaticamente el FP8 serializado al servir con vLLM 0.35.0.

## Capacidades

- Extraccion de JSON estructurado a partir de texto: OCR, correos electronicos y transcripciones, con contexto, tarea y esquema de salida proporcionados por el usuario.
- Generacion de texto conversacional y `text-generation` como pipeline declarado.
- Salida condicionada a un esquema (structured output), con validacion posterior recomendada por el autor.
- Uso con temperatura 0 y etiquetas think desactivadas (`chat_template_kwargs.enable_thinking = false`) para extraccion determinista.
- No procesa imagenes: no es un modelo multimodal ni acepta ficheros de imagen.
- Soporte de tool calling, agentes, vision, audio o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: tras aplicar OCR externo, el modelo recibe el texto y un esquema JSON con campos como importe, fecha e IVA, y devuelve los valores respaldados por el texto fuente; es adecuado porque el autor lo entreno especificamente para este tipo de extraccion.
- Procesamiento de correos electronicos: se le pasa el cuerpo del mensaje como contexto y un esquema con remitente, asunto e importe para poblar un CRM o un sistema de tickets, aprovechando la salida estructurada y la temperatura 0.
- Transcripcion de reuniones a datos accionables: a partir de una transcripcion textual, extrae acuerdos, responsables y fechas en un JSON validable, lo que encaja con el caso de uso declarado de transcripciones.
- Enriquecimiento de pipelines ETL documentales: sirve como etapa de normalizacion entre un OCR y una base de datos, con validacion del JSON contra el esquema antes de la insercion.
- Extraccion de datos de contratos y polizas: el contexto largo del documento se envia como texto y el modelo devuelve clausulas y partes en un esquema fijo, reduciendo el trabajo manual de revision.
- Servicio interno de extraccion con vLLM: despliegue con `vllm serve ... --dtype bfloat16 --reasoning-parser qwen3` sobre hardware compatible con FP8, con throughput superior al de un modelo de 9B en BF16 gracias a la cuantizacion.
- Generacion de formularios prellenados: a partir de texto libre del usuario, el modelo produce el JSON que alimenta la interfaz, siempre con validacion de esquema en el servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 11,0 GB en safetensors; en FP8 la inferencia requiere del orden de 10-12 GB de VRAM para pesos, mas memoria para cache KV y activaciones. Cifras exactas no disponibles.
- GPU recomendadas: hardware compatible con FP8, como NVIDIA H100, H200, L40S o A100 (este ultimo con soporte FP8 limitado segun la version de vLLM). El autor exige hardware compatible con FP8 y vLLM 0.35.0.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; el soporte FP8 en estas tarjetas depende de la version de vLLM y no esta documentado en la informacion proporcionada.
- Opciones de despliegue: vLLM 0.35.0 con `--dtype bfloat16 --reasoning-parser qwen3`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| System One OCR Layout Refined FP8 | 8.953.803.264 | No disponible | safetensors FP8 | Apache 2.0 | Especializado en extraccion JSON desde texto; requiere vLLM 0.35.0 |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | safetensors | Apache 2.0 | Modelo generalista del que deriva; sin ajuste especifico de extraccion |
| Alternativas de extraccion documental de ~9B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- No lee imagenes: solo acepta texto; el OCR debe realizarse con un sistema externo.
- El propio autor advierte de que se deben comprobar valores numericos, elementos ausentes y la validez del esquema antes de usar la salida.
- Riesgo de alucinacion inherente a los modelos generativos: puede inventar valores no presentes en el contexto, por lo que la validacion contra el esquema y la fuente es obligatoria.
- Modelo sin descargas ni likes y con validacion independiente inexistente; no hay benchmarks publicados.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o del castellano no esta garantizado.
- Longitud de contexto no documentada, lo que impide planificar documentos largos con seguridad.
- Requiere vLLM 0.35.0 y hardware compatible con FP8; el despliegue en otras pilas o GPUs no esta soportado segun la model card.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/system-one-qwen3.5-9b-ocr-layout-refined-fp8
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
