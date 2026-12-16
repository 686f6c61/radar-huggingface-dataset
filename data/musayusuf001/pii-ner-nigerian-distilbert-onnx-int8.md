# Musayusuf001/pii-ner-nigerian-distilbert-onnx-int8

## Resumen

`Musayusuf001/pii-ner-nigerian-distilbert-onnx-int8` es la version cuantizada a INT8 y exportada a ONNX de un modelo DistilBERT fine-tuneado para deteccion de informacion personal identificable (PII) en texto nigeriano. Lo publica el usuario Musayusuf001 y esta pensado para ejecutarse en el navegador mediante Transformers.js o en CPU, con un peso en disco de 65,7 MB.

El modelo subyacente parte de `distilbert-base-cased` y se ha ajustado sobre un corpus sintetico nigeriano de 34.801 registros de entrenamiento, 4.350 de desarrollo y 4.350 de test, cubriendo 15 dominios operativos y 65 tipos de entidad (131 etiquetas BIO). La exportacion a ONNX (opset 17) y la cuantizacion dinamica a QInt8 reducen el tamano 3,99 veces y mejoran la latencia en CPU 2,98 veces respecto al checkpoint FP32, con una perdida de F1 exacto de 0,0133 en desarrollo.

Su relevancia practica esta en que permite redactar PII nigeriana (BVN, NIN, numeros de cuenta, tarjetas, telefonos, etc.) en entornos sin GPU y sin enviar datos a servicios externos, algo critico en flujos de cumplimiento de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, `distilbert-base-cased`) |
| Parametros totales | no disponible (modelo base DistilBERT, ~66M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QInt8) sobre ONNX |
| Idiomas soportados | no disponible (orientado a texto nigeriano, presumiblemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), cuantizado INT8 |

## Arquitectura y entrenamiento

El modelo es un DistilBERT encoder de tipo token-classification (NER) con cabeza de clasificacion por token sobre 131 etiquetas BIO correspondientes a 65 tipos de entidad. El checkpoint base es `distilbert-base-cased`, fine-tuneado sobre el Synthetic Nigerian PII Corpus, un dataset sintetico con 34.801 registros de entrenamiento, 4.350 de desarrollo y 4.350 de test (test_ng), distribuidos en 15 dominios operativos.

Tras el fine-tuning, el modelo se exporto a ONNX con opset 17 y se cuantizo dinamicamente a INT8 (QInt8) con ONNX Runtime. El autor reporta que la evaluacion se hizo con el mismo scorer de spans por caracteres y semilla 13 tanto para el checkpoint PyTorch FP32 como para la version ONNX INT8, de modo que las cifras de benchmark son comparables entre si. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (en un NER no son habituales).

## Capacidades

- Deteccion y etiquetado de 65 tipos de PII en texto, con 131 etiquetas BIO.
- Identidad y fiscalidad nigeriana: BVN, NIN, NIMC tracking ID, numero de tarjeta de votante, pasaporte, licencia de conducir, TIN, TAXID, CAC, codigo de estado NYSC.
- Banca y pagos: numero de cuenta, nombre de cuenta, banco, numero de tarjeta de credito, CVV, fecha de caducidad, REMITARRR, CSCS, CHN, PIN, OTP, importe.
- Datos sectoriales y personales: pension PIN, staff ID, NHIA, numero de hospital, registro JAMB, WAEC, matricula, nombre y apellido, telefono, email, fecha de nacimiento, calle, ciudad, LGA y estado.
- Salida en formato token-classification con spans de caracteres, apta para pipelines de redaccion o enmascarado.
- Ejecucion en navegador via Transformers.js y en CPU con ONNX Runtime; no requiere GPU.
- No dispone de tool calling, modo thinking, vision ni audio.

## Casos de uso

