# EroSngr1907/QuantumWallop-Elliptic

## Resumen

QuantumWallop-Elliptic es una red neuronal hibrida cuantico-clasica para clasificacion binaria de fraude financiero sobre datos tabulares, desarrollada por el usuario de Hugging Face EroSngr1907 y publicada el 21 de diciembre de 2026. El modelo combina una capa densa clasica con un circuito variacional de 8 qubits implementado en PennyLane sobre el simulador `default.qubit`, seguido de una proyeccion lineal que produce un logit. Resuelve un problema concreto de deteccion de anomalias: distinguir transacciones ilicitas de licitas en el conjunto de datos Elliptic Bitcoin, con un fuerte desequilibrio de clases.

Su relevancia es experimental y metodologica: sirve como referencia reproducible para evaluar si un modelo cuantico hibrido aporta ventajas frente a lineas base clasicas (regresion logistica, un MLP pequeno y XGBoost) sobre exactamente la misma particion temporal. El resultado publicado es mixto y honesto: el hibrido logra un ROC-AUC de 0,8768 y un PR-AUC de 0,6254, por debajo del XGBoost clasico (0,9462 y 0,8108). El repositorio es de tamano practicamente nulo (0,0 GB), tiene 45 descargas y ninguna interaccion social, y la propia model card lo declara como experimento de investigacion y uso educativo, no como sistema de produccion.

El modelo recibe 165 caracteristicas tabulares y tiene una ventana de contexto no aplicable: no es un modelo de lenguaje ni un transformer generativo, sino un clasificador supervisado con arquitectura de inferencia de un solo paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal hibrida cuantico-clasica: proyeccion lineal, embedding de angulos en 8 qubits, 4 capas de StronglyEntanglingLayers, medicion de valor esperado Z y capa lineal final |
| Parametros totales | No disponible (el repositorio no publica recuento; los pesos entrenables del circuito son los propios de StronglyEntanglingLayers con 8 qubits y 4 capas, mas las capas densas) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No aplica: clasificador tabular con vector de entrada fijo de 165 caracteristicas |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `model.pt` (PyTorch) en precision estandar |
| Idiomas soportados | No disponible; no maneja texto |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, cargado con `torch.load` y `weights_only=True`) |

## Arquitectura y entrenamiento

El flujo de inferencia es: vector de 165 caracteristicas, capa lineal, activacion `tanh` escalada por pi/2, AngleEmbedding sobre 8 qubits, cuatro bloques de StronglyEntanglingLayers, medicion de los valores esperados `<Z_i>`, capa lineal y logit. El circuito se ejecuta con PennyLane sobre el simulador `default.qubit`, por lo que no requiere hardware cuantico real. La reduccion de dimensionalidad indicada en la model card es `none`, aunque el fragmento de codigo de uso menciona aplicar el escalado (`mean`/`scale`) y PCA almacenados en `ckpt["preprocessing"]` antes de inferir: conviene revisar el checkpoint para confirmar el pipeline exacto.

Los datos provienen del conjunto Elliptic Bitcoin de transacciones (etiquetas 1 = ilicito, 0 = licito, con las filas sin etiquetar descartadas). La particion es temporal: el test corresponde a los pasos temporales 35 o superiores y el entrenamiento y la validacion a pasos anteriores. El escalado es estandar y el desequilibrio de clases se compensa con `pos_weight=7.6337` en `BCEWithLogitsLoss`. La model card menciona una submuestra estratificada de "hasta 0 filas", dato que aparece mal formado en el texto publicado y que no permite confirmar el tamano efectivo del conjunto de entrenamiento. La mejor epoca registrada es la 15. No se documenta ninguna fase de RLHF ni de ajuste por preferencias, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificacion binaria de transacciones como licitas o ilicitas a partir de 165 caracteristicas tabulares.
- Deteccion de anomalias en datos financieros con fuerte desequilibrio de clases, optimizada mediante `pos_weight`.
- Puntuacion por ranking: el modelo produce logits utilizables para priorizar revisiones humanas por riesgo.
- Integracion en pipelines de PyTorch mediante la clase `HybridQNN` y `ModelConfig` del repositorio de codigo.
- Ejecucion sobre simulador cuantico (`default.qubit`), sin dependencia de QPU.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni procesamiento multilingue.
- No soporta vision ni audio.

## Casos de uso

- Priorizacion de alertas antifraude en revision manual: usar los logits para ordenar transacciones por riesgo. Con revision del 5% de mayor riesgo, el modelo captura el 55,03% del fraude del conjunto de test, frente al 32,04% de la regresion logistica y el 41,00% del MLP pequeno.
- Investigacion academica en aprendizaje cuantico hibrido: replicar el experimento con exactamente la misma particion temporal y comparar con las lineas base publicadas, util para cursos y trabajos fin de master.
- Evaluacion de tecnicas de codificacion de datos: el esquema AngleEmbedding con 8 qubits permite estudiar el impacto de la compresion de 165 caracteristicas a 8 qubits en la calidad de la clasificacion.
- Prototipado de un sistema de alertas en entornos de prueba: el modelo se puede insertar en un cuaderno o script de analisis de la red de transacciones Elliptic para explorar umbrales de decision y su efecto en precision y exhaustividad.
- Referencia para comparativas de rendimiento: sus tablas de ROC-AUC, PR-AUC y captura de fraude en el top 0,5%, 1% y 5% sirven como base de comparacion para nuevas variantes de circuitos cuanticos.
- Educacion y divulgacion: proyecto con codigo abierto, documentacion de arquitectura y licencia MIT que ilustra de forma concreta el flujo de PennyLane a PyTorch en un problema real.

