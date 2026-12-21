# EroSngr1907/QuantumWallop-Elliptic

## Resumen

QuantumWallop-Elliptic es un modelo hibrido cuantico-clasico para clasificacion binaria de fraude financiero, desarrollado por el usuario EroSngr1907 y publicado en Hugging Face con licencia MIT. El modelo combina una capa de embedding angular sobre 8 qubits con cuatro capas de entrelazamiento fuerte en un simulador `default.qubit` de PennyLane, integrado dentro de una red PyTorch que procesa 165 caracteristicas tabulares del conjunto de datos Elliptic Bitcoin.

El problema que aborda es la deteccion de transacciones ilicitas en grafos temporales de Bitcoin, un caso de uso con fuerte desequilibrio de clases (tratado con `pos_weight=7.6337` en la funcion de perdida BCEWithLogitsLoss). Su relevancia es fundamentalmente experimental: sirve como referencia reproducible para comparar si una capa cuantica aporta ventajas frente a modelos clasicos como regresion logistica, MLP o XGBoost sobre el mismo split temporal.

No es un modelo de lenguajes ni tiene parametros en el sentido de un transformer: es un clasificador tabular que se distribuye como checkpoint PyTorch (`model.pt`) con su configuracion y pipeline de preprocesado. El autor lo declara explicitamente como experimento de investigacion y educacion, no como sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal hibrida cuantico-clasica (AngleEmbedding sobre 8 qubits + StronglyEntanglingLayers x4 + capa lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) con diccionario `config`, `state_dict` y `preprocessing` |

## Arquitectura y entrenamiento

La arquitectura sigue el patron `x (165 features) -> Linear -> tanh * pi/2 -> AngleEmbedding(8 qubits) -> StronglyEntanglingLayers x 4 -> <Z_i> -> Linear -> logit`. Es decir, una proyeccion lineal reduce las 165 caracteristicas de entrada a 8 valores que se escalan con `tanh` y se multiplican por pi/2 para actuar como angulos de rotacion en un circuito variacional de PennyLane. El circuito usa cuatro capas de entrelazamiento fuerte y se mide el valor esperado del operador Z en cada qubit, cuyas 8 salidas alimentan una capa lineal final que produce el logit de clasificacion binaria. La simulacion se ejecuta con `default.qubit`.

El entrenamiento se realizo sobre el conjunto Elliptic Bitcoin transaction dataset, con etiquetas 1 = ilicita y 0 = licita, descartando filas sin etiquetar. Se aplico un split temporal (test = pasos de tiempo >= 35, entrenamiento y validacion con pasos anteriores), escalado estandar y un submuestreo estratificado cuyo tamano maximo aparece en la model card como "up to 0 rows", dato que no resulta interpretable tal cual. El desequilibrio de clases se compenso con `pos_weight=7.6337` en `BCEWithLogitsLoss`. No se documenta el numero de epochs totales, solo que el mejor checkpoint corresponde al epoch 15, ni se menciona uso de RLHF, DPO ni tecnicas de aumentacion de datos.

## Capacidades

- Clasificacion binaria tabular de transacciones financieras (ilicita frente a licita).
- Deteccion de anomalias en datos con fuerte desequilibrio de clases.
- Procesamiento de 165 caracteristicas numericas por muestra, con pipeline de preprocesado incluido en el checkpoint (escalado estandar y PCA).
- Inferencia reproducible mediante PyTorch y el simulador `default.qubit` de PennyLane.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento multi-paso.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingue: no procesa lenguaje natural.

## Casos de uso

- Investigacion academica en QML: el modelo permite reproducir un experimento controlado de clasificacion cuantica hibrida sobre un dataset publico, con comparativa honesta frente a lineas base clasicas en el mismo split.
- Docencia en computacion cuantica aplicada: sirve como ejemplo minimo y ejecutable de integracion entre PennyLane y PyTorch, con un circuito de 8 qubits y cuatro capas de entrelazamiento que cabe en un simulador de portatil.
- Evaluacion de arquitecturas hibridas: util para medir si la capa cuantica mejora el PR-AUC frente a un MLP pequeno o una regresion logistica sobre las mismas caracteristicas, tal como documenta el autor.
- Prototipado de deteccion de fraude en entornos de investigacion: con ROC-AUC de 0.8728 y PR-AUC de 0.6033, puede emplearse como linea base experimental en estudios de deteccion de anomalias en grafos de transacciones.
- Benchmarking de simuladores cuanticos: permite comparar el coste y la fidelidad de `default.qubit` frente a otros backends de PennyLane en una tarea tabular concreta.
- Educacion en desequilibrio de clases: el uso de `pos_weight` en BCEWithLogitsLoss y las metricas ROC-AUC y PR-AUC lo convierten en un caso practico para explicar por que el PR-AUC es mas informativo que el ROC-AUC en clases minoritarias.

