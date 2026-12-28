# Jezyk43/f1-overtake-predictor

## Resumen

F1 Overtake Predictor es un paquete de modelos tabulares y de series temporales en PyTorch, entrenados desde cero, que predicen si se producira un adelantamiento limpio en pista en las tres vueltas siguientes (`[t+1, t+3]`) para cualquier pareja en lucha cercana (gap <= 2,0 s, vuelta >= 6) en Formula 1. Lo desarrolla Kamil Rózanski (usuario Jezyk43 en Hugging Face) y esta disenado de forma estrictamente causal (`bidirectional=False`, sin fuga de informacion futura) para uso en telemetria en tiempo real durante carrera.

El repositorio contiene un bundle de inferencia autocontenido de unos 4 MB con cuatro arquitecturas (GRU causal, MLP, ResNet tabular y ResNet con PCA) mas una variante de ensamblado hibrido GRU + MLP recomendada. Los modelos se entrenaron con datos de las temporadas 2023-2026 de Formula 1 (93 de 93 Grands Prix, 25.407 parejas de lucha limpias tras censurar paradas en boxes, abandonos, coches de seguridad y banderas rojas), con tres semillas cada uno, ajuste de hiperparametros con Optuna, adaptacion al reglamento de 2026 mediante L2-SP y experience replay, y calibracion con Platt Scaling.

