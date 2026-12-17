# expandaix/expand-extruct-small

## Resumen

Expand Extruct small es un modelo especializado en extraccion estructurada de informacion desarrollado por expandaix. Se construye sobre el modelo base google/gemma-4-E2B-it (Gemma 4 E2B de Google) mediante un adaptador LoRA de rango 32 en todas las capas lineales del modelo de lenguaje, junto con unas cabeceras de extraccion propias entrenadas por el autor. El modelo recibe un documento en texto plano y un conjunto de campos tipados, y devuelve un valor por campo o `null` cuando el documento no contiene la informacion solicitada.

Forma parte de una familia de tres tamanos: small (Gemma 4 E2B, Extract Index 83,25), medium (Gemma 4 E4B, 86,38) y large (Gemma 4 12B, 89,45). El modelo destaca por su enfoque de decodificacion: las cabeceras leen el documento una vez y redactan todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, y el modelo final escribe las respuestas en pocas pasadas. Segun el autor, procesa una peticion en 0,109 segundos en una A100, lo que lo hace relevante para pipelines de extraccion documental de alto volumen donde la latencia y el coste por peticion son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B) con adaptador LoRA (rango 32) y cabeceras de extraccion |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; el modelo base es Gemma 4 E2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, heads.safetensors) y PEFT |

## Arquitectura y entrenamiento

El modelo combina el backbone de Gemma 4 E2B con un adaptador LoRA de rango 32 aplicado a todas las capas lineales del modelo de lenguaje, mas unas cabeceras de extraccion especificas (`heads.safetensors`) y una configuracion de cabeceras (`turion_extract.json`). El mecanismo de extraccion funciona en dos fases: las cabeceras leen el documento una vez y redactan borradores de todos los campos, principalmente mediante tecnicas de pointing al texto que responde cada campo; despues el modelo escribe todos los campos en paralelo, cada uno como continuacion independiente del prompt compartido, y toma los tokens de los borradores cuando coinciden con lo que el propio modelo generaria. Las respuestas finales son las respuestas greedy del modelo, obtenidas en unas pocas pasadas por peticion.

El entrenamiento utilizo los splits de entrenamiento de seis conjuntos de datos publicos: SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD, ademas de documentos sinteticos. Se excluyo todo documento que aparece en el conjunto de evaluacion Extract Index. El adaptador y las cabeceras se entrenaron conjuntamente en una primera fase; despues las cabeceras se reentrenaron sobre las propias respuestas del modelo con el adaptador congelado. El pipeline de entrenamiento esta disponible en el repositorio de GitHub del proyecto. Las cabeceras de extraccion y el diseno del prompt provienen de Turion Extract alpha (Turion AI, Apache-2.0).

## Capacidades

- Extraccion estructurada de campos tipados: texto, numero, fecha, hora, fecha-hora, duracion y lista, con soporte opcional de unidad, decimales e instrucciones por campo.
- Gestion explicita de valores ausentes: devuelve `null` cuando el documento no contiene el dato solicitado, lo que reduce las alucinaciones en campos inexistentes.
- Procesamiento de documentos en texto plano como entrada.
- Extraccion de multiples campos en paralelo en una misma peticion, con decodificacion compartida entre campos.
- Capacidad conversacional y de generacion de texto heredada del modelo base Gemma 4 E2B.
- Formato de peticion especifico del Extract Index, con campos tipados y metadatos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Procesamiento de facturas y documentos contables: el modelo extrae numero de factura, importe total, fecha de emision, plazo de pago y numero de orden de compra a partir del texto de la factura, devolviendo `null` en los campos ausentes. La latencia de 0,109 segundos por peticion permite procesar lotes grandes en pipelines contables.
- Extraccion de datos de recibos y tickets (CORD v2): captura de importes, fechas, establecimiento y lineas de producto con tipos numericos y de fecha validados.
- Analisis de contratos (CUAD): extraccion de clausulas, partes, fechas de vigencia y obligaciones a partir de texto contractual, con instrucciones por campo para desambiguar terminos juridicos.
- Procesamiento de informes financieros y tablas (TAT-QA): extraccion de cifras y magnitudes con unidad y decimales especificados, util para normalizar datos financieros.
- Enriquecimiento de registros y bases de datos: dado un documento y un esquema de campos, poblar registros estructurados de forma automatica en procesos ETL o de ingesta documental.
- Extraccion de entidades nombradas (Few-NERD): identificacion de personas, organizaciones y lugares con campos tipados y listas, integrable en pipelines de anonimizacion o indexacion.
- Respuesta a preguntas sobre documentos (SQuAD 2.0): localizacion de respuestas exactas en el texto o deteccion de preguntas sin respuesta mediante el valor `null`.
- Procesamiento de alto volumen con requisitos de latencia estrictos: al ejecutarse en una unica A100 con unos 11 GB de VRAM y 0,109 segundos por peticion, es adecuado para servicios de extraccion en tiempo real o por lotes.

