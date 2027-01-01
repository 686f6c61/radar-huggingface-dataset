# mangaba-ai/jepa-sigreg-ulb

## Resumen

Mangaba JEPA Fraude (ULB) es un modelo de deteccion de fraude en transacciones tabulares desarrollado por Mangaba AI (Brasil), disenado para clasificar ventanas de 32 transacciones consecutivas como fraudulentas o no fraudulentas. El modelo combina un encoder Transformer preentrenado con el paradigma JEPA (Joint Embedding Predictive Architecture) mediante aprendizaje autosupervisado sobre el dataset ULB de fraude en tarjetas de credito, seguido de un ajuste fino supervisado con una cabeza de clasificacion binaria.

El modelo se publica en dos variantes que comparten arquitectura y pipeline, diferenciandose unicamente en el regularizador anti-colapso empleado durante el preentrenamiento: VICReg (varianza y covarianza) o SIGReg (LeJEPA, basado en la hipotesis de que las proyecciones del embedding siguen una gaussiana estandar). Con 4 capas, dimension 128 y 4 cabezas de atencion, es un modelo compacto orientado a entornos con recursos limitados. Su relevancia radica en la aplicacion de tecnicas de aprendizaje autosupervisado al dominio tabular de series temporales financieras, un area menos explorada que el texto o la vision, y en el enfoque de comparar regularizadores anti-colapso bajo un mismo pipeline controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm, 4 capas, dimension 128, 4 cabezas de atencion; preditor de 2 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 32 transacciones consecutivas |
| Tipos de cuantizacion | no disponible (preentrenado en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico; el autor etiqueta `pt`) |
| Licencia | other (propiedad intelectual de Mangaba AI, restricciones no detalladas) |
| Formato de pesos | checkpoints PyTorch (`.pt`): `encoder.pt` y `fraud_best.pt` |

## Arquitectura y entrenamiento

El encoder es un Transformer pre-norm de 4 capas con dimension 128 y 4 cabezas de atencion, acoplado a un preditor de 2 capas propio de la arquitectura JEPA. El preentrenamiento autosupervisado se realizo sobre ventanas de 32 transacciones consecutivas extraidas del dataset ULB, durante 2000 pasos con tasa de aprendizaje 3e-4, mascara del 40% y EMA inicial de 0,996. Una ventana se etiqueta como positiva si contiene al menos una transaccion fraudulenta.

La unica diferencia entre las dos variantes publicadas es el regularizador anti-colapso: VICReg utiliza pesos de varianza 1,0 y covarianza 0,04; SIGReg (LeJEPA) emplea peso 0,05 y 256 proyecciones para comprobar si las proyecciones del embedding siguen una distribucion gaussiana estandar. El ajuste fino supervisado se realizo durante 5 epocas con lr 1e-4 en el encoder y 1e-3 en la cabeza de clasificacion, usando entropia cruzada binaria con ponderacion de clases. El codigo de entrenamiento es privado; solo se distribuyen los checkpoints.

## Capacidades

- Clasificacion binaria de ventanas de 32 transacciones como fraudulentas o legitimas.
- Deteccion de fraude tabular sobre features anonimizadas del dataset ULB de tarjetas de credito.
- Extraccion de representaciones (embeddings) mediante el encoder JEPA preentrenado.
- Preentrenamiento autosupervisado con enmascaramiento del 40% de las entradas.
- Evaluacion robusta con metricas de desequilibrio de clases: Average Precision, AUC y recall a 1% de FPR.
- Dos variantes con el mismo pipeline para comparacion controlada de regularizadores anti-colapso.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso (es un modelo estrictamente tabular).

## Casos de uso

- Deteccion de fraude en tiempo real en pasarelas de pago: el modelo evalua ventanas de 32 transacciones para marcar posibles fraudes con un recall@1%FPR del 0,779, útil cuando el coste de los falsos positivos debe mantenerse bajo.
- Investigacion sobre aprendizaje autosupervisado en datos tabulares: la comparacion VICReg vs SIGReg con el mismo pipeline sirve como referencia reproducible para estudiar regularizadores anti-colapso en JEPA tabular.
- Prototipado academico de deteccion de anomalias financieras: el modelo compacto (4 capas, dimension 128) puede ejecutarse en CPU y usarse como linea base en trabajos de investigacion sobre fraude en tarjetas de credito.
- Extraccion de embeddings para clustering de patrones fraudulentos: el encoder preentrenado permite proyectar transacciones en un espacio latente para analisis exploratorio posterior.
- Evaluacion comparativa de tecnicas anti-colapso en dominios no textuales: util para equipos que desarrollan arquitecturas JEPA sobre series temporales o datos tabulares.
- Validacion de disenos de pipelines MLOps para fraude: la estructura de checkpoints (`encoder.pt`, `fraud_best.pt`) con configuracion embebida facilita integrar el modelo en pruebas de despliegue end-to-end en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de validacion, epoca 5, una sola semilla:

| Regularizador | AP | AUC | recall@1%FPR |
|---|---|---|---|
| VICReg | 0,801 | 0,913 | 0,779 |
| SIGReg (LeJEPA) | 0,806 | 0,913 | 0,779 |

La diferencia de AP entre variantes es de 0,005. El propio autor advierte que con una sola semilla y 68 positivos en validacion, las diferencias por debajo de ~0,01 de AP no son fiables. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente, pero dado el tamano (Transformer de 4 capas, dimension 128), se puede ejecutar holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con soporte PyTorch funciona (GTX 1060 o superior, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las consumer actuales e incluso en CPUs de gama media.
- Opciones de despliegue: `torch.load` en PyTorch; no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es tabular, no de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados bajo el paradigma JEPA aplicado a fraude tabular en la informacion disponible. Como referencia general del dominio, existirian lineas base clasicas de scikit-learn o gradient boosting sobre el dataset ULB, pero no se dispone de datos de comparacion directa.

| Modelo | Arquitectura | Contexto | Rendimiento (AUC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jepa-sigreg-ulb | Transformer JEPA (4 capas, dim 128) | ventana de 32 transacciones | 0,913 | other | Hugging Face (mangaba-ai) |
| jepa-vicreg-ulb | Transformer JEPA (4 capas, dim 128) | ventana de 32 transacciones | 0,913 | other | Hugging Face (mangaba-ai) |
| Alternativas JEPA tabular | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola semilla por variante, sin intervalo de confianza; la diferencia de AP (0,005) no es concluyente.
- La validacion tiene solo 68 positivos; diferencias por debajo de ~0,01 de AP no son fiables.
- El fine-tune se evaluo en validacion (`--eval_split val`); los numeros son optimistas.
- El dataset ULB carece de identificador de cliente, por lo que las ventanas mezclan origenes y no representan un escenario de produccion con secuencias por cliente.
- No se ha probado con datos reales de clientes.
- Licencia "other" con propiedad intelectual de Mangaba AI: las restricciones exactas de uso comercial no estan detalladas en la informacion disponible; consultar con el autor antes de uso en produccion.
- Codigo de entrenamiento privado; la reproducibilidad solo es posible contactando con Mangaba AI.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Dataset ULB: https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Web de Mangaba AI: https://mangaba.ia.br
- Coleccion de modelos de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Todos los modelos y bases de Mangaba AI: https://huggingface.co/mangaba-ai
