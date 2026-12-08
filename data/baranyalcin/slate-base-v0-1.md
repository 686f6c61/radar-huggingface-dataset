# baranyalcin/Slate-Base-v0.1

## Resumen

Slate-Base-v0.1 es un modelo de lenguaje compacto de 1.543.714.304 parametros (aproximadamente 1,54 mil millones) desarrollado por el usuario baranyalcin, especializado en extraccion de informacion guiada por esquema (schema-guided information extraction). El modelo recibe un documento y un JSON Schema, y devuelve una linea por cada campo solicitado: `null` cuando la informacion no esta en el texto, o bien una cita del documento (evidencia) opcionalmente seguida del valor extraido. Esta construido como un fine-tune del modelo base Qwen/Qwen2.5-1.5B, con arquitectura transformer tipo Qwen2 y licencia Apache 2.0.

La propuesta de valor del modelo es su ejecucion local en CPU convencional con un consumo de memoria en torno a 2 GB de RAM usando la cuantizacion GGUF de 4 bits (0,99 GB), sin necesidad de API externa ni de librerias de decodificacion restringida. Esto lo situa como una alternativa ligera para pipelines de extraccion estructurada que requieren trazabilidad (cada valor extraido va acompanado de una cita verificable contra el documento fuente) y que no pueden depender de servicios en la nube.

El modelo se distribuye junto a un hermano menor (Slate-Small-v0.1, 0,5B), una version GGUF Q4_K_M para llama.cpp y un adaptador LoRA, lo que facilita su despliegue en entornos con recursos limitados. Su enfoque en salida estructurada y verificabilidad lo hace relevante para tareas de procesamiento documental donde la precision y la auditabilidad priman sobre la generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), fine-tune de Qwen/Qwen2.5-1.5B |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado e inferido con n_ctx=4096 en el ejemplo de llama.cpp; no se especifica contexto maximo oficial |
| Tipos de cuantizacion | GGUF Q4_K_M (0,99 GB); pesos fp16 en el repositorio principal; adaptador LoRA disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp16), GGUF (Q4_K_M), adaptador LoRA |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Libreria | transformers (>=5), llama-cpp-python |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Slate-Base-v0.1 es un fine-tune del modelo Qwen2.5-1.5B, que emplea una arquitectura transformer decoder-only con atencion por causalidad estandar. El modelo se ha especializado mediante ajuste fino supervisado para una unica tarea: la extraccion de campos definidos por un JSON Schema a partir de un documento de entrada. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no incluye estos datos.

La innovacion principal reside en el formato de salida y en el diseno del prompt. El modelo se entrena sin plantilla de chat ni instrucciones: el prompt tiene una estructura fija (`Document:`, `Schema:` con JSON compacto y `Output:`) y el modelo continua tras el ultimo salto de linea hasta emitir el token de fin de secuencia. La salida es una linea por campo en el orden del esquema, con evidencia citada como cadena JSON y, cuando el valor difiere de la evidencia, una flecha `->` seguida del valor tipado. El modelo soporta objetos anidados mediante rutas con puntos (`company.hq`) y arrays de tipos primitivos, pero no soporta booleanos, arrays de objetos ni nombres de propiedad que contengan un punto. Se recomienda decodificacion greedy (temperatura 0) y al menos 1.024 tokens nuevos.

## Capacidades

- Extraccion de informacion guiada por esquema: dado un documento y un JSON Schema, devuelve una linea por campo con valor, evidencia o `null`.
- Salida estructurada con evidencia verificable: cada valor extraido incluye una cita del documento que puede comprobarse con `evidence in document`.
- Manejo de tipos primitivos: `string`, `integer`, `number` y arrays de estos.
- Soporte de objetos anidados mediante rutas con puntos (`company.hq`).
- Deteccion de campos ausentes: emite `null` cuando la informacion no aparece en el texto.
- Ejecucion local en CPU con cuantizacion de 4 bits (aproximadamente 2 GB de RAM).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No soporta booleanos, arrays de objetos ni nombres de propiedad con punto.

## Casos de uso

