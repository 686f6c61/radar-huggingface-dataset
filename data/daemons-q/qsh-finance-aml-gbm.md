# Daemons-Q/qsh-finance-aml-gbm

## Resumen

qsh-finance-aml-gbm es un modelo de clasificación tabular para detección de blanqueo de capitales (AML, anti-money laundering) publicado por Daemons-Q como parte del proyecto de demostración QSMPC-QKD-QHE-AI-Hybrid, una orquestación de seguridad post-cuántica. El modelo combina 114 características de entrada —32 atributos propios de cada transacción y de sus cuentas, 79 características de grafo por transacción (fan-in, fan-out, estadísticas de vértice y scatter-gather al estilo del Graph Feature Preprocessor de IBM) y 3 recuentos de pares— alimentando un clasificador XGBoost. Se distribuye en formato ONNX para inferencia en onnxruntime-web.

El modelo resuelve un problema de clasificación binaria con un desbalance extremo: solo el 0,102 % de las transacciones del conjunto de test son positivas (2.321 de 1.523.504). Sobre un split temporal 56/14/30, alcanza un F1 de clase minoritaria de 0,6161, un AUPRC de 0,6428 frente a una línea base de 0,0015, y un AUROC de 0,9732. El entrenamiento se realizó sobre 2.843.872 transacciones y la evaluación sobre 1.523.504, con un tiempo de ejecución de 557,4 segundos.

Es relevante ahora porque se publica junto a una comparación explícita con las líneas base del estado del arte en el corpus IBM AMLworld HI-Small, incluyendo el techo publicado de ExSTraQt (0,789) y la referencia de GFP+XGBoost (0,6323). El modelo incluye además un mapa de calibración Platt ajustado sobre el split de validación, con métricas de Brier y log-loss reportadas antes y después de la calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting (XGBoost) sobre 114 características tabulares y de grafo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación tabular por transacción) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX, presumiblemente float32) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | CDLA-Sharing-1.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo no es una red neuronal transformer sino un ensamblado de gradient boosting (XGBoost) que opera sobre un vector de 114 características por transacción. De ellas, 32 corresponden a atributos de la transacción y agregados causales por cuenta (11 de ellos calculados de forma causal), 79 son características de grafo por transacción calculadas en lotes de 2.048 y con un retardo máximo de 17 minutos respecto a la transacción, y 3 son recuentos de pares. No se realiza enumeración de ciclos. Las características de grafo siguen el estilo del Graph Feature Preprocessor de IBM pero son propias del proyecto, no las de IBM.

El entrenamiento utiliza un split temporal 56/14/30 (ajuste, validación y test) sin lectura de datos más allá del horizonte de cada transacción. El conjunto de ajuste contiene 2.843.872 transacciones, el de validación 710.969 (801 positivas) y el de test 1.523.504 (2.321 positivas). El umbral de decisión es 0,745127. Se ajustó un mapa de calibración Platt sobre la validación con parámetros a = -0,650727 y b = 1,504235, que reduce el log-loss de 0,00475425 a 0,00449744 a costa de aumentar el Brier score de 0,00077072 a 0,00082539. El modelo se distribuye como modelo en texto plano: ningún camino de código lo evalúa bajo cifrado.

## Capacidades

- Clasificación binaria de transacciones financieras como sospechosas o no de blanqueo de capitales.
- Cálculo implícito de características de grafo por transacción (fan-in, fan-out, estadísticas de vértice, scatter-gather) en lotes de 2.048.
- Agregados causales por cuenta (11 características) sin fuga de información futura.
- Recuentos de pares como señal estructural adicional.
- Inferencia en navegador mediante onnxruntime-web.
- Salida de probabilidad calibrada mediante mapa Platt, con umbral de decisión configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador tabular, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Monitorización de transacciones en tiempo casi real: el modelo puntúa cada transacción con un retardo máximo de 17 minutos y un throughput medido de 557,4 segundos para 1,5 millones de transacciones de test, adecuado para pipelines de scoring por lotes en entidades financieras.
- Detección de redes de blanqueo mediante características de grafo: los 79 atributos estructurales capturan fan-in, fan-out y patrones de dispersión que revelan cuentas mula y cadenas de transferencia, sin necesidad de enumerar ciclos.
- Priorización de alertas en equipos de cumplimiento: con un umbral de decisión de 0,745 y una probabilidad calibrada, el equipo puede ordenar las alertas por riesgo esperado y reducir falsos positivos frente a reglas heurísticas.
- Despliegue en el navegador para demos y auditorías: al estar en ONNX y usar onnxruntime-web, permite ejecutar la inferencia en cliente sin enviar datos sensibles a un servidor, útil en entornos de demostración de privacidad.
- Evaluación comparativa de características de grafo: sirve como referencia reproducible para medir el impacto de features estructurales frente a líneas base como GFP+XGBoost en el corpus HI-Small.
- Investigación en detección de fraude con desbalance extremo: el modelo documenta métricas de AUPRC, F1 de clase minoritaria, Brier y log-loss con calibración, lo que facilita la comparación metodológica con otros trabajos.
- Integración en sistemas de scoring batch nocturno: el modelo puede ejecutarse sobre lotes de 2.048 transacciones, alineado con la ventana usada en el cálculo de características.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 0,9991335762820446 |
| AUPRC | 0,6428339350667854 |
| AUPRC baseline | 0,0015234617040716665 |
| AUROC | 0,9732365980304583 |
| F1 clase minoritaria | 0,6160558464223386 |
| Umbral de decision | 0,745127 |
| n features | 114 |
| n train | 2.843.872 |
| n val | 710.969 |
| n test | 1.523.504 |
| Tasa de positivos | 0,00101943 |
| Tiempo de ejecucion | 557,4 s |
| Brier score (bruto a calibrado) | 0,00077072 a 0,00082539 |
| Log-loss (bruto a calibrado) | 0,00475425 a 0,00449744 |
| Brier skill frente a tasa base | 0,4574 |

