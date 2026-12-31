# mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF

## Resumen

Qwen3.5-4B-SGWealth-v2-GGUF es la version cuantizada en formato GGUF del modelo mundasuto/Qwen3.5-4B-SGWealth-v2, un ajuste fino de la familia Qwen3.5 orientado al dominio de gestion de patrimonio privado en Singapur y al cumplimiento normativo financiero. Lo publica el usuario mundasuto bajo licencia Apache-2.0 como parte de una coleccion de artefactos (BF16, AWQ de 4 bits, adaptador LoRA y este GGUF) acompanada del benchmark SGWealthBench.

El modelo resuelve un problema concreto: ejecutar en local tareas de compliance de riqueza privada, verificaciones KYC y razonamiento sobre tablas financieras sin depender de APIs en la nube, manteniendo los datos sensibles en el dispositivo del usuario. Con 4.205.751.296 parametros y un contexto declarado de hasta 24.576 tokens en llama.cpp, esta pensado para MacBooks, CPU de portatil y GPU de consumo.

Su relevancia actual radica en la combinacion de tamano reducido, cuantizacion lista para Ollama, LM Studio y llama.cpp, y un enfoque explicito en abstencion ante alucinaciones, un requisito critico en dominios regulados donde una respuesta inventada tiene consecuencias legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | no disponible en la model card; 24.576 tokens en el ejemplo de llama.cpp |
| Tipos de cuantizacion | Q4_K_M (2,51 GiB) y Q8_0 (4,17 GiB); tambien existen AWQ de 4 bits y LoRA (163 MB) en repos separados |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de arquitectura en la informacion proporcionada: si emplea atencion completa o lineal, la configuracion de capas, el tipo de normalizacion o si incorpora mecanismos de razonamiento con "etiquetas think" no se detalla mas alla de pertenecer a la familia Qwen3.5. El ejemplo de llama.cpp usa el parametro enable_thinking, lo que indica que el modelo base soporta un modo de razonamiento activable o desactivable.

El artefacto es una cuantizacion cuantizada de mundasuto/Qwen3.5-4B-SGWealth-v2, que a su vez es un ajuste fino del Qwen3.5-4B sobre el dataset mundasuto/SGWealthBench. La model card menciona explicitamente objetivos de "hallucination-abstention" y "regulatory-compliance", es decir, entrenamiento orientado a que el modelo decline responder cuando la informacion no es verificable y a respetar marcos normativos singapurenses. No se proporcionan cifras de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y chino con foco en dominio financiero y de gestion de patrimonio.
- Razonamiento sobre tablas financieras y documentos estructurados.
- Tareas de compliance normativo singapurense: KYC, verificaciones y evaluacion de requisitos regulatorios.
- Mecanismo de abstencion ante alucinaciones: el modelo esta entrenado para declinar responder cuando no dispone de evidencia.
- Modo de razonamiento opcional mediante enable_thinking (activado o desactivado por parametro).
- Conversaciones multi-turno (tag conversational).
- Compatible con endpoints OpenAI mediante llama-server.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agentes multi-paso: no disponibles de forma explicita.

## Casos de uso

- Verificacion KYC automatizada: el modelo procesa fichas de clientes y documentos de identidad textuales para comprobar coherencia y detectar campos incompletos, ejecutandose en local sin exponer datos personales a terceros.
- Revision de cumplimiento normativo MAS/SGX: apoyo en la deteccion de incumplimientos en documentos de fondos o productos financieros, con abstencion cuando la norma no esta cubierta por el conocimiento del modelo.
- Analisis de extractos y tablas de carteras: razonamiento sobre tablas de posiciones, rentabilidades y asignacion de activos en formato texto, aprovechando el contexto de hasta 24.576 tokens.
- Asistente interno de gestores de patrimonio: respuestas multi-turno sobre procesos internos y politicas de la entidad, desplegado en portatiles mediante Ollama o LM Studio.
- Generacion de borradores de informes de idoneidad: redaccion en ingles o chino de resumenes de clientes con campos estructurados, sujetos a revision humana.
- Filtro previo de alucinaciones en pipelines financieros: uso del comportamiento de abstencion como primera capa de control antes de escalar consultas a un modelo mayor o a un analista.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en CPU o GPU de consumo sin llamadas externas, encaja en arquitecturas donde la normativa exige residencia local de la informacion.

## Benchmarks y rendimiento

La model card referencia el benchmark SGWealthBench v2.0 (dataset mundasuto/SGWealthBench), pero no publica en la informacion disponible cifras concretas de evaluacion como MMLU, HumanEval o GSM8K, ni comparativas numericas frente a otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 2,5 GiB de pesos, con overhead de contexto y KV cache; cabria en GPU de 6-8 GB.
- VRAM estimada para Q8_0: aproximadamente 4,2 GiB de pesos, manejable en GPU de 8 GB.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 funcionan pero sobredimensionan el modelo.
- Cabe en GPU de consumo: si, en toda la gama con 8 GB o mas; tambien en MacBook con memoria unificada mediante Ollama.
- Opciones de despliegue: Ollama (ollama run hf.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF:Q4_K_M), llama.cpp con llama-server (API compatible con OpenAI), LM Studio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-SGWealth-v2-GGUF | 4.205.751.296 | no disponible (24.576 en ejemplo) | en, zh | Apache-2.0 | GGUF | Ajuste de dominio financiero singapurense |
| Qwen3.5-4B-SGWealth-v2 (BF16) | 4.205.751.296 | no disponible | en, zh | Apache-2.0 | safetensors (inferido del nombre BF16) | Version sin cuantizar del mismo modelo |
| Qwen3.5-4B base | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo de partida; detalles no incluidos en la informacion |
| Qwen3.5-4B-SGWealth-v2-AWQ-4bit | 4.205.751.296 | no disponible | en, zh | Apache-2.0 | AWQ | Cuantizacion de 4 bits para GPU |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card, aunque el ajuste en un dominio regulatorio concreto puede reducir la generalidad frente al modelo base.
- Riesgo de alucinacion: mitigado mediante entrenamiento en abstencion, pero no eliminado; cualquier salida en contexto regulatorio debe revisarse por un humano cualificado.
- Limitaciones de idioma: solo se declaran ingles y chino; el castellano no esta soportado.
- Alcance normativo: el modelo esta orientado a Singapur; su aplicabilidad a otras jurisdicciones no esta garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y mantencion del aviso de licencia.
- Descargo del autor: la publicacion es investigacion abierta independiente y no esta afiliada a MAS, ABS, SDIC, CPF Board, SGX ni a ninguna entidad financiera, lo que implica que no constituye asesoramiento normativo oficial.
- Caveat de produccion: el ajuste fino y el benchmark asociados proceden de un autor independiente con 657 descargas y 1 like en el repositorio GGUF; conviene validar el comportamiento con datos propios antes de adoptarlo.
- Compatibilidad: al ser GGUF, no es directamente utilizable en pipelines que requieran PyTorch nativo; para eso existen las variantes BF16, AWQ y LoRA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-GGUF
- Modelo base BF16: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2
- Variante AWQ de 4 bits: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-AWQ-4bit
- Adaptador LoRA: https://huggingface.co/mundasuto/Qwen3.5-4B-SGWealth-v2-LoRA
- Dataset y benchmark SGWealthBench: https://huggingface.co/datasets/mundasuto/SGWealthBench