- Extraccion de datos de contratos y facturas: el modelo recibe el texto del documento y un esquema con campos como `partes`, `fecha`, `importe` o `moneda`, y devuelve cada valor con su cita textual, lo que permite auditar la extraccion contra el original. Es adecuado porque su salida con evidencia facilita la verificacion manual en entornos legales y financieros.
- Procesamiento de notas de prensa y comunicados corporativos: con un esquema de campos como `empresa`, `fecha_anuncio`, `ciudad`, `empleados` o `inversion`, el modelo extrae la informacion estructurada de forma local y sin API, tal como muestra el ejemplo de la model card.
- Enriquecimiento de bases de datos documentales: integrado en un pipeline batch, el modelo procesa lotes de documentos en CPU y rellena tablas con campos normalizados, usando `null` para los ausentes y evidencia para los presentes.
- Extraccion en entornos con requisitos de privacidad: al ejecutarse en CPU local con 2 GB de RAM, permite procesar documentos sensibles sin enviarlos a servicios externos, cumpliendo restricciones de confidencialidad.
- Preprocesamiento para sistemas RAG o de busqueda: la extraccion estructurada con evidencia puede alimentar indices o bases de datos vectoriales con metadatos verificables, mejorando la trazabilidad de las respuestas.
- Prototipado rapido de esquemas de extraccion: al no requerir decodificacion restringida ni librerias adicionales, permite iterar sobre disenos de JSON Schema y validar la calidad de la extraccion con llama.cpp en un portatil convencional.
- Filtrado y clasificacion documental: usando esquemas simples, el modelo puede determinar la presencia o ausencia de campos clave en grandes volumenes de texto, actuando como primer filtro antes de un procesamiento mas costoso.

## Benchmarks y rendimiento

La model card menciona una seccion de evaluacion sobre documentos publicos reales no vistos en entrenamiento, medidos con el GGUF Q4_K_M y generacion greedy en un Intel Core i5-1135G7 con 4 hilos, usando llama-cpp-python 0.3.38. Sin embargo, la informacion proporcionada se interrumpe en la tabla de resultados (columna "Field score" incompleta), por lo que no se dispone de cifras concretas verificables.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB de RAM en CPU con GGUF Q4_K_M (0,99 GB de pesos); aproximadamente 6 GB de RAM con pesos fp16 en transformers (se cargan en float32 y se convierten, segun la model card).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para fp16 (por ejemplo, RTX 3050, RTX 4060, T4); en GPU se carga con `dtype=torch.float16` y `device_map="cuda"`.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM en fp16, y en CPU con el GGUF de 4 bits.
- Opciones de despliegue: llama.cpp (via llama-cpp-python), transformers (>=5), Ollama (a traves del GGUF), TGI (el tag text-generation-inference esta presente, aunque no se detalla configuracion).
- Latencia y throughput estimados: no disponibles de forma cuantitativa; la model card indica ejecucion en CPU con 4 hilos en un i5-1135G7, pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate-Base-v0.1 | 1,54B | 4096 (en ejemplo) | Extraccion guiada por esquema con evidencia | Apache 2.0 | Hugging Face (fp16, GGUF, LoRA) |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 (segun Qwen2.5) | Generacion de texto general | Apache 2.0 | Hugging Face |
| Slate-Small-v0.1 | 0,5B | no disponible | Extraccion guiada por esquema | no disponible | Hugging Face |

La comparativa con alternativas especializadas en extraccion estructurada (por ejemplo, modelos con decodificacion restringida o basados en gramaticas) no esta disponible en la informacion proporcionada. Frente a su modelo base Qwen2.5-1.5B, Slate-Base-v0.1 sacrifica capacidades generales de generacion y multilingues a cambio de una salida estructurada con evidencia verificable y un formato de prompt fijo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-1.5B puede heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: aunque el formato exige evidencia citada, el modelo podria generar citas que no aparezcan literalmente en el documento; la model card recomienda verificar con `evidence in document`.
- Limitaciones de contexto: el ejemplo usa n_ctx=4096; no se especifica el contexto maximo oficial, y esquemas con muchos campos pueden requerir mas de 1.024 tokens nuevos.
- Limitaciones de idioma: solo soporta ingles; no se ha entrenado para castellano ni otros idiomas.
- Limitaciones de esquema: no soporta booleanos, arrays de objetos ni nombres de propiedad que contengan un punto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-1.5B.
- Caveat para produccion: el modelo no tiene plantilla de chat ni instrucciones; el prompt debe seguir exactamente el formato documentado, y se recomienda decodificacion greedy (temperatura 0).
- El modelo esta marcado con `inference: false` en la model card, lo que puede indicar que no esta desplegado en la infraestructura de inferencia de Hugging Face.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baranyalcin/Slate-Base-v0.1
- Version GGUF: https://huggingface.co/baranyalcin/Slate-Base-v0.1-GGUF
- Adaptador LoRA: https://huggingface.co/baranyalcin/Slate-Base-v0.1-LoRA
- Modelo hermano menor: https://huggingface.co/baranyalcin/Slate-Small-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Referencia arXiv citada en los tags: arxiv:2012.04373 (no se detalla su relacion con el modelo en la informacion disponible)
