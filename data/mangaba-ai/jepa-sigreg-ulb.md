# mangaba-ai/jepa-sigreg-ulb

## Resumen

Mangaba JEPA Fraude (ULB) es un modelo de deteccion de fraude en transacciones tabulares desarrollado por Mangaba AI (Brasil). El modelo combina un encoder Transformer pre-entrenado mediante JEPA (Joint Embedding Predictive Architecture), una tecnica de aprendizaje auto-supervisado que predice representaciones latentes de porciones enmascaradas de la entrada, con una cabeza de clasificacion supervisada para deteccion de fraude. Se distribuye en dos variantes que comparten el mismo pipeline y solo difieren en el regularizador anti-colapso empleado durante el pre-entrenamiento: VICReg (varianza y covarianza) y SIGReg (LeJEPA, que verifica que las proyecciones del embedding sigan una gaussiana estandar).

El modelo opera sobre ventanas de 32 transacciones consecutivas del dataset ULB (David-Egea/Creditcard-fraud-detection), clasificando cada ventana como positiva si contiene al menos una transaccion fraudulenta. El encoder es un Transformer pre-norm de 4 capas, dimension 128 y 4 cabezas de atencion, acompanado de un predictor de 2 capas. El pre-entrenamiento se realiza durante 2000 pasos con una mascara del 40% y EMA inicial de 0,996; el fine-tune supervisado posterior dura 5 epocas con BCE ponderada por clase.

