# Abdullah1Hizam/arabic-spam-phishing-detector

## Resumen

El modelo `arabic-spam-phishing-detector` de Abdullah1Hizam es un clasificador binario de spam y phishing para mensajes en arabe. No es un modelo de lenguaje neuronal: se trata de un pipeline hibrido de machine learning clasico construido con scikit-learn que combina un vectorizador TF-IDF sobre texto limpio con ocho caracteristicas de comportamiento extraidas de cada mensaje (presencia de enlaces, numeros de telefono, simbolos monetarios, palabras de urgencia, signos de exclamacion, longitud, numero de palabras y proporcion de digitos).

El autor entrena y compara cuatro algoritmos (Logistic Regression, Linear SVM, Random Forest y Multinomial Naive Bayes) y selecciona automaticamente el mejor segun el Spam F1-Score. El resultado se exporta como un bundle `.joblib` que contiene el clasificador, el transformador TF-IDF y la lista de palabras de alerta.

Su relevancia es practica: ofrece una solucion ligera, sin GPU, para filtrar mensajes fraudulentos en arabe, un idioma con menos herramientas abiertas que el ingles o el castellano. El repositorio no incluye pesos publicados (tamano 0.0 GB), por lo que el modelo debe regenerarse ejecutando el notebook del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ML clasico: TF-IDF (1-2 n-grams) + 8 caracteristicas de comportamiento + clasificador scikit-learn |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (clasificacion por mensaje individual) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | arabe |
| Licencia | no disponible |
| Formato de pesos | joblib (bundle `arabic_spam_detector_bundle.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline hibrido de dos ramas. La primera rama aplica limpieza y normalizacion de texto arabe (con PyArabic) y extrae caracteristicas TF-IDF con n-grams de 1 a 2. La segunda rama calcula ocho senales de comportamiento fraudulento: presencia de enlaces (http, bit.ly, dominios .xyz, etc.), numeros de telefono o codigos largos, simbolos monetarios y porcentajes de descuento, palabras de urgencia y reclamo (como "urgente", "felicidades", "inmediatamente"), repeticion de signos de exclamacion e interrogacion, longitud del mensaje, numero de palabras y proporcion de digitos. Ambas matrices se concatenan con `scipy.sparse.hstack` y se alimentan al clasificador seleccionado.

En lugar de eliminar enlaces y numeros durante el preprocesado, el autor los sustituye por tokens semanticos unificados (por ejemplo, token de enlace electronico y token de numero), de modo que el clasificador conserve esa informacion. El entrenamiento compara Logistic Regression, Linear SVM, Random Forest y Multinomial Naive Bayes, con particion estratificada 80/20 (`random_state=42`) y seleccion del modelo con mayor Spam F1-Score. Si no existe un archivo `arabic_spam.csv` externo con columnas `text` y `label` (spam/ham), el notebook genera automaticamente un conjunto de datos arabes balanceado. No se documenta el numero de tokens, la composicion del dataset ni si hubo ajuste fino adicional.

## Capacidades

- Clasificacion binaria de mensajes en arabe en las categorias spam (fraudulento) y ham (legitimo).
- Deteccion de phishing a partir de senales textuales y de comportamiento (enlaces sospechosos, dominios acortados, urgencia, premios economicos).
- Normalizacion de texto arabe con PyArabic antes de la vectorizacion.
- Extraccion explicita de caracteristicas interpretables (enlaces, telefonos, divisas, signos de puntuacion), lo que facilita auditar decisiones.
- Exportacion como bundle joblib autocontenido para integrarlo en scripts o APIs.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes. Es exclusivamente un clasificador supervisado.

## Casos de uso

- Filtrado de correo y SMS en arabe: integrar el bundle en un servicio de mensajeria que preprocese cada mensaje entrante con `clean_arabic_spam_text` y `extract_behavioral_features` y descarte los clasificados como spam antes de la bandeja de entrada.
- Deteccion de phishing bancario: los mensajes que combinan enlaces acortados, cifras monetarias y palabras de urgencia reciben puntuacion alta en la rama de comportamiento, lo que permite alertar al usuario en tiempo real.
- Moderacion de comentarios y publicaciones en plataformas arabes: clasificar contenido promocional o fraudulento en foros y redes antes de su publicacion.
- Analisis forense de campanas de fraude: agrupar mensajes historicos y etiquetar automaticamente los que pertenecen a campanas de phishing para priorizar la investigacion.
- Enriquecimiento de datasets para entrenar modelos mayores: usar este clasificador como etiquetador debil de grandes volumenes de mensajes arabes y generar datos de entrenamiento para un LLM o un modelo neuronal especifico.
- Sistemas de alerta en pasarelas de pago: analizar el texto adjunto a transacciones o notificaciones para marcar operaciones con descripciones sospechosas.
- Evaluacion comparativa de tecnicas NLP en arabe: servir como linea base clasica frente a modelos transformer a la hora de medir mejoras en tareas de deteccion de spam.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la seleccion automatica del mejor clasificador por Spam F1-Score, pero no incluye cifras concretas de F1, precision, recall ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: el pipeline TF-IDF mas clasificador scikit-learn es muy ligero y puede ejecutarse en cualquier CPU moderna sin GPU.
- VRAM estimada: 0 GB; no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y, de hecho, en equipos sin GPU dedicada.
- Opciones de despliegue: script Python con `joblib.load`, API REST con FastAPI o Flask, o integracion en un pipeline de datos con pandas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del pipeline se espera del orden de milisegundos por mensaje en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa, el enfoque se situa en la misma categoria que otros clasificadores de spam en arabe basados en TF-IDF y modelos lineales (por ejemplo, pipelines de scikit-learn con Logistic Regression o Naive Bayes), pero no se han encontrado en la informacion proporcionada modelos concretos comparables con especificaciones verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Abdullah1Hizam/arabic-spam-phishing-detector | no disponible (modelo clasico) | no aplica | no disponible | Repo HF sin pesos publicados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0.0 GB y no incluye los pesos del modelo; es necesario ejecutar el notebook del autor para regenerar el bundle `.joblib`.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- El rendimiento real depende del dataset de entrenamiento; si se usa el conjunto sintetico generado automaticamente, la generalizacion a mensajes reales puede ser limitada.
- Al ser un clasificador TF-IDF mas caracteristicas manuales, es sensible a variaciones de vocabulario, dialectos arabes y errores ortograficos no cubiertos en el entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques de evasion (por ejemplo, ofuscacion de enlaces o sustitucion de caracteres).
- Riesgo de falsos positivos en mensajes legitimos que contengan enlaces, cifras o palabras de urgencia en contextos benignos.
- No apto para tareas generativas, razonamiento ni comprension profunda del texto; solo devuelve una etiqueta binaria.
- No se han publicado cifras de benchmarks, por lo que no es posible validar su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-spam-phishing-detector
