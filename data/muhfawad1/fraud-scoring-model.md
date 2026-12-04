# MuhFawad1/fraud-scoring-model

## Resumen

fraud-v1 es un modelo de clasificacion tabular para puntuar transacciones de tarjeta como fraudulentas o legitimas. Lo desarrolla MuhFawad1 como parte del proyecto fraud-scoring-stream, un servicio de referencia construido sobre Java 25 y Kafka Streams que puntua cada pago en proceso mediante ONNX Runtime. No es un modelo de lenguaje ni un transformer: es un GradientBoostingClassifier de scikit-learn con 200 arboles de profundidad 3, exportado a ONNX, con un tamano de 110 KB.

El modelo resuelve un problema acotado: servir como pieza funcional de una pipeline de referencia que demuestra contratos de features, paridad entre entrenamiento y serving, definicion de umbrales y metricas de decision en un contexto de fraude en pagos. Su entrenamiento se realizo exclusivamente con datos sinteticos (219.553 transacciones sobre 1.500 tarjetas durante 30 dias, de las cuales 1.024 son fraudulentas, un 0,47%), por lo que el propio autor advierte que no debe usarse para decisiones reales de pago.

Su relevancia actual es la de un artefacto pedagogico y de testing: permite levantar el servicio fraud-scoring-stream, ejecutar sus tests de paridad y experimentar con umbrales de revision y declive sin necesidad de datos reales ni de infraestructura costosa. La licencia MIT y el formato ONNX lo hacen trivialmente desplegable en cualquier runtime compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (scikit-learn `GradientBoostingClassifier`, 200 arboles, profundidad 3) |
| Parametros totales | no disponible (modelo de arboles; 110 KB en disco) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 9 features) |
| Tipos de cuantizacion | no disponible (exportado en float32; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17 mas `ai.onnx.ml` 1, exportado con skl2onnx 1.20.0) |

## Arquitectura y entrenamiento

El modelo es un ensemble de gradient boosting sobre arboles de decision poco profundos: 200 arboles de profundidad 3, entrenados con scikit-learn y exportados a ONNX. La entrada es un tensor `features` de tipo float32 con forma `[batch, 9]`; las salidas son `label` (int64) y `probabilities` (float32, `[batch, 2]`), donde la columna 1 es la puntuacion de fraude. Las nueve features son: `amount_log` (ln(1+importe)), `txn_count_1h`, `amount_sum_1h`, `txn_count_24h`, `amount_ratio_24h`, `foreign`, `night`, `risky_mcc` y `seconds_since_last`. La lista exacta y su orden se almacenan en los metadatos ONNX bajo la clave `features`, y el servicio rechaza arrancar si no coinciden con su codigo.

El entrenamiento se realizo sobre datos sinteticos: 219.553 transacciones de 1.500 tarjetas a lo largo de 30 dias, con 1.024 fraudulentas (0,47%). Los primeros 24 dias se usan para entrenar y los ultimos 6 para test, de modo que el modelo siempre se evalua sobre transacciones posteriores a las que aprendio. Los datos legitimos incluyen comportamientos que parecen arriesgados (viajes al extranjero, compras nocturnas, compras compulsivas, electronica) y el fraude incluye patrones que parecen normales (tomas de control diurnas y nacionales) y pruebas de tarjeta (pagos minusculos separados por minutos antes de otros mayores). No se documenta uso de RLHF, DPO ni tecnicas de ajuste adicionales. La innovacion tecnica destacable es la paridad estricta entre entrenamiento y serving: el fichero `parity.jsonl` contiene 2.189 eventos de entrenamiento (33 fraudulentos) con sus features y puntuaciones, y el `ParityTest` del servicio los reproduce exigiendo coincidencia de features a 1e-6 relativo y de puntuaciones a 1e-5.

## Capacidades

- Clasificacion binaria de transacciones de tarjeta en fraudulentas o legitimas, con salida de probabilidad calibrada en la columna 1 de `probabilities`.
- Puntuacion por lotes: la entrada admite un eje de batch arbitrario (`[batch, 9]`).
- Decision en tres niveles integrada en los metadatos del modelo: declive (score >= 0.664745), revision (score >= 0.020290) y aprobacion (por debajo de ambos).
- Politica de umbrales versionada: cambiar umbrales implica publicar una nueva version del modelo, no modificar codigo.
- Integracion en streaming: disenado para ejecutarse dentro de un servicio Kafka Streams con ONNX Runtime, puntuando cada pago en proceso.
- Fail-safe definido: si el modelo falla en tiempo de ejecucion, el servicio envia el pago a revision en lugar de aprobarlo o declinarlo.
- Verificacion de paridad reproducible mediante `verify_parity.py` y el fichero `parity.jsonl`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues; es un modelo tabular puro.

## Casos de uso

