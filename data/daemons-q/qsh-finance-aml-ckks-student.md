# Daemons-Q/qsh-finance-aml-ckks-student

## Resumen

`qsh-finance-aml-ckks-student` es un modelo de clasificación tabular en formato ONNX desarrollado por Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación con criptografía post-cuántica. Se trata de una regresión logística destilada a partir de un profesor de gradient boosting (XGBoost/GFP) para la detección de blanqueo de capitales (AML) en el conjunto de datos sintético IBM AMLworld HI-Small.

Su relevancia radica en que está diseñado para ser evaluado bajo cifrado homomórfico CKKS: con solo 115 parámetros, es lo bastante pequeño como para ejecutarse sobre datos cifrados sin degradar el rendimiento de forma prohibitiva. No es un modelo de lenguaje ni un transformer, sino un clasificador lineal tabular pensado para inferencia privada y compatible con entornos web mediante `onnxruntime-web`.

El modelo se distribuye bajo licencia CDLA-Sharing-1.0, con un tamaño de repositorio de 0,1 GB, y forma parte de una demo de orquestación quantum-safe orientada al caso de uso `finance_aml`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (clasificador lineal tabular) destilada de un profesor de gradient boosting |
| Parámetros totales | 115 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un estudiante de destilación cuya arquitectura es una regresión logística pura: la probabilidad de blanqueo se calcula como `q = σ(wᵀz + c)`, donde `z` son las características estandarizadas (z-scored), `w` los pesos y `c` el intercepto con el umbral ajustado incorporado. El profesor del que se destila es un modelo de gradient boosting con parámetros de 123.956, frente a los 115 del estudiante, lo que supone una reducción de más de tres órdenes de magnitud.

El entrenamiento se realizó sobre el conjunto IBM AMLworld HI-Small (5 millones de transacciones, 515.000 cuentas, aproximadamente 1 transacción de blanqueo por cada 981), un dataset sintético generado por IBM con un modelo de mundo virtual multiagente. La partición empleada es 56 % para ajuste y 14 % para validación, evaluando sobre el último 30 % de las transacciones. El bloque estructural de las características de grafo se ajustó sobre la ventana de entrenamiento. El modelo incorpora además un mapa de calibración de Platt (parámetros `a = -0,8987` y `b = 2,4518`) ajustado sobre 710.969 filas de validación (801 positivas) y evaluado sobre 1.523.504 filas de test (2.321 positivas).

## Capacidades

- Clasificación binaria tabular de transacciones financieras como sospechosas o no de blanqueo de capitales.
- Inferencia sobre datos cifrados mediante esquema CKKS (evaluación homomórfica de una regresión logística).
- Ejecución en navegador mediante `onnxruntime-web`, gracias a su formato ONNX y su reducido tamaño.
- Calibración de probabilidades mediante mapa de Platt estrictamente monótono, que preserva el orden de las puntuaciones (AUPRC crudo y calibrado de 0,18400147).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Detección de blanqueo en entornos con privacidad reforzada: el modelo puede evaluarse bajo CKKS sobre transacciones cifradas, de modo que el proveedor de servicios no expone los datos en claro al operador del modelo.
- Inferencia en el navegador del cliente: al exportarse en ONNX y ejecutarse con `onnxruntime-web`, permite puntuar transacciones localmente sin enviar datos a un servidor.
- Filtrado previo de alertas en pipelines AML: con 115 parámetros y una curva de decisión calibrada, actúa como primera capa de triaje antes de modelos más costosos.
- Demostraciones de orquestación quantum-safe: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid como modelo de la capa cifrada del caso `finance_aml`.
- Evaluación de calibración en producción: el mapa de Platt y las métricas Brier/log-loss publicadas permiten integrar el modelo en sistemas que requieran probabilidades bien calibradas (Brier calibrado de 0,00138016 frente a 0,00367774 crudo).
- Investigación en destilación de modelos tabulares para cifrado homomórfico: sirve como referencia de hasta qué punto un estudiante lineal puede aproximar a un profesor de gradient boosting (acuerdo de 0,996803).

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| `agreement` con el profesor | 0,996803 |
| `disagreement_on_positives` | 0,244722 |
| `metric_delta` | 0,307281 |
| `metric_delta_pp` | 30,7281 |
| `n_eval` | 1.523.504 |
| `student_metric` (F1 clase minoritaria) | 0,308775 |
| `teacher_metric` (F1 clase minoritaria) | 0,616056 |
| `student_params` | 115 |
| `teacher_params` | 123.956 |
| Brier score, crudo a calibrado | 0,00367774 a 0,00138016 |
| Log-loss, crudo a calibrado | 0,01594755 a 0,00620012 |
| CORP miscalibration (MCB), crudo a calibrado | 0,0023748 a 0,00007722 |
| Brier skill frente a la tasa base | 0,0927 |

