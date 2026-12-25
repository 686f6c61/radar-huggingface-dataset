# Daemons-Q/qsh-finance-aml-ckks-student

## Resumen

`qsh-finance-aml-ckks-student` es un modelo de clasificación tabular publicado por Daemons-Q, un estudiante de regresión logística destilado a partir de un profesor de gradient boosting (XGBoost) para detección de blanqueo de capitales (AML). Su rasgo diferencial es el tamaño: 115 parámetros en un único modelo lineal, lo que permite evaluarlo sobre datos cifrados con el esquema homomórfico CKKS dentro de la demo de orquestación cuántico-segura QSMPC-QKD-QHE-AI-Hybrid.

El modelo se distribuye en formato ONNX (repo de 0,1 GB) y está pensado para ejecutarse en el navegador vía `onnxruntime-web`, formando parte de una capa cifrada en la que la inferencia puede realizarse sin descifrar las características de entrada. No es un modelo de lenguaje ni un transformer: es una regresión logística sobre características tabulares z-normalizadas, con un mapa de calibración de Platt ajustado sobre el split de validación.

Su relevancia radica en el compromiso entre privacidad y coste computacional: con 115 parámetros, la evaluación bajo CKKS es viable en entornos interactivos, algo inviable para el profesor de 123.956 parámetros. La contrapartida es una caída sustancial de calidad predictiva respecto al profesor, documentada explícitamente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica lineal (modelo tabular destilado) |
| Parametros totales | 115 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, sin capacidades linguisticas) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una regresión logística pura: \(q = \sigma(w^\top z + c)\), donde \(z\) son las características z-normalizadas y \(c\) es el intercepto (con el umbral de operación plegado dentro de \(c\), de modo que el punto de decisión queda en \(q = 0.5\), logit 0). Se obtuvo por destilación desde un profesor de gradient boosting con 123.956 parámetros, del que hereda la señal de decisión pero no la capacidad representacional.

Los datos de entrenamiento proceden del dataset IBM AMLworld HI-Small (5 millones de transacciones, 515.000 cuentas, aproximadamente 1 transacción de blanqueo cada 981), generado sintéticamente con un modelo de mundo virtual multiagente y publicado en NeurIPS 2023 Datasets and Benchmarks (Altman et al.). El protocolo de evaluación usa el último 30 % de las transacciones como test, con un 56 % para ajuste y un 14 % para validación; las características de grafo se ajustan sobre la ventana de entrenamiento. El modelo incluye además un mapa de calibración de Platt (\(a = -0.8987138518434814\), \(b = 2.451842975513334\)) ajustado sobre 710.969 filas de validación (801 positivas) y evaluado sobre 1.523.504 filas de test (2.321 positivas).

## Capacidades

- Clasificación binaria tabular de transacciones financieras (blanqueo de capitales frente a operativa normal).
- Evaluación bajo cifrado homomórfico CKKS, gracias a su tamaño de 115 parámetros.
- Ejecución en navegador mediante `onnxruntime-web`, sin servidor de inferencia dedicado.
- Salida de probabilidad calibrada mediante mapa de Platt (Brier score de 0,00367774 sin calibrar a 0,00138016 calibrado; log-loss de 0,01594755 a 0,00620012).
- Integración en pipelines de orquestación cuántico-segura (QSMPC-QKD-QHE-AI-Hybrid).
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es un clasificador tabular.

## Casos de uso

- Detección de blanqueo en tiempo real en banca digital: el modelo evalúa cada transacción con 115 parámetros y latencia mínima, apto para scoring en línea dentro de un flujo de autorización.
- Scoring con privacidad reforzada en entorno cifrado: al ser evaluable bajo CKKS, permite calcular la probabilidad de riesgo sobre características cifradas sin exponer los datos del cliente al operador del servicio.
- Inferencia en el cliente (navegador): el formato ONNX y `onnxruntime-web` permiten ejecutar el clasificador en el propio dispositivo del usuario, reduciendo la exposición de datos financieros en tránsito.
- Filtro de primera etapa en una cascada de modelos: su bajo coste lo hace adecuado como preclasificador que descarte la mayoría de transacciones y derive solo las sospechosas al profesor de gradient boosting o a un modelo de grafo más costoso.
- Demo educativa de orquestación cuántico-segura: sirve como pieza de la capa cifrada en la demo QSMPC-QKD-QHE-AI-Hybrid para ilustrar inferencia homomórfica sobre un caso financiero realista.
- Auditoría y reproducibilidad de calibración: el mapa de Platt y las métricas documentadas (Brier, log-loss, CORP MCB) permiten usar el modelo como referencia en estudios sobre calibración de clasificadores de fraude.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Agreement con el profesor | 0,996803 |
| Disagreement on positives | 0,244722 |
| Student metric (F1 clase minoritaria) | 0,308775 |
| Teacher metric (F1 clase minoritaria) | 0,616056 |
| Metric delta | 0,307281 (30,7281 pp) |
| n_eval | 1.523.504 |
| Baseline a superar (GFP+XGBoost, HI-Small) | 0,6323 ± 0,17 |
| Techo publicado (ExSTraQt, HI-Small) | 0,789 ± 0,23 |
| Brier score (sin calibrar / calibrado) | 0,00367774 / 0,00138016 |
| Log-loss (sin calibrar / calibrado) | 0,01594755 / 0,00620012 |
| Brier skill frente a tasa base | 0,0927 |

