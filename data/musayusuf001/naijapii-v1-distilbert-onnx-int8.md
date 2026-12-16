# Musayusuf001/naijapii-v1-distilbert-onnx-int8

## Resumen

NaijaPII v1 DistilBERT (INT8 ONNX) es una versión cuantizada a INT8 en formato ONNX del modelo `Musayusuf001/naijapii-v1-distilbert`, desarrollado por el usuario Musayusuf001. Se trata de un modelo de clasificación de tokens (token-classification) especializado en detección de información personal identificable (PII) en texto nigeriano e inglés, pensado para ejecutarse en CPU, navegador y dispositivos edge mediante transformers.js.

El modelo parte de `distilbert-base-cased`, afinado sobre el dataset NaijaPII v1 (69.602 registros que combinan datos ingleses de `ai4privacy` con registros sintéticos nigerianos, cubriendo 15 dominios y 83 tipos de entidad con 167 etiquetas BIO). Posteriormente se exportó a ONNX (opset 17) y se cuantizó dinámicamente a INT8 con ONNX Runtime, reduciendo el tamaño en disco de 262,2 MB a 65,7 MB (3,99x menor) y la latencia mediana en CPU de 56,8 ms a 20,0 ms (2,85x más rápido), con una pérdida de F1 exacto de solo 0,0050.

