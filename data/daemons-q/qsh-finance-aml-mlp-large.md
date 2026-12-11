# Daemons-Q/qsh-finance-aml-mlp-large

## Resumen

qsh-finance-aml-mlp-large es un perceptrón multicapa (MLP) publicado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación "quantum-safe" que combina criptografía post-cuántica con computación multipartita segura. El modelo resuelve una tarea de clasificación tabular: detectar transacciones sospechosas de blanqueo de capitales (AML) en el corpus sintético IBM AMLworld. No es un modelo de lenguaje ni un transformer generativo, sino una red densa de 23.106 parámetros que opera sobre 114 características tabulares derivadas de cada transacción, sus cuentas y ventanas temporales.

Su relevancia no está en el rendimiento bruto (que queda por debajo de los modelos de grafos publicados), sino en el escenario de despliegue: sus capas lineales se ejecutan bajo el esquema de cifrado homomórfico CKKS y sus activaciones ReLU y su argmax en circuitos garbled, lo que permite inferencia sobre datos cifrados. Se distribuye en formato ONNX y está pensado para ejecutarse en el navegador mediante onnxruntime-web. El modelo se entrenó por destilación generalizada a partir de un profesor XGBoost sobre las mismas 114 características.

La ficha refleja únicamente los datos publicados en la model card; cualquier especificación no documentada se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP denso [114, 128, 64, 2] con activación ReLU |
| Parámetros totales | 23.106 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular; procesa lotes de 2.048 transacciones) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

La red es un MLP de tres capas densas con dimensiones 114 → 128 → 64 → 2 y activación ReLU, sumando 23.106 parámetros. La entrada son 114 características por transacción: 32 atributos propios de la transacción y de sus cuentas (11 de ellos agregados por cuenta calculados de forma causal), 79 características de ventana por transacción y 3 características de par. Las características se calculan en lotes de 2.048 transacciones, de modo que cada transacción ve el resto de su lote hasta un máximo de 17 minutos posteriores a ella, siguiendo el procesamiento descrito en el artículo del Graph Feature Preprocessor.

El entrenamiento emplea destilación generalizada (López-Paz et al., ICLR 2016): la etiqueta efectiva es 0,7 veces la etiqueta real más 0,3 veces la probabilidad que asigna el profesor Multi-PNA+EU de IBM (semilla 1, con estadísticas de BatchNorm recalculadas sobre la ventana de ajuste) en las mismas ventanas. Se usan pesos de clase para compensar el desbalanceo. La partición es temporal: 56 % de ajuste (2.843.872 transacciones), 14 % de validación (710.969) y 30 % de prueba (1.523.504). El escalado y la semilla se eligieron sobre la validación. La inferencia cifrada ejecuta las capas lineales bajo CKKS y las ReLU y el argmax en circuitos garbled.

## Capacidades

- Clasificación binaria tabular de transacciones financieras (blanqueo o no blanqueo) a partir de 114 características numéricas.
- Inferencia sobre datos cifrados: capas lineales bajo CKKS y activaciones no lineales en circuitos garbled.
- Ejecución en navegador mediante onnxruntime-web.
- Procesamiento por lotes de 2.048 transacciones con características de ventana causal.
- Destilación de un profesor de grafos (Multi-PNA+EU) con concordancia medida de 0,999185.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador tabular, no un modelo generativo.

## Casos de uso

- Detección de blanqueo en entornos con requisitos de privacidad: el modelo permite puntuar transacciones sin que el operador descifre los datos en claro, gracias a la ejecución de sus capas lineales bajo CKKS y sus ReLU en circuitos garbled.
- Demostración de orquestación post-cuántica: sirve como componente de referencia en el proyecto QSMPC-QKD-QHE-AI-Hybrid para validar pipelines que combinan CKKS, circuitos garbled y QKD.
- Evaluación en navegador: al distribuirse en ONNX, puede integrarse en una página web con onnxruntime-web para mostrar inferencia local sobre datos de prueba, como hace la página finance_aml del proyecto.
- Prototipado de detección AML sobre IBM AMLworld: útil para investigadores que necesiten una línea base no lineal ligera sobre las mismas 114 características y comparen con XGBoost o modelos de grafos.
- Docencia y reproducción de destilación generalizada: el modelo y su profesor permiten estudiar el efecto de la destilación desde un GNN hacia un MLP en datos tabulares desbalanceados.
- Verificación de pipelines de características: las 16 filas reservadas incluidas en weights.json permiten comprobar la corrección de una implementación de preprocesado antes de desplegar.
- Comparación de protocolos de privacidad: su reducido tamaño (23.106 parámetros) lo hace adecuado para medir costes de latencia de CKKS y circuitos garbled sin la sobrecarga de modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (semilla 0, conjunto de prueba de 1.523.504 transacciones):