## Benchmarks y rendimiento

Resultados en el split de test reservado, segun la model card:

| Modelo | Test ROC-AUC | Test PR-AUC |
|---|---|---|
| HybridQNN (cuantico) | 0.8728 | 0.6033 |
| logistic_regression (clasico) | 0.8881 | 0.3299 |
| mlp_tiny (clasico) | 0.8800 | 0.3856 |
| xgboost (clasico) | 0.9462 | 0.8108 |

Metricas adicionales del modelo cuantico: loss 0.3493 y mejor epoch 15.

## Requisitos de hardware

- Inferencia en CPU: viable, al tratarse de un circuito de 8 qubits simulado con `default.qubit` y una red lineal pequena; el cuello de botella es la simulacion del circuito, no la memoria.
- VRAM estimada: no disponible; el checkpoint PyTorch es de tamano reducido (repo de 0.0 GB segun Hugging Face) y no requiere GPU.
- GPUs recomendadas: no aplica; cualquier CPU moderna es suficiente para inferencia y para entrenamiento de este tamano.
- Cabe en GPU consumer: si, aunque no es necesario; el simulador de 8 qubits puede ejecutarse en GPU si se configura el dispositivo de PennyLane.
- Opciones de despliegue: carga directa con `torch.load` y `huggingface_hub.hf_hub_download`, tal como muestra la model card. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Test ROC-AUC | Test PR-AUC | Licencia |
|---|---|---|---|---|---|---|
| QuantumWallop-Elliptic | Hibrido cuantico-clasico (8 qubits) | no disponible | no aplica | 0.8728 | 0.6033 | MIT |
| logistic_regression | Clasico lineal | no disponible | no aplica | 0.8881 | 0.3299 | no disponible |
| mlp_tiny | Clasico MLP | no disponible | no aplica | 0.8800 | 0.3856 | no disponible |
| xgboost | Clasico de arboles | no disponible | no aplica | 0.9462 | 0.8108 | no disponible |

La comparativa procede de la propia model card y se entreno sobre exactamente el mismo split. XGBoost supera claramente al modelo cuantico en ambas metricas; la regresion logistica obtiene mejor ROC-AUC pero peor PR-AUC, y el MLP pequeno queda por debajo en ambas.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es solo para investigacion y educacion, y que no es un sistema de fraude en produccion.
- XGBoost supera al modelo hibrido en ROC-AUC (0.9462 frente a 0.8728) y en PR-AUC (0.8108 frente a 0.6033), por lo que no hay evidencia de ventaja practica de la capa cuantica en esta tarea.
- El rendimiento se ha medido en un unico split temporal del dataset Elliptic; no se documenta validacion cruzada ni evaluacion en otros conjuntos.
- El campo de submuestreo aparece como "up to 0 rows" en la model card, lo que impide conocer el tamano efectivo del conjunto de entrenamiento.
- El modelo depende de PennyLane y de un simulador cuantico; no se ha probado en hardware cuantico real segun la informacion disponible.
- No procesa lenguaje natural ni datos no tabulares; no debe emplearse fuera de su dominio de 165 caracteristicas del dataset Elliptic.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, con un PR-AUC de 0.6033 que indica precision limitada en la clase minoritaria.
- Sesgos conocidos: no disponibles; el dataset Elliptic cubre un periodo temporal concreto de transacciones Bitcoin y el modelo puede no generalizar a otros periodos o criptomonedas.
- Licencia MIT: permite uso comercial, pero el disclaimer del autor restringe el uso a fines de investigacion y educacion, lo que genera una tension que conviene resolver con el autor antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/EroSngr1907/QuantumWallop-Elliptic
- Codigo en GitHub: https://github.com/eren1907sngr-blip/QuantumWallop
- Pagina del proyecto: https://quantumwallop.atmaca.company
- Logo del proyecto: https://raw.githubusercontent.com/eren1907sngr-blip/QuantumWallop/main/assets/logo.png
