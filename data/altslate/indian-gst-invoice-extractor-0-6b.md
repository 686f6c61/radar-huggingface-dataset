# altslate/indian-gst-invoice-extractor-0.6b

## Resumen

Indian GST invoice extractor (0.6B) es un modelo especializado en extracción de información estructurada a partir del texto de facturas indias con GST (Impuesto sobre Bienes y Servicios). Lo desarrolla el usuario altslate y parte de un ajuste completo (full fine-tune) de Qwen3-0.6B, con 596 millones de parámetros. Convierte el texto obtenido por OCR o extraído de un PDF en un único objeto JSON estructurado que sigue el esquema abierto `extraction.v2` del proyecto statute.

El modelo cubre los campos habituales de una factura GST: proveedor y destinatario (nombre, dirección, GSTIN, código de estado), número y fechas de factura, lugar de suministro, reverse charge, líneas de detalle (HSN/SAC, cantidad, precio, valor imponible, tipos y cuantías de CGST/SGST/IGST), otros cargos, totales y el importe en letras convertido a número. La versión v3 (diciembre de 2026) se entrenó con facturas mayoristas reales con columnas de pack, lote, caducidad, MRP, cantidad gratuita y descuento, donde las versiones anteriores fallaban.

Su relevancia actual radica en que un modelo de 0.6B ejecutable en CPU, con licencia Apache-2.0 y GGUF F16 incluido, ofrece una alternativa de bajo coste para automatizar la contabilidad y el cumplimiento fiscal en India. El propio autor advierte de que la precisión en facturas reales de farmacia es todavía limitada (61 % de líneas correctas), por lo que el modelo debe usarse con validaciones posteriores y revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 (0.6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | F16 (GGUF incluido); Q8_0 mencionado pero descartado segun la regla del autor; otros no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (F16) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parámetros. No se ha modificado la arquitectura base; el ajuste se centró en la tarea de extracción de JSON a partir de texto de facturas. El autor indica que se usó el prompt de sistema `SFT_SYSTEM` del proyecto statute (licencia Apache-2.0), incluido en el repositorio como `system_prompt.txt`, y que el turno de usuario es `"INVOICE TEXT:\n"` seguido del texto de la factura. La decodificación recomendada es greedy y con el modo thinking desactivado (etiquetas think desactivadas mediante `enable_thinking=False`).

El dataset de entrenamiento citado en los metadatos es `priyansh2308/statute-indian-gst-sft`, correspondiente al proyecto statute. La versión v3 se entrenó con facturas mayoristas reales (incluyendo facturas de farmacia con columnas de pack, lote, caducidad, MRP, cantidad gratuita y descuento) además de facturas sintéticas generadas por statute. No se dispone de información detallada sobre número de tokens de entrenamiento, composición exacta del dataset ni sobre si se aplicó RLHF o DPO. El autor señala que los conjuntos de test no contienen texto de entrenamiento y que los resultados se puntuaron una sola vez tras fijar el modelo y las reglas de evaluación.

## Capacidades

- Extracción de información estructurada: convierte texto de factura GST en un objeto JSON conforme al esquema `extraction.v2`.
- Generación de texto y formato JSON válido: en los tests reportados produce JSON válido en el 100 % de las facturas sintéticas (114/114) y el 100 % de las facturas reales evaluadas (68/68).
- Extracción de campos de cabecera: número de factura, fechas, nombres, GSTIN, totales.
- Extracción de líneas de detalle: HSN/SAC, cantidad, precio, valor imponible, tipos y cuantías de CGST/SGST/IGST.
- Conversión del importe en letras a número.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el autor recomienda desactivar el modo thinking).
- Capacidades multilingües: solo inglés; el texto de factura procesado está en inglés.
- Capacidad especial: salida estructurada JSON con esquema abierto del proyecto statute; ejecutable en CPU.

## Casos de uso