## Benchmarks y rendimiento

Resultados en la particion de test temporal (pasos temporales >= 35):

| Modelo | ROC-AUC | PR-AUC (average precision) |
|---|---|---|
| HybridQNN (cuantico) | 0,8768 | 0,6254 |
| logistic_regression (clasico) | 0,8881 | 0,3299 |
| mlp_tiny (clasico) | 0,8800 | 0,3856 |
| xgboost (clasico) | 0,9462 | 0,8108 |

El hibrido registra una perdida de 0,3042 y su mejor epoca de entrenamiento es la 15.

Fraccion del fraude total del test capturada al revisar solo las transacciones de mayor riesgo:

| Modelo | Top 0,5% | Top 1% | Top 5% |
|---|---|---|---|
| HybridQNN (cuantico) | 0,0674 | 0,1422 | 0,5503 |
| logistic_regression (clasico) | 0,0295 | 0,0628 | 0,3204 |
| mlp_tiny (clasico) | 0,0148 | 0,0554 | 0,4100 |
| xgboost (clasico) | 0,0766 | 0,1542 | 0,7211 |

## Requisitos de hardware

- Inferencia sobre simulador de estado vectorial cuantico: 8 qubits implican un espacio de estado de 2^8 = 256 amplitudes, por lo que el coste es minimo y el modelo cabe en CPU.
- Memoria estimada: inferior a 1 GB de RAM para el modelo y el simulador; VRAM no requerida, salvo que se fuerce ejecucion en GPU mediante PyTorch.
- GPU recomendadas: no son necesarias. Cualquier GPU consumer (desde RTX 3060 en adelante) o incluso CPU de escritorio son suficientes para esta carga.
- Opciones de despliegue: script de PyTorch con `huggingface_hub.hf_hub_download` y PennyLane; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | ROC-AUC | PR-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumWallop-Elliptic | Hibrido cuantico-clasico (8 qubits) | 0,8768 | 0,6254 | MIT | Hugging Face, repo Git de codigo abierto |
| XGBoost (linea base del propio estudio) | Arboles de decision con boosting | 0,9462 | 0,8108 | Depende de la implementacion (tipicamente Apache 2.0) | Entrenado por el autor, no publicado como checkpoint |
| MLP pequeno (linea base del propio estudio) | Red neuronal clasica | 0,8800 | 0,3856 | Depende de la implementacion del autor | No publicado como checkpoint |
| Regresion logistica (linea base del propio estudio) | Modelo lineal | 0,8881 | 0,3299 | Depende de scikit-learn (BSD) | No publicado como checkpoint |

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo es solo para investigacion y uso educativo, y que no es un sistema de fraude de produccion.
- No es asesoramiento financiero; clasifica datos del conjunto Elliptic y no debe usarse para decisiones economicas reales sin validacion adicional.
- Sesgos conocidos: el conjunto Elliptic tiene una representacion temporal y una composicion de etiquetas muy especificas; el rendimiento puede degradarse ante distribuciones de transacciones diferentes.
- Riesgo de alucinacion: no aplica en sentido de generacion de texto, pero si existe el riesgo de falsos positivos y falsos negativos; el PR-AUC de 0,6254 indica que la precision en la clase positiva es moderada.
- El XGBoost clasico obtiene metricas claramente superiores en todas las medidas publicadas, por lo que el modelo no justifica su uso frente a lineas base tabulares en produccion.
- La model card contiene un campo mal formado ("subsample de hasta 0 filas") y no documenta el numero de tokens de datos, la composicion exacta de la submuestra ni el tiempo de entrenamiento, lo que dificulta la reproducibilidad completa.
- El pipeline de preprocesamiento mezcla la indicacion de "reduction: none" con la referencia a PCA en el codigo de uso; debe verificarse antes de reentrenar o inferir.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias y la responsabilidad sobre el uso en un sistema real recae en el integrador.
- No hay informacion publicada sobre idiomas ni sobre robustness ante datos faltantes o valores atipicos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/EroSngr1907/QuantumWallop-Elliptic)
- [Repositorio de codigo en GitHub](https://github.com/eren1907sngr-blip/QuantumWallop)
- [Pagina del proyecto](https://quantumwallop.atmaca.company)
- [Logo del proyecto](https://raw.githubusercontent.com/eren1907sngr-blip/QuantumWallop/main/assets/logo.png)