| Métrica | Valor |
|---|---|
| Accuracy | 0,998885 |
| AUPRC | 0,643212 |
| AUPRC de línea base | 0,00152346 |
| AUROC | 0,988645 |
| F1 clase minoritaria | 0,627795 |
| F1 clase minoritaria (mínimo entre semillas) | 0,594431 |
| F1 clase minoritaria (mediana entre semillas) | 0,623607 |
| F1 clase minoritaria (máximo entre semillas) | 0,636814 |
| Precisión | 0,639 |
| Recall | 0,616975 |
| Concordancia con el profesor | 0,999185 |
| Umbral sobre validación | 0,94103 |
| Alcance del lote | 17 minutos |
| Ventana de lote | 2.048 |
| Tiempo de ejecución | 283,1 s |

Comparación con referencias publicadas citadas en la model card (distintos protocolos en cada caso):

| Referencia | F1 clase minoritaria (HI-Small) |
|---|---|
| Este modelo | 0,6278 (0,6368 máximo entre semillas) |
| GFP + XGBoost (NeurIPS 2023 D&B) | 0,6323 ± 0,17 |
| GFP + XGBoost, lote 2.048 (ICAIF 2024) | 0,6477 |
| Multi-PNA+EU (AAAI 2024) | 0,6816 |
| Multi-FraudGT (MEGA, TMLR 2026) | 0,7581 ± 0,75 |
| TCEE-PNA (ICAIF '26) | 0,7788 ± 1,34 |
| ExSTraQt (arXiv:2604.02899) | 0,7890 ± 0,23 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el modelo tiene 23.106 parámetros y el repositorio pesa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime (incluida la variante web, onnxruntime-web), y por extensión cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador tabular.
- Latencia y throughput: el tiempo de ejecución medido durante el entrenamiento y evaluación fue de 283,1 s para todo el proceso; no se publican cifras de latencia por inferencia ni de throughput en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | F1 minoritaria (HI-Small) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-mlp-large | 23.106 | 114 características tabulares, lotes de 2.048 | 0,6278 | CDLA-Sharing-1.0 | Hugging Face (ONNX) |
| GFP + XGBoost | no disponible | características de grafo, lote 128 o 2.048 | 0,6323 / 0,6477 | no disponible | referencia publicada |
| Multi-PNA+EU | no disponible | grafo transaccional | 0,6816 | no disponible | referencia publicada |
| ExSTraQt | no disponible | grafo cuasi-temporal | 0,7890 | no disponible | preprint |

La comparación directa más significativa, según la propia model card, es con el booster sobre las mismas 114 características: AUPRC de 0,6432 frente a 0,6368. Los modelos de grafos superan a este MLP en F1, pero no ofrecen la misma facilidad de ejecución cifrada en navegador.

## Limitaciones y advertencias

- El corpus IBM AMLworld es sintético por declaración del propio IBM; los resultados no garantizan transferencia a datos reales.
- El F1 de la clase minoritaria (0,6278) queda por debajo de modelos de grafos publicados (hasta 0,7890 en ExSTraQt), aunque los protocolos de evaluación difieren.
- La partición temporal (56/14/30) y las características propias del proyecto no coinciden con los splits 60/20/20 o 64/19/17 de los artículos de referencia, lo que limita las comparaciones directas.
- Las características de ventana ven transacciones hasta 17 minutos posteriores dentro del lote de 2.048; esto introduce una dependencia del tamaño de lote y del orden de procesamiento.
- El umbral operativo (0,94103) se fijó sobre validación; la probabilidad mostrada es la sigmoide sin calibrar del logit y no debe interpretarse como riesgo.
- Licencia CDLA-Sharing-1.0: conviene revisar sus condiciones antes de un uso comercial, ya que impone obligaciones de compartición.
- No se documentan sesgos, idiomas ni comportamiento fuera del dominio AMLworld; el modelo no es un generador de texto y no admite instrucciones.
- Solo se publican 16 filas de retención para comprobaciones; no hay información sobre robustez ante deriva de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-mlp-large
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Graph Feature Preprocessor (Blanusa et al.): arXiv:2402.08593
- ExSTraQt: arXiv:2604.02899
- TCEE-PNA (Savvidi et al., ICAIF '26): arXiv:2610.29667
- MEGA (TMLR 2026): arXiv:2412.00241
- Bilgi et al. (CKKS y GNN polinómicas): arXiv:2610.18054
- Destilación generalizada (López-Paz et al., ICLR 2016): arXiv:2507.08835 (referencia citada en los tags)
- Referencia adicional en tags: arXiv:2611.18914
