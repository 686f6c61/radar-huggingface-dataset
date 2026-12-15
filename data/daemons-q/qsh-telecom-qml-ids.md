# Daemons-Q/qsh-telecom-qml-ids

## Resumen

`Daemons-Q/qsh-telecom-qml-ids` es un clasificador tabular en formato ONNX publicado por el autor Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demo de orquestacion quantum-safe. El artefacto publicado es un bosque aleatorio de scikit-learn con 200 arboles entrenado sobre 7 caracteristicas de telemetria para distinguir 8 clases: 7 tipos de ataque QKD mas el canal normal. No es un modelo de lenguaje: es un clasificador tabular de deteccion de intrusiones (IDS) para redes de distribucion de clave cuantica (QKD).

El modelo se publica como pieza de una comparativa mas amplia entre enfoques clasicos y cuanticos (SVC con kernel cuantico y QNN variacional, ambos binarios y no incluidos en el ONNX). La model card es inusualmente explicita sobre las limitaciones metodologicas del campo: los datos son sinteticos, generados por el propio repositorio, y los resultados publicados en la literatura son mixtos, no uniformemente inferiores al bosque aleatorio. El interes actual reside en la transparencia de la evaluacion y en servir como referencia reproducible para quien trabaje en deteccion de ataques a infraestructura QKD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random forest (scikit-learn), 200 arboles, 7 caracteristicas de entrada |
| Parametros totales | No disponible (modelo de arboles, no neuronal; 200 arboles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular por fila) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (clasificacion tabular, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto publicado es un bosque aleatorio de scikit-learn con 200 arboles sobre 7 caracteristicas de telemetria. La model card menciona dos comparaciones offline que no forman parte del ONNX: un SVC con kernel cuantico (PCA seguido de angle embedding, cuyo kernel de fidelidad equivale exactamente al kernel producto clasico prod cos^2((x_i - x'_i)/2)) y una QNN variacional con StronglyEntanglingLayers y 25 parametros. Ambos modelos cuanticos son clasificadores binarios ataque-contra-normal.

Los datos de entrenamiento son sinteticos, generados por el propio repositorio (`src/qsh/qml_ids/attacks.py`). Las 8 clases (7 ataques mas normal) siguen la lista de Al-Kuwari et al. (IET Quantum Communication 7(1), e70028, 2026), pero las 7 caracteristicas y sus valores de firma son diseno propio del proyecto, ilustrativos y no ajustados a mediciones reales. La model card indica que no se encontro ninguna captura publica real de ataques QKD. El conjunto de evaluacion reportado tiene 2400 muestras.

## Capacidades

- Clasificacion tabular supervisada en 8 clases: 7 tipos de ataque QKD mas trafico normal.
- Inferencia en navegador mediante ONNX Runtime Web (tag `onnxruntime-web`).
- Ejecucion offline en CPU sin dependencias de GPU.
- Comparativa documentada frente a dos alternativas cuanticas (SVC con kernel cuantico y QNN variacional de 25 parametros), ambas binarias.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es un clasificador tabular puro.

## Casos de uso

- Deteccion de intrusiones en enlaces QKD: el modelo clasifica telemetria de 7 caracteristicas en una de las 8 categorias (normal o uno de los 7 ataques), lo que permite alertar sobre patrones como intercept-resend o photon-number splitting en un pipeline de monitorizacion.
- Prototipado en navegador: al publicarse como ONNX y con soporte de onnxruntime-web, puede integrarse en una demo web que reciba telemetria simulada y muestre la clasificacion sin backend.
- Referencia reproducible para investigacion: el repositorio incluye el generador de datos y los scripts de entrenamiento, lo que permite reproducir las cifras y comparar nuevos enfoques sobre el mismo conjunto sintetico.
- Evaluacion de metodologias cuanticas: sirve como linea base clasica frente a la que medir SVC con kernel cuantico y QNN variacional en el mismo generador, tal como hace la model card.
- Educacion y divulgacion sobre QKD: la lista de 8 clases y las firmas de ataque documentadas permiten ilustrar que tipos de ataque existen y como se manifiestan en telemetria.
- Integracion en pipelines de orquestacion quantum-safe: el modelo forma parte de la demo QSMPC-QKD-QHE-AI-Hybrid, donde puede actuar como componente de decision en un flujo de demostracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| aggregate_accuracy | 0.986667 |
| classical_rf_macro_f1 | 0.986629 |
| n_classes | 8 |
| n_samples | 2400 |
| quantum_qnn_accuracy | 0.875 |
| quantum_qnn_binary_f1 | 0.933333 |
| quantum_qnn_macro_f1 | 0.466667 |
| quantum_qnn_n_params | 25 |
| quantum_svc_accuracy | 0.908333 |
| quantum_svc_binary_f1 | 0.945274 |
| quantum_svc_macro_f1 | 0.831611 |
| wall_clock_s | 341.5 |

La model card advierte de que el macro F1 de 0.467 de la QNN equivale practicamente a predecir "ataque" en todas las filas, y que las cifras de los modelos cuanticos corresponden a clasificacion binaria sobre su propio split, no a las 8 clases. Tambien senala que los resultados publicados en la literatura son mixtos: Al-Kuwari et al. (arXiv:2509.14282) reportan un QLSTM hibrido con 94.7% de exactitud y F1 frente a su propio bosque aleatorio, mientras que arXiv:2512.05069 fue retirado por sus autores por limitaciones en la evaluacion experimental.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un bosque aleatorio de 200 arboles en ONNX y se ejecuta en CPU.
- GPU recomendadas: ninguna especifica; puede ejecutarse en CPU de servidor o en navegador.
- Consumo en GPU de consumo: irrelevante, el modelo cabe en cualquier equipo.
- Despliegue: ONNX Runtime (Python, C++, JS) y onnxruntime-web para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card solo reporta `wall_clock_s` = 341.5 s para el proceso de entrenamiento/evaluacion completo, no para inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Macro F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-telecom-qml-ids (este) | Random forest (200 arboles) | 8 | 0.986629 | Apache-2.0 | ONNX en Hugging Face |
| SVC con kernel cuantico (mismo proyecto) | SVC binario | 2 | 0.831611 | Apache-2.0 | No incluido en el ONNX |
| QNN variacional (mismo proyecto) | QNN, 25 parametros | 2 | 0.466667 | Apache-2.0 | No incluido en el ONNX |
| Al-Kuwari et al. QLSTM hibrido | QLSTM | No disponible | 94.7% F1 (su propio split) | No disponible | Paper IET Quantum Communication 7(1) |
| Isha et al. XGBoost (arXiv:2608.04047) | XGBoost | 8 | 0.8803 | No disponible | Preprint |

Las cifras no son directamente comparables: cada trabajo usa su propio simulador, sus propias caracteristicas y su propio split. La model card insiste en que estas referencias son anclas, no baselines.

## Limitaciones y advertencias

- Datos completamente sinteticos: las 7 caracteristicas y sus firmas son diseno propio del proyecto, no ajustadas a mediciones reales. No se encontro ninguna captura publica real de ataques QKD.
- El modelo no es un LLM ni un sistema generativo; no debe evaluarse con criterios de modelos de lenguaje.
- Las metricas de los modelos cuanticos (SVC y QNN) corresponden a clasificacion binaria sobre su propio split y no son comparables con el macro F1 de 8 clases del bosque aleatorio.
- La QNN con macro F1 0.467 equivale a predecir "ataque" en todas las filas; su exactitud de 0.875 es enganosa.
- La model card cita arXiv:2512.05069, retirado por sus autores por limitaciones en la evaluacion experimental, y una revision de Future Internet 18(5):234 (2026) que senala practicas de evaluacion inconsistentes en el campo.
- El propio autor advierte de que un score sintetico puede no transferirse: QF-LOG (arXiv:2610.25203) reporta macro F1 0.82 en su generador y 0.56 con parametros operativos desplazados.
- No hay informacion sobre sesgos, alucinacion ni comportamiento multilingue porque no aplican a un clasificador tabular.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- El repositorio ocupa 0.0 GB y no registra descargas ni likes, lo que sugiere un proyecto en fase temprana o de demostracion.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-telecom-qml-ids
- Repositorio GitHub: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Al-Kuwari et al., IET Quantum Communication 7(1), e70028: https://doi.org/10.1049/qtc2.70028
- Al-Kuwari et al., preprint: https://arxiv.org/abs/2509.14282
- arXiv:2512.05069 (retirado): https://arxiv.org/abs/2512.05069
- arXiv:2608.04047 (Isha et al., XGBoost): https://arxiv.org/abs/2608.04047
- arXiv:2610.25203 (QF-LOG): https://arxiv.org/abs/2610.25203
- arXiv:2508.12749 (anomalias en receptor QKD experimental): https://arxiv.org/abs/2508.12749
- Kaissar, Bou Nassif & Bouridane, Future Internet 18(5):234: https://doi.org/10.3390/fi18050234
- IACR ePrint 2026/1282: https://eprint.iacr.org/2026/1282
