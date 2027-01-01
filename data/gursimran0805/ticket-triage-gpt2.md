# gursimran0805/ticket-triage-gpt2

## Resumen

Ticket triage es un clasificador de intenciones para mensajes bancarios en inglés, obtenido mediante un ajuste fino de GPT-2 (124 millones de parámetros) sobre las 77 categorías del conjunto de datos Banking77. Lo publica el usuario gursimran0805 bajo licencia MIT, distribuido como un único archivo ONNX de 94 MB cuantizado, con el objetivo de ejecutarse directamente en un navegador mediante `onnxruntime-web`.

El modelo resuelve un problema operativo concreto: enrutar automáticamente los mensajes entrantes de una bandeja de soporte bancario y derivar a un agente humano los casos con confianza baja. Con un umbral de confianza de 0,6022 fijado a priori sobre 1.000 mensajes separados, el sistema deja sin atender manualmente el 94,5 % de los mensajes y mantiene un 95,6 % de precisión en los que gestiona solo, frente al 90,4 % de F1 y 9,4 % de derivaciones de una línea base TF-IDF con regresión logística.

Es relevante ahora porque demuestra que un transformer pequeño cuantizado a 4 bits puede ejecutar clasificación de texto en cliente (navegador), sin servidor, con 93,0 % de exactitud y 93,0 % de F1 macro sobre las 3.080 frases de test de Banking77, reduciendo el coste de inferencia y los problemas de privacidad asociados al envío de mensajes bancarios a un backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decodificador causal) adaptado como clasificador de secuencia; el token de última posición se mapea a 77 logits |
| Parametros totales | 124 millones (base: GPT-2 124M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto generativo; el campo `maxTokens` del archivo `triage.json` define la entrada maxima practica (valor no publicado en la ficha) |
| Tipos de cuantizacion | Peso 4 bits con una escala por cada 32 (mayoria de pesos) y tabla de embeddings 8 bits con una escala por palabra; ONNX QInt8/UInt8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`classifier.onnx`, 94 MB); metadatos en `triage.json` |

## Arquitectura y entrenamiento

El modelo parte de `openai-community/gpt2` (124M). Sobre esa pila de bloques transformer con atención causal se sustituye la cabeza de lenguaje por una cabeza de clasificación que toma el logit de la última posición y produce 77 salidas correspondientes a las intenciones de Banking77. El ajuste fino se realizó sobre `PolyAI/banking77` (Casanueva et al., "Efficient Intent Detection with Dual Sentence Encoders", 2020, conjunto CC BY 4.0). La model card no documenta número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO, por lo que esos extremos quedan como no disponibles.

En la inferencia, la salida bruta de logits se reescala con una temperatura almacenada en `triage.json` y se normaliza con softmax. Si la probabilidad máxima cae por debajo del umbral 0,6022 (seleccionado sobre 1.000 mensajes separados antes de evaluar), el mensaje se deriva a un humano. El entrenamiento se ejecutó con una única semilla y la evaluación se hizo una sola vez sobre las 3.080 frases de test de Banking77 con el archivo ONNX final.

La cuantizaciación es heterogénea: los pesos de los bloques transformer se almacenan en 4 bits con una escala por bloque de 32 elementos, mientras que la tabla de embeddings de tokens se mantiene en 8 bits con una escala por token, preservando vocabulario y mapeo de entrada. El resultado es un archivo de 94 MB apto para el tamaño estándar de descarga inicial de una aplicación web.

## Capacidades

- Clasificación de intención en español no aplica: el modelo clasifica mensajes bancarios en inglés en una de las 77 categorías de Banking77.
- Devuelve una distribución de probabilidad sobre las 77 categorías, reescalada con temperatura, útil para decidir el enrutado o la derivación.
- Umbral de confianza configurable para derivar a un humano (por defecto 0,6022).
- Ejecución en navegador vía `onnxruntime-web`, con tokenización mediante la librería `tokenizers` de Hugging Face usando el vocabulario de GPT-2.
- No es un modelo generativo: no produce texto libre ni razonamiento de múltiples pasos.
- No dispone de tool calling, function calling, soporte de agentes ni modo thinking.
- No soporta visión ni audio.
- Capacidades multilingües: limitadas al inglés.
- Requiere que cada mensaje se preprocese como una única línea, sustituyendo saltos de línea por espacios, tal y como se construyó el conjunto de entrenamiento.

## Casos de uso

