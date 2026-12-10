# baranyalcin/Slate-Small-v0.1

## Resumen

Slate-Small-v0.1 es un modelo de lenguaje compacto de 494 millones de parametros especializado en extraccion de informacion guiada por esquema (schema-guided information extraction). Lo desarrolla el autor independiente baranyalcin y se construye como un fine-tuning del modelo base Qwen2.5-0.5B de Alibaba. Su tarea es concreta: dado un documento corto y un JSON Schema, el modelo emite una linea por cada campo solicitado, indicando `null` si no encuentra el dato o una cita de evidencia copiada literalmente del documento, opcionalmente seguida del valor extraido.

La propuesta resulta relevante porque aborda un problema recurrente en pipelines de datos: convertir texto no estructurado en registros estructurados con trazabilidad. Al obligar al modelo a citar evidencia textual y a producir una salida por lineas conforme al esquema, reduce el riesgo de valores inventados y facilita la validacion posterior. Su tamano reducido permite ejecutarlo en CPU o en GPUs de consumo, lo que lo hace atractivo para procesamiento local y de bajo coste.

Se trata de una version de investigacion (v0.1) pensada para experimentacion y para extraer campos sencillos de textos breves en ingles. No es un modelo conversacional ni de instrucciones: se entrena sin plantilla de chat y requiere un formato de prompt exacto, decodificacion voraz y un parser estricto para interpretar la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como spec formal; entrenamiento con prompts de hasta 768 tokens (documento, esquema y salida) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en float32; no se libera variante cuantizada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32, ~1,98 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only heredado de Qwen2.5-0.5B, afinado para una unica tarea de generacion condicionada por esquema. No emplea plantilla de chat ni formato de instrucciones: el prompt debe construirse literalmente con el documento, el esquema como JSON compacto (separadores `,` y `:` y `ensure_ascii=False`) y la marca `Output:` con salto de linea final. El modelo continua la generacion tras ese salto y termina con el token de fin de secuencia.

El entrenamiento se apoya en el dataset SchemaIE, construido con un pipeline propio a partir de fuentes como CrossNER y SQuAD 2.0. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO; lo que si se documenta es el formato de salida supervisado: una linea por campo en el orden del esquema, con evidencia citada como cadena JSON y valores opcionales tras la flecha `->`. La innovacion principal no esta en la arquitectura, sino en la restriccion de la salida: la evaluacion se realiza con un decodificador "grounded" que solo admite cadenas de evidencia presentes en el documento, lo que acota la generacion a texto verificable.

## Capacidades

- Extraccion de informacion guiada por esquema: genera una linea por campo con estado encontrado o no encontrado.
- Citacion de evidencia: cada valor encontrado se acompana de una cita literal del documento como cadena JSON.
- Soporte de esquemas anidados hasta cuatro niveles, con propiedades nombradas mediante rutas con punto (`company.hq`).
- Soporte de tipos `string`, `integer`, `number`, arrays de esos tipos y objetos anidados.
- Manejo de listas como arrays JSON, con evidencia por item y valores opcionales.
- Salida conforme al esquema: la model card reporta un 98,6 % de salidas compatibles con el esquema en su evaluacion.
- No soporta `boolean`, arrays de objetos ni nombres de propiedad que contengan un punto.
- Capacidad multilingue: no disponible; solo se documenta ingles.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de agentes.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades de contratos y facturas: dado un documento breve y un esquema con campos como nombre de empresa, fecha y direccion, el modelo devuelve cada valor con la cita textual que lo respalda, lo que permite auditar el resultado antes de insertarlo en una base de datos.
- Enriquecimiento de registros CRM: procesar notas o descripciones cortas de clientes para poblar campos estructurados (nombre, sector, ubicacion) manteniendo la evidencia para revision humana.
- Procesamiento local en CPU: al requerir unos 2,9 GB de RAM y 10,4 s por ejemplo en un Intel Core i5-1135G7 con cuatro hilos, encaja en entornos sin GPU o con requisitos de privacidad que impiden enviar datos a la nube.
- Preprocesado para pipelines de datos: convertir texto no estructurado en JSON alineado con un esquema antes de pasarlo a un sistema de analitica o a un indice de busqueda.
- Extraccion de metadatos de articulos o noticias: obtener autor, fecha, lugar y organizaciones mencionadas a partir de textos cortos, con evidencia por campo para validacion.
- Prototipado de esquemas de extraccion: al ser una version de investigacion de bajo coste, sirve para iterar sobre definiciones de JSON Schema y medir la calidad de la extraccion antes de invertir en modelos mayores.
- Filtrado y normalizacion de listas de menciones: extraer arrays de nombres o entidades con evidencia por item, util para deduplicacion y revision manual.