El estudiante queda muy por debajo del profesor (0,3088 frente a 0,6161 en F1 de la clase minoritaria) y del baseline publicado (0,6323). La model card advierte explícitamente de que estas cifras deben leerse contra el profesor y no contra la literatura publicada, ya que el protocolo de evaluación difiere del usado en los trabajos de referencia.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (115 parámetros en ONNX); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; ejecuta en CPU sin penalización apreciable.
- Compatibilidad con GPU de consumo: total, incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: `onnxruntime` (Python/C++), `onnxruntime-web` (navegador), y evaluación bajo CKKS mediante la demo QSMPC-QKD-QHE-AI-Hybrid.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo se espera latencia de microsegundos en CPU para inferencia en claro, y el coste dominante en el camino cifrado proviene de las operaciones CKKS, no del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 clase minoritaria (HI-Small) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-ckks-student | 115 | No aplica | 0,3088 | CDLA-Sharing-1.0 | Hugging Face (ONNX) |
| Profesor gradient boosting (mismo proyecto) | 123.956 | No aplica | 0,6161 | CDLA-Sharing-1.0 (datos) | No publicado como modelo separado |
| GFP+XGBoost (baseline publicado) | No disponible | No aplica | 0,6323 ± 0,17 | No disponible | Referencia en paper (NeurIPS 2023 D&B) |
| ExSTraQt (techo publicado) | No disponible | No aplica | 0,789 ± 0,23 | No disponible | Referencia en paper (ACM SAC '26) |

## Limitaciones y advertencias

- Pérdida de rendimiento severa frente al profesor: 30,73 puntos porcentuales de F1 en la clase minoritaria (0,3088 frente a 0,6161).
- Desacuerdo elevado en positivos: `disagreement_on_positives` de 0,244722, es decir, cerca del 24,5 % de los casos positivos del profesor no son reconocidos como tales por el estudiante.
- Entrenado sobre datos sintéticos: IBM AMLworld HI-Small es generado por un modelo de mundo virtual multiagente; la model card subraya que no es data real y que no se encontró un corpus real etiquetado bajo licencia permisiva.
- Protocolo de evaluación no comparable con la literatura: el split (último 30 % de transacciones) y las características de grafo propias difieren de los protocolos de GFP, ExSTraQt y otros trabajos citados.
- Calibración dependiente de la ventana: el mapa de Platt se ajustó sobre la validación de este proyecto; su transferencia a otras distribuciones no está garantizada.
- Licencia CDLA-Sharing-1.0: permite uso comercial pero exige compartir mejoras bajo la misma licencia; conviene revisar las obligaciones antes de integrarlo en producto.
- Modelo tabular sin capacidades lingüísticas ni de razonamiento: no debe emplearse fuera de su tarea de clasificación.
- La model card advierte de que no todos los casos de uso de la demo cifran este modelo; el camino cifrado concreto depende del caso.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-ckks-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset IBM AMLworld HI-Small: https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml
- Paper del dataset (Altman et al., NeurIPS 2023 D&B): https://arxiv.org/abs/2402.08593
- ExSTraQt (Tariq y Hassani, ACM SAC '26): doi:10.1145/3748522.3779790, citado en https://arxiv.org/abs/2604.02899
- TCEE-PNA (Savvidi et al., ACM ICAIF '26): https://arxiv.org/abs/2610.29667
- MEGA (TMLR 08/2026): https://arxiv.org/abs/2412.00241
