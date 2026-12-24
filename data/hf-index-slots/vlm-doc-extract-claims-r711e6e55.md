# hf-index-slots/vlm-doc-extract-claims-r711e6e55

## Resumen

VLM-doc-extract-claims-r711e6e55 es un modelo de vision-lenguaje afinado a partir de Qwen/Qwen3-VL-2B-Instruct, desarrollado por el usuario hf-index-slots, especializado en la extraccion estructurada de campos a partir de formularios de reclamaciones de seguros. Recibe una imagen del documento (escaneo o fotografia de movil) y un prompt de texto, y devuelve un unico objeto JSON con nueve campos normalizados.

Con 2.127.532.032 parametros y pesos completos en safetensors sin codigo remoto ni adaptadores, el modelo resuelve un caso de uso de automatizacion documental concreto: convertir documentos manuscritos o escaneados en datos estructurados consumibles por sistemas de gestion de siniestros. Su relevancia radica en que combina el entendimiento visual del modelo base Qwen3-VL con un esquema de salida estricto y reglas de normalizacion de fechas, importes y categorias.

Ha sido entrenado sobre 2.000 escaneos etiquetados del split `train` de `hf-index-slots/fx-vlm-doc-extract-claims`, con aumento de datos en tiempo de ejecucion para simular fotografias de movil, lo que permite cubrir tanto captura por escaner plano como captura movil. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, `model_type: qwen3_vl`) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no especifica cuantizaciones) |
| Idiomas soportados | no disponible en metadatos; el autor indica formularios en ingles y frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo 4,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal vision-lenguaje de 2,13B de parametros que procesa imagenes y texto para generar texto. El afinado se realizo con LoRA sobre todas las capas lineales, incluida la torre de vision, seguido de la fusion del adaptador en los pesos base y el guardado del modelo completo en safetensors sin codigo remoto.

El entrenamiento se realizo sobre 2.000 escaneos planos etiquetados del split `train` de `hf-index-slots/fx-vlm-doc-extract-claims`, con aumento de datos en tiempo de ejecucion que simula fotografias de movil mediante rotacion, deformacion de perspectiva, cambios de iluminacion y artefactos JPEG. El formato de salida esperado es un objeto JSON de una sola linea con las claves `claim_number`, `policy_number`, `policyholder`, `date_of_loss`, `claim_type`, `amount_claimed`, `postcode`, `police_report` y `attachments`, con reglas de normalizacion especificas (fechas `YYYY-MM-DD`, nombre y apellido en ese orden, `claim_type` entre `THEFT`, `WATER`, `FIRE`, `COLLISION`, `GLASS`, `STORM`, `police_report` como `YES` o `NO`, numero decimal con punto para `amount_claimed`, entero 0-5 para `attachments`). No se documentan detalles sobre datos de post-entrenamiento como RLHF o DPO.

## Capacidades