Su relevancia actual reside en dos aspectos: por un lado, la adaptacion explicita a la era OOD de 2026 (aerodinamica activa y boost), donde el modelo mantiene PR-AUC de 0,6940 frente a 0,7223 en el dominio de 2025; por otro, la calibracion probabilistica (ECE de 0,028-0,045), poco frecuente en modelos de analitica deportiva, que lo hace util para sistemas de alerta en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro variantes: GRU causal de 1 capa + rama estatica + MLP tabular + ResNet tabular (con y sin PCA); ensamblado hibrido de voto suave calibrado 50/50 |
| Parametros totales | Hibrido: 58.386; GRU: 34.001; MLP: 24.385; ResNet: 108.481; ResNet+PCA: 159.361 (por semilla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el sentido de ventana de texto; secuencia temporal de 5 vueltas (`(5, 12)`) + snapshot de 1 vuelta (`26` caracteristicas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo tabular, no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) mas artefactos `preprocessors_full.pkl` y `feature_artifacts_full.json` |

## Arquitectura y entrenamiento

El modelo no es un transformer de lenguaje, sino un clasificador tabular/series temporales. La variante `gru` emplea una GRU causal de 1 capa de 96 unididades con LayerNorm, una rama estatica de 16 dimensiones y una cabeza de 16, recibiendo una secuencia `(5, 12)` mas 14 caracteristicas estaticas. El `mlp` procesa un snapshot de 26 caracteristicas con capas [192, 96] bajo el patron Linear -> BatchNorm -> GELU -> Dropout(0,4). El `resnet` proyecta a 160 y aplica dos bloques residuales Pre-Norm con Dropout 0,35; la variante `resnet_pca` usa 20 caracteristicas (15 componentes PCA que retienen el 96,72% de la varianza mas 5 variables binarias) y tres bloques residuales. El hibrido combina GRU y MLP con voto suave 50/50 calibrado y es la opcion recomendada.

El entrenamiento se realizó desde cero con tres semillas (42, 123, 777), optimizacion de hiperparametros multi-semilla con Optuna v2, adaptacion al dominio 2026 mediante L2-SP y experience replay para mitigar el olvido catastrofico, y calibracion final con Platt Scaling monotono. El preprocesado incluye medianas calculadas solo en entrenamiento para imputar valores ausentes, StandardScaler y transformador PCA. Los splits de evaluacion son cronologicos estrictos: Test ID con 3.590 parejas de 2025 (13,8% de adelantamientos) y Test OOD con 3.052 parejas de 2026 (23,8%).

## Capacidades

- Clasificacion binaria de probabilidad de adelantamiento limpio en las tres vueltas siguientes para parejas con gap <= 2,0 s a partir de la vuelta 6.
- Procesamiento de secuencias temporales de 5 vueltas (12 caracteristicas por vuelta) junto a un snapshot instantaneo de 26 caracteristicas y 14 variables estaticas.
- Inferencia estrictamente causal, apta para telemetria en directo sin fuga de informacion futura.
- Calibracion probabilistica con Platt Scaling, con ECE entre 0,028 y 0,045.
- Imputacion de valores ausentes mediante medianas de entrenamiento y gestion de NaN en la entrada.
- Adaptacion al cambio de reglamento 2026 (Active Aero & Boost).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un modelo tabular de proposito especifico.

## Casos de uso

- Sistemas de alerta en directo para retransmisiones: el modelo consume las 5 ultimas vueltas de telemetria de cada pareja en lucha y emite una probabilidad calibrada de adelantamiento en las tres vueltas siguientes, permitiendo al realizador o a la grafica en pantalla predecir la accion antes de que ocurra. La calibracion con ECE ~0,03-0,04 es clave para que la etiqueta "alta probabilidad" sea fiable en pantalla.
- Analisis post-carrera de estrategia: con los checkpoints y el pipeline completo, un equipo puede puntuar cada pareja de cada vuelta y reconstruir que batallas terminaron en adelantamiento frente a cuales no, comparando el comportamiento del modelo en eras DRS y Active Aero.
- Deteccion de anomalias en telemetria: parejas con probabilidad muy alta y sin adelantamiento resultante pueden senalar perdidas de rendimiento, problemas mecanicos o errores de piloto que merecen revision.
- Investigacion en analitica deportiva: el bundle incluye ablaciones (PCA frente a caracteristicas completas, GRU frente a MLP) y tres semillas por arquitectura, lo que permite reproducir el estudio de generalizacion OOD entre reglamentos como banco de pruebas de tecnicas de adaptacion (L2-SP, experience replay).
- Priorizacion de recursos de retransmision: en carreras con multiples luchas simultaneas, el modelo ordena por probabilidad de adelantamiento las parejas candidatas, ayudando a decidir a que camara dedicar el plano.
- Entrenamiento de modelos de simulacion de carrera: las probabilidades del predictor pueden usarse como funcion de recompensa o como prior en simuladores de estrategia para estimar el coste de perder una posicion en pista.
- Evaluacion de pilotos y coches: agregando probabilidades de adelantamiento por piloto y por circuito a lo largo de una temporada se obtiene una metrica contextualizada de agresividad y eficacia en pista.

## Benchmarks y rendimiento

Resultados de los ensamblados de 3 semillas con calibracion Platt, en splits cronologicos retenidos:

| Modelo (adaptado + Platt) | Test ID PR-AUC | Test ID ROC-AUC | Test ID Macro F1 | Test ID Brier / ECE | Test OOD PR-AUC | Test OOD ROC-AUC | Test OOD Macro F1 | Test OOD Brier / ECE |
|---|---|---|---|---|---|---|---|---|
| Hybrid GRU + MLP (50/50) | 0,7223 | 0,9127 | 0,7929 | 0,0685 / 0,0381 | 0,6940 | 0,8589 | 0,7552 | 0,1203 / 0,0325 |
| F1BattleGRU | 0,7177 | 0,9108 | 0,7884 | 0,0691 / 0,0304 | 0,6713 | 0,8464 | 0,7355 | 0,1265 / 0,0454 |
| F1MLP | 0,7027 | 0,9073 | 0,7820 | 0,0717 / 0,0459 | 0,6865 | 0,8591 | 0,7548 | 0,1212 / 0,0326 |
| F1TabularResNet | 0,6973 | 0,9057 | 0,7800 | 0,0729 / 0,0497 | 0,6783 | 0,8543 | 0,7461 | 0,1230 / 0,0342 |
| F1TabularResNet + PCA | 0,6944 | 0,9057 | 0,7625 | 0,0728 / 0,0482 | 0,6719 | 0,8513 | 0,7493 | 0,1237 / 0,0279 |

Significancia estadistica (bootstrap emparejado, B=2.000): en Test ID (2025) el hibrido supera a F1MLP en +0,0196 PR-AUC (p = 0,001); en Test OOD (2026) supera a F1BattleGRU en +0,0240 PR-AUC frente a zero-shot (p < 0,0001). El Platt Scaling reduce el ECE de 0,08-0,17 a 0,028-0,045 sin olvido catastrofico en 2025.

## Requisitos de hardware

- Inferencia en CPU: el bundle completo ocupa unos 4 MB y el modelo mas grande tiene 159.361 parametros por semilla, por lo que la inferencia es viable en CPU sin GPU, con latencias del orden de microsegundos a milisegundos por pareja.
- VRAM estimada: inferior a 100 MB incluso cargando los 12 checkpoints (4 arquitecturas x 3 semillas) junto con los preprocesadores; no requiere GPU dedicada.
- GPU recomendadas: cualquiera; no hay dependencia de CUDA para el uso previsto, aunque PyTorch puede aprovechar GPU si esta disponible.
- Cabe en cualquier GPU de consumo e incluso en entornos embebidos; no se publican cifras de latencia ni throughput.
- Despliegue: el autor proporciona `inference.py` con la clase `F1OvertakePredictor` y `snapshot_download` de `huggingface_hub`; dependencias: torch, numpy, scikit-learn, pyyaml. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- La model card se corta antes de completar el ejemplo de uso, por lo que no se dispone de datos adicionales de despliegue.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada; se trata de un predictor especifico de adelantamientos en Formula 1 y el autor no cita lineas base externas. La comparativa interna entre las cuatro arquitecturas del propio bundle se detalla en la seccion de benchmarks.

## Limitaciones y advertencias

- La model card esta truncada: las instrucciones de uso (`Quick Start`) quedan incompletas y no se documenta el esquema completo de caracteristicas de entrada.
- El modelo solo cubre parejas con gap <= 2,0 s y vuelta >= 6; las luchas mas lejanas o las primeras vueltas quedan fuera de su dominio de aplicacion.
- El entrenamiento censura paradas en boxes, abandonos, coches de seguridad, VSC y banderas rojas, de modo que los adelantamientos producidos en esas circumstancias no se predicen.
- El rendimiento cae en el dominio OOD de 2026: PR-AUC baja de 0,7223 a 0,6940 y el Brier empeora de 0,0685 a 0,1203, reflejo del cambio de reglamento y de la mayor tasa base de adelantamientos (23,8% frente a 13,8%).
- No se han publicado analisis de sesgo por piloto, equipo o circuito; existe riesgo de sesgo hacia los patrones dominantes de 2023-2025.
- La calibracion Platt depende del dominio de entrenamiento; en circuitos o condiciones meteorologicas atipicas la fiabilidad de las probabilidades no esta garantizada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no se indica restriccion adicional alguna.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion externa ni revision por pares.
- Los datos de entrenamiento provienen de temporadas hasta 2026 y no se documenta la fuente exacta de la telemetria ni su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Jezyk43/f1-overtake-predictor
- Codigo fuente y pipeline de entrenamiento: https://github.com/Jezykai2/f1-overtake-predictor
- PyTorch: https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
- README en polaco (referenciado en la model card): ./README_PL.md (no se proporciona URL absoluta)