- Redaccion de PII en frontend web: el modelo puede ejecutarse en el navegador con Transformers.js (`dtype: "q8"`) para enmascarar nombres, telefonos y numeros de cuenta antes de enviar formularios a un backend, evitando que datos sensibles salgan del dispositivo.
- Cumplimiento de privacidad en backoffice: procesar tickets o correos de clientes nigerianos en lote sobre CPU para localizar BVN, NIN o numeros de tarjeta y aplicar reglas de retencion o anonimizado.
- Preprocesado para analitica: detectar y sustituir identificadores bancarios y personales en datasets antes de alimentar modelos de analitica o entrenamiento, con 65 clases ya definidas para el contexto nigeriano.
- Enriquecimiento de documentos KYC: extraer automaticamente numero de pasaporte, licencia, fecha de nacimiento y direccion de formularios escaneados con OCR previo, usando los spans devueltos para poblar campos estructurados.
- Deteccion de fugas en logs: pasar logs de aplicaciones por el modelo para marcar lineas que contengan OTP, PIN, CVV o numeros de cuenta antes de almacenarlas o exportarlas.
- Filtrado en soporte al cliente: clasificar mensajes entrantes y separar los que contienen PII para dirigirlos a un flujo con controles reforzados, aprovechando la latencia de 19,7 ms en CPU (4 hilos) que permite procesar en tiempo real.
- Prototipado en entornos sin GPU: servir el modelo en un contenedor CPU o en un worker edge para pruebas de concepto de privacidad, con 65,7 MB de peso en disco.

## Benchmarks y rendimiento

Evaluacion con el mismo scorer de spans por caracteres y semilla 13:

| Metrica | PyTorch FP32 | ONNX Dynamic INT8 | Delta / Ganancia |
|---|---:|---:|---:|
| Tamano en disco | 262,1 MB | 65,7 MB | 3,99x menor |
| Latencia mediana CPU (4 hilos) | 58,7 ms | 19,7 ms (p95: 32,1 ms) | 2,98x mas rapido |
| Dev Exact F1 | 0,8735 | 0,8602 | -0,0133 |
| Dev Relaxed F1 | 0,9176 | 0,9133 | -0,0043 |
| Test NG Exact F1 | 0,8547 | 0,8418 | -0,0130 |
| Test NG Relaxed F1 | 0,8986 | 0,8934 | -0,0052 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos NER en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU y navegador. En GPU, el peso INT8 ocupa ~66 MB mas overhead de runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. En GPU, cualquier tarjeta con soporte ONNX Runtime (RTX 4090, A100, H100) sirve, pero no aporta ventaja frente a CPU para este tamano.
- Cabe en cualquier equipo consumer: 65,7 MB de pesos permiten ejecucion en portatiles, moviles y navegadores.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`, `dtype: "q8"`), ONNX Runtime (Python, C++, JS), y cualquier runtime compatible con ONNX opset 17. No se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,7 ms de mediana en CPU con 4 hilos (p95: 32,1 ms) para una inferencia; el throughput exacto en peticiones por segundo no esta disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como `dslim/bert-base-NER`, `Jean-Baptiste/camembert-ner` o modelos PII genericos. A nivel cualitativo:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| `pii-ner-nigerian-distilbert-onnx-int8` | no disponible (~66M) | no disponible | PII nigeriana, 65 entidades | Apache 2.0 | ONNX INT8 |
| `dslim/bert-base-NER` | ~110M | 512 | NER generico (PER/ORG/LOC/MISC) | MIT | PyTorch/safetensors |
| `Jean-Baptiste/camembert-ner` | ~110M | 512 | NER en frances | MIT | PyTorch |

La diferencia principal es la especializacion: este modelo cubre identificadores nigerianos especificos (BVN, NIN, NIMC, NYSC, CSCS, etc.) que los modelos NER genericos no reconocen, a cambio de un alcance linguistico y geografico mas limitado.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos nigerianos sinteticos; el rendimiento sobre texto real puede degradarse respecto a las cifras de test reportadas.
- El propio autor recomienda validar las predicciones y combinarlas con reglas deterministas de regex o checksum antes de usarlo en flujos de privacidad o cumplimiento en produccion.
- Riesgo de alucinacion de spans: al ser un NER, puede etiquetar como PII fragmentos que no lo son o perder entidades fuera de las 65 clases entrenadas.
- Idiomas soportados no documentados; el modelo base es cased en ingles, por lo que el soporte de texto en pidgin, hausa, yoruba o igbo no esta garantizado.
- Longitud de contexto no documentada; al derivar de DistilBERT, el limite tipico es 512 tokens, pero no se confirma en la ficha.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la procedencia del corpus sintetico.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- No se ha publicado informacion sobre sesgos demograficos o geograficos del corpus sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Musayusuf001/pii-ner-nigerian-distilbert-onnx-int8
- Modelo base (PyTorch FP32): https://huggingface.co/Musayusuf001/pii-ner-nigerian-distilbert
- Libreria Transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
