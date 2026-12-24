# mangaba-ai/jepa-fraude-ulb-weights

## Resumen

`mangaba-ai/jepa-fraude-ulb-weights` es un paquete de pesos publicado por Mangaba AI (Brasil) para deteccion de fraude en tarjetas de credito sobre el dataset publico ULB. No es un modelo de lenguaje, sino un ensemble de dos componentes: un encoder Transformer con objetivo JEPA (joint embedding predictive architecture) preentrenado de forma auto-supervisada sobre ventanas de 32 transacciones consecutivas, y cinco modelos HistGradientBoosting de scikit-learn entrenados exclusivamente con el conjunto de entrenamiento.

El blend por ranks (0,25 JEPA + 0,75 HGB) obtiene una precision media (AP) de 0,8087 en validacion frente a 0,7952 del HGB aislado, pero la diferencia (+0,013) tiene un intervalo de confianza del 95 % por bootstrap pareado de -0,010 a +0,045: no es estadisticamente significativa. El propio autor marca el modelo como "Legado" y redirige a `jepa-sigreg-ulb` como version actual.

Es relevante como caso de estudio metodologico (protocolo de evaluacion temporal 70/10/20 sobre datos muy desbalanceados, uso de VICReg para evitar colapso en JEPA tabular), no como componente listo para produccion: el codigo de inferencia, el preprocesamiento y los scripts de entrenamiento son privados, por lo que los ficheros publicados no son ejecutables directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer pre-norm con objetivo JEPA (preditor de 2 capas, alvo EMA, terminos VICReg) + ensemble de 5 HistGradientBoosting |
| Parametros totales | 8 capas, dimension 192, 4 cabezas en el encoder JEPA; tamano de parametros no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 32 transacciones consecutivas |
| Tipos de cuantizacion | No disponible (pesos PyTorch y pickle de scikit-learn) |
| Idiomas soportados | `pt` segun la model card; la tarea es numerica, no linguistica |
| Licencia | `other` / `mangaba-proprietary` (propiedad intelectual de Mangaba AI) |
| Formato de pesos | `jepa_seed0.pt` a `jepa_seed5.pt` (PyTorch) y `hgb_seeds_train_only.pkl` (pickle de scikit-learn) |

## Arquitectura y entrenamiento

El componente JEPA sigue un esquema tipo I-JEPA adaptado a series tabulares: un encoder Transformer pre-norm con 8 capas, dimension 192 y 4 cabezas procesa ventanas de 32 transacciones; un preditor de 2 capas reconstruye las posiciones mascaradas (ratio de mascara 0,456) contra un alvo generado por una copia EMA del encoder (EMA inicial 0,9966). Para evitar el colapso de representaciones se anaden terminos de varianza y covarianza de tipo VICReg con peso de covarianza 0,015. El preentrenamiento auto-supervisado se realizo durante 1500 pasos con learning rate 1,28e-4, configuracion seleccionada sobre el conjunto de desarrollo.

El fine-tune de clasificacion de fraude usa BCE con peso de clase, learning rate 8,95e-5 en el encoder y 1e-3 en la cabeza, 6 epocas y seleccion por AP en desarrollo; la cabeza opera sobre la media y el maximo de los embeddings validos. Se entrenaron seis sementes (0 a 5) y se promediaron sus probabilidades. El componente HGB se entrena con cinco sementes sobre el conjunto de entrenamiento con features de media, desvio, maximo y minimo por ventana. La division es temporal 70/10/20 sobre ULB (`David-Egea/Creditcard-fraud-detection`), y el peso del blend (0,25 JEPA) se fijo antes de evaluar la validacion.

## Capacidades

- Clasificacion binaria de fraude en transacciones de tarjeta a partir de features tabulares agregadas por ventana de 32 eventos.
- Aprendizaje de representaciones auto-supervisado (JEPA) sobre series tabulares sin etiquetas, reutilizable para fine-tune con etiquetas escasas.
- Extraccion de embeddings del encoder y de la cabeza, combinables con modelos de gradiente para potenciar con un blend por ranks.
- Generacion de puntuaciones de riesgo no calibradas (dependientes del lote al emplear ranking).
- Soporte multilingue, tool calling, modo thinking, vision y audio: no aplica (modelo numerico tabular).

## Casos de uso

- Estudio metodologico de evaluacion en datos extremadamente desbalanceados: el repositorio documenta un protocolo temporal 70/10/20 con 30 positivos en desarrollo y 68 en validacion, util como plantilla para disenar evaluaciones honestas en deteccion de fraude.
- Investigacion en JEPA para datos tabulares: replicar la combinacion de preditor de 2 capas, EMA y VICReg para series de transacciones si se dispone de acceso al codigo privado.
- Combinacion con modelos de gradiente en banca: el blend por ranks (0,25 JEPA + 0,75 HGB) sirve como referencia para ponderar un modelo neuronal sobre uno de arboles en pipelines de scoring.
- Auditoria de licencias y propiedad intelectual: util como caso practico de un modelo con licencia propietaria y pesos publicos no ejecutables.
- Docencia y formacion en MLOps: ejemplo de separacion entre artefactos publicados (pesos) y codigo privado (inferencia, preprocesamiento, entrenamiento).
- Base para un prototipo de alerta por lotes: aunque las puntuaciones no estan calibradas, el ranking ordena transacciones sospechosas dentro de un lote fijo para revision manual.

