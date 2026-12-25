# altslate/indian-bank-statement-extractor-0.6b

## Resumen

Indian bank statement extractor (0.6B) es un modelo de extraccion de informacion desarrollado por altslate, un fine-tune completo de Qwen/Qwen3-0.6B (596 millones de parametros) especializado en convertir el texto de extractos bancarios indios en JSON estructurado. Extrae banco, numero de cuenta, titular, periodo, saldo inicial y final, y cada transaccion (fecha, narracion, debe/haber, importe, saldo y referencia) procesando una pagina cada vez.

El modelo esta disenado para ejecutarse en CPU, lo que lo hace adecuado para entornos sin GPU. Se entreno sobre 2.500 extractos sinteticos (5.978 paginas) generados proceduralmente con estilos de narracion indios (UPI, NEFT, IMPS, cheques, mandatos, pagos con tarjeta) y se evaluo frente a FinAnalyzer (4B, Q8), un modelo 6,7 veces mayor, obteniendo resultados comparables o superiores en varios escenarios.

Su relevancia radica en que demuestra que un modelo de 0,6B puede igualar o superar a modelos de 4B en una tarea de extraccion estructurada muy especifica, con licencia Apache-2.0 y despliegue sencillo via llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, fine-tune completo) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (configurado en los ejemplos de despliegue) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 (GGUF, 0,64 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (Apache-2.0) y se sometio a un fine-tune completo con learning rate 2e-5, deteniendose en el paso 390 de 597. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF o DPO.

Los datos de entrenamiento consisten en 2.500 extractos sinteticos (5.978 paginas) producidos por un generador procedural propio: bancos y personas ficticios, estilos de narracion indios (UPI, NEFT, IMPS, cheques, mandatos, pagos con tarjeta), PDFs reales renderizados en multiples disenos y leidos de vuelta con pdfplumber o pdftotext. No se usaron extractos reales, ni texto generado por modelos de lenguaje, ni nada copiado del conjunto de test. El system prompt y los nombres de campos siguen el formato publicado de FinAnalyzer, lo que permite intercambiar ambos modelos. Los errores en los extractos de desarrollo 1-20 influyeron en que disenos se generaban.

## Capacidades

- Extraccion de informacion estructurada: convierte texto de extractos bancarios en JSON con campos de cabecera y transacciones.
- Generacion de JSON valido: 0,997 de paginas con JSON valido en el test publico y 0,998 con campos de cabecera correctos.
- Procesamiento pagina a pagina: lee una pagina cada vez, con prompt de usuario del tipo "Statement page 1 of 3:" seguido del texto.
- Soporte de esquema JSON: el servidor puede recibir un JSON schema para garantizar que todos los campos esten presentes.
- Decodificacion greedy con modo thinking desactivado.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingues: solo ingles (en).
- No se mencionan tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Extraccion automatizada de extractos bancarios: el modelo procesa PDFs con texto real (descargas de banca online) y devuelve JSON con transacciones, saldos y metadatos. Es adecuado porque se ejecuta en CPU y maneja disenos de extractos indios con narraciones UPI, NEFT o IMPS.
- Conciliacion contable en pymes: al convertir extractos en JSON estructurado, se pueden cruzar transacciones con facturas o libros contables. Su ventana de 12.288 tokens permite procesar paginas completas sin truncar filas.
- Pipelines de analisis financiero en servidor sin GPU: con GGUF Q8_0 (0,64 GB) y llama.cpp, el modelo cabe en cualquier maquina y permite procesar lotes de extractos en entornos de bajo coste.
- Auditoria de cuentas corrientes y de ahorro: el script `extract.py` marca en `rows_to_check` las filas sin importe o saldo, o cuyo importe no coincide con la variacion de saldo, facilitando la revision manual.
- Integracion en herramientas de gestion documental: el modelo puede sustituir a FinAnalyzer (4B) en arquitecturas existentes gracias a que comparte prompt y nombres de campos, reduciendo el coste de inferencia.
- Extraccion con validacion de esquema: usando JSON schema en el servidor y la regla de saldo (debe/haber derivado de la variacion de saldo impreso), se obtiene una tasa de filas correctas del 0,9766 en el test publico.
- Procesamiento por lotes de extractos sinteticos o de prueba: util para generar datos etiquetados en desarrollo de software financiero, dado que el modelo se entreno y evaluo con extractos sinteticos.

## Benchmarks y rendimiento

Resultados del test publico (AgamiAI/Indian-Bank-Statements, 160 extractos, 954 paginas) y de disenos desconocidos (60 extractos, 156 paginas), comparados con FinAnalyzer (4B, Q8):

| Test | Este modelo (0.6B) | FinAnalyzer (4B, Q8) |
|---|---|---|
| Test publico: filas correctas | 0,9766 | 0,9698 |
| Test publico: sin regla de saldo | 0,9612 | 0,9603 |
| Test publico: paginas con JSON valido / cabecera correcta | 0,997 / 0,998 | 1,000 / 1,000 |
| Test publico: extractos con numero exacto de filas | 140/160 | 135/160 |
| Disenos desconocidos: filas correctas | 0,9437 | 0,8889 |
| Disenos desconocidos: 12 con 0,00 en columna vacia | 0,9072 | 0,7884 |

Desglose por diseno (Type1): FinAnalyzer obtuvo el numero exacto de filas en 80 de 80 extractos frente a 69 de 80 del modelo de 0,6B, con filas correctas practicamente iguales (0,9644 frente a 0,9645). En disenos desconocidos, el saldo inicial fue correcto en el 82% de los extractos (FinAnalyzer 93%) y el saldo final en el 83% (FinAnalyzer 80%).

Comparativa de formatos en los 40 extractos de desarrollo:

| Formato | Filas correctas | JSON valido |
|---|---|---|
| safetensors (bf16, vLLM) | 0,9779 | 0,996 |
| Q8_0 GGUF, 0,64 GB (llama.cpp) | 0,9772 | 0,992 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16 (596M parametros) y 0,64 GB en GGUF Q8_0.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server --jinja -c 12288`), vLLM (`vllm serve ... --max-model-len 12288`), text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Dependencias para la extraccion: `pdfplumber` y `huggingface_hub` para el flujo de `extract.py`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Filas correctas (test publico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian bank statement extractor 0.6B | 0,6B | 12.288 tokens (configurado) | 0,9766 | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| FinAnalyzer | 4B | no disponible | 0,9698 | no disponible en la informacion | Hugging Face (Q8) |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | no aplica (no especializado) | Apache-2.0 | Hugging Face |

El modelo de 0,6B supera a FinAnalyzer en el test publico y en disenos desconocidos, aunque FinAnalyzer es mejor en el diseno Type1 (numero exacto de filas en 80/80 frente a 69/80) y en saldo inicial en disenos desconocidos (93% frente a 82%). La ventaja principal del modelo de 0,6B es su menor huella de memoria y su ejecucion en CPU.

## Limitaciones y advertencias

- Solo se ha probado con extractos sinteticos; hay que verificar los resultados con el formato del banco real antes de confiar en ellos.
- Orden de columnas no visto en entrenamiento: si la columna de deposito aparece antes que la de retiro, puede dejar importes vacios y escribir el retiro como saldo (en un caso, 4 de 9 filas).
- Fechas erroneas no se marcan: `rows_to_check` solo compara importes y saldos. En disenos desconocidos, 21 de 3.417 filas con importe y saldo correctos tenian fecha erronea (FinAnalyzer: 82 de 3.291).
- Paginas sin transacciones: en paginas de cierre ("End of statement") el modelo puede inventar filas o repetirse hasta el limite de 5.000 tokens (ocurrio en las 3 paginas ilegibles del test publico). `extract.py` omite paginas posteriores a la primera sin importes; un desglose de comisiones con importes puede generar 4 filas falsas.
- Aproximadamente el 12% de las filas del test publico tienen un saldo impreso que no sigue el de la fila anterior, lo que dificulta determinar debe/haber para ambos modelos.
- En disenos desconocidos, el nombre del banco fallo en el 3% de los extractos Type2.
- No se entreno ni probo con extractos de tarjeta de credito.
- Los PDFs escaneados o fotos necesitan OCR previo y no se probaron.
- Sin las dos reglas de decodificacion (JSON schema y regla de saldo), los resultados son inferiores.
- Riesgo de alucinacion en paginas sin transacciones y en campos de cabecera de disenos no vistos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Idiomas: solo ingles; no soporta otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indian-bank-statement-extractor-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo comparable FinAnalyzer: https://huggingface.co/ganmoor-ai-labs/finanalyzer-indian-bank-statements
- Dataset de evaluacion: https://huggingface.co/datasets/AgamiAI/Indian-Bank-Statements
