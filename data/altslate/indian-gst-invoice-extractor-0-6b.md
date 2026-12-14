# altslate/indian-gst-invoice-extractor-0.6b

## Resumen

El modelo `altslate/indian-gst-invoice-extractor-0.6b` es un ajuste fino completo de Qwen3-0.6B especializado en extraer datos estructurados en JSON a partir del texto de facturas indias con GST (Goods and Services Tax). Lo desarrolla el usuario altslate sobre el proyecto open source `statute`, cuyo esquema `extraction.v2` define la estructura de salida: datos del proveedor y receptor (nombre, direccion, GSTIN, codigo de estado), numero y fechas de factura, lugar de suministro, reverse charge, lineas de detalle con HSN/SAC, cantidades, tasas y desglose de CGST/SGST/IGST, cargos adicionales y totales, incluyendo el importe en letras convertido a numero.

Con 596 millones de parametros, el modelo esta pensado para ejecutarse en CPU o en GPUs de consumo, lo que lo hace adecuado para pipelines de contabilidad y facturacion en produccion donde el coste por inferencia importa. Su relevancia actual radica en que iguala en precision a un modelo de 1.7B con licencia CC-BY-NC (no comercial) en formatos de factura ocultos, pero con licencia Apache-2.0 y un tamano tres veces menor, lo que facilita su despliegue y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | bf16 (transformers), F16 GGUF (unica cuantizacion GGUF publicada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (F16) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (full fine-tune) de Qwen3-0.6B, un transformer decoder-only de 596 millones de parametros. El entrenamiento duro 1 epoca con learning rate 2e-5 y calculo de loss unicamente sobre la respuesta del asistente. El checkpoint final se selecciono por field accuracy sobre 200 de las 285 facturas del conjunto de desarrollo.

Los datos de entrenamiento suman 24.000 facturas, todas con licencia Apache-2.0 y sin texto generado por LLMs. 12.000 provienen del conjunto SFT de statute (`priyansh2308/statute-indian-gst-sft`, 3.939 filas) y de su generador (`src/gen`, commit 44b8469). Las otras 12.000 son re-renderizados de facturas del propio generador en estilos variados (etiquetas, separadores, orden de secciones, estilos de partes y lineas, formatos de numero y fecha, lineas de relleno) realizados con un renderer propio. Esta segunda mitad se anadio tras descubrir que una version anterior, entrenada solo con los layouts estandar del generador, memorizaba esos layouts y fallaba en layouts no vistos (0.9353 de field accuracy frente al umbral de 0.9687). La version publicada incorpora re-renderizado procedural y seleccion de checkpoint sobre layouts re-renderizados retenidos.

## Capacidades

- Extraccion de informacion estructurada a JSON siguiendo el esquema `extraction.v2` del proyecto statute.
- Parseo de facturas GST indias: datos de proveedor y receptor, GSTIN, codigo de estado, numero y fechas, lugar de suministro, reverse charge, lineas con HSN/SAC, tasas CGST/SGST/IGST, totales y conversion del importe en palabras a numero.
- Generacion de texto conversacional (hereda las capacidades base de Qwen3-0.6B, aunque el ajuste esta orientado a la tarea de extraccion).
- Modo thinking desactivado por defecto en el ejemplo de uso (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Automatizacion contable: el modelo convierte el texto OCR de facturas GST en JSON listo para insertar en un ERP o sistema de contabilidad, eliminando la introduccion manual de lineas y totales.
- Digitalizacion de archivos historicos: permite procesar lotes de PDFs de facturas antiguas almacenadas como texto y poblar una base de datos fiscal estructurada.
- Validacion de cumplimiento GST: al extraer GSTIN, codigo de estado, lugar de suministro y desglose CGST/SGST/IGST, se pueden cruzar los campos contra reglas de validacion tributaria antes de registrar la factura.
- Pipeline de OCR + extraccion: encaja como segundo eslabon tras un motor OCR; su tamano de 0.6B permite ejecutarlo en CPU junto al OCR sin necesidad de GPU dedicada.
- Procesamiento en el borde o en servidores modestos: con el GGUF F16 y llama.cpp (`llama-server --jinja -c 8192`) puede correr en portatiles o servidores sin GPU, adecuado para despachos pequenos.
- Auditoria y conciliacion: la salida JSON determinista (decodificacion greedy) facilita comparar facturas de proveedor contra registros internos y detectar discrepancias en importes o tasas.
- Extraccion de importes en letras: convierte el importe escrito en palabras a numero, util para detectar manipulaciones o errores en facturas donde la cifra y el texto no coinciden.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre dos conjuntos de test frescos de 600 facturas cada uno, generados con el generador de statute desde semillas no usadas en entrenamiento ni seleccion de modelo, con el mismo prompt de sistema, decodificacion greedy y hasta 3.000 tokens nuevos:

| Test (600 facturas cada uno) | Este modelo (0.6B) | lfm3-1.7b-indian-gst-invoice (1.7B, Q8) |
|---|---|---|
| Formatos ocultos (etiquetas, formatos de linea, nombres, pares de estados reservados) - field accuracy | 0.9956 | 0.9948 |
| Formatos ocultos - JSON valido / invoice exact | 0.998 / 0.885 | 1.000 / 0.737 |
| Layouts de pagina no vistos (8 layouts ausentes del entrenamiento) - field accuracy | 0.9721 | 0.9795 |
| Layouts no vistos - JSON valido / invoice exact | 0.997 / 0.543 | 1.000 / 0.528 |

Puntos debiles en layouts no vistos (field accuracy, este modelo / lfm3): O1 0.893 / 0.930; O5 0.969 / 0.988; O7 0.985 / 0.998. En O4 el JSON fue invalido en 2 de 80 facturas (0.975). Mejor que lfm3 en O0 (0.973 / 0.961) y O3 (0.998 / 0.992).

Rendimiento por cuantizacion sobre 285 facturas de desarrollo con layouts dificiles retenidos (llama.cpp, greedy):

| Fichero | Field accuracy dev | JSON valido | Publicado |
|---|---|---|---|
| transformers (bf16) | 0.9266 | 0.996 | si |
| F16 GGUF | 0.9254 | 0.996 | si |
| Q8_0 | 0.9195 | 0.993 | no (-0.71) |
| Q4_K_M | 0.9110 | 0.986 | no (-1.56) |

## Requisitos de hardware

- VRAM estimada: alrededor de 1,2 GB en bf16/F16 (596M parametros a 2 bytes); en CPU el consumo de RAM es similar.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (RTX 3050, RTX 4060, etc.); tambien A100, H100 o T4 para despliegues en servidor, aunque el modelo no las aprovecha especialmente por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB de VRAM; el autor indica que corre en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp con el GGUF F16 (`llama-server -m indian-gst-invoice-extractor-0.6b-F16.gguf --jinja -c 8192`), Ollama y LM Studio (el GGUF incluye la plantilla de chat); compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Field accuracy formatos ocultos | Field accuracy layouts no vistos | JSON valido (layouts no vistos) |
|---|---|---|---|---|---|
| altslate/indian-gst-invoice-extractor-0.6b | 0.6B | Apache-2.0 | 0.9956 | 0.9721 | 0.997 |
| thelaggingway/lfm3-1.7b-indian-gst-invoice (Q8) | 1.7B | CC-BY-NC | 0.9948 | 0.9795 | 1.000 |

El modelo de 0.6B ofrece practicamente la misma precision que el de 1.7B en formatos ocultos, con mejor invoice exact (0.885 frente a 0.737), y cede 0.7 puntos en layouts nunca vistos. La ventaja decisiva es la licencia Apache-2.0 frente a CC-BY-NC del 1.7B, que impide uso comercial. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el modelo esta entrenado exclusivamente con facturas GST indias generadas proceduralmente, por lo que su dominio es estrecho.
- Riesgo de alucinacion: en layouts no vistos la field accuracy baja a 0.9721 y el invoice exact a 0.543; el autor recomienda verificar una muestra si las facturas se alejan de los formatos tipicos de Tally/ERP indios.
- Limitacion de layouts: en los layouts O1, O5 y O7 el rendimiento cae por debajo del modelo de 1.7B; en O4 se produjeron 2 JSON invalidos de 80 facturas.
- Limitacion de idioma: solo soporta ingles; facturas con texto en otros idiomas o alfabetos no estan cubiertas.
- Restricciones de licencia: Apache-2.0, uso comercial permitido.
- Caveat de cuantizacion: solo se publica F16 GGUF; Q8_0 y Q4_K_M se descartaron por perder mas de 0.5 puntos de field accuracy frente al modelo completo, por lo que no hay versiones mas ligeras verificadas.
- Requiere el prompt de sistema exacto (`system_prompt.txt`) y decodificacion greedy con thinking desactivado; desviarse de esta configuracion puede degradar la calidad de extraccion.
- El modelo espera texto de factura ya extraido (OCR o PDF); no realiza OCR por si mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indian-gst-invoice-extractor-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Proyecto statute: https://github.com/priyansh-narang2308/statute
- Dataset de entrenamiento: https://huggingface.co/datasets/priyansh2308/statute-indian-gst-sft
- Modelo comparable (lfm3-1.7b-indian-gst-invoice): https://huggingface.co/thelaggingway/lfm3-1.7b-indian-gst-invoice
