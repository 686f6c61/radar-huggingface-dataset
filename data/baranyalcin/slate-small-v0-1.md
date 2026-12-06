# baranyalcin/Slate-Small-v0.1

## Resumen

Slate-Small-v0.1 es un modelo de lenguaje compacto de 494 millones de parametros, desarrollado por el usuario baranyalcin, especializado en extraccion de informacion guiada por esquema (schema-guided information extraction). Dado un documento corto en ingles y un JSON Schema, el modelo genera una linea por cada campo solicitado, devolviendo `null` si no encuentra la informacion o una cita de evidencia copiada del documento, opcionalmente seguida del valor extraido. Es un fine-tune del modelo base Qwen2.5-0.5B de Alibaba.

El modelo esta disenado para ejecutarse localmente, incluso en CPU, lo que lo hace adecuado para pipelines de extraccion en entornos con recursos limitados o requisitos de privacidad que impiden enviar datos a la nube. Es una research preview (v0.1) pensada para experimentacion y extraccion de campos simples en textos cortos en ingles.

Su relevancia actual radica en la creciente demanda de modelos pequenos y especializados que puedan realizar tareas estructuradas de forma fiable y economica, frente a alternativas mas grandes y costosas. La licencia Apache 2.0 facilita su adopcion comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (incluyendo esquema y salida, segun datos de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32, 1.98 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar. Con 494 millones de parametros, es un fine-tune del modelo Qwen2.5-0.5B, adaptado especificamente para la tarea de extraccion de informacion estructurada. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset, aunque la model card indica que los datos de entrenamiento se construyeron con un pipeline propio a partir de fuentes como CrossNER y SQuAD 2.0, con documentos tipicos de 200 a 900 caracteres.

El modelo fue entrenado sin plantilla de chat ni instrucciones, utilizando un formato de prompt estricto: `Document:\n{document}\n\nSchema:\n{schema}\nOutput:\n`. La salida sigue un formato de lineas por campo, con soporte para objetos anidados (hasta cuatro niveles) y arrays. Una innovacion destacable es el uso de un decodificador con restricciones (grounded decoder) durante la evaluacion, que solo permite generar citas de evidencia que aparezcan literalmente en el documento, aunque este decodificador no forma parte del repositorio. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Extraccion de informacion guiada por esquema JSON: genera valores para campos definidos en un JSON Schema a partir de un documento de texto.
- Manejo de campos ausentes: devuelve `null` cuando no encuentra la informacion solicitada.
- Citas de evidencia: copia fragmentos textuales del documento como justificacion del valor extraido.
- Soporte de tipos de datos: string, integer, number, arrays de estos tipos y objetos anidados (hasta cuatro niveles).
- Formato de salida estructurado: una linea por campo, con sintaxis `nombre: valor` o `nombre: "evidencia" -> valor`.
- Generacion determinista: el modelo esta pensado para decodificacion greedy (sin muestreo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos legales: el modelo puede procesar contratos o escrituras cortas para extraer nombres de partes, fechas y direcciones, devolviendo citas de evidencia que permiten verificar la extraccion manualmente.
- Procesamiento de facturas y recibos: dado un esquema con campos como `proveedor`, `fecha` e `importe_total`, el modelo extrae los valores de documentos de texto corto, adecuado para pipelines de contabilidad automatizada con validacion posterior.
- Enriquecimiento de registros CRM: a partir de notas de reuniones o correos cortos, se pueden extraer nombres de empresas, cargos y datos de contacto siguiendo un esquema predefinido, con la ventaja de que el modelo cabe en CPU y puede ejecutarse on-premise.
- Extraccion de metadatos en articulos cientificos: para documentos con secciones cortas, el modelo puede identificar autores, afiliaciones y anos de publicacion, aunque su rendimiento en campos que requieren comprension lectora es menor.
- Clasificacion y estructuración de tickets de soporte: extrayendo campos como `producto`, `version` y `tipo_de_error` de descripciones breves, el modelo facilita el enrutamiento automatico en sistemas de helpdesk.
- Preprocesamiento para pipelines de RAG: antes de indexar documentos, el modelo puede extraer campos estructurados (titulo, fecha, autor, resumen) que mejoren la recuperacion y el filtrado en sistemas de generacion aumentada por recuperacion.
- Analisis de curriculos: extrayendo nombre, experiencia y formacion de CVs en texto plano, con la ventaja de que el procesamiento local garantiza la privacidad de los datos personales.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una unica evaluacion sobre un split de test de 440 ejemplos (1.249 campos), construido con el mismo pipeline que los datos de entrenamiento y separado por documento fuente (300 ejemplos de CrossNER y 140 de SQuAD 2.0). La salida se decodifico con un parser estricto y un decodificador con restricciones que no forma parte del repositorio. No se evaluo la generacion con `generate()` estandar.

| Metrica | Resultado |
|---|---|
| Value F1 (precision / recall) | 0.472 (0.500 / 0.446) |
| `not_found` F1 | 0.875 |
| Campos ausentes para los que se produjo un valor | 0.081 |
| Registros con todos los campos correctos | 0.359 |
| Salidas conformes al esquema | 0.986 |

Desglose de Value F1 por tipo de campo: string 0.432, array 0.435 (a nivel de item 0.759), integer 0.739, number 0.500 (12 campos, insuficientes para interpretar). Por fuente: CrossNER 0.490, SQuAD 0.436. En el split de validacion, una regla que marca todos los campos como `not_found` obtiene 0.000 de Value F1 y acierta todos los campos en el 10,7% de los registros.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en GPU (float32, medido en NVIDIA T4).
- RAM estimada en CPU: aproximadamente 2,9 GB (float32, medido en Intel Core i5-1135G7 con 4 hilos).
- GPU recomendadas: NVIDIA T4 es suficiente; cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar el modelo en float32.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con 4 GB o mas de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (segun tags), y potencialmente llama.cpp u Ollama si se generan conversiones a GGUF (no disponibles oficialmente).
- Latencia y throughput estimados: 10,4 segundos por ejemplo en CPU (4 hilos, float32) y 1,5 segundos por ejemplo en GPU T4 (float32), para prompts de aproximadamente 230 tokens con 50-60 tokens generados. No se dispone de datos de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate-Small-v0.1 | 494M | 768 tokens | Extraccion guiada por esquema | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32.768 tokens | Generacion de texto general | Apache 2.0 | Hugging Face |
| NuExtract (varios tamanos) | 0.5B-8B | Variable | Extraccion estructurada | MIT / otras | Hugging Face |

La comparacion con NuExtract es la mas directa en cuanto a tarea, aunque no se dispone de datos de rendimiento comparables en la informacion proporcionada. Frente al modelo base Qwen2.5-0.5B, Slate-Small-v0.1 sacrifica capacidades generales y longitud de contexto a cambio de especializacion en extraccion estructurada con citas de evidencia. No se dispone de comparativas con otros modelos especializados en extraccion de informacion en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para texto en ingles y documentos cortos (tipicamente 200-900 caracteres, maximo 768 tokens incluyendo esquema y salida). Documentos mas largos no fueron evaluados.
- Mejor rendimiento en campos tipo entidad (nombres, lugares, fechas, numeros, listas de menciones) que en campos que requieren comprension lectora.
- `not_found` significa que el modelo no encontro la informacion, no que esta ausente del documento.
- Una cita de evidencia puede respaldar un valor incorrecto, y sin decodificacion restringida la evidencia podria no ser una cita exacta. Se recomienda verificar resultados importantes.
- No evaluado en dominios de esquema no vistos, nombres de campo desconocidos ni documentos mas largos.
- No soporta booleanos, arrays de objetos ni nombres de propiedad que contengan puntos.
- Los numeros se generan habitualmente como cadenas entrecomilladas; es necesario convertirlos en el codigo de post-procesamiento si el esquema exige `integer` o `number`.
- Solo se distribuyen pesos en float32; no hay variantes cuantizadas oficiales.
- El decodificador con restricciones usado en la evaluacion no forma parte del repositorio, por lo que los resultados con `generate()` estandar pueden diferir.
- Riesgo de alucinacion: el 8,1% de los campos ausentes recibieron un valor producido por el modelo.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero al ser una research preview v0.1, no se recomienda para produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baranyalcin/Slate-Small-v0.1
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper de referencia CrossNER (arxiv:2012.04373): https://arxiv.org/abs/2012.04373
- SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