Comparación con líneas base publicadas en el corpus IBM AMLworld HI-Small (F1 de clase minoritaria):

| Modelo | F1 clase minoritaria | Protocolo |
|---|---|---|
| qsh-finance-aml-gbm | 0,6161 | Split 56/14/30 por tiempo, características propias |
| GFP + XGBoost (NeurIPS 2023 D&B) | 0,6323 ± 0,17 | Split 60/20/20, lote de 128 |
| GFP (Blanusa et al., arXiv:2402.08593, Tabla 4) | 0,6477 ± 0,47 | Lote de 2.048 |
| Multi-FraudGT (MEGA, Tabla 16, TMLR 08/2026) | 0,7581 ± 0,75 | Protocolo distinto |
| TCEE-PNA (arXiv:2610.29667) | 0,7788 ± 1,34 | Split 64/19/17, embeddings Chronos-2 congelados |
| ExSTraQt (arXiv:2604.02899, Tabla 2) | 0,7890 ± 0,23 | Split GFP 60/20/20, cinco semillas |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y el modelo es un ensamblado XGBoost exportado a ONNX, por lo que la huella en memoria es muy reducida (del orden de decenas o pocos cientos de MB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para scoring de grandes volúmenes, cualquier GPU moderna (A100, H100, RTX 4090) aceleraría la inferencia ONNX, pero no es imprescindible.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con suficiente memoria para el runtime de ONNX; el modelo en sí es pequeño.
- Opciones de despliegue: onnxruntime (CPU/GPU), onnxruntime-web para navegador, y exportación a otros runtimes compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador tabular.
- Latencia y throughput: el tiempo de ejecución medido es de 557,4 segundos para 1.523.504 transacciones de test, lo que equivale a aproximadamente 2.734 transacciones por segundo en el entorno de medida (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | F1 minoritaria | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qsh-finance-aml-gbm | XGBoost + features de grafo | no disponible | no aplica | 0,6161 | CDLA-Sharing-1.0 | Hugging Face, ONNX |
| GFP + XGBoost | Preprocesador de grafo + XGBoost | no disponible | no aplica | 0,6323 | no disponible | Referencia académica |
| ExSTraQt | Modelo de grafo cuasi-temporal | no disponible | no aplica | 0,7890 | no disponible | Preprint arXiv |
| TCEE-PNA | GNN con embeddings Chronos-2 | no disponible | no aplica | 0,7788 | no disponible | arXiv / ACM ICAIF |

La comparación no es directa: cada trabajo usa un protocolo de split y un modo de generación de características distinto, por lo que las cifras de F1 no son estrictamente comparables. El propio autor lo advierte en la model card.

## Limitaciones y advertencias

- El modelo se distribuye en texto plano; ningún camino de código lo evalúa bajo cifrado, pese a las etiquetas de privacidad y seguridad cuántica del repositorio.
- El F1 de clase minoritaria (0,6161) queda por debajo de la línea base publicada de GFP+XGBoost (0,6323) y muy lejos del techo de ExSTraQt (0,7890), aunque los protocolos difieren.
- La tasa de positivos es extremadamente baja (0,102 %), lo que hace que la accuracy (0,9991) sea engañosa como métrica principal.
- El modelo produce exactamente 0 en 63.274 filas de test (2 de ellas positivas) por resolución de float32, lo que penaliza el log-loss en esos casos (34,5 nats cada uno).
- La calibración Platt empeora el Brier score en test (de 0,00077072 a 0,00082539) aunque mejora el log-loss; la isotónica obtiene mejor Brier (0,00081774) pero peor log-loss (0,00450874).
- No hay información sobre sesgos demográficos o geográficos, ni sobre el origen y composición del corpus más allá de HI-Small.
- La licencia CDLA-Sharing-1.0 impone condiciones de compartición; debe revisarse antes de uso comercial.
- No soporta procesamiento de lenguaje natural ni datos no tabulares; su ámbito es exclusivamente la clasificación de transacciones con las 114 características definidas.
- El retardo de hasta 17 minutos en el cálculo de características limita su uso en detección en tiempo real estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gbm
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- GFP (Blanusa et al.): arXiv:2402.08593
- ExSTraQt: arXiv:2604.02899
- TCEE-PNA (Savvidi et al., ACM ICAIF '26): arXiv:2610.29667
- MEGA (TMLR 08/2026): arXiv:2412.00241
- Referencias adicionales citadas en los tags: arXiv:2507.08835, arXiv:2611.18914
