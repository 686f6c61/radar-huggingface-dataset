# arabic-safe-messages/arabic-scam-detector

## Resumen

`arabic-safe-messages/arabic-scam-detector` es un clasificador de texto en arabe que distingue entre mensajes fraudulentos (scam), promocionales y normales. Lo desarrolla el proyecto `arabic-safe-messages` y se publica en Hugging Face bajo licencia MIT. No es una red neuronal: es un pipeline clasico de procesamiento de lenguaje natural basado en TF-IDF y regresion logistica multinomial, empaquetado en un unico fichero JSON de 168 KB que se ejecuta con Python estandar, sin GPU ni dependencias de aprendizaje profundo.

Su relevancia radica en la eficiencia y la portabilidad: al no requerir framework de inferencia, puede desplegarse en entornos muy limitados (funciones serverless, navegador mediante la implementacion en JavaScript incluida, dispositivos sin GPU) y ofrece una latencia practicamente nula. El modelo se entrena sobre un conjunto de datos sintetico propio, `arabic-safe-messages/arabic-scam-messages`, y reporta un Macro F1 de 0,894 ± 0,019 en validacion cruzada de cinco pliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (palabras, bigramas y n-gramas de caracteres de 3 y 4) + regresion logistica multinomial (C=10) |
| Parametros totales | No disponible (modelo lineal; pesos almacenados en `model.json` de 168 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion a nivel de documento; el modelo card no especifica limite) |
| Tipos de cuantizacion | No aplica (pesos en texto JSON, no hay cuantizacion) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`, formato textual seguro en lugar de pickle) |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas. Primero, una normalizacion del texto arabe que unifica alef, ya y ta marbuta, elimina diacriticos (tashkil) y normaliza digitos y enlaces. Segundo, extraccion de caracteristicas TF-IDF sobre palabras individuales, pares de palabras y n-gramas de caracteres de longitud 3 y 4. Tercero, un clasificador de regresion logistica multinomial con parametro de regularizacion `C=10` que produce tres clases: mensaje normal, anuncio promocional y fraude.

El entrenamiento se realiza con el script `train.py` incluido en el repositorio, a partir del dataset publicado `arabic-safe-messages/arabic-scam-messages`. No se documenta el numero de tokens ni la composicion exacta del corpus, pero el modelo card indica que los datos son sinteticos. El repositorio incluye tambien `classifier.js`, una reimplementacion del mismo clasificador en JavaScript para ejecucion en navegador, y `results.json` con las metricas completas.

## Capacidades

- Clasificacion de texto en arabe en tres categorias: mensaje normal, anuncio promocional y fraude.
- Deteccion de indicadores tipicos de fraude, como enlaces sospechosos o solicitudes urgentes de datos personales.
- Ejecucion sin GPU y sin bibliotecas de aprendizaje profundo: solo requiere Python y el fichero `model.json`.
- Inferencia en navegador mediante la version JavaScript incluida (`classifier.js`).
- Reentrenamiento reproducible a partir del dataset publicado con `train.py`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Filtrado de SMS fraudulentos en pasarelas de mensajeria: el clasificador puede ejecutarse en linea sobre cada mensaje entrante con coste computacional minimo, marcando como fraude aquellos que superen un umbral de confianza antes de entregarlos al usuario.
- Moderacion de comentarios y mensajes en plataformas arabofonas: al clasificar en tres clases, permite separar contenido promocional no deseado del fraude real y aplicar politicas distintas a cada uno.
- Extension de navegador o cliente de correo: la implementacion en JavaScript permite analizar mensajes localmente en el navegador sin enviar el texto a un servidor, lo que reduce riesgos de privacidad.
- Prototipado rapido en entornos sin GPU: al no requerir framework de inferencia, sirve como linea base en experimentos de deteccion de fraude antes de invertir en modelos neuronales.
- Filtrado previo en pipelines de atencion al cliente: puede descartar mensajes fraudulentos antes de que lleguen a un agente humano o a un modelo generativo, reduciendo coste y riesgo.
- Educacion y demostraciones: el Space de demostracion asociado permite mostrar a usuarios no tecnicos como se identifican patrones de fraude en arabe.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validacion cruzada de 5 pliegues (Macro F1) | 0,894 ± 0,019 |
| Test (216 mensajes) - Accuracy | 0,940 |
| Test (216 mensajes) - Macro F1 | 0,940 |
| Validacion (216 mensajes) - Accuracy | 0,806 |
| Validacion (216 mensajes) - Macro F1 | 0,808 |
| Modelo base con palabras individuales (test) - Accuracy | 0,889 |
| Modelo base con palabras individuales (test) - Macro F1 | 0,887 |

Rendimiento por clase en test:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Mensaje normal | 0,90 | 0,92 | 0,91 |
| Anuncio | 0,92 | 0,90 | 0,91 |
| Fraude | 1,00 | 1,00 | 1,00 |

El modelo card indica que todas las metricas se calcularon sobre formulaciones no vistas durante el entrenamiento. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es CPU-only y no usa GPU.
- GPU recomendadas: ninguna; funciona en cualquier CPU.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo ocupa 168 KB en disco.
- Opciones de despliegue: Python estandar con `huggingface_hub.snapshot_download` y el modulo `arabic_clf.py`; JavaScript en navegador con `classifier.js`; cualquier entorno que pueda leer JSON y ejecutar aritmetica basica.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza lineal del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arabic-safe-messages/arabic-scam-detector` | TF-IDF + regresion logistica | No disponible (168 KB) | No disponible | MIT | Hugging Face |
| Clasificadores neuronales arabes (p. ej. basados en BERT) | Transformer | Cientos de millones | 512 tokens tipicos | Variable | Hugging Face |
| Reglas heuristicas / listas negras | Basado en reglas | No aplica | No aplica | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. Frente a un transformer arabe, este modelo ofrece un coste de despliegue y latencia mucho menores a cambio de una capacidad de generalizacion limitada al dominio sintetico de entrenamiento.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos y no probado sobre mensajes reales, segun advierte el propio model card.
- El resultado es un indicador de apoyo, no un veredicto definitivo; no debe usarse como unica senal para bloquear o descartar mensajes.
- Riesgo de alucinacion no aplica (no genera texto), pero si de falsos positivos y falsos negativos fuera de la distribucion de entrenamiento.
- Solo soporta arabe; no se ha evaluado en dialectos ni en texto mezclado con latin.
- La licencia MIT permite uso comercial sin restricciones, pero el autor recomienda no confiar en el modelo para decisiones de seguridad criticas.
- El model card incluye una advertencia explicita: no pulsar enlaces ni compartir codigos aunque el modelo clasifique el mensaje como normal.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, lo que dificulta evaluar su cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arabic-safe-messages/arabic-scam-detector
- Demo (Space): https://huggingface.co/spaces/arabic-safe-messages/arabic-scam-detector-demo
- Dataset: https://huggingface.co/datasets/arabic-safe-messages/arabic-scam-messages