- Automatización contable en pymes: el modelo recibe el texto OCR de una factura GST y devuelve el JSON con proveedor, destinatario, líneas y totales, que puede volcarse a un ERP sin transcripción manual. Es adecuado por su tamaño (0.6B) y porque corre en CPU sin GPU.
- Procesamiento por lotes de facturas de proveedores: con llama.cpp o Transformers se pueden procesar cientos de facturas en un servidor sin GPU, aplicando después comprobaciones de suma de valores imponibles y revisión manual de las que fallen.
- Prellenado de declaraciones fiscales: la extracción de desgloses CGST/SGST/IGST por línea facilita la preparación de resúmenes para la declaración de GST, siempre que un humano valide los importes.
- Digitalización de archivos de farmacias y distribuidores: el modelo v3 se entrenó específicamente con facturas mayoristas reales de farmacia, por lo que es una opción para digitalizar facturas con columnas de lote, caducidad y MRP, con revisión obligatoria de las líneas.
- Integración en pipelines de OCR + extracción: el modelo encaja como paso intermedio entre un motor OCR (por ejemplo PP-OCRv5) y una base de datos, siempre que el texto se pase en orden de lectura y con las celdas de una fila en la misma línea.
- Validación de facturas recibidas: al comparar el JSON extraído con los datos esperados de un pedido se pueden detectar discrepancias de precios o cantidades, usando el modelo como primer filtro y derivando a revisión humana los casos dudosos.
- Generación de datasets etiquetados: el modelo puede usarse para preetiquetar facturas y que un revisor corrija solo las discrepancias, reduciendo el coste de anotación.

## Benchmarks y rendimiento

Resultados reportados por el autor (decodificación greedy, mismo prompt de sistema para todos los modelos, test puntuados una vez tras fijar modelo y reglas).

Facturas reales: 68 facturas GST distribuidor-farmacia del conjunto `blind` de `indian-pharmacy-invoices` (CC BY 4.0), como texto OCR; 124 líneas etiquetadas de comprimidos y cápsulas. Una línea se considera correcta si coinciden la cantidad y uno de los importes impresos.

| Metrica | v3 (0.6B) | v2 (0.6B) | lfm3-1.7b-indian-gst-invoice (1.7B, Q8) |
|---|---|---|---|
| Lineas correctas | 76 / 124 (61%) | 10 / 124 (8%) | 6 / 124 (5%) |
| JSON valido | 68 / 68 | 62 / 68 | 56 / 68 |

Facturas sintéticas de terceros: 114 páginas limpias y escaneadas del conjunto de test de `Divya52/indian-gst-invoices` (CC BY 4.0), leídas con PP-OCRv5.

| Metrica | v3 | v2 | lfm3 (1.7B) |
|---|---|---|---|
| Campos de cabecera correctos (numero, fecha, nombres, GSTIN, totales) | 0.988 | 0.957 | 0.962 |
| Lineas de detalle, F1 (cantidad, precio y valor imponible coinciden) | 0.982 | 0.978 | 0.939 |
| JSON valido | 114 / 114 | 113 / 114 | 112 / 114 |

Facturas nuevas del generador de statute: 600 facturas por modelo, semillas nuevas, metrica del propio proyecto statute. *Invoice exact* significa que todos los campos son correctos.

| Metrica | v3 | v2 |
|---|---|---|
| Formatos retenidos por el generador: precision de campos / invoice exact | 0.9984 / 0.930 | 0.9958 / 0.915 |
| Disenos de página ausentes en todo el entrenamiento: precision de campos / invoice exact | 0.9777 / 0.628 | 0.9745 / 0.543 |

