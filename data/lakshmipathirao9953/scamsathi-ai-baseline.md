# lakshmipathirao9953/scamsathi-ai-baseline

## Resumen

ScamSathi AI Baseline es un modelo de clasificacion de texto binaria que distingue entre mensajes digitales legitimos y potencialmente fraudulentos (scam). Lo desarrolla el usuario de Hugging Face lakshmipathirao9953 y se publica como prototipo educativo orientado a la concienciacion sobre fraude digital en SMS, correo electronico, WhatsApp y ofertas de empleo.

No se trata de un modelo de lenguaje neuronal, sino de un pipeline clasico de scikit-learn compuesto por vectorizacion TF-IDF (unigramas y bigramas) seguida de una regresion logistica. Se entreno con 341 ejemplos sinteticos unicos en ingles (241 scam, 100 legitimos) y se distribuye como un unico fichero `joblib` de tamano practicamente nulo (0.0 GB en el repositorio).

Su relevancia es limitada pero clara: sirve como linea base reproducible y ligera para comparar enfoques de deteccion de scam, y como ejemplo de evaluacion honesta, ya que el autor advierte explicitamente de que las metricas publicadas estan infladas por la naturaleza sintetica y plantillada de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (unigramas y bigramas) + regresion logistica (scikit-learn) |
| Parametros totales | no disponible (modelo lineal, no se reporta numero de parametros; el vectorizador TF-IDF determina el tamano efectivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el pipeline TF-IDF no tiene ventana de contexto definida; depende de la longitud de entrada admitida por el vectorizador entrenado) |
| Tipos de cuantizacion | no disponible (no aplica a un pipeline scikit-learn) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`scamsathi_pipeline.joblib`) |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de procesamiento de lenguaje natural: extraccion de caracteristicas mediante TF-IDF sobre unigramas y bigramas y clasificacion final con regresion logistica. No emplea redes neuronales, atencion ni mecanismos de decodificacion especulativa; la inferencia es directa y determinista salvo por las probabilidades de salida de la regresion logistica.

El entrenamiento se realizo con 341 mensajes sinteticos unicos (241 de clase `scam` y 100 de clase `legitimate`) sobre una particion estratificada 80/20. El conjunto de test resultante tiene 69 ejemplos. No se reporta uso de RLHF, DPO ni tecnicas de ajuste por refuerzo, algo coherente con la familia de modelo. La model card indica que el modelo es una linea base y que no se entreno mediante Adaption AutoScientist.

## Capacidades

- Clasificacion binaria de texto en ingles con etiquetas `scam` y `legitimate`.
- Salida de probabilidades mediante `predict_proba`, ademas de la etiqueta predicha.
- Deteccion de patrones textuales asociados a fraude en SMS, correo electronico, WhatsApp y mensajes de reclutamiento.
- Inferencia muy ligera, ejecutable en CPU sin GPU y con dependencias limitadas a scikit-learn y joblib.
- Integracion sencilla en scripts Python mediante carga del fichero `joblib`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.

## Casos de uso

- Filtrado previo de SMS sospechosos en una aplicacion de mensajeria: el pipeline se invoca por cada mensaje entrante y, si la probabilidad de `scam` supera un umbral configurable, se muestra al usuario un aviso informativo. Es adecuado por su baja latencia y porque no requiere GPU.
- Clasificacion de correos de phishing en prototipos academicos: permite construir un corpus etiquetado y comparar rapidamente con otros clasificadores clasicos (Naive Bayes, SVM) antes de invertir en modelos neuronales.
- Senalizacion de ofertas de empleo fraudulentas en un portal de reclutamiento: el modelo puede marcar automaticamente anuncios que contengan patrones de scam, y derivar los casos marcados a revision humana.
- Educacion y concienciacion: integrado en una demo web o notebook, permite al usuario pegar un mensaje y ver la etiqueta y la probabilidad, ilustrando como funciona la deteccion automatica de fraude.
- Generacion de datos etiquetados para entrenar modelos mayores: usar el pipeline como etiquetador debil sobre grandes volumenes de mensajes no etiquetados y luego revisar manualmente las predicciones con mayor confianza.
- Monitorizacion de canales de atencion al cliente: clasificar en tiempo real las consultas entrantes para enrutar las potencialmente fraudulentas a un equipo especializado, siempre con validacion humana posterior.
- Benchmark de referencia interno: al ser un modelo MIT y de ejecucion trivial, sirve como baseline para medir si un modelo neuronal mas complejo aporta mejoras reales sobre un enfoque TF-IDF + regresion logistica.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card, sobre el conjunto de test sintetico de 69 ejemplos:

| Metrica | Valor |
|---|---|
| Accuracy | 97.10 % |
| Ejemplos de test | 69 |
| Recall clase legitima | 90.00 % |
| Recall clase scam | 100.00 % |
| Matriz de confusion (legitimo, scam) | [[18, 2], [0, 49]] |

El autor advierte de que estos resultados son exploratorios y estan potencialmente inflados porque los datos son sinteticos y pueden compartir plantillas entre entrenamiento y test. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el pipeline puede ejecutarse integramente en CPU.
- GPU recomendadas: no aplica; cualquier GPU es irrelevante para este modelo.
- Compatibilidad con GPU de consumo: si, en cualquier equipo, incluido un portatil sin GPU dedicada; la memoria en RAM sera del orden de megabytes.
- Opciones de despliegue: carga directa con `joblib.load` en Python, exposicion mediante FastAPI o Flask, o integracion en un pipeline de scikit-learn. No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de pesos GGUF ni un transformer.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la naturaleza del pipeline (TF-IDF + regresion logistica), cabe esperar latencias de milisegundos por mensaje en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ScamSathi AI Baseline | TF-IDF + regresion logistica | no disponible | no disponible | Accuracy 97.10 % en test sintetico de 69 ejemplos | MIT | Hugging Face |
| Clasificadores clasicos tipo Naive Bayes / SVM sobre TF-IDF | Clasicos (scikit-learn) | no disponible | no disponible | no disponible | variable segun implementacion | Bibliotecas estandar |
| Modelos transformer pequenos ajustados para deteccion de spam (p. ej. BERT-base) | Transformer encoder | ~110 M | normalmente 512 tokens | no disponible en esta ficha | variable (MIT, Apache-2.0, etc.) | Hugging Face y otros |

No se dispone de comparativas publicadas con alternativas concretas dentro de la informacion proporcionada. La comparacion con transformers de deteccion de spam es cualitativa: aquellos requieren GPU o al menos mas recursos y datos reales etiquetados, mientras que este modelo es una linea base ligera y reproducible.

## Limitaciones y advertencias

- Entrenado unicamente con 341 ejemplos sinteticos; no se ha validado sobre mensajes reales.
- Solo admite ingles; no hay soporte para otros idiomas.
- Riesgo alto de sobreajuste a plantillas sinteticas: la accuracy del 97.10 % no debe interpretarse como rendimiento en produccion.
- Puede producir falsos positivos en mensajes legitimos de concienciacion de seguridad, segun reconoce el propio autor.
- Puede no detectar ofertas de empleo fraudulentas sofisticadas que no compartan patrones con los ejemplos sinteticos.
- Las probabilidades de salida no son garantia de correccion.
- No debe usarse como unica base para decisiones financieras, de seguridad o legales; siempre requiere verificacion por canales oficiales.
- No es una solucion de ciberseguridad apta para produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/lakshmipathirao9953/scamsathi-ai-baseline
- Fichero del modelo: `scamsathi_pipeline.joblib` (en el repositorio de Hugging Face)
- Metricas de evaluacion: `evaluation_metrics.json` (en el repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
