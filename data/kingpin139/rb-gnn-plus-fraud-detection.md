# Kingpin139/rb-gnn-plus-fraud-detection

## Resumen

RB-GNN+ Fraud Detection es un modelo de red neuronal de grafos (GNN) híbrida orientado a la detección de fraude en transacciones con tarjeta no presente (card-not-present). Lo desarrolla el usuario Kingpin139 y se publica bajo licencia MIT con pesos en PyTorch, ONNX y TorchScript. El modelo combina tres ramas: una rama relacional sobre un grafo heterogéneo (transacción ↔ tarjeta, dispositivo, correo, dirección, producto), una rama temporal sobre el historial de transacciones por tarjeta y un codificador de características estáticas de 283 variables.

La relevancia del modelo es acotada: se trata de una implementación de referencia entrenada desde cero sobre el dataset público IEEE-CIS Fraud Detection de Kaggle, con un tamaño reducido (hidden size 32) y una finalidad declarada de investigación y demostración de portafolio. No es un modelo de lenguaje ni un modelo fundacional; es un clasificador tabular con estructura de grafo que predice la probabilidad de fraude de una transacción.

Con 590.540 transacciones de entrenamiento disponibles y una tasa de fraude del 3,499 %, el modelo alcanza un ROC-AUC de 0,8575 y un PR-AUC de 0,3644 en el conjunto de test. Es útil como base reproducible para experimentar con GNN en dominios financieros, no como sistema listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RelationalTemporalFusionModel: RBGNN relacional + RBGNNPlus temporal + codificador estático, fusión por atención |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular/grafo, no secuencial) |
| Tipos de cuantización | no disponible (pesos en FP32; exportación ONNX y TorchScript) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt`), ONNX (opset 18), TorchScript (`model.torchscript.pt`) |

## Arquitectura y entrenamiento

El modelo se organiza en tres ramas que se fusionan mediante atención. La rama relacional (RBGNN) opera sobre un grafo heterogéneo que conecta transacciones con tarjetas, dispositivos, correos, direcciones y productos. La rama temporal (RBGNNPlus) procesa el historial de transacciones por tarjeta, usando la clave compuesta `card1_addr1_d1`. La tercera rama es un codificador de 283 características estáticas de transacción. La salida de la fusión alimenta una cabeza de riesgo que devuelve la probabilidad de fraude.

La configuración es compacta: hidden size 32, dos capas relacionales, dos capas temporales y dropout de 0,1. El entrenamiento se realizó con Adam, learning rate 0,005, hasta 40 épocas con parada temprana (paciencia 8), semilla 42 y en CPU, con un tiempo total de 424,6 segundos. Los datos provienen de `train_transaction` (590.540 filas) y `train_identity` (144.233 filas) del dataset IEEE-CIS, con partición de 413.378 para entrenamiento, 88.581 para validación y 88.581 para test. No se menciona uso de RLHF ni de ajuste por preferencias, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación binaria de fraude en transacciones con tarjeta no presente, con salida de probabilidad de riesgo.
- Modelado relacional de entidades heterogéneas (tarjeta, dispositivo, correo, dirección, producto).
- Modelado temporal del historial de transacciones por tarjeta.
- Integración de 283 características tabulares estáticas mediante codificador dedicado.
- Fusión por atención de las tres fuentes de información.
- Exportación a ONNX (opset 18) y TorchScript con paridad numérica frente a PyTorch dentro de 1,5e-7.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Investigación académica en detección de fraude: sirve como línea base reproducible con partición y semilla fijas para comparar variantes de GNN relacionales y temporales.
- Prototipado de sistemas antifraude en fintech: permite evaluar el pipeline completo (featurizer, grafo de entidades, cabeza de riesgo) antes de invertir en datos propios.
- Detección de anomalías relacionales: el grafo heterogéneo permite explorar señales de fraude que dependen de la reutilización de dispositivos, correos o direcciones entre tarjetas.
- Análisis temporal por tarjeta: la rama RBGNNPlus captura patrones de secuencia de transacciones, útil para estudiar fraude de ráfaga o de cuenta comprometida.
- Despliegue ligero en entornos con CPU: al tener hidden size 32 y exportación ONNX, puede ejecutarse en servicios de inferencia modestos para demostraciones o pruebas de integración.
- Docencia y formación: el repositorio incluye adaptador IEEE-CIS, configuración de grafo y manifiesto con hashes, lo que facilita reproducir el experimento en cursos de machine learning aplicado a finanzas.
- Evaluación comparativa de métricas bajo desbalance extremo: el PR-AUC de 0,3644 con una tasa de fraude del 3,499 % permite ilustrar por qué ROC-AUC sobreestima el rendimiento en clases desbalanceadas.

## Benchmarks y rendimiento

| Split | ROC-AUC | PR-AUC |
|---|---|---|
| Validación | 0,8622 | 0,4056 |
| Test | 0,8575 | 0,3644 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño declarado (hidden size 32, repo de 0,0 GB) es un modelo muy ligero que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en CPU en 424,6 segundos, por lo que la inferencia no requiere GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para el grafo y el lote de inferencia (no se detalla el consumo exacto).
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (opset 18) y TorchScript.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (GNN para detección de fraude) en la información recibida.

## Limitaciones y advertencias

- Entrenado sobre un único dataset público (IEEE-CIS) con características anonimizadas; no validado para decisiones de producción.
- El propio autor indica que no debe usarse como única base para bloquear clientes o transacciones.
- El PR-AUC de 0,3644 refleja un desbalance de clases severo (3,499 % de fraude); el ROC-AUC puede resultar engañoso como métrica principal.
- No hay información sobre sesgos demográficos, geográficos o de otro tipo; las características están anonimizadas, lo que limita la auditoría de equidad.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos y falsos negativos con impacto directo en clientes.
- No se especifican idiomas soportados ni cobertura multilingüe; el modelo opera sobre variables tabulares, no sobre texto libre.
- La licencia MIT permite uso comercial, pero el dataset de Kaggle está sujeto a sus propias reglas de competición y no se redistribuye con el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kingpin139/rb-gnn-plus-fraud-detection
- Repositorio de código: https://github.com/Kingpin139/hybrid-fraud-intelligence
- Dataset IEEE-CIS Fraud Detection: https://www.kaggle.com/c/ieee-fraud-detection
