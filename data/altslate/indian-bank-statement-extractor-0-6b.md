# altslate/indian-bank-statement-extractor-0.6b

## Resumen

Indian bank statement extractor 0.6B es un modelo especializado de extracción de información desarrollado por el usuario altslate, construido mediante ajuste fino sobre Qwen/Qwen3-0.6B. Su función es convertir el texto de extractos bancarios indios en PDF (descargados de banca electrónica) en JSON estructurado con banco, número de cuenta, titular, periodo, saldos de apertura y cierre, y cada transacción individual (fecha, concepto, debe o haber, importe, saldo y referencia). Procesa una página cada vez y está diseñado para ejecutarse en CPU.

El modelo aborda un problema concreto de automatización financiera en India: la ingesta de extractos bancarios en formato PDF sin necesidad de infraestructura de GPU. Con 596 millones de parámetros, se centra en los extractos de cuentas de ahorro y corrientes; no se entrenó ni probó con tarjetas de crédito. Su relevancia actual radica en que compite con un modelo de 4B (FinAnalyzer) en precisión de extracción de filas, con puntuaciones cercanas (0,9766 frente a 0,9698 en el conjunto público de pruebas) usando una fracción del tamaño.

La licencia Apache-2.0 permite uso comercial sin restricciones significativas, y el repositorio incluye pesos en safetensors y GGUF, además de un script extract.py con reglas de decodificación y reparaciones posteriores que mejoran la fiabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3-0.6B (según model card y tags) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no especificadas); pesos completos en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (identificado como modelo base y como cuantización del mismo) y se ajusta específicamente para la tarea de extracción de datos de extractos bancarios indios. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, por lo que esos datos no están disponibles. La documentación sí indica que el modelo se entrenó con extractos sintéticos generados con un generador propio, con opciones de diseño (layouts) retenidas fuera del entrenamiento para evaluar generalización ante formatos no vistos.

Técnicamente, la extracción se complementa con dos reglas de decodificación en producción: un esquema JSON forzado en el servidor para garantizar que todos los campos estén presentes, y una regla de saldo que determina debe o haber a partir del cambio en el saldo impreso cuando ese cambio coincide con el importe. El script extract.py añade reparaciones posteriores: completar fechas mal escritas, hacer negativos los saldos marcados como Dr, rellenar importes vacíos a partir de la variación de saldo y descartar filas en páginas donde nada justifica un cambio de saldo. Con estas reparaciones, la precisión de filas correctas en 88 extractos nuevos pasó de 0,9177 a 0,9603, y las páginas sin transacciones que no devolvían filas pasaron de 24 de 79 a 79 de 79.

## Capacidades

- Extracción de texto de PDFs de extractos bancarios indios (documentos con texto real, como descargas de banca electrónica) a JSON estructurado.
- Salida con campos de cabecera: banco, número de cuenta, titular, periodo, saldo de apertura y saldo de cierre.
- Extracción transacción a transacción: fecha, concepto, debe o haber, importe, saldo y referencia.
- Procesamiento página a página, apto para ejecución en CPU.
- Formato JSON con esquema forzado en el servidor para garantizar la presencia de todos los campos.
- Reglas de decodificación y reparaciones en extract.py para mejorar la fiabilidad (regla de saldo, complemento de fechas, negativización de saldos Dr, relleno de importes vacíos, descarte de páginas sin justificación de cambio de saldo).
- Capacidad conversacional y de generación de texto general heredada del modelo base Qwen3-0.6B (el tag de pipeline es text-generation).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Conteo y conciliación de cuentas de ahorro y corrientes: el modelo convierte extractos PDF descargados de la banca en filas JSON con importe, saldo y fecha, suficientes para alimentar un sistema contable sin captura manual.
- Automatización de líneas de crédito y evaluación de solvencia: se extraen saldos de apertura y cierre y la secuencia de transacciones para calcular el flujo de caja mensual a partir de extractos corrientes.
- Análisis de gasto personal o pymes: cada transacción extraída se clasifica posteriormente por concepto y fecha; el modelo ofrece la narrativa y el importe ya estructurados.
- Ingesta documental en procesos KYC y perfilado de cliente: número de cuenta, titular y periodo se extraen en la misma pasada que las transacciones, lo que simplifica el registro de cliente.
- Conciliación bancaria en flujos de tesorería: las filas con debe o haber, importe y saldo permiten cruzar movimientos contra el libro mayor; las reparaciones de extract.py reducen el trabajo manual de revisión.
- Extracción en CPU para puntos de venta o back-office con hardware limitado: al ser un modelo de 0,6B que se ejecuta en CPU, se puede desplegar en entornos sin GPU (sucursales, oficinas contables).
- Validación y auditoría caso por caso: la salida incluye la lista rows_to_check para señalar filas con importe o saldo ausentes o inconsistentes, lo que permite centrar la revisión humana en los casos dudosos.

## Benchmarks y rendimiento

