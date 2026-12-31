# Jezyk43/f1-overtake-predictor

## Resumen

f1-overtake-predictor es un paquete de inferencia de modelos tabulares y de series temporales desarrollado por Jezyk43 (Kamil Różański) que predice si se producirá un adelantamiento limpio en pista en Formula 1 dentro de las siguientes tres vueltas (`[t+1, t+3]`) para cualquier par de pilotos en batalla cercana (`gap <= 2.0 s`, `lap >= 6`). No es un modelo de lenguaje: es un clasificador binario entrenado desde cero en PyTorch sobre datos de telemetría y cronometraje de las temporadas 2023–2026 (93 de 93 Grandes Premios, 25.407 pares de batalla tras censurar paradas en boxes, abandonos, SC/VSC y banderas rojas).

El repositorio incluye cuatro arquitecturas entrenadas (GRU causal de una capa, MLP, Tabular ResNet y una variante con PCA) junto con un ensemble híbrido 50/50 de GRU y MLP, calibrado con Platt Scaling y adaptado a la era reglamentaria 2026 (Active Aero & Boost) mediante L2-SP y experience replay. La construcción estrictamente causal (`bidirectional=False`, sin fuga de futuro) lo hace apto para inferencia en directo durante carrera.

Es relevante ahora porque cubre el cambio de reglamento de 2026 con evaluación explícita de dominio cruzado (Test ID sobre 2025 y Test OOD sobre 2026), y porque el bundle completo ocupa ~4 MB y se sirve también como demo ONNX WebAssembly en Hugging Face Spaces, lo que permite validarlo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble tabular/serie temporal: GRU causal (1 capa, `GRU(96)` + LayerNorm + rama estática de 16 + cabeza de 16) y MLP (`Linear -> BN -> GELU -> Dropout(0.4)`, capas [192, 96]); alternativas Tabular ResNet (bloques residuales Pre-Norm) y ResNet + PCA |
| Parametros totales | 58.386 (ensemble híbrido GRU + MLP, 1 semilla); GRU 34.001; MLP 24.385; ResNet 108.481; ResNet+PCA 159.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia de 5 vueltas `(5, 12)` + snapshot estático de 14 características para el GRU; snapshot de 1 vuelta `(26)` para MLP y ResNet. Objetivo de predicción: ventana `[t+1, t+3]` |
| Tipos de cuantizacion | no disponible (exportación a ONNX para demo WebAssembly; no se documentan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo numérico, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch `.pt` (`checkpoints/*_hpo_adapted_seed{42,123,777}.pt`), 12 checkpoints adaptados y calibrados con Platt; exportación ONNX para la demo |

## Arquitectura y entrenamiento

El modelo resuelve una clasificación binaria sobre características tabulares y secuenciales. La arquitectura recomendada (`hybrid`) es un ensemble de soft-voting calibrado 50/50 entre `F1BattleGRU` —una GRU causal de una capa con 96 unidades ocultas, LayerNorm, una rama estática de dimensión 16 y una cabeza de 16— y `F1MLP`, una red densa con capas de 192 y 96 neuronas, normalización por lotes, activación GELU y dropout de 0.4. Se incluyen además un Tabular ResNet con proyección a 160 dimensiones y dos bloques residuales Pre-Norm (dropout 0.35), y una variante PCA con tres bloques residuales sobre 20 características (15 componentes PCA que retienen el 96.72 % de la varianza más 5 características binarias).

El entrenamiento se realizó desde cero, con 3 semillas por arquitectura (42, 123, 777) y ajuste de hiperparámetros con Optuna multi-semilla (HPO v2). La adaptación al reglamento 2026 (Active Aero & Boost) se hizo con L2-SP y experience replay, y las probabilidades se calibraron con Platt Scaling monótono. Los preprocesadores (medianas calculadas solo sobre entrenamiento, `StandardScaler`, transformador PCA y orden exacto de características) se distribuyen con el bundle en `preprocessors_full.pkl` y `feature_artifacts_full.json`. La censura de eventos (paradas en boxes, DNFs, SC/VSC, banderas rojas) evita etiquetas contaminadas.

## Capacidades

- Predicción binaria de adelantamiento limpio en pista dentro de las tres vueltas siguientes para pares en batalla cercana.
- Modelado de secuencia temporal de 5 vueltas con 12 características por vuelta más 14 características estáticas (GRU), y modelado de instantánea de 1 vuelta con 26 características (MLP/ResNet).
- Inferencia estrictamente causal, apta para uso en directo sobre telemetría de carrera.
- Probabilidades calibradas (Platt Scaling) con ECE de 0.028–0.045, utilizables directamente como umbral operativo.
- Adaptación de dominio al cambio reglamentario de 2026 sin olvido catastrófico sobre 2025.
- Exportación a ONNX y ejecución en navegador vía WebAssembly; demo interactiva con las cuatro arquitecturas más el híbrido.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador numérico.

## Casos de uso

- Estrategia de carrera en directo: alimentar el modelo con la batalla activa (gap, degradación, edad de neumáticos, vueltas restantes) para estimar la probabilidad de adelantamiento en las próximas tres vueltas y decidir si se protege posición o se ataca.
- Ingeniería de simulaciones: usar el predictor como oráculo rápido dentro de simuladores de estrategia para ponderar escenarios de undercut/overcut con una probabilidad calibrada en lugar de heurísticas manuales.
- Analítica de retransmisión: generar gráficos de probabilidad de adelantamiento en tiempo real para overlays de TV o streams, aprovechando la inferencia causal y el coste computacional mínimo (58.386 parámetros en el ensemble).
- Evaluación de pilotos y comparativas históricas: cuantificar la agresividad o la defensa de cada piloto calculando la probabilidad de adelantamiento esperada frente a la observada en las temporadas 2023–2026.
- Detección de anomalías en datos de cronometraje: pares con probabilidad muy alta de adelantamiento y ninguno observado en las tres vueltas siguientes pueden señalar errores de sensor o de ingesta.
- Demo educativa y de portfolio técnico: la demo ONNX WebAssembly permite ejecutar el modelo íntegramente en el navegador sin servidor, útil para formación en ML tabular y despliegue edge.
- Investigación sobre cambio de dominio: el par de conjuntos Test ID (2025, DRS) y Test OOD (2026, Active Aero & Boost) sirve como banco de pruebas reproducible para técnicas de adaptación de dominio en datos tabulares.

## Benchmarks y rendimiento

Evaluación sobre particiones cronológicas estrictamente reservadas. Test ID: temporada 2025, rondas R14–R24 (era DRS), 3.590 pares de batalla con 13.8 % de adelantamientos. Test OOD: temporada 2026, rondas R12–R23 (era Active Aero & Boost), 3.052 pares con 23.8 % de adelantamientos. Ensembles de 3 semillas, adaptados y calibrados con Platt.

| Modelo | PR-AUC ID | ROC-AUC ID | Macro F1 ID | Brier / ECE ID | PR-AUC OOD | ROC-AUC OOD | Macro F1 OOD | Brier / ECE OOD |
|---|---|---|---|---|---|---|---|---|
| Hybrid GRU + MLP (50/50) | 0.7223 | 0.9127 | 0.7929 | 0.0685 / 0.0381 | 0.6940 | 0.8589 | 0.7552 | 0.1203 / 0.0325 |
| F1BattleGRU | 0.7177 | 0.9108 | 0.7884 | 0.0691 / 0.0304 | 0.6713 | 0.8464 | 0.7355 | 0.1265 / 0.0454 |
| F1MLP | 0.7027 | 0.9073 | 0.7820 | 0.0717 / 0.0459 | 0.6865 | 0.8591 | 0.7548 | 0.1212 / 0.0326 |
| F1TabularResNet | 0.6973 | 0.9057 | 0.7800 | 0.0729 / 0.0497 | 0.6783 | 0.8543 | 0.7461 | 0.1230 / 0.0342 |
| F1TabularResNet + PCA | 0.6944 | 0.9057 | 0.7625 | 0.0728 / 0.0482 | 0.6719 | 0.8513 | 0.7493 | 0.1237 / 0.0279 |

Significancia estadística con bootstrap emparejado (B=2.000): en Test ID el híbrido supera a F1MLP en +0.0196 de PR-AUC (p = 0.001); en Test OOD supera a F1BattleGRU en +0.0240 de PR-AUC frente a zero-shot (p < 0.0001). La calibración Platt reduce el ECE entre 3 y 4 veces (de 0.08–0.17 a 0.028–0.045) sin olvido catastrófico sobre 2025.

## Requisitos de hardware

- VRAM para inferencia: el bundle completo ocupa ~4 MB; los pesos del ensemble recomendado son 58.386 parámetros, por lo que la inferencia cabe en pocos MB de memoria y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU es suficiente por el tamaño del modelo.
- Cabe con holgura en GPU consumer y en dispositivos de gama baja; también en ejecución WebAssembly en el navegador vía ONNX.
- Opciones de despliegue: inferencia directa con PyTorch (`inference.py`, clase `F1OvertakePredictor.from_bundle_dir`), exportación ONNX para Spaces/WebAssembly, y ejecución local con Gradio (`python app.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible en la información proporcionada; por arquitectura (GRU de 96 unidades y MLP de dos capas) el coste por predicción es del orden de microsegundos en CPU.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables publicados de predicción de adelantamientos en F1 con esta cobertura de datos. Se compara en su lugar con las arquitecturas alternativas del propio repositorio:

| Modelo | Parametros | Entrada | PR-AUC ID | PR-AUC OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hybrid GRU + MLP | 58.386 | Secuencia 5 vueltas + snapshot | 0.7223 | 0.6940 | MIT | Hugging Face, ONNX WebAssembly |
| F1BattleGRU | 34.001 | Secuencia `(5, 12)` + 14 estáticas | 0.7177 | 0.6713 | MIT | Hugging Face |
| F1MLP | 24.385 | Snapshot `(26)` | 0.7027 | 0.6865 | MIT | Hugging Face |
| F1TabularResNet | 108.481 | Snapshot `(26)` | 0.6973 | 0.6783 | MIT | Hugging Face |
| F1TabularResNet + PCA | 159.361 | 20 características (15 PCA + 5 binarias) | 0.6944 | 0.6719 | MIT | Hugging Face |

## Limitaciones y advertencias

- El modelo predice adelantamientos limpios en pista dentro de tres vueltas; no modela adelantamientos en boxes, salidas de boxes ni incidentes con bandera.
- El conjunto de entrenamiento filtra paradas en boxes, DNFs, SC/VSC y banderas rojas, por lo que la salida no es válida en condiciones de carrera neutralizada.
- Requiere las 26 características (o 12 por vuelta más 14 estáticas en el GRU) y el preprocesador exacto distribuido; usar otro orden de características o medianas distintos invalida la salida.
- La adaptación a 2026 se apoya en solo 12 rondas (3.052 pares), por lo que el rendimiento en circuitos o condiciones fuera de esa distribución no está garantizado.
- El Brier score y el ECE aumentan notablemente en OOD (Brier 0.1203 frente a 0.0685 en ID), señal de menor fiabilidad de las probabilidades con el cambio reglamentario.
- Sesgos conocidos: no se documentan análisis de sesgo por piloto, escudería o circuito; la cobertura se limita a temporadas 2023–2026 y a las rondas incluidas en las particiones.
- Riesgo de alucinación no aplicable (no es un modelo generativo), pero sí de sobreconfianza si las entradas se encuentran fuera de rango, algo que exige acotar valores en producción.
- Licencia MIT: permite uso comercial, modificaciones y redistribución con atribución y aviso de copyright, sin garantía.
- El modelo se creó el 27 de diciembre de 2026 y apenas cuenta con 35 descargas y 1 me gusta; no hay evidencia de validación externa independiente.
- No disponer de esquemas de cuantización documentados impide estimar degradación de precisión en despliegues de tipo cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Jezyk43/f1-overtake-predictor
- Demo ONNX WebAssembly en Hugging Face Spaces: https://huggingface.co/spaces/Jezyk43/f1-overtake-predictor
- Código fuente y pipeline de entrenamiento: https://github.com/Jezykai2/f1-overtake-predictor
- PyTorch: https://pytorch.org/
- Licencia MIT: https://opensource.org/licenses/MIT
