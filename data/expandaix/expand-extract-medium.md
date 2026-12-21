# expandaix/expand-extract-medium

## Resumen

Expand Extruct Medium es un modelo de extracción estructurada de información desarrollado por Expandaix (Expand AI). Se construye como un adaptador LoRA de rango 32 sobre el modelo base Google Gemma 4 E4B (variante instruct), al que se añaden cabezas de extracción entrenadas específicamente para la tarea. El modelo recibe un documento en texto plano junto con un conjunto de campos tipados (texto, número, fecha, hora, fecha-hora, duración o lista) y devuelve un valor por campo, o `null` cuando el documento no contiene la información solicitada.

Forma parte de una familia de tres tamaños (small sobre Gemma 4 E2B, medium sobre Gemma 4 E4B y large sobre Gemma 4 12B) con un enfoque de decodificación propio: las cabezas leen el documento una vez y redactan todos los campos apuntando al texto relevante; después el modelo escribe todos los campos en paralelo como continuaciones independientes del mismo prompt y adopta los tokens de los borradores cuando coinciden con lo que él mismo generaría de forma greedy. Según el autor, esto permite obtener respuestas propias del modelo en pocas pasadas por petición.

El modelo es relevante porque ataca un problema concreto de producción —la extracción de datos estructurados fiable desde documentos no estructurados— con una latencia baja (0,150 s por petición en una A100, una petición a la vez) y un rendimiento medido en su propio Extract Index (86,38), situándose entre las variantes small (83,25) y large (89,45). El repositorio ocupa 0,4 GB y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Gemma 4 E4B instruct) con adaptador LoRA (rango 32 en todas las capas lineales del modelo de lenguaje) y cabezas de extracción adicionales |
| Parametros totales | No disponible (el repositorio contiene solo el adaptador LoRA y las cabezas; el modelo base no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `heads.safetensors`) más `adapter_config.json`, `turion_extract.json` y ficheros de tokenizador (`tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) de rango 32 aplicado sobre todas las capas lineales del modelo de lenguaje de Gemma 4 E4B instruct, complementado con un conjunto de cabezas de extracción entrenadas por Expandaix y basadas en el diseño de prompt y cabezas de Turion Extract alpha (Turion AI, Apache-2.0). El flujo de inferencia es en dos fases: primero las cabezas leen el documento una vez y generan borradores para todos los campos, apuntando mayoritariamente al texto que responde a cada campo; después el modelo genera todos los campos en paralelo como continuaciones independientes del mismo prompt compartido y acepta los tokens de los borradores cuando coinciden con lo que escribiría de forma greedy. El resultado son las respuestas greedy del propio modelo en unas pocas pasadas por petición.

El entrenamiento utilizó los splits de entrenamiento de seis conjuntos públicos —SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD— más documentos sintéticos, excluyendo explícitamente todo documento que aparece en el Extract Index de evaluación. El adaptador y las cabezas se entrenaron de forma conjunta en una primera fase; después se reentrenaron las cabezas con el adaptador congelado sobre las propias respuestas del modelo. El pipeline de entrenamiento está publicado en el repositorio de GitHub del proyecto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción estructurada de campos tipados: `text`, `number`, `date`, `time`, `datetime`, `duration` y `list`, con unidad opcional, número de decimales e instrucciones por campo.
- Detección de ausencia de información: devuelve `null` cuando el documento no contiene el dato solicitado (capacidad heredada del entrenamiento con SQuAD 2.0, que incluye preguntas sin respuesta).
- Extracción de múltiples campos en paralelo en una sola petición, mediante continuaciones independientes sobre un prompt compartido.
- Razonamiento sobre documentos y preguntas (entrenado con DROP, que requiere operaciones discretas sobre el texto).
- Extracción sobre documentos financieros y tablas (TAT-QA, CUAD) y sobre recibos (CORD v2).
- Reconocimiento de entidades y campos de tipo lista (Few-NERD).
- Generación de texto conversacional y plantilla de chat, heredadas del modelo base Gemma 4 E4B instruct.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de cuentas por cobrar y facturación: el modelo extrae número de factura, importe total con unidad y decimales, fecha de emisión y plazo de pago desde el texto de una factura, devolviendo `null` en los campos ausentes (por ejemplo, número de pedido del cliente). El ejemplo de la model card muestra exactamente este flujo con tipos `text`, `number`, `date` y `duration`.
- Procesamiento de contratos: entrenado con CUAD, puede localizar cláusulas y campos contractuales (fechas, partes, importes, plazos) definiendo cada campo con su tipo e instrucciones, lo que encaja en pipelines de revisión legal asistida.
- Extracción de datos de recibos y documentos escaneados: el entrenamiento con CORD v2 lo orienta a campos de tickets (fechas, totales, listas de líneas) una vez el documento se ha convertido a texto plano.
- Preguntas y respuestas sobre informes financieros y tablas: el entrenamiento con TAT-QA y DROP cubre preguntas que requieren operaciones sobre cifras y comparaciones, útil para extracción de métricas de informes anuales.
- Enriquecimiento de bases de datos y CRM: dado un texto libre (correos, notas, descripciones) y un esquema de campos tipados, el modelo rellena los campos en una sola petición con latencia de 0,150 s en A100, adecuado para procesos por lotes de alta volumetría.
- Extracción de entidades con salida en lista: el entrenamiento con Few-NERD permite definir campos de tipo `list` para recuperar conjuntos de entidades (personas, organizaciones, productos) de un documento.
- Clasificación y normalización de fechas y duraciones: los tipos `date`, `time`, `datetime` y `duration` con unidad permiten normalizar expresiones como "3 de marzo de 2026" o "30 días" a valores estructurados directamente consumibles por sistemas posteriores.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del Extract Index propio del autor (preguntas de SQuAD 2.0 barajadas, 1.997 peticiones, medido en una A100 con una petición a la vez):

| Modelo | Base | Extract Index | Segundos por petición |
|---|---|---|---|
| expand-extruct-small | Gemma 4 E2B | 83,25 | 0,109 |
| expand-extruct-medium (este modelo) | Gemma 4 E4B | 86,38 | 0,150 |
| expand-extruct-large | Gemma 4 12B | 89,45 | 0,272 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para este modelo, según la model card (incluye el modelo base Gemma 4 E4B y el adaptador).
- GPU recomendadas: el autor mide el rendimiento en una NVIDIA A100; no se especifican otras GPU.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; los 16 GB estimados quedan por encima de las GPU de consumo habituales de 8-12 GB y solo encajarían en modelos de 16 GB o más, sin confirmación del autor.
- Sistema operativo y dependencias: Linux, una GPU NVIDIA, gestor de paquetes `uv`. El modelo base está restringido (gated), por lo que hay que aceptar los términos de Gemma en su página y autenticarse con `hf auth login`.
- Opciones de despliegue: el paquete `expand-extruct` (repositorio de GitHub) ejecuta los pesos con el decodificador con el que se midieron y descarga los pesos y el modelo base fijado en el primer uso. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,150 s por petición en una A100 con una petición a la vez. La carga del modelo compila todas las formas de las pasadas, lo que tarda varios minutos según la model card. No se documenta throughput en paralelo.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Extract Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| expand-extruct-small | Gemma 4 E2B | No disponible | No disponible | 83,25 | Apache-2.0 | Hugging Face (expandaix/expand-extruct-small) |
| expand-extruct-medium | Gemma 4 E4B | No disponible | No disponible | 86,38 | Apache-2.0 | Hugging Face (este modelo) |
| expand-extruct-large | Gemma 4 12B | No disponible | No disponible | 89,45 | Apache-2.0 | Hugging Face (expandaix/expand-extruct-large) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base Gemma 4 E4B, los sesgos de dicho modelo pueden persistir.
- Riesgo de alucinación: el diseño devuelve `null` cuando el documento no contiene el dato, pero no se publican tasas de falsos positivos ni de valores incorrectos en campos presentes.
- Limitaciones de contexto e idioma: no se declaran la longitud de contexto ni los idiomas soportados; los datasets de entrenamiento son mayoritariamente en inglés, lo que puede degradar la extracción en otros idiomas.
- Restricciones de licencia: el adaptador y las cabezas son Apache-2.0, pero el modelo base Gemma 4 E4B está restringido (gated) y requiere aceptar los términos de Google; el uso comercial está sujeto a dichos términos.
- Dependencia del decodificador propio: el rendimiento medido corresponde al decodificador del paquete `expand-extruct`; no se garantiza el mismo comportamiento con motores de inferencia genéricos.
- Coste de arranque: la compilación de todas las formas de las pasadas al cargar el modelo tarda varios minutos, lo que afecta a despliegues con arranque frecuente.
- Requisitos de plataforma: solo se documenta Linux con GPU NVIDIA y `uv`; no hay soporte documentado para CPU, macOS ni otros aceleradores.
- Datos de entrenamiento con licencias propias: SQuAD 2.0, DROP y Few-NERD son CC BY-SA 4.0; TAT-QA, CUAD y CORD v2 son CC BY 4.0. Conviene revisar las obligaciones de atribución y compartir-igual si se redistribuyen derivados.
- Repositorio con muy poca tracción: 33 descargas y 0 likes en el momento de la consulta, sin validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expandaix/expand-extruct-medium
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante small: https://huggingface.co/expandaix/expand-extruct-small
- Variante large: https://huggingface.co/expandaix/expand-extruct-large
- Blog técnico: https://expand.ai/blog/fast-accurate-structured-data-from-documents
- Repositorio del paquete y pipeline de entrenamiento: https://github.com/expandai/expand-extruct
