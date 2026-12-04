# aidancoit9203/cs2-map-winner-predictor

## Resumen

El modelo `cs2-map-winner-predictor`, publicado por el usuario aidancoit9203 en Hugging Face, es un clasificador binario tabular basado en XGBoost que estima la probabilidad de que un equipo gane un mapa concreto en Counter-Strike 2 (CS2). No es un modelo de lenguaje ni una red neuronal profunda: se trata de un `XGBClassifier` regularizado y calibrado mediante escalado sigmoide de Platt, empaquetado como artefacto `joblib` y orientado a analitica deportiva de esports. Su funcion es transformar un conjunto de variables prepartido (puntos y ranking VRS, ranking mundial, Elo por mapa, tasas de victoria por mapa suavizadas bayesianamente, diferenciales de rondas, historial cara a cara y cuotas de cierre opcionales) en una probabilidad calibrada de victoria.

El interes tecnico del artefacto reside en su construccion de caracteristicas sin fuga de informacion: el estado de Elo y del mapa se calienta cronologicamente desde el 1 de enero de 2023 hasta el 5 de agosto de 2024, cada consulta de ranking VRS selecciona estrictamente la instantanea mas reciente anterior al dia del partido y las cuotas se filtran como estrictamente prepartido. El conjunto de entrenamiento cubre 52.113 mapas entre el 6 de agosto de 2024 y el 25 de octubre de 2026, con un tramo de calibracion de 709 mapas y un test fuera de muestra de 1.411 mapas entre el 6 de noviembre y el 1 de diciembre de 2026.

Es relevante ahora porque demuestra como un modelo de gradient boosting bien regularizado y calibrado compite con lineas base mas simples (Elo online, regresion logistica sobre puntos VRS, cuotas de cierre) en un dominio con ruido irreducible alto, y porque expone metricas de calibracion (ECE, Brier) ademas de las habituales de discriminacion. El repositorio ocupa 0,0 GB, no registra descargas ni likes y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBClassifier regularizado, calibrado con `CalibratedClassifierCV` (sigmoide de Platt) |
| Parametros totales | no disponible (modelo de arboles; no aplica recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular; no hay ventana de tokens) |
| Tipos de cuantizacion | no disponible (no aplica a modelos de arboles) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serializacion joblib de scikit-learn/XGBoost); esquema en `feature_schema.json` |

## Arquitectura y entrenamiento

El modelo es un `XGBClassifier` regularizado sobre caracteristicas tabulares, seguido de una capa de calibracion de probabilidades mediante `CalibratedClassifierCV` con escalado sigmoide de Platt. La construccion de caracteristicas es cronologica y sin fuga: Elo por mapa, tasas de victoria por mapa con suavizado bayesiano, diferenciales medios de rondas y conteos cara a cara se calientan desde el 1 de enero de 2023 hasta el 5 de agosto de 2024, periodo excluido del ajuste. Cada consulta de ranking VRS toma la instantanea mas reciente con fecha estrictamente anterior al dia del partido, y las cuotas se filtran con `in_play = false` y `close_timestamp <= starts_at`. La orientacion Equipo A / Equipo B se balancea de forma determinista al 50/50 mediante un hash del identificador de mapa, lo que evita sesgos de posicion en la etiqueta.

El ajuste emplea 52.113 mapas entre el 6 de agosto de 2024 y el 25 de octubre de 2026; la calibracion de Platt usa 709 mapas del 26 de octubre al 5 de noviembre de 2026, y la evaluacion fuera de muestra cubre 1.411 mapas del 6 de noviembre al 1 de diciembre de 2026. Las diez caracteristicas con mayor cuota de ganancia son `elo_expected_prob` (0,3924), `elo_diff` (0,2692), `h2h_map_diff` (0,0510), `map_played_diff` (0,0441), `world_rank_log_diff` (0,0316), `vrs_rank_log_diff` (0,0298), `map_round_margin_diff` (0,0283), `recent_round_margin_15_diff` (0,0278), `vrs_points_diff` (0,0224) y `recent_map_wr_15_diff` (0,0154). El modelo no incorpora RLHF, DPO ni mecanismos de decodificacion: es un clasificador supervisado puro.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de que el Equipo A gane un mapa concreto de CS2 frente al Equipo B.
- Probabilidades calibradas: la salida pasa por escalado sigmoide de Platt, con ECE de 0,0412 en el test completo, lo que permite interpretar la probabilidad como frecuencia esperada.
- Integracion de senales multiples: combina Elo por mapa, VRS, ranking mundial, tasas de victoria por mapa, diferenciales de rondas, historial cara a cara y cuotas de cierre prepartido.
- Condicionamiento por mapa y contexto de serie: acepta `map_name`, `map_number` y `best_of` como entradas, de modo que distingue un mapa 1 de un mapa decisivo en una serie al mejor de tres.
- Inferencia standalone: el modulo `inference.py` expone `predict_map(...)` con un diccionario por equipo y parametros de contexto del mapa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: su unica funcion es la prediccion tabular.
- Capacidades multilingues: no aplica; no procesa lenguaje natural.

