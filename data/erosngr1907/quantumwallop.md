# EroSngr1907/QuantumWallop

## Resumen

QuantumWallop es un modelo hibrido cuantico-clasico para clasificacion binaria de fraude financiero y deteccion de anomalias en datos tabulares, desarrollado por el usuario EroSngr1907 y publicado bajo licencia MIT. Combina una capa lineal clasica con un circuito cuantico variacional de 4 qubits implementado en PennyLane sobre el simulador `default.qubit`, integrado en un flujo de PyTorch.

El modelo toma 29 caracteristicas tabulares, las proyecta mediante una capa lineal y una activacion `tanh * pi/2`, las codifica con `AngleEmbedding` en 4 qubits, aplica dos capas `StronglyEntanglingLayers` y mide los valores esperados `<Z_i>` para producir un logit final. Se entrenó sobre un submuestreo estratificado de hasta 20.000 filas del conjunto OpenML id 1597, con ponderacion de clases (`pos_weight=559.0`) para compensar el fuerte desbalance.

Su relevancia es fundamentalmente experimental: sirve como referencia reproducible de aprendizaje automatico cuantico hibrido aplicado a datos tabulares y permite comparar de forma honesta frente a lineas base clasicas (regresion logistica, MLP y XGBoost) sobre exactamente el mismo split. El propio autor lo declara como experimento de investigacion y uso educativo, no como sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal hibrida cuantico-clasica (capa lineal + circuito variacional de 4 qubits con AngleEmbedding y 2 StronglyEntanglingLayers + medicion de valores esperados Z) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`model.pt`) con `config`, `state_dict` y `preprocessing` |
| Entradas | 29 caracteristicas tabulares |
| Salida | logit binario (clasificacion fraude / no fraude) |
| Simulador cuantico | PennyLane `default.qubit` |
| Librerias | PyTorch, PennyLane, huggingface_hub |

## Arquitectura y entrenamiento

La arquitectura sigue el patron de red neuronal cuantica hibrida: las 29 caracteristicas de entrada pasan por una capa lineal y una activacion `tanh * pi/2` que las comprime al rango angular adecuado para `AngleEmbedding` sobre 4 qubits. A continuacion se aplican dos capas `StronglyEntanglingLayers` (circuito variacional parametrizado) y se miden los valores esperados `<Z_i>` de cada qubit, que alimentan una capa lineal final que produce el logit. El circuito se ejecuta en el simulador `default.qubit` de PennyLane, por lo que no requiere hardware cuantico real.

El entrenamiento utiliza un submuestreo estratificado de hasta 20.000 filas de OpenML id 1597, con escalado estandar y particion estratificada train/val/test. La reduccion de dimensionalidad se fija en `none`. El desbalance de clases se trata con `pos_weight=559.0` en `BCEWithLogitsLoss`. El mejor epoch fue el 5. No se especifica el numero de tokens (no aplica), la composicion exacta del dataset ni si hubo tecnicas de regularizacion adicionales; no se menciona RLHF ni DPO por tratarse de un modelo supervisado tabular.

## Capacidades

- Clasificacion binaria de fraude financiero y deteccion de anomalias sobre datos tabulares de 29 caracteristicas.
- Inferencia sobre datos tabulares preprocesados (escalado estandar y PCA, segun el objeto `preprocessing` incluido en el checkpoint).
- Ejecucion en simulador cuantico (`default.qubit`) sin necesidad de hardware cuantico.
- Integracion con PyTorch para entrenamiento, evaluacion e inferencia.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Deteccion de fraude en tarjetas de credito: el modelo clasifica transacciones tabulares con 29 caracteristicas y devuelve un logit; su ROC-AUC de 0,9396 en test lo hace util como linea base de investigacion en escenarios de fraude altamente desbalanceado.
- Investigacion en aprendizaje cuantico hibrido: sirve como referencia reproducible para comparar circuitos variacionales de 4 qubits frente a lineas base clasicas sobre el mismo split de datos.
- Docencia y formacion: ejemplo didactico completo de como integrar PennyLane en PyTorch, desde la codificacion angular hasta la medicion de valores esperados y el entrenamiento con `BCEWithLogitsLoss`.
- Evaluacion de tecnicas de desbalance: el uso de `pos_weight=559.0` documenta una estrategia concreta para clases extremadamente minoritarias, replicable en otros dominios de anomalias.
- Prototipado de pipelines de deteccion de anomalias: el checkpoint incluye el objeto `preprocessing` (media y escala del scaler, mas PCA), lo que permite reproducir el flujo completo de inferencia sin reentrenar.
- Benchmark de simuladores cuanticos: permite medir coste computacional y precision de `default.qubit` en circuitos de 4 qubits y 2 capas de entrelazamiento fuerte frente a alternativas clasicas.
- Comparacion metodologica honesta: el propio autor publica resultados de regresion logistica, MLP y XGBoost sobre el mismo split, lo que facilita estudios comparativos sobre la ventaja real de los modelos cuanticos hibridos.