## Benchmarks y rendimiento

| Modelo | AP dev | AUC dev | AP val | AUC val |
|---|---|---|---|---|
| HGB (5 sementes, entrenamiento) | 0,8798 | 0,9827 | 0,7952 | 0,9240 |
| JEPA, ensemble de 6 sementes | 0,8776 | 0,9524 | 0,8194 | 0,9228 |
| Blend 0,25 JEPA + 0,75 HGB | 0,8854 | 0,9817 | 0,8087 | 0,9292 |

Reservas declaradas por el autor: diferencia de AP del blend frente a HGB en validacion = +0,013 con IC 95 % bootstrap pareado de -0,010 a +0,045 (incluye cero). El conjunto de desarrollo es de 30 positivos y el de validacion de 68; diferencias por debajo de ~0,01 de AP no son fiables. El dev se empleo para seleccionar la configuracion del JEPA y la validacion ya se habia consultado antes de la evaluacion final, por lo que no es un test ciego. En AUC de desarrollo el blend queda ligeramente por debajo de HGB (0,9817 frente a 0,9827).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,1 GB, por lo que el modelo cabe en CPU y en cualquier GPU consumer con <1 GB de memoria; el cuello de botella es la deserializacion de pickle de scikit-learn, no la memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU x86-64 o ARM. Una RTX 4090 o A100 solo aportarian aceleracion marginal en el componente JEPA.
- Cabe en consumer GPU: si, en cualquier modelo con al menos 1 GB de VRAM o mediante ejecucion en CPU.
- Opciones de despliegue: PyTorch para los `.pt`, scikit-learn + joblib para el `.pkl`; sin soporte declarado en vLLM, llama.cpp, Ollama ni TGI (no son aplicables). Requiere reimplementar el preprocesamiento por ventanas al estar el codigo privado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mangaba-ai/jepa-fraude-ulb-weights | Encoder 8 capas, dim 192 + 5 HGB | 32 transacciones | AP val 0,8087; AUC 0,9292 | Propietaria | Pesos publicos, codigo privado |
| HGB solo (mismo repo) | 5 modelos scikit-learn | 32 transacciones | AP val 0,7952; AUC 0,9240 | Propietaria | Incluido en el repo |
| jepa-sigreg-ulb (mangaba-ai) | no disponible | no disponible | no disponible | Propietaria | Version actual referenciada |
| Dectector de fraude ULB en Kaggle (regresion logistica / XGBoost) | no disponible | fila individual | AUC tipico ~0,90-0,98 segun validacion | Variada | Amplia en Kaggle |

## Limitaciones y advertencias

- Resultado sobre un unico dataset publico (ULB) con ventanas de 32 transacciones construidas artificialmente; no se ha probado con datos reales de clientes.
- ULB no incluye identificador de cliente, por lo que no se evalúan modelos de secuencia por cliente, que son la aplicacion mas relevante en produccion.
- La ventaja sobre HGB es pequena y no esta confirmada estadisticamente (IC incluye cero).
- Posible sesgo de evaluacion: el dev se uso para elegir la configuracion del JEPA y la validacion ya se habia consultado antes de la evaluacion final.
- Las puntuaciones del blend por ranks no son probabilidades calibradas; dependen del lote y no sirven directamente para thresholds fijos entre lotes.
- Licencia propietaria (`mangaba-proprietary`): el uso comercial, la reproduccion y la redistribucion requieren autorizacion de Mangaba AI.
- Pesos publicos no ejecutables: el codigo de inferencia, el preprocesamiento y los scripts de entrenamiento son privados; sin acceso a ellos el modelo no es directamente desplegable.
- El dataset ULB no se redistribuye; su uso queda bajo la licencia original de `David-Egea/Creditcard-fraud-detection`.
- Propiedad intelectual en transicion: hasta la apertura del CNPJ la titularidad figura a nombre del fundador, Dheiver Santos, y se cedera integramente a la empresa.
- Estado "Legado": el propio autor redirige a `jepa-sigreg-ulb` como version vigente.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/jepa-fraude-ulb-weights
- Coleccion de la linea Decisao, risco e fraude: https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Version actual del modelo: https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://mangaba.ia.br y https://www.mangaba.ia.br
- Dataset ULB (espelho de Kaggle): https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Articulo original de I-JEPA (referencia del metodo, no vinculada al modelo): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
