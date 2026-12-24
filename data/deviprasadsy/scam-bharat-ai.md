# DeviprasadSY/Scam-bharat-ai

## Resumen

ScamShield Bharat AI (repositorio `DeviprasadSY/Scam-bharat-ai`) es un clasificador de mensajes sospechosos orientado a la deteccion de phishing, fraude UPI, ofertas de empleo falsas y esquemas de inversion. No es un modelo de lenguaje generativo ni un chatbot: es un modelo de machine learning clasico basado en un clasificador Naive Bayes multinomial sobre n-gramas de caracteres, entrenado localmente y sin dependencias de APIs externas de IA. El autor lo publica bajo licencia MIT junto con el codigo de entrenamiento, un CLI y una aplicacion Streamlit.

El proyecto incluye un conjunto semilla de 60 ejemplos sinteticos en ingles, hindi, kannada y hinglish, un detector opcional de spam SMS en ingles y un modelo binario de scam/legitimo entrenable a partir de CSV externos. El modelo destaca por su enfoque de privacidad: todo el procesamiento ocurre en local usando solo la biblioteca estandar de Python, lo que evita enviar mensajes potencialmente sensibles a servicios de terceros.

Es relevante ahora por la proliferacion de fraudes financieros multilingues en la India (UPI, SMS, mensajes en alfabetos latin, devanagari y kannada) y porque demuestra que modelos ligeros, entrenables y desplegables sin GPU pueden cubrir tareas de filtrado de seguridad con coste practicamente nulo. Su principal caveat es que el dataset semilla es sintetico y las metricas presentadas no constituyen evidencia de rendimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres Unicode |
| Parametros totales | No disponible (modelo estadistico, no neuronal; pesos guardados en JSON) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (clasificador por documento completo, sin ventana de contexto definida) |
| Tipos de cuantizacion | No disponible (formato JSON con pesos del clasificador; no aplica cuantizacion) |
| Idiomas soportados | Ingles, hindi, kannada y hinglish (segun la model card) |
| Licencia | MIT |
| Formato de pesos | JSON (`artifacts/scamshield.model.json`, `artifacts/binary_scam.model.json`, `artifacts/sms_spam.model.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial sobre n-gramas de caracteres. Aprende patrones de caracteres Unicode tanto en alfabeto latino como en escritura kannada y devanagari, lo que le permite tolerar cierta variacion ortografica y cambios de idioma (code-switching) en el mismo mensaje. No hay red neuronal, tokenizador basado en subpalabras ni vectores de embedding: la inferencia consiste en aplicar las probabilidades del clasificador a los n-gramas de caracteres extraidos del mensaje.

El entrenamiento se realiza con el comando `python -m scamshield.cli train` y puede combinar varios CSV. El conjunto semilla incluido tiene 60 ejemplos sinteticos escritos a mano (no son mensajes reales de victimas). Con los CSV aportados por el autor, el entrenamiento binario uso 22.152 mensajes deduplicados; se eliminan duplicados antes de entrenar y se mantienen conjuntos de test separados (los splits `test.csv` y `test` de ScamBharat nunca se incorporan al entrenamiento). El proyecto tambien incorpora un detector opcional de spam SMS en ingles entrenado desde un `spam.csv`, independiente del clasificador multilingue, que se omite cuando el mensaje contiene alfabetos no latinos.

## Capacidades

- Clasificacion de mensajes en categorias de fraude: phishing, pago UPI fraudulento, ofertas de empleo falsas e inversion falsa.
- Deteccion binaria scam/legitimo mediante el modelo `binary_scam.model.json`.
- Detector adicional de spam SMS generico en ingles (`sms_spam.model.json`), separado de la clasificacion de fraude para no etiquetar spam generico como phishing.
- Manejo de variacion ortografica y code-switching indi (hinglish) gracias a los n-gramas de caracteres.
- Soporte de escrituras latin, devanagari y kannada.
- Explicabilidad ligera: la model card menciona pistas de patrones explicativas y recomendaciones de seguridad especificas por clase.
- No es un chatbot: no genera texto libre ni mantiene conversacion.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Filtrado de mensajes sospechosos en banca digital: el clasificador puede analizar el texto de SMS o notificaciones y asignar una categoria de fraude junto con una recomendacion de seguridad, todo en local para no enviar contenido sensible a servicios externos.
- Analisis previo en aplicaciones de mensajeria (WhatsApp, SMS): integrable como paso de preprocesado con dos clases (scam/legitimo) para marcar mensajes antes de mostrar un aviso al usuario.
- Teleoperadores y soporte en India: con soporte de ingles, hindi, kannada y hinglish, permite triaje de mensajes reportados por clientes que escriben en su idioma y alfabeto habitual.
- Prototipado y evaluacion de seguridad sin GPU: al usar solo la biblioteca estandar de Python, el modelo se ejecuta en cualquier entorno, incluidos portatiles, lo que facilita pruebas de concepto de filtrado antiphishing.
- Analisis por lotes en pipelines de investigacion: el CLI permite procesar colecciones de mensajes y comparar contra una linea base de reglas por palabras clave, con metricas de precision/recall/F1 por clase.
- Demostracion interactiva con Streamlit: la aplicacion `app.py` permite a analistas y equipos de fraude probar mensajes en un panel local sin telemetria ni llamadas a APIs externas.
- Formacion de modelos propios: un equipo puede entrenar el clasificador binario con sus propios CSV de fraude y evaluar sobre un split reservado para generar metricas antes de un despliegue.

## Benchmarks y rendimiento

La model card reporta resultados del modelo binario entrenado con los CSV aportados por el autor:

| Conjunto | Tamano | Accuracy | Precision scam | Recall scam | F1 macro |
|---|---|---|---|---|---|
| `test.csv` externo | 600 mensajes | 91,17 % | 92,82 % | 92,56 % | 90,77 % |
| Split de validacion ScamBharat | 1.235 mensajes | 82,11 % | 82,46 % | no disponible | no disponible |
| Split de test ScamBharat | 3.214 mensajes | 98,23 % | 97,20 % | 100 % | 98,11 % |

El modelo suministrado `scam_bharat_model.json` se evaluo por separado y obtuvo 81,38 % de accuracy en validacion frente al 82,11 % del modelo entrenado con los mensajes de Adaption. El autor advierte explicitamente de que las metricas del test de ScamBharat no deben interpretarse como garantia de rendimiento en el mundo real. El test held-out del conjunto semilla contiene un ejemplo por idioma y clase, por lo que sus metricas son solo una prueba de humo no estadisticamente fiable. No se han publicado benchmarks comparables con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un clasificador Naive Bayes almacenado en JSON y se ejecuta en CPU.
- GPU: no requiere GPU. Funciona en cualquier CPU capaz de ejecutar Python.
- Cabe en cualquier portatil o incluso en entornos de servidor muy limitados; el unico requisito adicional es Streamlit para la interfaz web (`python -m pip install -r requirements.txt`).
- Opciones de despliegue: CLI (`python -m scamshield.cli`), aplicacion Streamlit local (`python -m streamlit run app.py --server.address 127.0.0.1`), ejecucion directa de `app.py` en VS Code con apertura automatica del navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se han publicado cifras. Al tratarse de un clasificador de n-gramas, la inferencia es sensiblemente mas rapida que la de un modelo neuronal, pero no hay mediciones en la informacion disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni resultados de referencias externas. Como referencia interna, el proyecto mantiene dos versiones del modelo binario: la entrenada con mensajes de Adaption (82,11 % de accuracy en validacion) y la suministrada `scam_bharat_model.json` (81,38 %), con resultados muy cercanos en el test externo y sin evidencia de superioridad general de ninguna de las dos.

## Limitaciones y advertencias

- El conjunto semilla de 60 ejemplos es sintetico y escrito a mano; no es un corpus representativo ni evidencia de precision real.
- El test held-out del conjunto semilla tiene un solo ejemplo por idioma y clase; las metricas son una prueba de humo, no una estimacion fiable.
- Los resultados de los CSV externos (ScamBharat, `test.csv`) pueden proceder de datos sinteticos o de una distribucion especifica; el 98,23 % en el test de ScamBharat no es una garantia de rendimiento real.
- El detector de spam SMS esta disenado para SMS mayoritariamente en ingles y se omite cuando detecta alfabetos no latinos; ademas, "ham" significa "no etiquetado como spam", no prueba de que el mensaje sea seguro.
- El detector de spam puede sufrir fuga de datos si el corpus contiene duplicados; el autor advierte de que su puntuacion proviene de un holdout estratificado del mismo corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente con mensajes fuera de la distribucion de los datos.
- Sesgos: dependen totalmente del corpus de entrenamiento; no se ha documentado una evaluacion de sesgos por idioma, dialecto o region.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el autor recomienda ampliar y revisar el dataset con ejemplos reales, consentidos y anonimizados antes de desplegar en produccion.
- Privacidad: aunque el modelo local no envia datos a APIs externas, el autor advierte de no enviar mensajes sensibles a servicios externos sin consentimiento explicito y garantias adecuadas.

## Enlaces

- Hugging Face: https://huggingface.co/DeviprasadSY/Scam-bharat-ai
- Demo en Streamlit: https://scam-bharat-ai-wmau3ottubxkserfttuu43.streamlit.app/
- No se han encontrado otros enlaces (papers, blogs, repositorios) en la informacion disponible.