Regresiones señaladas por el autor: en el diseno O1, v3 obtiene 0.869 frente a 0.888 de v2 (ninguna factura O1 completamente correcta en v3, frente al 30 % en v2); en el diseno O4, 0.989 frente a 0.998. lfm3 no se evaluó en estos dos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 0.6B parámetros en F16 el peso de los pesos es de aproximadamente 1.2 GB, y el repositorio completo ocupa 4.8 GB (incluye safetensors y GGUF).
- GPU recomendadas: no disponible; el autor indica que el modelo se ejecuta en CPU.
- Cabe en GPU de consumo: sí, con 0.6B parámetros es viable en cualquier GPU consumer; modelos concretos no disponibles.
- Opciones de despliegue: transformers, llama.cpp (`llama-server -m indian-gst-invoice-extractor-0.6b-F16.gguf --jinja -c 8192`), Ollama, LM Studio y text-generation-inference (etiqueta `text-generation-inference` en el repositorio).
- Latencia y throughput estimados: no disponibles.
- Recomendación del autor: usar GGUF F16 (el único formato GGUF incluido); Q8_0 y otras cuantizaciones se descartaron por su regla de no perder más de 0.5 puntos frente a F16 en cuatro medidas de desarrollo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (facturas reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| altslate/indian-gst-invoice-extractor-0.6b (v3) | 0.6B | no disponible | 76/124 lineas (61%), 68/68 JSON valido | Apache-2.0 | Hugging Face, GGUF F16, ejecutable en CPU |
| altslate/indian-gst-invoice-extractor-0.6b (v2) | 0.6B | no disponible | 10/124 lineas (8%), 62/68 JSON valido | Apache-2.0 | Etiqueta `v2` en el mismo repositorio |
| thelaggingway/lfm3-1.7b-indian-gst-invoice (Q8) | 1.7B | no disponible | 6/124 lineas (5%), 56/68 JSON valido | no disponible | Hugging Face |

En facturas sintéticas, v3 destaca sobre v2 y lfm3 (0.988 frente a 0.957 y 0.962 en campos de cabecera; 0.982 frente a 0.978 y 0.939 en F1 de líneas). El autor calcula una ventaja de v3 sobre lfm3 de 56 puntos en facturas reales, con intervalo de confianza del 95 % de 44 a 69.

## Limitaciones y advertencias

- Precisión insuficiente en facturas reales: el autor advierte de que v3 falla en unas 4 de cada 10 líneas de facturas reales de farmacia; la salida debe revisarse antes de archivar, pagar o contabilizar.
- Tamaño del conjunto de evaluación: las facturas reales provienen de una única colección de farmacias de una ciudad y se revisaron 66 facturas adicionales de la misma colección durante el diseño del entrenamiento. Otros sectores y formatos de factura no se han medido.
- Regresión en disenos O1 y O4 del generador de statute respecto a v2.
- Campo `discount` poco fiable: en 66 facturas de desarrollo el modelo rellenó el descuento en 46 casos y solo 2 sumaban como importes en rupias; a menudo copia el porcentaje o un número vecino.
- Recomendación de validación: comprobar que los valores imponibles de las líneas suman el total imponible y que ningún valor imponible supera cantidad × precio; enviar a una persona las facturas que fallen.
- Alucinación inherente a un modelo generativo: produce JSON válido pero los valores pueden ser incorrectos, especialmente con OCR de mala calidad.
- Idiomas: solo inglés.
- Calidad del texto de entrada: debe pasarse en orden de lectura, con las celdas de una fila de tabla en la misma línea y los escaneos enderezados antes del OCR, o las celdas pueden acabar en la fila equivocada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar también la licencia del prompt de sistema de statute (Apache-2.0) y de los datasets utilizados.
- Repositorio de 4.8 GB: contiene múltiples formatos de pesos, lo que aumenta los requisitos de almacenamiento.
- Modelo con pocas descargas (298) y ningún like en el momento de la consulta: adopción limitada y poca validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indian-gst-invoice-extractor-0.6b
- Proyecto statute (GitHub): https://github.com/priyansh-narang2308/statute
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/priyansh2308/statute-indian-gst-sft
- Dataset de facturas reales de farmacia: https://huggingface.co/datasets/rajdeepsingh67/indian-pharmacy-invoices
- Dataset de facturas sintéticas: https://huggingface.co/datasets/Divya52/indian-gst-invoices
- Modelo comparable lfm3: https://huggingface.co/thelaggingway/lfm3-1.7b-indian-gst-invoice
