# divyajot5005/sys1-extract-v4

## Resumen

sys1-extract-v4 es un modelo de lenguaje especializado en extraccion estructurada de informacion (structured extraction) publicado por el usuario divyajot5005 en Hugging Face. Se distribuye como un fine-tuning sobre la familia Qwen3.5 (etiqueta de arquitectura `qwen3_5_text`), con 2.905.616.896 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos densos de aproximadamente 3.000 millones de parametros. Su proposito declarado es recibir el texto de un documento, una peticion de extraccion y un esquema JSON a traves de una API compatible con chat completions, y devolver un objeto JSON conforme a ese esquema.

El modelo resulta relevante para flujos de trabajo donde se necesita convertir documentos no estructurados (facturas, contratos, informes, correos) en datos estructurados y validables por maquina, sin depender de un modelo de proposito general de gran tamano. Al estar afinado especificamente para la tarea, un modelo de 3.000 millones de parametros puede ofrecer latencia y coste de inferencia bajos frente a alternativas de mayor tamano, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La informacion publicada es escasa: la model card es minima, no se detallan datos de entrenamiento, composicion del dataset, idiomas soportados ni resultados de benchmarks. El repositorio ocupa 7,0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere una publicacion muy reciente y sin validacion comunitaria todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, etiqueta `qwen3_5_text`) |
| Parametros totales | 2.905.616.896 (aproximadamente 2,9 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye pesos en safetensors; se menciona `compressed-tensors` como tag) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso de la familia Qwen3.5, segun la etiqueta `qwen3_5_text` y la libreria `transformers`. El modelo se presenta como un fine-tuning orientado a extraccion estructurada: recibe texto de documento, instruccion de extraccion y un esquema JSON, y genera un objeto JSON. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento, etc.).

El repositorio incluye pesos modificados, configuracion y activos de tokenizer, y lleva la etiqueta `compressed-tensors`, lo que indica que puede contener pesos comprimidos o cuantizados ademas de los safetensors estandar. No se detalla el esquema de compresion ni los niveles de cuantizacion disponibles.

## Capacidades

- Generacion de texto y salida en formato JSON conforme a un esquema proporcionado por el usuario.
- Extraccion estructurada de informacion a partir de texto de documentos.
- Integracion via API compatible con chat completions (tag `endpoints_compatible`).
- Soporte de conversacion multi-turno (tag `conversational`).
- Capacidad de seguir instrucciones de extraccion junto con un esquema JSON como restriccion de salida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de una factura y un esquema JSON con campos como numero de factura, fecha, emisor, base imponible e IVA, y devuelve el objeto estructurado listo para insertar en un ERP o base de datos.
- Procesamiento de contratos: a partir del texto de un contrato y un esquema con partes, vigencia, clausulas y penalizaciones, el modelo genera un JSON que alimenta un sistema de gestion documental o de revision legal asistida.
- Enriquecimiento de correos y formularios: se envian correos de clientes junto con un esquema de campos (producto, incidencia, prioridad) para clasificar y estructurar automaticamente las solicitudes en un sistema de tickets.
- Extraccion de entidades de informes financieros: con un esquema de metricas (ingresos, margen, deuda), el modelo convierte informes en texto a registros comparables para analisis y reporting.
- Normalizacion de datos de CV y candidatos: dado el texto de un curriculum y un esquema con formacion, experiencia y habilidades, el modelo produce registros estructurados para un ATS.
- Pipelines de ingestion documental a gran escala: al ser un modelo de aproximadamente 2,9 mil millones de parametros con licencia Apache 2.0, puede desplegarse en infraestructura modesta y procesar lotes de documentos con coste controlado, integrándose en colas de trabajo o funciones serverless.
- Extraccion desde APIs de chat: al ser compatible con endpoints de chat completions, puede conectarse directamente a plataformas de inferencia gestionada sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 5,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa en torno a 7-8 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3 GB para pesos; en 4 bits, aproximadamente 1,5-2 GB para pesos.
- GPU recomendadas: A100, H100, L40S o similares para despliegues de produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y cargas moderadas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmado en el repositorio), y plataformas compatibles con endpoints de chat completions.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-extract-v4 | 2,9 mil millones | no disponible | Extraccion estructurada JSON (fine-tuning de Qwen3.5) | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 mil millones | 32.768 tokens (tipico en la familia) | Proposito general con buen seguimiento de instrucciones | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,2 mil millones | 128.000 tokens | Proposito general, multilingue | Llama 3.2 Community License | Hugging Face / Meta |
| Phi-3.5-mini-instruct | 3,8 mil millones | 128.000 tokens | Proposito general, razonamiento y codigo | MIT | Hugging Face |

La comparativa es orientativa: no se dispone de datos de rendimiento de sys1-extract-v4 que permitan una comparacion cuantitativa con estas alternativas. La ventaja principal del modelo es su especializacion en extraccion JSON y su licencia permisiva; la desventaja es la ausencia de benchmarks publicados y de informacion sobre contexto e idiomas.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real en tareas de extraccion no esta validado de forma independiente.
- La model card es minima: no se documentan datos de entrenamiento, idiomas, longitud de contexto ni proceso de alineacion.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar valores para campos del esquema cuando la informacion no esta presente en el documento; se recomienda validacion posterior contra el esquema y reglas de negocio.
- Riesgo de incumplimiento del esquema JSON en casos limite; conviene usar validadores y reintentos.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset ni sobre evaluaciones de sesgo.
- Limitaciones de idioma: no se especifican los idiomas soportados; el rendimiento fuera del ingles o del chino (idiomas habituales en la familia Qwen) es incierto.
- El repositorio incluye pesos modificados y activos de tokenizer; conviene verificar la integridad y procedencia antes de desplegar en produccion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; no impone restricciones adicionales conocidas.
- Modelo sin traccion comunitaria (0 descargas, 0 likes en la consulta), lo que reduce la confianza en su mantenimiento y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/divyajot5005/sys1-extract-v4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