- Aprendizaje de scoring de fraude en streaming: el modelo permite montar el servicio fraud-scoring-stream y observar el ciclo completo de extraccion de features, puntuacion ONNX, aplicacion de umbrales y emision de decisiones sobre un flujo Kafka.
- Testing de pipelines de pago: sirve como modelo conocido y estable (SHA-256 publicado) contra el que validar contratos de features y detectar regresiones en el codigo Java de extraccion.
- Validacion de paridad entrenamiento-serving: el fichero `parity.jsonl` y el `ParityTest` permiten comprobar que la implementacion de produccion reproduce exactamente las features y puntuaciones del entrenamiento, un paso critico antes de conectar cualquier modelo a un flujo real.
- Simulacion de politicas de decision: al estar los umbrales en los metadatos, se pueden generar versiones del modelo con distintas politicas de revision y declive y comparar el porcentaje de trafico derivado a cada cola sin tocar el codigo del servicio.
- Docencia y demos de MLOps: su tamano de 110 KB y su formato ONNX permiten ejecutarlo en cualquier portatil, incluso sin GPU, para ilustrar conceptos de feature engineering, metricas de decision y fail-safes en sistemas de pago.
- Pruebas de carga y latencia del runtime: al ser un modelo minimo, aislar el coste de ONNX Runtime y del procesamiento de streams frente al coste del propio modelo en benchmarks de infraestructura.
- Prototipado de extractores de features: el codigo `FeatureExtractor.java` y `model/train.py` sirven de plantilla para definir nuevas features (ventanas temporales, ratios, indicadores de riesgo) y verificar su impacto en las metricas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el periodo de test (43.911 transacciones, 208 fraudulentas):

| Metrica | Valor |
|---|---|
| ROC AUC | 0.9925 |
| Average precision | 0.7730 |
| Recall de fraude en revision o superior | 85,10% |
| Precision en revision o superior | 40,14% |
| Recall de fraude declinado automaticamente | 64,90% |
| Porcentaje de trafico enviado a revision o declive | 1,00% |

Estas cifras describen exclusivamente los datos sinteticos y demuestran que la pipeline funciona; el autor advierte que no dicen nada sobre el comportamiento del modelo con fraude real. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo pesa 110 KB y cabe en CPU. No requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de forzar aceleracion, cualquier GPU compatible con ONNX Runtime serviria, pero no aporta ventaja apreciable.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (contenedores, funciones serverless, dispositivos embebidos).
- Opciones de despliegue: ONNX Runtime (Python, Java, C++, etc.), integracion en Kafka Streams mediante el servicio fraud-scoring-stream, y cualquier runtime compatible con ONNX opset 17 mas `ai.onnx.ml` 1. No se publican variantes GGUF ni soporte nativo para llama.cpp, Ollama, vLLM o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; por el tamano del modelo y la naturaleza del gradient boosting, la inferencia es del orden de microsegundos a pocos milisegundos por lote en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, podria compararse con otros clasificadores tabulares de fraude basados en gradient boosting (XGBoost, LightGBM, CatBoost) o con modelos de regresion logistica, pero no se han publicado metricas de estos en el contexto de este modelo ni sobre el mismo dataset sintetico, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fraud-v1 (este modelo) | 200 arboles, profundidad 3 (110 KB) | no aplica (9 features) | ROC AUC 0.9925 en datos sinteticos | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos: el modelo aprende los patrones inyectados por el generador, no el fraude real. El autor lo declara explicitamente no apto para decisiones reales de pago.
- No se realizo ningun analisis de equidad ni de sesgo, porque no hay personas reales en los datos.
- El uso en produccion requeriria datos reales etiquetados, una revision de las features y una validacion independiente de umbrales y metricas.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de falsos positivos y negativos con distribuciones de datos distintas a la sintetica; las metricas de precision en revision (40,14%) implican que mas de la mitad de las alertas revisadas serian legitimas en el escenario simulado.
- Dependencia estricta del contrato de features: cualquier cambio en el orden, tipo o definicion de las nueve features invalida el modelo y el servicio rechaza arrancar si detecta discrepancia.
- Los umbrales estan fijados en los metadatos del modelo; modificarlos exige publicar una nueva version, lo que puede complicar la iteracion rapida de politicas si no se automatiza.
- El modelo no procesa texto ni lenguaje natural: no admite prompts, tool calling ni razonamiento multi-paso.
- Aunque la licencia es MIT y permite uso comercial, el propio autor desaconseja su uso en produccion con pagos reales; la licencia no exime de la responsabilidad de validar el modelo en el dominio de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuhFawad1/fraud-scoring-model
- Repositorio del servicio: https://github.com/MuhFawad1/fraud-scoring-stream
- Script de entrenamiento: https://github.com/MuhFawad1/fraud-scoring-stream/blob/01bafb1c4202854f70d5302ce0b06fcfb1c60720/model/train.py
- Extractor de features en Java: https://github.com/MuhFawad1/fraud-scoring-stream/blob/main/src/main/java/io/github/muhfawad1/fraud/FeatureExtractor.java
- README del servicio: https://github.com/MuhFawad1/fraud-scoring-stream#readme
