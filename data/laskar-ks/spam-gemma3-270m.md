# laskar-ks/spam-gemma3-270m

## Resumen

`laskar-ks/spam-gemma3-270m` es un ajuste fino (fine-tune) del modelo `google/gemma-3-270m-it` de Google, especializado en clasificacion de mensajes cortos (SMS y chat) como spam o ham, con una categorizacion adicional del tipo de spam. Lo publica el usuario independiente `laskar-ks` en Hugging Face y esta disenado para un caso de uso muy acotado: filtrar mensajes en ingles e indonesio y devolver una etiqueta junto a una categoria (`scam`, `phishing`, `promo`, `gambling`, `loan`, `none`).

El modelo parte de la arquitectura Gemma 3 en su variante de 270 millones de parametros, lo que lo situa en la gama ultra-ligera: el repositorio ocupa 0,6 GB y los pesos completos suman 268.098.176 parametros. Su interes practico radica en que puede ejecutarse en hardware muy modesto (incluso CPU) mediante el archivo GGUF incluido (`spam-q8_0.gguf`) y en que el autor documenta un umbral de decision calibrado (0,78) y un contrato de backend (`spam_spec.json`) para integrarlo en un servidor `llama-server --jinja`.

La relevancia es limitada pero concreta: es un ejemplo de especializacion de un modelo pequeno de proposito general para una tarea de clasificacion binaria con categorias, con metricas publicadas sobre un conjunto de prueba de 1373 mensajes y un conjunto adicional de 28 mensajes. No hay descargas ni "likes" registrados en el momento de la consulta, lo que indica un modelo recien publicado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only), variante `gemma3_text` de 270M |
| Parametros totales | 268.098.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (`spam-q8_0.gguf`); pesos en safetensors |
| Idiomas soportados | en, id (ingles e indonesio) |
| Licencia | Gemma (Gemma Terms of Use + Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `google/gemma-3-270m-it`, la variante mas pequena de la familia Gemma 3 de Google, con arquitectura transformer decoder-only y 268 millones de parametros. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO adicionales; la informacion disponible solo indica que se parte de la version instruct (`-it`) y que la tarea objetivo es la clasificacion de mensajes cortos.

La innovacion practica del ajuste no esta en la arquitectura sino en la interfaz de salida: el modelo devuelve una unica linea con el formato `<label> | <category>`, donde `label` es `spam` o `ham` y `category` es una de `scam`, `phishing`, `promo`, `gambling`, `loan` o `none`. La probabilidad de spam se calcula comparando la probabilidad del primer token `spam` frente a `ham`, con un umbral recomendado de 0,78. El repositorio incluye `spam_spec.json` (system prompt, formato y umbral como contrato de backend) y `spam_data.py` (formato de prompt, parser de respuesta y generador de datos), lo que facilita reproducir el pipeline de inferencia.

## Capacidades

- Clasificacion binaria de mensajes cortos en spam o ham.
- Categorizacion del tipo de spam en seis clases: `scam`, `phishing`, `promo`, `gambling`, `loan` y `none`.
- Salida estructurada de una linea con formato `<label> | <category>`, facil de parsear.
- Soporte multilingue limitado a ingles e indonesio.
- Inferencia via `llama-server --jinja` con el archivo GGUF Q8_0 incluido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Filtrado de SMS en pasarelas de mensajeria: el modelo clasifica cada mensaje entrante como spam o ham y asigna una categoria, permitiendo enrutar automaticamente los mensajes sospechosos a una cola de revision o a una carpeta de spam.
- Moderacion de chats de atencion al cliente: al procesar mensajes de usuarios en ingles o indonesio, el modelo puede marcar intentos de phishing o promociones no solicitadas antes de que lleguen a un agente humano.
- Deteccion de campanas de prestamos y apuestas: la categorizacion especifica (`loan`, `gambling`) permite construir reglas de negocio o alertas para operadores de telecomunicaciones y plataformas de mensajeria.
- Clasificacion previa en pipelines de analitica: el modelo actua como primer filtro barato (270M parametros, Q8_0) antes de enviar solo los mensajes relevantes a modelos mayores o a sistemas de revision manual.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPU de gama baja, es adecuado para filtrado en el borde (edge) o en servidores sin acelerador dedicado.
- Generacion de datos etiquetados: el script `spam_data.py` incluido permite generar y formatear datos de entrenamiento o evaluacion para reentrenar o ampliar el clasificador.

## Benchmarks y rendimiento

| Conjunto | n | Umbral | Exactitud | Precision | Recall |
|---|---|---|---|---|---|
| UJI (todos) | 1373 | 0,78 | 98,3 % | 99,7 % | 94,4 % |
| GAME | 28 | 0,78 | 85,7 % | 100,0 % | 71,4 % |

Los datos provienen de la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q8_0 (el archivo GGUF del repositorio forma parte de un repo de 0,6 GB); en FP16 los pesos de 268M parametros ocupan aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 270M parametros.
- Cabe en GPU consumer y tambien en CPU: al ser un modelo de 270M parametros, la inferencia en CPU es viable para clasificacion de mensajes individuales.
- Opciones de despliegue: `llama-server --jinja` con el GGUF incluido (documentado por el autor); tambien es compatible con llama.cpp, Ollama y, en general, con cualquier runtime que cargue GGUF o safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laskar-ks/spam-gemma3-270m | 268M | no disponible | Clasificacion spam (en, id) | Gemma | Hugging Face |
| google/gemma-3-270m-it | 270M | no disponible | Modelo base instruct generalista | Gemma | Hugging Face |
| Modelos de clasificacion tipo BERT pequenos (p. ej. distilbert-base) | ~66M-110M | 512 tokens tipicos | Clasificacion de texto generica | Apache 2.0 / MIT segun variante | Hugging Face |

La comparativa se limita a la familia Gemma 3 y a clasificadores BERT pequenos por falta de datos detallados de alternativas especificas de deteccion de spam en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tune sobre Gemma 3 hereda los sesgos del modelo base.
- Riesgo de alucinacion: bajo en la tarea de clasificacion, pero el formato de salida `<label> | <category>` depende de que el modelo respete la plantilla; se recomienda usar el parser incluido en `spam_data.py`.
- Limitaciones de contexto o idioma: solo se declaran ingles e indonesio; el rendimiento en otros idiomas no esta evaluado. La longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia Gemma impone los Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial esta permitido bajo esas condiciones, pero requiere cumplir las restricciones de uso prohibido.
- Caveats para produccion: el conjunto de evaluacion GAME tiene solo 28 mensajes y un recall del 71,4 %, lo que indica que el modelo puede dejar pasar spam; el umbral de 0,78 esta calibrado para ese conjunto y conviene revalidarlo con datos propios. El modelo tiene 0 descargas y 0 likes, sin validacion comunitaria.
- El modelo esta especializado en una unica tarea; no debe usarse como modelo generalista de conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/laskar-ks/spam-gemma3-270m
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