- Extraccion de campos de formularios de reclamaciones a partir de imagenes de documentos, con salida JSON estructurada.
- Comprension de texto manuscrito en formularios, tanto en escaneos planos como en fotografias de movil con perspective warp, rotaciones y artefactos JPEG.
- Normalizacion de campos segun reglas fijas: fechas, importes, categorias de siniestro y presencia de partes policiales y adjuntos.
- Enfoque en documentos en ingles y frances (segun la descripcion del autor).
- Conversacion multimodal (`conversational`, pipeline `image-text-to-text`): el autor especifica un turno de usuario con la imagen seguida del texto `Extract the claim form fields as JSON.`.
- Decodificacion greedy recomendada por el autor, con maximo de 256 tokens nuevos.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Tramitacion de siniestros en aseguradoras: ingesta de parte de reclamacion escaneado o fotografiado y conversion directa a JSON con numeros de poliza, siniestro e importe, para alimentar el sistema de expedientes sin revisión manual campo por campo.
- Digitalizacion de archivos historicos: procesamiento por lotes de formularios en papel almacenados en repositorios fisicos, normalizando fechas e importes a formatos estándar para carga en ERP o base de datos.
- Asistentes para agentes de seguros: extraccion prioritaria de datos clave (`claim_number`, `amount_claimed`, `claim_type`) en el punto de atencion al cliente para reducir el tiempo de captura presencial.
- Flujos de gestion documental para correduria: ingesta de partes enviados por clientes mediante fotos de movil, aprovechando el entrenamiento con aumento de datos de tipo fotografia movil.
- Integracion en pipelines de automatizacion de seguros con Python y `transformers` ≥ 5.27.0, cargando el modelo en bfloat16 y usando decodificacion greedy con un limite fijo de 256 tokens para controlar costes.
- Deteccion de siniestros destructivos para priorizacion: `claim_type` entre `FIRE`, `WATER`, `STORM`, `THEFT`, `COLLISION` o `GLASS` permite enrutar automaticamente a los equipos correspondientes.
- Control de documentacion incompleta: los campos `police_report` y `attachments` (0-5) permiten detectar reclamaciones sin parte policial o sin adjuntos antes de asignar un tramitador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en safetensors de 4,3 GB de tamano de repo; con 2,13B parametros en bfloat16 la huella de pesos ronda los 4,2 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de modelo, en bfloat16 se requiere aproximadamente 6-8 GB contando pesos y activaciones moderadas, y menos en cuantizacion 8 bits o 4 bits (no publicada).
- GPU recomendadas: no disponibles en la informacion; por tamano, GPUs con 8 GB o mas de VRAM como RTX 3070, RTX 4070, RTX 4090, A10G, L4 o A100/H100 deberian gobernar el modelo.
- Cabe en GPU consumer de gama media (8 GB o superior) si se usa bfloat16 o cuantizacion; no hay datos oficiales sobre cuantizaciones disponibles.
- Opciones de despliegue: `transformers` ≥ 5.27.0 con `AutoProcessor` y `AutoModelForImageTextToText`, `trust_remote_code=False`, `use_safetensors=True`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI. Los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| vlm-doc-extract-claims-r711e6e55 | 2,13B | no disponible | apache-2.0 | Extraccion JSON de partes de reclamacion, EN/FR | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | ~2,1B | no disponible | no disponible | VLM generalista, base de este modelo | Hugging Face |
| hf-index-slots/fx-vlm-doc-extract-claims | no disponible | no disponible | no disponible | Dataset de 2.000 escaneos etiquetados | Hugging Face |

El modelo aqui tratado es un ajuste especifico del Qwen3-VL-2B-Instruct para un esquema de salida fijo; frente al base generalista, gana en consistencia de formato JSON y normalizacion, pero pierde generabilidad fuera del dominio de formularios de reclamaciones. No se dispone de benchmarks comparativos ni de alternativas adicionales documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta analisis de sesgo.
- Riesgo de alucinacion: el modelo fue entrenado sobre 2.000 ejemplos y con un esquema de 9 campos; en documentos fuera de distribucion (otros formatos de formulario, manuscritos ilegibles) puede inventar valores o devolver campos vacios o mal normalizados.
- Dominio restringido: solo cubre formularios de reclamaciones de seguros con el esquema de 9 campos; no es un modelo de OCR general ni de extraccion de otros documentos.
- Contexto y longitud no documentados: no se informa la ventana de contexto del modelo ni el limite de resolucion de imagen admitido.
- Idiomas: la model card menciona ingles y frances; los metadatos del Hub indican idiomas no disponibles, por lo que el soporte real fuera de esos dos idiomas es incierto.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones heredadas del modelo base Qwen/Qwen3-VL-2B-Instruct (no detalladas en esta informacion).
- Version de `transformers`: el autor exige transformers ≥ 5.27.0, lo que puede limitar entornos de produccion con versiones anteriores.
- Produccion: se recomienda decodificacion greedy y maximo de 256 tokens nuevos segun el autor; no hay informacion publicada sobre latencia, throughput ni pruebas con documentos reales fuera del conjunto de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks publicados; conviene validar exhaustivamente en datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/vlm-doc-extract-claims-r711e6e55
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-index-slots/fx-vlm-doc-extract-claims