## Benchmarks y rendimiento

La model card reporta una unica medicion sobre un split de test de 440 ejemplos (1.249 campos) del dataset SchemaIE, con `subset` = `extended` y `reference_split` = `test`. La salida se leyo con un parser estricto y un decodificador grounded que solo admite evidencia presente en el documento; ese decodificador no forma parte del repositorio y la generacion con `generate()` sin el no fue evaluada.

| Metrica | Resultado |
|---|---|
| Value F1 (precision / recall) | 0,472 (0,500 / 0,446) |
| `not_found` F1 | 0,875 |
| Campos ausentes para los que se produjo un valor | 0,081 |
| Registros con todos los campos correctos | 0,359 |
| Salidas conformes al esquema | 0,986 |

Desglose de Value F1 por tipo de campo: string 0,432; array 0,435 (a nivel de item 0,759); integer 0,739; number 0,500 (12 campos, demasiado pocos para interpretar). Por fuente: derivados de CrossNER 0,490; derivados de SQuAD 0,436. En el split de validacion, una regla que marca todos los campos como `not_found` obtiene 0,000 de Value F1 y acierta todos los campos en el 10,7 % de los registros.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que el benchmark procede de las mismas dos fuentes y del mismo pipeline que los datos de entrenamiento, por lo que cabe esperar cifras inferiores en otros textos y esquemas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,3 GB de memoria GPU en float32 (medido en una NVIDIA T4).
- Memoria en CPU: unos 2,9 GB de RAM en float32 con cuatro hilos.
- GPU recomendadas: NVIDIA T4 es la referencia medida; cualquier GPU con al menos 3 GB de VRAM deberia bastar en float32. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, dado el reducido tamano de los pesos (1,98 GB en float32); no se publica variante cuantizada, por lo que no hay cifras para GGUF o 4 bits.
- Opciones de despliegue: transformers (probado con `transformers>=5` y PyTorch); el tag del repositorio incluye `text-generation-inference`, aunque no se documenta configuracion especifica. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 10,4 s por ejemplo en CPU (Intel Core i5-1135G7, cuatro hilos, float32) y 1,5 s por ejemplo en GPU T4 (float32). Un ejemplo es un prompt de unos 230 tokens con 50 a 60 tokens generados; las mediciones se hicieron con el decodificador grounded, sobre 60 ejemplos de validacion en CPU y 300 en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate-Small-v0.1 | 494 M | hasta 768 tokens en entrenamiento | Extraccion guiada por esquema con evidencia | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494 M | no disponible en la informacion | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo ingles y documentos cortos: los documentos de entrenamiento suelen tener entre 200 y 900 caracteres (como maximo 768 tokens incluyendo esquema y salida); no se evaluaron documentos mas largos.
- Mejor rendimiento en campos tipo entidad (nombres, lugares, fechas, numeros, listas de menciones); los campos que exigen comprension lectora obtienen puntuaciones inferiores.
- `not_found` significa que el modelo no encontro la informacion, no que esta ausente del documento.
- Una cita de evidencia puede respaldar un valor incorrecto; la evidencia no garantiza por si sola la correccion del valor.
- Riesgo de alucinacion: la evaluacion se hizo con un decodificador grounded que restringe la evidencia al documento, pero ese decodificador no se distribuye y la generacion con `generate()` no fue evaluada, por lo que en uso directo el riesgo aumenta.
- El benchmark procede de las mismas fuentes y pipeline que los datos de entrenamiento; se esperan cifras inferiores en dominios distintos.
- No soporta `boolean`, arrays de objetos ni nombres de propiedad con punto.
- No es un modelo conversacional ni de instrucciones; requiere el formato de prompt exacto y decodificacion voraz.
- Los numeros suelen emitirse como cadenas entrecomilladas aunque el esquema pida `integer` o `number`; hay que convertirlos en el codigo tras validar que el texto es un numeral.
- Licencia Apache 2.0, que permite uso comercial, pero al ser una version de investigacion (v0.1) conviene validar la calidad en el dominio propio antes de llevarla a produccion.
- No se liberan pesos cuantizados y los pesos estan en float32, lo que limita el ahorro de memoria a tecnicas de cuantizacion aplicadas por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baranyalcin/Slate-Small-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de evaluacion SchemaIE: https://huggingface.co/datasets/baranyalcin/SchemaIE
- Paper de referencia citado en los tags (arXiv:2012.04373): https://arxiv.org/abs/2012.04373
