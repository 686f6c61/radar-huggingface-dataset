# ghostcitadel/invoice-delay-risk

## Resumen

`ghostcitadel/invoice-delay-risk` es un clasificador binario tabular basado en CatBoost, entrenado desde cero (sin checkpoint preentrenado ni fine-tuning) para predecir la probabilidad de que una factura bloqueada se liquide después de su fecha de vencimiento contractual en un proceso de cuentas a pagar simulado. Lo publica el usuario `ghostcitadel` como artefacto de investigacion y docencia sobre analisis de coste de espera, no como modelo de produccion para riesgo crediticio.

El modelo opera sobre una unica instantanea ("first actionable morning snapshot") de cada factura y devuelve una probabilidad calibrada de forma imperfecta, pero con buena capacidad de ranking (AP 0,922 en el split de test). Su relevancia actual es metodologica: ilustra como un modelo tabular ligero puede priorizar colas de excepciones y reducir coste economico frente a una politica FIFO, siempre que se use como ranking y no como nivel absoluto de riesgo.

No es un modelo de lenguaje ni un transformer: es un ensamblado de arboles de decision con boosting por gradiente, con 13 arboles efectivos tras early stopping, entrenado sobre datos sinteticos del mundo "Ghost Citadel".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosted decision trees), clasificacion binaria con `loss_function="Logloss"` |
| Parametros totales | No disponible como numero de parametros; 13 arboles efectivos, profundidad 6 (mejor iteracion 12) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; 14 caracteristicas por fila) |
| Tipos de cuantizacion | No disponible (formato nativo `.cbm` de CatBoost) |
| Idiomas soportados | Ingles (`en`); los nombres de caracteristicas y valores categoricos estan en ingles |
| Licencia | MIT |
| Formato de pesos | `.cbm` (CatBoost nativo); esquema en `feature_schema.json` y vectores de prueba en `test_vectors.json` |

## Arquitectura y entrenamiento

El modelo es un `CatBoostClassifier` con funcion de perdida Logloss y metrica de evaluacion Logloss, entrenado con `iterations=600`, `depth=6`, `learning_rate=0.05`, `l2_leaf_reg=5.0`, `random_seed=20261216`, `task_type="CPU"`, `thread_count=4` y `has_time=True`. El ajuste usó `cat_features=categorical_columns`, `eval_set=(X_valid, y_valid)`, `early_stopping_rounds=50` y `use_best_model=True`. El resultado registrado es una mejor iteracion en 12 y un total de 13 arboles, lo que indica que el modelo converge muy rapido y que la capacidad efectiva es baja.

Los datos de entrenamiento proceden del dataset sintetico `ghostcitadel/the-cost-of-waiting`, fijado al commit `de41db30f627ce0407e08352af30051e38482753`, y solo se uso la semilla 20261216. No hay RLHF, DPO ni ajuste por preferencias: es un ajuste supervisado clasico sobre etiquetas binarias (1 = liquidacion tardia). Las caracteristicas cubren planta, banda de tamano de proveedor, codigo de condiciones de pago, importe en centimos, antiguedad, dias hasta vencimiento, descuento, tipo de discrepancia, longitud de cola abierta, traspasos previos, retraso de recepcion observado y tasa historica de retraso del proveedor.

## Capacidades

- Clasificacion binaria tabular: devuelve la probabilidad de que una factura se liquide tarde (`predict_proba`, clase positiva 1 = "late").
- Manejo nativo de variables categoricas (`plant`, `supplier_size_band`, `terms_code`, `mismatch_type`) mediante el soporte `cat_features` de CatBoost.
- Codificacion explicita de valores ausentes: `NaN` para numericas y `"__MISSING__"` para categoricas.
- Ranking de colas de revision: la salida esta pensada para ordenar facturas por riesgo, no para umbralizar como probabilidad absoluta.
- Reproducibilidad: incluye `feature_schema.json` (contrato de caracteristicas, unidades, rangos validos y procedencia) y `test_vectors.json` con tolerancia 1e-8 en el mismo entorno CPU fijado.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Priorizacion de colas de excepciones en cuentas a pagar: el modelo puntua cada factura bloqueada en su primera instantanea accionable y permite ordenar la cola por probabilidad de retraso; en la simulacion del autor, la puntuacion congelada redujo el coste economico total entre 12.282 y 17.426 EUR por cada 1.000 facturas frente a FIFO, con una cuota de puntualidad de 0,943 frente a 0,866.
- Analisis de coste de espera en investigacion: sirve como artefacto docente para estudiar como una politica de priorizacion economica afecta a plazos de pago, incluido el efecto adverso sobre proveedores pequenos (el p95 de retraso de los casos tardios de micro y pequenos proveedores paso de 36 a 200 dias).
- Baseline de benchmark para politicas de riesgo: el propio autor lo presenta como linea base frente a la cual comparar politicas de decision mas elaboradas, como la politica de prioridad economica con salvaguarda para pequenos proveedores recomendada en la nota de decision del dataset.
- Simulacion de escenarios what-if en entornos sinteticos: al estar entrenado sobre datos generados, permite experimentar con cambios de regimen (por ejemplo, el endurecimiento de la cola tras el cambio de regimen de septiembre, con prevalencia que pasa de 0,361 en julio a 0,913 en octubre) sin exponer datos reales de proveedores.
- Deteccion de facturas de alto riesgo para revision manual: con el umbral top-10% diario, el modelo marca 1.370 facturas de las cuales 1.341 son realmente tardias (precision 0,979, recall 0,137), util para asignar capacidad limitada de revision a los casos mas probables.
- Monitorizacion de deriva por segmento: los ficheros `model_segments.json` permiten seguir metricas por planta y por banda de tamano de proveedor (AP entre 0,917 y 0,929 en todos los segmentos), lo que facilita construir alertas de degradacion en un pipeline simulado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el split de test (primeras instantaneas de julio a diciembre de 2025, n = 13.175):