La relevancia del modelo radica en su enfoque: aplicar arquitecturas JEPA al dominio tabular y de series temporales de fraude, un area donde predominan los modelos de gradient boosting. Ademas, la comparacion entre VICReg y SIGReg aborda un problema central en el aprendizaje auto-supervisado (el colapso de representaciones). Las diferencias observadas entre variantes son minimas (AP de 0,801 frente a 0,806), por lo que el modelo debe considerarse un estudio experimental mas que una solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm (encoder JEPA) con predictor de 2 capas y cabeza de clasificacion supervisada |
| Parametros totales | No disponible (dim 128, 4 capas, 4 cabezas en el encoder; tamano exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 32 transacciones consecutivas |
| Tipos de cuantizacion | No disponible (pesos en PyTorch state dict) |
| Idiomas soportados | Portuguese (pt) segun la model card; el modelo opera sobre datos tabulares, no texto natural |
| Licencia | Other (propiedad intelectual de Mangaba AI; uso sujeto a consulta) |
| Formato de pesos | Checkpoints PyTorch (`encoder.pt`, `fraud_best.pt` con state dicts) |

## Arquitectura y entrenamiento

El encoder es un Transformer pre-norm de 4 capas con dimension de modelo 128 y 4 cabezas de atencion. Se pre-entrena bajo el paradigma JEPA: se enmascara un 40% de la entrada y el modelo aprende a predecir las representaciones latentes de las porciones enmascaradas mediante un predictor de 2 capas. El pre-entrenamiento consta de 2000 pasos con tasa de aprendizaje 3e-4 y un coeficiente EMA inicial de 0,996, metodo habitual para mantener actualizado el encoder objetivo en arquitecturas JEPA y evitar que el objetivo se desplace demasiado rapido.

Las dos variantes se distinguen por el regularizador anti-colapso: VICReg penaliza con peso 1,0 la varianza y 0,04 la covarianza de las representaciones, mientras que SIGReg (LeJEPA) aplica un peso de 0,05 sobre 256 proyecciones para verificar que las proyecciones del embedding sigan una distribucion gaussiana estandar. Tras el pre-entrenamiento, se anade una cabeza de fraude y se realiza un fine-tune supervisado durante 5 epocas con tasa 1e-4 en el encoder y 1e-3 en la cabeza, usando entropia cruzada binaria con peso de clase. El codigo de entrenamiento no es publico.

## Capacidades

- Clasificacion binaria de fraude sobre ventanas de 32 transacciones consecutivas.
- Extraccion de representaciones latentes de datos tabulares y de series temporales mediante el encoder JEPA pre-entrenado.
- Pre-entrenamiento auto-supervisado con prediccion de representaciones enmascaradas (JEPA).
- Dos estrategias de regularizacion anti-colapso intercambiables (VICReg y SIGReg/LeJEPA).
- Operacion sobre atributos tabulares del dataset ULB (variables anonimizadas de tarjetas de credito).
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multimodales; la etiqueta de idioma `pt` no implica procesamiento de lenguaje natural.

## Casos de uso

- Deteccion de fraude en tarjetas de credito en produccion: el modelo clasifica ventanas de 32 transacciones y puede marcar como sospechosas aquellas ventanas con al menos una operacion fraudulenta, sirviendo como filtro previo a revision humana.
- Investigacion academica en aprendizaje auto-supervisado tabular: las dos variantes (VICReg frente a SIGReg) permiten reproducir la comparacion de regularizadores anti-colapso en un dominio concreto.
- Baseline para sistemas de scoring de riesgo: sus metricas (AP 0,801-0,806, AUC 0,913, recall@1%FPR 0,779) pueden servir de referencia al evaluar modelos de gradient boosting o redes tabulares alternativas sobre el mismo dataset.
- Prototipado de motores de alertas antifraude en entornos con datos tabulares anonimizados: el encoder puede reutilizarse como extractor de caracteristicas congelado en pipelines posteriores.
- Evaluacion offline de estrategias de umbral: el recall@1%FPR de 0,779 permite estudiar el compromiso entre deteccion y carga operativa de revisiones manuales.
- Benchmark de pre-entrenamiento JEPA en datos tabulares: util para grupos que investigan si JEPA supera al pre-entrenamiento supervisado en tareas tabulares con etiquetas escasas.

## Benchmarks y rendimiento

Resultados publicados por el autor (validacion, epoca 5, una semilla):

| Regularizador | AP | AUC | recall@1%FPR |
|---|---|---|---|
| VICReg | 0,801 | 0,913 | 0,779 |
| SIGReg (LeJEPA) | 0,806 | 0,913 | 0,779 |

La diferencia de AP entre variantes es de 0,005, no significativa con una sola semilla y 68 positivos en validacion. No se publican comparaciones con modelos de referencia (por ejemplo, gradient boosting o redes tabulares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con dimension 128, 4 capas y ventanas de 32 transacciones, el modelo es muy pequeno y cabe holgadamente en GPU consumer, aunque no se publica la cifra exacta de parametros.
- GPU recomendadas: cualquier GPU con al menos algunos GB de VRAM resulta suficiente; tambien se puede ejecutar en CPU, como muestra el ejemplo de carga del autor con `map_location="cpu"`.
- Cabe en GPU consumer: si, con amplio margen (modelo de dimension 128 y 4 capas).
- Opciones de despliegue: inferencia directa con PyTorch cargando `fraud_best.pt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones con modelos comparables en la informacion proporcionada. El autor no publica resultados frente a baselines de deteccion de fraude tabular (regresion logistica, XGBoost, LightGBM, redes tabulares o modelos JEPA similares), por lo que no es posible construir una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Una sola semilla por variante y sin intervalos de confianza; diferencias por debajo de 0,01 de AP no son fiables con 68 positivos en validacion.
- La evaluacion se hizo sobre el conjunto de validacion (`--eval_split val`) y la epoca elegida fue la ultima en ambas variantes, por lo que los numeros son optimistas.
- El dataset ULB no tiene identificador de cliente: las ventanas mezclan origenes y el modelo no representa el escenario real de produccion con secuencias por cliente.
- No se ha probado con datos reales de clientes.
- El codigo de entrenamiento es privado; la reproduccion depende del autor.
- Los pesos y la model card son propiedad intelectual de Mangaba AI; la licencia es `other` y no se detallan permisos explicitos de uso comercial. Mangaba AI se encuentra en constitucion y la titularidad esta registrada a nombre del fundador.
- El dataset no se redistribuye; el uso debe respetar la licencia original de `David-Egea/Creditcard-fraud-detection`.
- La etiqueta de idioma `pt` no implica capacidades de procesamiento de lenguaje natural: el modelo solo opera sobre datos tabulares.
- No hay informacion publicada sobre sesgos; al entrenarse con un unico dataset financiero anonimizado, la generalizacion a otros dominios o distribuciones es incierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/jepa-sigreg-ulb
- Dataset usado: https://huggingface.co/datasets/David-Egea/Creditcard-fraud-detection
- Coleccion de Mangaba AI (decision, riesgo y fraude): https://huggingface.co/collections/mangaba-ai/mangaba-ai-decisao-risco-e-fraude-6b0c19cc13450a8df1d30192
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio de Mangaba AI: https://mangaba.ia.br y https://www.mangaba.ia.br
