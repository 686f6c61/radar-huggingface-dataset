# lakshmipathirao9953/scamsathi-ai-baseline

## Resumen

ScamSathi AI es un prototipo experimental de clasificacion binaria de texto creado por el usuario lakshmipathirao9953. Su objetivo es distinguir mensajes digitales potencialmente fraudulentos (SMS, correo electronico, WhatsApp, ofertas de empleo falsas) de mensajes legitimos, devolviendo una etiqueta, una estimacion de confianza y recomendaciones generales de seguridad. No es un modelo de lenguaje neuronal: se trata de un pipeline clasico de scikit-learn basado en TF-IDF y regresion logistica.

El modelo se ha entrenado con 1.200 ejemplos sinteticos en ingles que cubren phishing, fraude de pagos UPI, ofertas de empleo falsas, robo de OTP, fraude KYC, suplantacion de identidad y enlaces maliciosos. El autor declara explicitamente que se trata de un prototipo de investigacion y concienciacion, no de un sistema de seguridad listo para produccion.

Su relevancia es limitada pero ilustrativa: sirve como linea base reproducible y ligera para problemas de deteccion de estafas y como ejemplo de buenas practicas de documentacion responsable (advertencia explicita sobre fuga de datos entre entrenamiento y prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF + regresion logistica (pipeline de scikit-learn) |
| Parametros totales | no disponible (no es un modelo neuronal; el numero de coeficientes depende del vocabulario TF-IDF) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (clasificacion por bolsa de palabras, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (pesos serializados en joblib) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | joblib (`scamsathi_pipeline.joblib`) |

## Arquitectura y entrenamiento

El pipeline combina una etapa de vectorizacion TF-IDF sobre texto en ingles y un clasificador de regresion logistica, ambos de scikit-learn. La tarea es clasificacion binaria: "Scam" frente a "Legitimate". No hay red neuronal, atencion, ni entrenamiento con RLHF o DPO; el modelo se ajusta con descenso de gradiente sobre las caracteristicas TF-IDF extraidas de 1.200 mensajes sinteticos generados por plantillas.

El autor reporta una exactitud del 100% sobre una particion aleatoria 80/20 (240 ejemplos de prueba), pero advierte de que el resultado es exploratorio y probablemente este inflado por fuga de informacion entre entrenamiento y prueba, dado que los ejemplos sinteticos comparten plantillas muy similares. No se han publicado hiperparametros, tamano de vocabulario, ni detalles sobre el proceso de generacion sintetica.

## Capacidades

- Clasificacion binaria de mensajes de texto en ingles como "Scam" o "Legitimate".
- Estimacion de confianza asociada a la prediccion (probabilidad de la regresion logistica).
- Cobertura de categorias de fraude: phishing, fraude de pagos UPI, ofertas de empleo falsas, robo de OTP, fraude KYC, suplantacion de identidad y enlaces maliciosos.
- Generacion de recomendaciones generales de seguridad a partir de la clasificacion.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No es multilingue: solo ingles.

## Casos de uso

- Filtrado previo de SMS en una aplicacion de mensajeria: el pipeline puede ejecutarse en el dispositivo o en un servicio ligero para marcar mensajes sospechosos antes de mostrarlos al usuario, gracias a su huella minima (joblib de pocos KB/MB) y a la ausencia de GPU.
- Concienciacion y formacion en ciberseguridad: el modelo y su dataset sintetico permiten construir demos educativas que muestran como se clasifican mensajes fraudulentos y por que las plantillas sinteticas inflan las metricas.
- Linea base para investigacion en deteccion de estafas: cualquier trabajo posterior con modelos neuronales o transformers puede compararse contra este TF-IDF + regresion logistica como referencia minima reproducible.
- Prototipado rapido de un clasificador de spam/phishing en un backend Python: al cargarse con `joblib.load`, se integra en un endpoint Flask o FastAPI en pocas lineas sin dependencias de GPU.
- Etiquetado asistido de correos en una bandeja de soporte: el modelo puede preclasificar mensajes entrantes de clientes para que un operador humano revise solo los marcados como sospechosos, siempre con verificacion manual posterior.
- Generacion de alertas en un panel de concienciacion: combinado con reglas simples, puede alimentar un panel que muestre al usuario recomendaciones de seguridad cuando se detecta una posible estafa.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Exactitud en prueba (80/20 aleatorio) | 100% sobre 240 ejemplos | Resultado exploratorio; el autor advierte de posible fuga por similitud de plantillas sinteticas |
| Evaluacion en datos reales | no disponible | No se ha validado con mensajes reales |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 GB (modelo de scikit-learn, se ejecuta en CPU).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier GPU consumer y tambien en CPU de portatil o incluso en dispositivos moviles si se porta el pipeline.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integracion en Flask, FastAPI, Streamlit o scripts de linea de comandos. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan pensados para modelos neuronales.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del pipeline (TF-IDF + regresion logistica) se espera del orden de milisegundos por inferencia en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamSathi AI baseline | TF-IDF + regresion logistica | no disponible | no aplica | MIT | Hugging Face (repo de 0.0 GB) |
| Clasificadores de spam con Naive Bayes (p. ej. variantes sobre SMS Spam Collection) | TF-IDF/BoW + Naive Bayes | no disponible | no aplica | variable | Multiples repos en Hugging Face y scikit-learn |
| Modelos transformer de deteccion de phishing (p. ej. fine-tunes de BERT) | Transformer encoder | ~110M (BERT-base) | 512 tokens tipicos | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada. La comparativa se limita a categoria, arquitectura y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con 1.200 ejemplos sinteticos en ingles; no se ha validado con mensajes reales.
- La exactitud del 100% en prueba es probablemente artificial por fuga de informacion entre plantillas sinteticas; no debe interpretarse como rendimiento real.
- Solo soporta ingles; no hay capacidades multilingues.
- Las puntuaciones de confianza no son prueba de que un mensaje sea seguro o fraudulento.
- No debe usarse como unica base para decisiones financieras o de ciberseguridad.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, pero sin garantia alguna.
- Es un prototipo de investigacion y concienciacion, no un sistema de seguridad de grado produccion.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos por la simplicidad del clasificador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lakshmipathirao9953/scamsathi-ai-baseline
- Repositorio del proyecto en GitHub: https://github.com/lakshmipathirao9953/scamsathi-ai
- Dataset en Kaggle: https://www.kaggle.com/datasets/lakshmipathirao9953/scamsathi-ai-digital-scam-detection-dataset