| Metrica | Valor |
|---|---|
| Prevalencia en test | 0,743 |
| Average precision | 0,922 (IC 95% bootstrap por bloques de semana calendario: 0,891-0,951, 400 replicas, exploratorio) |
| Brier score | 0,241 |
| Log loss | 0,894 |
| Diagnostico top-10% diario | 1.370 marcadas, 1.341 tardias reales, precision 0,979, recall 0,137 |

Metricas por segmento (todos los segmentos con n >= 1.423):

| Segmento | Valor | n | Prevalencia | AP |
|---|---|---|---|---|
| plant | PLT-CZ | 4.576 | 0,736 | 0,917 |
| plant | PLT-HU | 4.364 | 0,747 | 0,922 |
| plant | PLT-SK | 4.235 | 0,746 | 0,924 |
| supplier_size_band | micro | 4.267 | 0,748 | 0,921 |
| supplier_size_band | small | 4.446 | 0,738 | 0,920 |
| supplier_size_band | medium | 3.039 | 0,737 | 0,923 |
| supplier_size_band | large | 1.423 | 0,756 | 0,929 |

Deriva mensual en la ventana de test (prevalencia -> AP): julio 0,361 -> 0,923; agosto 0,668 -> 0,963; septiembre 0,898 -> 0,961; octubre 0,913 -> 0,967; noviembre 0,894 -> 0,957; diciembre 0,872 -> 0,958.

La model card menciona comparaciones internas sobre filas elegibles identicas, pero indica que son solo informativas y que los pesos de las lineas base no estan subidos, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13 arboles de profundidad 6 y 14 caracteristicas, el modelo es de tamano muy reducido y cabe holgadamente en memoria principal de CPU.
- GPU recomendadas: no aplica; el entrenamiento registrado uso `task_type="CPU"` con 4 hilos y la inferencia es viable en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; tambien funciona en CPU sin GPU.
- Opciones de despliegue: carga nativa con la libreria `catboost` (`CatBoostClassifier().load_model(...)`), descarga del artefacto via `huggingface_hub.hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. La model card menciona comparaciones internas frente a lineas base sobre las mismas filas elegibles, pero los pesos de esas lineas base no estan subidos y no se ofrecen cifras. Como referencia de categoria, el propio modelo se presenta como baseline de una politica de riesgo para el benchmark `ghostcitadel/the-cost-of-waiting`; no se dispone de datos de otros clasificadores tabulares comparables en el mismo dataset.

## Limitaciones y advertencias

- Todos los datos son sinteticos: las probabilidades son estimaciones sobre el mundo simulado "Ghost Citadel" y no deben interpretarse como riesgo real de impago ni como modelo de solvencia crediticia.
- Calibracion deficiente: el modelo ordena bien (AP 0,922), pero sus probabilidades no estan calibradas frente a la deriva; los deciles mas bajos predicen ~0,03 cuando entre el 0,5 y el 0,7 de esas facturas se liquidan tarde, y los deciles mas altos predicen ~0,87-0,94 frente a un 0,98-0,995 observado. Debe usarse el ranking, no el valor absoluto.
- Efecto adverso sobre proveedores pequenos: la puntuacion congelada uso una vez en la primera elegibilidad multiplico por cinco el p95 de retraso de los casos tardios de los proveedores mas pequenos (200 dias frente a 36). La nota de decision del dataset recomienda una politica de prioridad economica con salvaguarda para pequenos proveedores; el ranking del modelo es solo una entrada a esa decision.
- Entrenado con una unica semilla (20261216) y con solo 13 arboles efectivos tras early stopping: la capacidad expresiva es limitada y la varianza entre semillas no esta caracterizada en la informacion disponible.
- Deriva de regimen: la prevalencia en test oscila entre 0,361 en julio y 0,913 en octubre; el rendimiento se mantiene en ranking, pero cualquier uso en produccion exigiria reentrenamiento y monitorizacion mensual.
- Cobertura idiomatica limitada al ingles en nombres de caracteristicas y valores categoricos; no hay soporte multilingue.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la propia licencia, pero la idoneidad tecnica para produccion real no esta avalada por el autor.
- No es un modelo de lenguaje: no admite prompts, generacion de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/invoice-delay-risk
- Dataset de reproduccion: https://huggingface.co/datasets/ghostcitadel/the-cost-of-waiting
- Commit fijado del dataset: `de41db30f627ce0407e08352af30051e38482753`
- Artefactos incluidos en el repositorio: `model.cbm`, `feature_schema.json`, `test_vectors.json`, `model_segments.json`, `source_revision.json`, `assets/reliability_diagram.svg`
- Acceso interactivo mencionado en la model card: https://hf.co/chat?mode=ml-intern y https://hf.co/chat?mode=ml-intern&prompt=Score%20my%20invoice%20queue%20with%20ghostcitadel%2Finvoice-delay-risk
- Documentacion de CatBoost: no disponible en la informacion proporcionada