## Benchmarks y rendimiento

Resultados en el split de test reservado, segun la model card:

| Modelo | ROC-AUC test | PR-AUC test |
|---|---|---|
| HybridQNN (quantum) | 0,9396 | 0,5097 |
| logistic_regression (clasico) | 0,8448 | 0,6186 |
| mlp_tiny (clasico) | 0,9979 | 0,7878 |
| xgboost (clasico) | 0,9697 | 0,8022 |

Metricas adicionales del modelo cuantico: loss 0,6024 y mejor epoch 5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y el modelo es muy pequeno (capa lineal sobre 29 caracteristicas, circuito de 4 qubits y capa lineal de salida), por lo que cabe en CPU.
- GPU recomendadas: no disponible; no requiere GPU, aunque puede ejecutarse en cualquier GPU compatible con PyTorch.
- Cabe en GPU de consumo: si, en cualquier GPU consumer o incluso en CPU.
- Opciones de despliegue: PyTorch directo con PennyLane (simulador `default.qubit`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo tabular).
- Latencia y throughput estimados: no disponibles. El coste dominante es la simulacion del circuito de 4 qubits en PennyLane, que es ligera, pero no se publican mediciones.

## Comparativa con modelos similares

No existen modelos publicados directamente comparables en la misma categoria (red neuronal cuantica hibrida para clasificacion tabular de fraude). La model card proporciona lineas base clasicas entrenadas sobre el mismo split:

| Modelo | Tipo | ROC-AUC test | PR-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumWallop (HybridQNN) | Cuantico hibrido | 0,9396 | 0,5097 | MIT | Hugging Face |
| logistic_regression | Clasico | 0,8448 | 0,6186 | no disponible | Entrenado por el autor |
| mlp_tiny | Clasico | 0,9979 | 0,7878 | no disponible | Entrenado por el autor |
| xgboost | Clasico | 0,9697 | 0,8022 | no disponible | Entrenado por el autor |

Los resultados muestran que el modelo cuantico hibrido supera a la regresion logistica en ROC-AUC pero queda por debajo de MLP y XGBoost tanto en ROC-AUC como en PR-AUC.

## Limitaciones y advertencias

- El autor declara explicitamente que es un experimento simulado de aprendizaje cuantico, solo para investigacion y uso educativo, y no un sistema de fraude en produccion.
- El rendimiento en PR-AUC (0,5097) es notablemente inferior al de las lineas base clasicas (0,6186 a 0,8022), lo que limita su utilidad practica en escenarios de alta precision.
- El modelo se ejecuta en simulador (`default.qubit`); no se ha validado en hardware cuantico real.
- Entrenado sobre un submuestreo de hasta 20.000 filas de un unico dataset (OpenML id 1597), por lo que la generalizacion a otros dominios o distribuciones no esta demostrada.
- Riesgo de alucinacion: no aplica (no es un modelo generativo), pero si existe riesgo de sobreajuste al split concreto y de falsos positivos/negativos en clases minoritarias.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La licencia MIT permite uso comercial, pero la advertencia del autor restringe el uso a investigacion y educacion; conviene respetar esa declaracion en produccion.
- El checkpoint incluye el objeto `preprocessing` (scaler y PCA); es imprescindible aplicarlo a las caracteristicas crudas antes de la inferencia para obtener resultados validos.
- No se especifican parametros totales, cuantizaciones ni latencias, lo que dificulta estimar costes de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EroSngr1907/QuantumWallop
- Codigo en GitHub: https://github.com/eren1907sngr-blip/QuantumWallop
- Pagina del proyecto: https://quantumwallop.atmaca.company
- Dataset OpenML id 1597: https://www.openml.org/d/1597
- PennyLane: https://pennylane.ai
- PyTorch: https://pytorch.org