## Benchmarks y rendimiento

El autor publica el Extract Index, una evaluacion con las preguntas de SQuAD 2.0 barajadas sobre 1.997 peticiones, medida en una A100 con una peticion a la vez:

| Modelo | Base | Extract Index | Segundos por peticion |
|---|---|---|---|
| small (este modelo) | Gemma 4 E2B | 83,25 | 0,109 |
| medium | Gemma 4 E4B | 86,38 | 0,150 |
| large | Gemma 4 12B | 89,45 | 0,272 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para este modelo, segun el autor.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA A100; no se especifican otras GPU probadas.
- Compatibilidad con GPU de consumo: no se documenta explicitamente, pero los 11 GB de VRAM estimados estan dentro del rango de GPU de consumo de gama alta con 12 GB o mas (por ejemplo, RTX 3060 de 12 GB, RTX 4070 o superiores), aunque no hay confirmacion del autor.
- Sistema operativo y dependencias: Linux, una GPU NVIDIA, y el gestor de paquetes uv.
- Opciones de despliegue: el paquete `expand-extruct` (repositorio de GitHub) ejecuta los pesos con el decodificador con el que se midieron; descarga los pesos y el modelo base fijado en el primer uso. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Autenticacion: el modelo base Gemma 4 E2B esta restringido, por lo que es necesario aceptar los terminos de Gemma en su pagina y ejecutar `hf auth login`.
- Latencia y throughput: 0,109 segundos por peticion en una A100, una peticion a la vez. La carga del modelo compila todas las formas de pasada, lo que tarda varios minutos.
- Almacenamiento: el repositorio ocupa 0,3 GB, mas el modelo base que se descarga aparte.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Extract Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| expand-extruct small | Gemma 4 E2B | No disponible | No disponible | 83,25 | Apache-2.0 | Hugging Face (PEFT) |
| expand-extruct medium | Gemma 4 E4B | No disponible | No disponible | 86,38 | Apache-2.0 | Hugging Face (PEFT) |
| expand-extruct large | Gemma 4 12B | No disponible | No disponible | 89,45 | Apache-2.0 | Hugging Face (PEFT) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base Gemma 4 E2B, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: el modelo esta disenado para devolver `null` cuando el documento no contiene el dato, pero no se publican tasas de falsos positivos ni de campos incorrectamente poblados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; los conjuntos de entrenamiento son mayoritariamente en ingles, lo que puede limitar el rendimiento en otros idiomas.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, pero el modelo base Gemma 4 E2B esta restringido y requiere aceptar los terminos de Gemma en su pagina antes de descargarlo.
- Dependencia del decodificador propietario: los pesos estan medidos y pensados para ejecutarse con el paquete `expand-extruct`; no se documenta compatibilidad con otros motores de inferencia.
- Requisitos de ejecucion: solo Linux, una GPU NVIDIA, y la compilacion inicial de todas las formas de pasada tarda varios minutos.
- Entrada limitada a texto plano: el modelo no procesa imagenes ni documentos escaneados directamente; requiere texto extraido previamente.
- Modelo con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/expandaix/expand-extruct-small
- Modelo medium: https://huggingface.co/expandaix/expand-extruct-medium
- Modelo large: https://huggingface.co/expandaix/expand-extruct-large
- Repositorio GitHub: https://github.com/expandai/expand-extruct
- Blog post: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset DROP: https://huggingface.co/datasets/ucinlp/drop
- Dataset TAT-QA: https://huggingface.co/datasets/next-tat/TAT-QA
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