- Enrutado de bandeja de entrada bancaria: el modelo clasifica cada mensaje en una de las 77 categorías y, si la confianza supera 0,6022, lo asigna directamente al equipo correspondiente; los mensajes por debajo del umbral se derivan a un operador. En la model card, el 94,5 % de los mensajes se resuelven sin intervención humana.
- Widget de soporte en la página web del banco: al ejecutarse como archivo ONNX de 94 MB con `onnxruntime-web`, el modelo puede clasificar el mensaje en el propio navegador del cliente sin enviar el texto a un servidor, lo que evita salida de datos sensibles y reduce costes de backend.
- Triaje previo en correos electronicos de asistencia: el modelo transforma asuntos o primeras líneas en etiquetas de intención que alimentan reglas de enrutado de un sistema de tickets; su rendimiento de 95,6 % de precisión en las derivaciones no enviadas a humano lo hace apto para preasignación.
- Clasificación de formularios y chats de contacto: se puede integrar antes de un systema de gestión de reclamaciones para etiquetar reclamaciones por motivo (tarjeta retenida, transferencia rechazada, cargo duplicado, etc.) y priorizar colas.
- Filtrado de mensajes fuera de dominio: el modelo siempre asigna una de las 77 categorías, por lo que no sirve como detector robusto de spam; solo el umbral de confianza puede usarse como señal de rechazo, aunque en la propia ficha se advierte que de 40 mensajes fuera de dominio 2 fueron mal enrutados.
- Análisis de volumen y tendencias: al clasificar lotes históricos de mensajes es posible agregar las categorías para cuantificar la evolución de intenciones por período sin usar un servicio de inferencia en la nube.
- Evaluación comparativa interna: el propio autor publica la línea base TF-IDF con regresión logística (90,4 % de F1, 9,4 % de derivaciones) frente a este modelo (93,0 % de F1, 5,5 % de derivaciones), lo que sirve como referencia para decidir si merece la pena sustituir un clasificador clásico.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos una única vez sobre las 3.080 frases de test de Banking77 con el archivo ONNX final.

| Metrica | Baseline (TF-IDF + regresion logistica) | Este modelo |
|---|---|---|
| Accuracy | 90,4 % | 93,0 % |
| Macro F1 | 90,4 % | 93,0 % |
| Mensajes derivados a humano | 9,4 % | 5,5 % |
| Precision en mensajes gestionados solos | 95,3 % | 95,6 % |

Se indica además que la categoría más difícil es `declined_transfer`, con un 73 % de reconocimiento de los mensajes. No se han publicado el resto de resultados por categoría ni métricas de referencia frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo es de 94 MB cuantizado, insuficiente para agotar la VRAM de cualquier GPU moderna; el uso en memoria en ejecución rondaría unos pocos cientos de MB, aunque no se publican cifras exactas.
- GPU recomendadas: cualquier GPU con unos pocos GB de VRAM, incluidas las integradas; para ejecución en servidor, una T4 o L4 sobran. Una RTX 4090, A100 o H100 no aportan ventaja significativa frente a una GPU de gama media por el reducido tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier tarjeta de gama media y baja (GTX 1050 en adelante) y también en CPU.
- Opciones de despliegue: `onnxruntime-web` para navegador (uso principal previsto), `onnxruntime` en Python para servidor y CPU, y formas habituales sobre ONNX como ONNX Runtime Server o Triton con backend ONNX. No se documentan integraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que se ejecuta en un navegador pero no publica tiempos de respuesta.
- Tokenización: requiere el vocabulario de GPT-2 mediante `tokenizers`; el archivo `triage.json` entrega `maxTokens`, temperatura, umbral y lista de etiquetas, además del SHA-256 del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ticket-triage-gpt2 | 124 M | definido por `maxTokens` | 93,0 % accuracy y 93,0 % F1 macro; 5,5 % derivaciones | MIT | ONNX en Hugging Face |
| Baseline TF-IDF + regresion logistica | No aplica | no aplica | 90,4 % accuracy y 90,4 % F1 macro; 9,4 % derivaciones | No disponible | No disponible como artefacto, solo referencia |
| GPT-2 base (`openai-community/gpt2`) | 124 M | 1024 tokens nominales | No evaluado en Banking77 en la informacion disponible | MIT | Hugging Face |
| Otros clasificadores publicados sobre Banking77 (BERT, USE, dual se encoders) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Solo está entrenado en inglés y para mensajes bancarios. Ante entradas en otro idioma o fuera del dominio bancario no dispone de mecanismo de rechazo fiable: siempre asigna una de las 77 categorías.
- En la prueba con 40 mensajes fuera de dominio, 2 fueron enrutados de forma incorrecta.
- Confusión entre categorías semejantes: la categoría más difícil es `declined_transfer`, con un 73 % de reconocimiento.
- El umbral de derivación (0,6022) se fijó sobre 1.000 mensajes separados y está calibrado para Banking77; su aplicación a la cola real de una empresa exige recalibrar sobre los mensajes de esa empresa antes de usarlo en producción.
- El entrenamiento se realizó una sola vez con una única semilla y la evaluación sobre un único conjunto de test; no se publican intervalos de confianza ni evaluaciones repetidas.
- Al ser un modelo derivado de GPT-2 con 124M y cuantizado a 4 bits la clasificación podría verse afectada en casos límite; no deacuerda documentación sobre el impacto de la cuantizaciación en F1.
- El preprocesado obliga a convertir cada mensaje en una única línea; mensajes muy largos quedan truncados al valor `maxTokens` de `triage.json`, cuyo valor no se detalla en la ficha.
- La licencia MIT permite uso comercial; sin embargo, los pesos base provienen de GPT-2 (MIT) y los datos de entrenamiento de Banking77 (CC BY 4.0), por lo que cualquier uso de los datos de entrenamiento debe respetar la atribución a PolyAI y Casanueva et al. (2020).
- El autor recomienda expresamente no usar el modelo con clientes reales sin probarlo primero con los mensajes de esos clientes.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir una etiqueta incorrecta con alta confianza en mensajes ambiguos o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gursimran0805/ticket-triage-gpt2
- Demo web: https://ticket-triage-app.pages.dev
- Repositorio con código, método y resultados completos: https://github.com/gursimran0880/ticket-triage
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- Conjunto de datos Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de referencia de Banking77: Casanueva et al., "Efficient Intent Detection with Dual Sentence Encoders" (2020)
