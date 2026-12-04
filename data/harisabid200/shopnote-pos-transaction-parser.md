# harisabid200/shopnote-pos-transaction-parser

## Resumen

ShopNote POS Transaction Parser es un adaptador LoRA (QLoRA de 4 bits) entrenado sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por Haris Abid y Muhammad Waqas. Su proposito es convertir notas informales de inventario y credito (khata) escritas en ingles, urdu o roman urdu en JSON estructurado con campos tipo POS: producto, cantidad, unidad, precio, contraparte y estado de credito. Resuelve un problema concreto del pequeño comercio en Pakistan, donde las compras y las deudas se anotan en cuadernos mezclando idiomas y luego se transcriben a mano al sistema de punto de venta.

Tecnicamente es un adaptador PEFT de rango 16 y alpha 32, con dropout 0,05, entrenado durante 3 epocas en una Tesla T4 de Google Colab sobre datos sinteticos. El repositorio solo contiene los pesos del adaptador (unos 0,1 GB), no el modelo completo; para usarlo hay que cargar Qwen3-1.7B y montar el adaptador encima. La evaluacion reportada por el autor es preliminar y de escala reducida: JSON valido en 101/101 ejemplos de un conjunto sintetico de evaluacion y coincidencia exacta en 97/101.

Es relevante como ejemplo de especializacion vertical de un modelo pequeño (1.700 millones de parametros) mediante fine-tuning ligero, y como caso de adaptacion multilingue a un registro informal (roman urdu) poco cubierto por los modelos generalistas. No obstante, el propio autor advierte que es un prototipo texto-a-JSON y que los registros generados requieren revision humana antes de contabilizarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | No disponible para el adaptador; modelo base de 1.700 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ingles, urdu (escritura arabe) y roman urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El fine-tuning emplea QLoRA con cuantizacion de 4 bits NF4, rango 16, alpha 32 y dropout 0,05, durante 3 epocas en una GPU Tesla T4. El conjunto de datos es enteramente sintetico: notas de tienda en ingles, urdu y roman urdu generadas artificialmente, sin registros comerciales reales. Tras eliminar prompts duplicados, el split queda en 819 ejemplos de entrenamiento, 99 de validacion y 101 de evaluacion.

No se documentan innovaciones arquitectonicas propias mas alla del propio esquema de adaptacion: el interes tecnico esta en la tarea (extraccion estructurada a JSON en un dominio y registro linguistico especificos) y en el uso de un modelo base pequeño para abaratar el despliegue. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset sintetico.

## Capacidades

- Generacion de texto orientada a extraccion estructurada: convierte una nota libre en JSON con campos de producto, cantidad, unidad, precio, contraparte y estado de credito.
- Comprension multilingue limitada a tres registros: ingles, urdu en escritura arabe y roman urdu.
- Manejo de vocabulario de dominio retail y khata (credito informal) en el contexto pakistani.
- Salida en formato JSON, lo que facilita su integracion en pipelines de datos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- No se documenta una ventana de contexto especifica del adaptador; la hereda del modelo base.

## Casos de uso

- Digitalizacion de cuadernos de inventario: el comerciante dicta o transcribe una nota de llegada de mercancia y el modelo la convierte en JSON listo para importar en el POS, evitando la reintroduccion manual.
- Registro de ventas a credito (khata): a partir de una frase como una compra anotada a nombre de un cliente, el modelo extrae contraparte, importe y estado de credito para alimentar el libro de deudas.
- Preprocesado en pipelines de conciliacion: el JSON generado se valida contra un esquema y se envia a un sistema contable, con revision humana en los casos de baja confianza.
- Prototipado de asistentes de voz para tienda: combinado con un motor de reconocimiento de voz en urdu o roman urdu, permite convertir ordenes habladas en registros estructurados.
- Normalizacion de datos historicos: procesar lotes de notas antiguas heterogeneas para construir un historial de inventario y credito coherente.
- Investigacion sobre adaptacion linguistica: servir de base para estudiar como un modelo pequeño responde al roman urdu en tareas de extraccion de informacion, un registro poco representado en los corpus habituales.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en evaluaciones sinteticas pequeñas:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Conjunto sintetico de 101 ejemplos | JSON valido | 101/101 |
| Conjunto sintetico de 101 ejemplos | Coincidencia exacta de JSON | 97/101 |
| Comparativa de 15 ejemplos, modelo base | JSON valido | 0/15 |
| Comparativa de 15 ejemplos, modelo ajustado | JSON valido | 15/15 |
| Comparativa de 15 ejemplos, modelo ajustado | Coincidencia exacta | 12/15 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor califica estas evaluaciones como no representativas de fiabilidad en produccion.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,1 GB; el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB de pesos, y en cuantizacion de 8 o 4 bits baja a rangos de 1,7-2 GB, aunque estas cifras no se confirman en la model card.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4 (16 GB), por lo que la inferencia cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, siempre que se use el modelo base en cuantizacion adecuada.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; el autor menciona inferencia offline descargando previamente base y adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShopNote POS Transaction Parser | Adaptador sobre 1,7B | No disponible | Extraccion texto-JSON retail en urdu/roman urdu | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Adaptadores de extraccion de informacion genericos | Variable | Variable | NER y extraccion estructurada | Variable | Variable |

No se dispone de comparaciones publicadas frente a alternativas especificas de parsing de notas comerciales en urdu o roman urdu.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos; puede no generalizar a notas reales con ruido, abreviaturas o errores ortograficos.
- El autor documenta errores observados en revision manual, incluidos contrapartes inventadas y confusiones en el tipo de transaccion.
- Es un prototipo texto-a-JSON: no actualiza inventarios ni libros contables por si mismo.
- Requiere revision humana de cada registro antes de contabilizarlo.
- Las evaluaciones reportadas son de escala muy reducida (101 y 15 ejemplos) y no constituyen garantia de fiabilidad.
- El alcance linguistico esta limitado al dominio retail pakistani; no se documenta comportamiento fuera de ese contexto.
- No se documentan sesgos especificos, aunque al derivar de un modelo base generalista puede heredar los suyos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de los datos extraidos recae en el integrador.
- No se especifica la longitud de contexto efectiva del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harisabid200/shopnote-pos-transaction-parser
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Notebook de entrenamiento e inferencia offline: https://www.kaggle.com/code/harisabid200/qwen-pakistan-pos-transaction-finetuning
- Perfil del autor: https://github.com/harisabid200
- Perfil del coautor: https://github.com/MuhammadWaqas3