Su relevancia radica en ofrecer detección de PII específica para el contexto nigeriano (BVN, NIN, números de tarjeta de votante, licencias de conducir, cuentas bancarias, etc.) en un paquete ligero desplegable en entornos sin GPU, algo poco cubierto por los modelos genéricos de PII entrenados solo con datos occidentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, `distilbert-base-cased`) |
| Parametros totales | no disponible (modelo base DistilBERT, ~66M típicamente, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (QInt8) sobre ONNX, opset 17 |
| Idiomas soportados | inglés y datos sintéticos nigerianos (no se declara lista formal de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo subyacente es un DistilBERT (`distilbert-base-cased`) afinado para clasificación de tokens con 167 etiquetas BIO que representan 83 tipos de entidad. El entrenamiento se realizó sobre el dataset NaijaPII v1, formado por 69.602 registros que fusionan el corpus inglés `ai4privacy` con registros sintéticos nigerianos, abarcando 15 dominios. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo de clasificación de tokens no es habitual).

La innovación técnica destacable es la cadena de optimización para despliegue: exportación a ONNX (opset 17) y cuantización dinámica a INT8 con ONNX Runtime. Esto permite una reducción de tamaño de 3,99x y una aceleración de 2,85x en CPU (4 hilos) manteniendo prácticamente el rendimiento (F1 exacto en dev de 0,9084 en FP32 frente a 0,9033 en INT8). El modelo está orientado a inferencia en navegador vía transformers.js y en CPU/edge vía ONNX Runtime.

## Capacidades

- Detección y clasificación de entidades PII en texto en inglés y nigeriano (token-classification / NER).
- Reconocimiento de 83 clases de entidad agrupadas en:
  - Identidad y fiscalidad nigeriana: BVN, NIN, NIMCTRACKINGID, VOTERCARDNUMBER, PASSPORTNUMBER, DRIVERLICENSENUMBER, TIN, TAXID, CACNUMBER, NYSCSTATECODE.
  - Banca y pagos: ACCOUNTNUMBER, ACCOUNTNAME, BANKNAME, CREDITCARDNUMBER, CREDITCARDCVV, CREDITCARDEXPIRY, REMITARRR, CSCSNUMBER, CHN, PIN, OTP, AMOUNT.
  - Sectoriales y personales: PENSIONPIN, STAFFID, NHIANUMBER, HOSPITALNUMBER, JAMBREGNUMBER, WAECNUMBER, MATRICNUMBER, FIRSTNAME, LASTNAME, PHONENUMBER, EMAIL, DOB, STREET, CITY, LGA, STATE.
- Ejecución ligera en CPU, navegador y dispositivos edge mediante transformers.js (JavaScript) y ONNX Runtime (Python).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio (es un modelo NER puro).

## Casos de uso

- Redacción y anonimización de documentos en cumplimiento de la NDPR (Nigeria Data Protection Regulation): el modelo identifica BVN, NIN, cuentas bancarias y datos personales en textos antes de almacenarlos o compartirlos, permitiendo aplicar máscaras o redacción selectiva.
- Detección de PII en formularios y chats de atención al cliente: al ejecutarse en navegador con transformers.js, puede marcar en tiempo real números de teléfono, correos o números de identificación introducidos por el usuario antes de enviarlos a un backend.
- Procesamiento de documentos financieros y KYC: extracción y etiquetado de números de cuenta, tarjetas, CVV, PIN y OTP en registros de transacciones o solicitudes de préstamo, con validación posterior mediante reglas deterministas y checksums.
- Enmascaramiento en pipelines de datos para entrenamiento: detección y sustitución de PII en corpus antes de usarlos para entrenar otros modelos, reduciendo el riesgo de fuga de datos personales.
- Cumplimiento en entornos sanitarios y educativos: identificación de números de hospital, matrícula, JAMB o WAEC en expedientes y registros académicos para control de acceso y auditoría.
- Despliegue en dispositivos edge sin GPU: en kioscos, terminales de sucursal bancaria o aplicaciones móviles donde no hay acceso a GPU, el modelo INT8 de 65,7 MB y ~20 ms de latencia mediana en CPU permite inferencia local en tiempo real.
- Filtrado de datos en logs y telemetría: escaneo de registros de aplicación para detectar y eliminar PII antes de enviarlos a sistemas de monitorización o almacenamiento externo.

## Benchmarks y rendimiento

Evaluado con el mismo scorer de spans de caracteres frente al checkpoint FP32 en PyTorch:

| Metrica | PyTorch FP32 | ONNX Dynamic INT8 | Delta / Ganancia |
|---|---:|---:|---:|
| Tamano en disco | 262,2 MB | 65,7 MB | 3,99x menor |
| Latencia mediana en CPU (4 hilos) | 56,8 ms | 20,0 ms (p95: 30,3 ms) | 2,85x mas rapido |
| Dev Exact F1 | 0,9084 | 0,9033 | -0,0050 |
| T1 English Exact F1 | 0,9267 | 0,9212 | -0,0055 |
| T2 Nigerian Exact F1 | 0,8904 | 0,8861 | -0,0043 |
| T2 Nigerian Relaxed F1 | 0,9219 | 0,9219 | 0,0000 |

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo ONNX INT8 ocupa 65,7 MB en disco y puede ejecutarse íntegramente en memoria RAM/CPU.
- GPU recomendadas: no son necesarias; el modelo está optimizado para CPU y edge. En caso de usar GPU, cualquier GPU con soporte ONNX Runtime sería suficiente, pero no se aportan datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: sí, incluso en navegadores y dispositivos de baja capacidad, al ser un modelo DistilBERT INT8 de 65,7 MB.
- Opciones de despliegue: transformers.js (JavaScript en navegador/Node), ONNX Runtime (Python con CPUExecutionProvider), y cualquier runtime compatible con ONNX (opset 17).
- Latencia y throughput estimados: 20,0 ms de latencia mediana (p95 30,3 ms) en CPU con 4 hilos según la model card; no se proporciona throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. Como referencia contextual, el propio autor compara la versión INT8 con el checkpoint FP32 original (`Musayusuf001/naijapii-v1-distilbert`), con los resultados mostrados en la sección de benchmarks. No se han publicado comparativas frente a otros modelos de detección de PII (por ejemplo, modelos basados en `ai4privacy` o Presidio) en la información disponible.

## Limitaciones y advertencias

- Entrenado sobre datos ingleses de `ai4privacy` y registros sintéticos nigerianos; el rendimiento en texto real nigeriano fuera de distribución puede diferir del reportado (F1 nigeriano exacto de 0,8861 en INT8).
- Riesgo de alucinación y falsos positivos/negativos: al ser un modelo NER, puede etiquetar incorrectamente entidades o pasar PII por alto; el autor recomienda validar las predicciones y combinarlas con reglas deterministas y checksums antes de usarlo en flujos de cumplimiento en producción.
- La cuantización INT8 introduce una pérdida pequeña pero no nula de F1 exacto (-0,0050 en dev), por lo que en escenarios de alta exigencia puede preferirse el checkpoint FP32.
- No se declara una lista formal de idiomas soportados; el soporte multilingüe no está garantizado más allá del inglés y los datos nigerianos sintéticos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero debe revisarse el cumplimiento de las condiciones de la licencia.
- No se han publicado datos de contexto máximo, número de parámetros exactos ni detalles del dataset más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Musayusuf001/naijapii-v1-distilbert-onnx-int8
- Modelo base FP32: https://huggingface.co/Musayusuf001/naijapii-v1-distilbert
- Dataset NaijaPII v1: https://huggingface.co/datasets/Musayusuf001/NaijaPII_V1