## Casos de uso

- Analisis prepartido para medios y creadores de contenido: dado un enfrentamiento y un mapa, el modelo devuelve una probabilidad calibrada que puede citarse como referencia cuantitativa junto a las cuotas, aprovechando su ECE bajo (0,0412) para no sobreestimar la confianza.
- Modelos de valoracion en apuestas deportivas: comparar la probabilidad del modelo con la cuota decimal implicita permite detectar discrepancias; en el segmento con cuotas cubiertas (649 mapas) el modelo alcanza ROC-AUC de 0,6656 y log-loss de 0,6484, util como filtro previo a la seleccion manual.
- Soporte a analistas de equipos: alimentar el modelo con las estadisticas internas prepartido de cada equipo para estimar el peso relativo de cada factor (Elo, VRS, forma reciente) en la probabilidad final, gracias a las cuotas de ganancia publicadas.
- Investigacion en analitica de esports: servir como linea base reproducible con particion cronologica estricta para comparar nuevas tecnicas de modelado (redes neuronales tabulares, modelos jerarquicos) sin fuga de informacion.
- Educacion y docencia: ejemplo didactico completo de construccion de caracteristicas sin fuga, calibracion de probabilidades y evaluacion con Brier y ECE, con notebook ejecutado incluido en el repositorio.
- Herramientas de scouting y planificacion de veto: estimar la probabilidad por mapa para orientar la seleccion de mapas en una serie al mejor de tres, condicionando por `map_number` y `best_of`.
- Paneles internos de casas de apuestas o plataformas de fantasy: integrar el `model.joblib` en un servicio de inferencia por lotes que puntue mapas programados a partir de un feed de VRS y Elo actualizado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo / segmento | N test | Accuracy | ROC-AUC | Log-loss | Brier | ECE (10 bins) |
|---|---:|---:|---:|---:|---:|---:|
| XGBoost calibrado (todos los mapas) | 1.411 | 0,5882 | 0,6260 | 0,6695 | 0,2383 | 0,0412 |
| Linea base Elo online por mapa (todos) | 1.411 | 0,5918 | 0,6224 | 0,6789 | 0,2417 | 0,0471 |
| XGBoost calibrado (segmento con VRS) | 1.235 | 0,5854 | 0,6196 | 0,6733 | 0,2400 | 0,0398 |
| Regresion logistica sobre puntos VRS (segmento VRS) | 1.235 | 0,5846 | 0,6274 | 0,6705 | 0,2388 | 0,0257 |
| XGBoost calibrado (segmento con cuotas) | 649 | 0,6163 | 0,6656 | 0,6484 | 0,2287 | 0,0348 |
| Cuotas de cierre prepartido (segmento con cuotas) | 649 | 0,6179 | 0,6864 | 0,6376 | 0,2236 | 0,0292 |

Rendimiento por mapa en el test fuera de muestra:

| Mapa | N | Accuracy | ROC-AUC | Log-loss | Brier |
|---|---:|---:|---:|---:|---:|
| Dust2 | 263 | 0,5475 | 0,5996 | 0,6803 | 0,2437 |
| Mirage | 252 | 0,5992 | 0,6137 | 0,6744 | 0,2409 |
| Ancient | 248 | 0,6048 | 0,6594 | 0,6564 | 0,2319 |
| Cache | 207 | 0,5845 | 0,6278 | 0,6707 | 0,2386 |
| Nuke | 164 | 0,5793 | 0,6232 | 0,6690 | 0,2385 |
| Inferno | 147 | 0,6122 | 0,6525 | 0,6581 | 0,2330 |
| Anubis | 130 | 0,6077 | 0,6362 | 0,6742 | 0,2398 |