Líneas base publicadas citadas en la model card (con protocolos distintos al de este proyecto):

- GFP+XGBoost: 0,6323 en HI-Small (NeurIPS 2023 D&B).
- ExSTraQt (arXiv:2604.02899v1): 0,789 en HI-Small.
- TCEE-PNA (arXiv:2610.29667v1): 0,7788 en su propia partición.
- MEGA / Multi-FraudGT (arXiv:2412.00241v3): 0,7581 en Small HI.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB dados los 115 parámetros y el tamaño de repositorio de 0,1 GB (que incluye artefactos adicionales).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 4090, etc.) es sobradamente suficiente, aunque innecesaria.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU, incluidos navegadores.
- Opciones de despliegue: ONNX Runtime, `onnxruntime-web` (navegador), y evaluación bajo esquemas CKKS para inferencia cifrada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 clase minoritaria (HI-Small) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-ckks-student | 115 | no aplica (tabular) | 0,308775 | CDLA-Sharing-1.0 | Hugging Face (ONNX) |
| Profesor gradient boosting (GFP+XGBoost) | 123.956 | no aplica (tabular) | 0,616056 | no disponible | no disponible |
| ExSTraQt | no disponible | no disponible | 0,789 | no disponible | preprint arXiv:2604.02899 |
| TCEE-PNA | no disponible | no disponible | 0,7788 | no disponible | preprint arXiv:2610.29667 |

La comparativa debe leerse con cautela: cada línea base emplea un protocolo de partición distinto al de este proyecto, tal como advierte la propia model card.

## Limitaciones y advertencias

- El estudiante pierde aproximadamente 30,7 puntos porcentuales de F1 respecto a su profesor (0,308775 frente a 0,616056); no debe compararse directamente con la literatura publicada.
- El desacuerdo en positivos es de 0,244722, lo que implica que una fracción significativa de transacciones de blanqueo no se detecta.
- Los datos de entrenamiento son sintéticos (IBM AMLworld HI-Small); el rendimiento sobre datos reales no está validado.
- El modelo es una regresión logística lineal: no captura interacciones no lineales complejas más allá de las características precalculadas.
- La licencia CDLA-Sharing-1.0 impone obligaciones de compartición de datos derivados; debe revisarse antes de uso comercial.
- El mapa de calibración de Platt se ajustó sobre una ventana concreta; su validez fuera de esa distribución no está garantizada.
- No hay información sobre sesgos, idiomas ni comportamiento fuera del dominio financiero AML.
- La evaluación bajo CKKS se midió en texto claro (offline); el rendimiento en el camino cifrado puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-ckks-student
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset IBM AMLworld HI-Small: https://www.kaggle.com/datasets/ealtman2019/ibm-transactions-for-anti-money-laundering-aml
- Paper de atribución del dataset: Altman et al., "Realistic Synthetic Financial Transactions for Anti-Money Laundering Models", NeurIPS 2023 Datasets and Benchmarks
- arXiv:2402.08593 (GFP, Blanusa et al.)
- arXiv:2604.02899 (ExSTraQt)
- arXiv:2610.29667 (TCEE-PNA, Savvidi et al., ACM ICAIF '26)
- arXiv:2412.00241 (MEGA, TMLR 08/2026)
- arXiv:2507.08835
- arXiv:2611.18914