| Test | Este modelo (0.6B) | FinAnalyzer (4B, Q8) |
|---|---|---|
| Prueba pública: 160 extractos, 954 páginas — filas correctas | 0,9766 | 0,9698 |
| — sin la regla de saldo | 0,9612 | 0,9603 |
| — páginas con JSON válido / campos de cabecera correctos | 0,997 / 0,998 | 1,000 / 1,000 |
| — extractos con número exacto de filas | 140/160 | 135/160 |
| Segundo conjunto: 132 extractos, 424 páginas, 11 diseños — filas correctas | 0,9397 | **0,9417** |
| — de ellos, 48 extractos con columna de depósito primero | 0,9682 | **0,9830** |
| — páginas sin transacciones que no devolvieron filas | 39 de 118 | **77 de 118** |
| Diseños no vistos, generador propio: 60 extractos, 156 páginas — filas correctas | 0,9437 | 0,8889 |
| — de ellos, 12 con 0,00 impreso en la columna vacía | 0,9072 | 0,7884 |

Con las reparaciones de extract.py (27 de diciembre) sobre 88 extractos nuevos y 283 páginas:

| Métrica | Antes | Con reparaciones |
|---|---|---|
| Filas correctas | 0,9177 | **0,9603** |
| Páginas sin transacciones que no devolvieron filas | 24 de 79 | **79 de 79** |
| Extractos con número exacto de filas | 33/88 | 70/88 |
| Páginas con transacciones vaciadas por error | – | 0 de 204 |

Para leer los resultados: una fila correcta exige fecha, debe o haber, importe y saldo correctos; una fila omitida cuenta como error. El conjunto público (AgamiAI/Indian-Bank-Statements, Apache-2.0) son extractos sintéticos empresariales en dos diseños, no extractos reales de clientes; el modelo se evaluó una sola vez, tras fijar el umbral, con hasta 0,5 puntos por debajo de FinAnalyzer. La prueba de diseños no vistos usa el mismo generador de entrenamiento, por lo que favorece al modelo. Las mismas reparaciones también mejoran a FinAnalyzer, que sigue por delante en el segundo conjunto (0,9777 frente a 0,9903, con ambos sin filas en 115 de 118 páginas sin transacciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 596 millones de parámetros, un modelo de este tamaño puede ejecutarse en CPU, según indica la model card; los tamaños concretos de cuantización GGUF no están detallados.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Es razonablemente esperable en tarjetas de consumo por el tamaño del modelo, pero no se especifica ninguna tarjeta concreta en la información proporcionada.
- Opciones de despliegue: transformadores (transformers), GGUF, text-generation-inference y endpoints compatibles (tags del repositorio). El script extract.py incluye la aplicación del esquema JSON y las reparaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Filas correctas (prueba pública) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian bank statement extractor 0.6B (altslate) | 0,6B | no disponible | 0,9766 | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| FinAnalyzer (ganmoor-ai-labs) | 4B (Q8 en la prueba) | no disponible | 0,9698 | no disponible | Hugging Face |

Notas de la comparativa: este modelo destaca por su tamaño (0,6B frente a 4B) con una precisión comparable en la prueba pública. FinAnalyzer es mejor en el segundo conjunto (0,9417 frente a 0,9397, y 0,9830 frente a 0,9682 en extractos con depósito primero) y, sobre todo, en dejar vacías las páginas sin transacciones (77 de 118 frente a 39 de 118). Con las reparaciones de extract.py aplicadas al mismo conjunto, FinAnalyzer mantiene la delantera (0,9903 frente a 0,9777). No hay más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrada limitada a PDFs con texto real: escaneos y fotos requieren OCR previo y no se probaron.
- Solo cuentas de ahorro y corrientes: los extractos de tarjeta de crédito no se entrenaron ni probaron.
- Sin extract.py, el modelo inventa filas en tablas de cargos, límites, depósitos o totales mensuales: de 118 páginas sin transacciones en el segundo conjunto, solo 39 salieron vacías (FinAnalyzer: 77). Conviene reutilizar las reparaciones en el código propio.
- Los saldos impresos como "1,234.00 Dr" pierden a menudo el signo negativo (aproximadamente un tercio de las filas en descubierto), y algunas fechas salen como "2023-09-1".
- No todas las filas erróneas quedan señaladas: en 88 extractos nuevos, 226 de las 4.043 filas entregadas eran erróneas o sobrantes y rows_to_check listó 111 de ellas. En el extracto largo más problemático, solo 69 de 105 filas fueron correctas.
- Orden de columnas depósito primero: no aparecía en el entrenamiento; aunque el 96,8% de esas filas salieron correctas en el segundo conjunto, en un extracto probado a mano 4 de 9 filas salieron con importe vacío y el retiro escrito como saldo. Deben revisarse a mano las filas de rows_to_check.
- Dependencia de reglas de decodificación: sin el esquema JSON forzado y la regla de saldo, las puntuaciones bajan.
- Idiomas: solo inglés; el resto de idiomas oficiales de India no están soportados según la model card.
- Riesgo de alucinación en sentido amplio: el modelo puede generar filas o campos plausible pero incorrectos en tablas no transaccionales; es un riesgo relevante para producción si no se aplican reparaciones y revisiones.
- Sesgos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: uso comercial permitido; el modelo derivado de Qwen/Qwen3-0.6B conserva la licencia Apache-2.0 indicada en el repositorio.
- El conjunto público de pruebas es sintético, no extractos reales de clientes, por lo que la precisión en datos reales de producción no se ha medido en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/altslate/indian-bank-statement-extractor-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de prueba pública: https://huggingface.co/datasets/AgamiAI/Indian-Bank-Statements
- Modelo comparable FinAnalyzer: https://huggingface.co/ganmoor-ai-labs/finanalyzer-indian-bank-statements