## Requisitos de hardware

- VRAM: no aplica; el modelo es un conjunto de arboles XGBoost serializado en `model.joblib`, se ejecuta en CPU y cabe holgadamente en memoria RAM (repositorio de 0,0 GB).
- GPU: no requiere GPU. Cualquier CPU moderna basta para inferencia; una GPU solo tendria sentido para reentrenamiento a gran escala.
- Consumer GPU: irrelevante para el despliegue; no hay requisito de VRAM.
- Opciones de despliegue: Python con `joblib`/scikit-learn y XGBoost, o exportacion a otros runtimes de arboles (ONNX, Treelite) si se necesita servir en produccion; tambien puede envolverse en un servicio HTTP propio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por la naturaleza del modelo (arboles poco profundos sobre decenas de caracteristicas) se espera latencia de microsegundos a pocos milisegundos por peticion en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Accuracy | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| cs2-map-winner-predictor | XGBoost calibrado | Tabular prepartido | 0,5882 | 0,6260 | MIT | Hugging Face |
| Linea base Elo online por mapa | Elo | Tabular prepartido | 0,5918 | 0,6224 | no disponible | Referencia interna del autor |
| Linea base regresion logistica VRS | Regresion logistica | Tabular prepartido | 0,5846 | 0,6274 | no disponible | Referencia interna del autor |
| Linea base cuotas de cierre | Mercado | Cuotas prepartido | 0,6179 | 0,6864 | no disponible | Referencia interna del autor |

No se dispone de comparativas con otros modelos publicos de prediccion de CS2 en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: ROC-AUC de 0,6260 y accuracy de 0,5882 en el test completo; en el segmento con cuotas, las cuotas de cierre superan al modelo en ROC-AUC (0,6864 frente a 0,6656) y log-loss (0,6376 frente a 0,6484), lo que sugiere que el mercado incorpora informacion no capturada por las caracteristicas.
- Calibracion inferior en segmentos concretos: la regresion logistica sobre VRS logra ECE de 0,0257 frente a 0,0398 del modelo en el mismo segmento, de modo que la calibracion no es uniformemente superior.
- Dependencia de datos externos: requiere alimentar Elo, VRS, rankings y cuotas actualizados y respetar estrictamente la semantica prepartido (`ranking_date < match_date`, `in_play = false`, `close_timestamp <= starts_at`); un uso descuidado reintroduce fuga de informacion y degrada la validez de las probabilidades.
- Cobertura limitada: el segmento con cuotas solo cubre 649 de 1.411 mapas del test; fuera de ese segmento la calidad de la senal es menor.
- Rendimiento desigual por mapa: Dust2 es el peor mapa (accuracy 0,5475, ROC-AUC 0,5996), mientras que Ancient e Inferno rinden mejor (ROC-AUC 0,6594 y 0,6525); conviene segmentar por mapa antes de confiar en las probabilidades.
- Riesgo de sobreajuste a la ventana temporal: el test cubre solo 26 dias (noviembre-diciembre de 2026); no hay evidencia de estabilidad a lo largo de parches, cambios de mapa o reestructuraciones del circuito.
- Sin soporte de lenguaje natural: no puede procesar texto, imagenes ni audio; cualquier caso de uso debe formularse como vector de caracteristicas tabulares.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; los resultados declarados no estan verificados de forma independiente.
- Sesgos: no se documentan sesgos conocidos, pero el modelo depende de rankings y cuotas historicamente sesgados hacia equipos de regiones con mas cobertura mediatica y de apuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidancoit9203/cs2-map-winner-predictor
- Dataset principal: https://huggingface.co/datasets/aidancoit9203/cs2-dataset
- Dataset de rankings VRS: https://huggingface.co/datasets/aidancoit9203/cs2-valve-vrs-rankings-dataset
- API de datos CS2 en vivo: https://citoapi.com/cs2-api/
- Portal para desarrolladores: https://cs2-api.org/
