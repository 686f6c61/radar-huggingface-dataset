# Jasleen05/my-local-chatbot

## Resumen

Jasleen05/my-local-chatbot es un modelo de generacion de texto en ingles obtenido por ajuste fino (instruction tuning) de DistilGPT2 sobre el conjunto de datos Stanford Alpaca. Lo publica la autora Jasleen05 (Jasleen Kaur Matharoo) en julio de 2025 y lo ha actualizado en diciembre de 2026. Su proposito es servir de motor para un chatbot que funciona integramente en local, sin conexion a internet, con un backend Flask y un frontend HTML/CSS/JavaScript sencillo.

El modelo hereda la arquitectura GPT-2 destilada de DistilGPT2, un transformer causal de 82 millones de parametros con una ventana de contexto de 1024 tokens, y anade la capacidad de seguir instrucciones al estilo Alpaca. Es relevante como ejemplo reproducible de pipeline completo de ajuste fino y despliegue offline sobre hardware muy modesto, no como alternativa competitiva a modelos actuales de instrucciones.

El repositorio ocupa 2,0 GB, incluye pesos en formato safetensors y se distribuye bajo licencia Apache 2.0. Las etiquetas del repositorio indican compatibilidad con endpoints de Hugging Face y el pipeline text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GPT-2 destilado, DistilGPT2) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base DistilGPT2 tiene 82 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base DistilGPT2 admite 1024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de distilbert/distilgpt2, un transformer causal decoder-only destilado de GPT-2. Sobre esa base se aplica un ajuste fino supervisado con el conjunto Stanford Alpaca (tatsu-lab/alpaca), que contiene instrucciones y respuestas en formato de prompt "Human/Assistant". La model card describe un flujo con scripts train.py, preprocess.py y download.py, y menciona que el entrenamiento genera un directorio temporal con los pesos ajustados.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset filtrado, hiperparametros, ni si se aplicaron tecnicas de RLHF o DPO. El tag "instruction-tuning" y la referencia al dataset Alpaca son los unicos datos sobre el procedimiento. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto autoregresiva condicionada por un prompt.
- Seguimiento basico de instrucciones derivado del ajuste fino sobre Stanford Alpaca.
- Conversacion de un solo turno con formato Human/Assistant; el historial se persiste en SQLite en la aplicacion, no en el modelo.
- Inferencia local sin acceso a internet una vez descargado el modelo.
- Ejecucion en CPU con respaldo CUDA cuando hay GPU disponible.
- Ajuste adicional o sustitucion por otro modelo compatible con Transformers modificando train.py.
- No se declara soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se declara capacidad multilingue fuera del ingles.
- No se declara modo de pensamiento, vision ni audio.

## Casos de uso

- Chatbot local de demostracion: el repositorio incluye una aplicacion Flask completa (app.py, templates/index.html, static/styles.css y script.js) que sirve un chat web en http://localhost:5005, con historial almacenado en chat_history.db. Sirve para validar un pipeline de extremo a extremo en un entorno sin red.
- Despliegue en entornos aislados o air-gapped: al no requerir internet tras la instalacion, es adecuado para pruebas internas en laboratorios, aulas o redes sin salida exterior donde solo se necesita un asistente generico muy ligero.
- Prototipado de pipelines de instruction tuning: los scripts train.py y preprocess.py permiten sustituir el modelo base o el dataset para experimentar con el formato de instrucciones antes de escalar a un modelo mayor.
- Ejercicio docente sobre ajuste fino y despliegue: el proyecto completo (dataset, entrenamiento, backend, frontend, base de datos) permite explicar cada etapa del ciclo de vida de un modelo pequeno sin depender de infraestructura externa.
- Generacion de respuestas cortas y plantillas: al estar entrenado con respuestas breves de Alpaca, puede emplearse para completar plantillas de texto o generar borradores cortos en tareas guiadas.
- Base para comparativas de cuantizacion: su tamano pequeno lo hace idoneo para medir latencia y calidad con distintas precisiones en CPU y en GPU consumer, siempre que se generen conversiones GGUF con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K ni ninguna otra evaluacion cuantitativa, y solo muestra un ejemplo cualitativo de prompt ("What is the capital of France?" con respuesta "The capital of France is Paris.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el tamano del modelo base DistilGPT2 (82 millones de parametros) y los 2,0 GB del repositorio, la huella en memoria de los pesos es muy reducida, pero la informacion proporcionada no da cifras.
- GPU recomendadas: la model card indica que se recomienda CUDA por velocidad, sin especificar modelos concretos (A100, H100, RTX 4090 no son mencionadas).
- Cabe en GPU consumer: la documentacion afirma que funciona en CPU y que una GPU CUDA acelera las respuestas; no se enumeran modelos de GPU concretos.
- Opciones de despliegue: la documentacion del repositorio describe unicamente el uso con Transformers (PyTorch) y un servidor Flask. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Solo se indica cualitativamente que en CPU es mas lento y que CUDA es mas rapido.
- El repositorio esta etiquetado como endpoints_compatible, por lo que puede servirse con la infraestructura de endpoints de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jasleen05/my-local-chatbot | No disponible (base DistilGPT2) | No disponible | safetensors | Apache 2.0 | Hugging Face, 0 descargas, 1 like |
| DistilGPT2 (modelo base) | 82 millones (dato del modelo base citado) | 1024 tokens (dato del modelo base citado) | safetensors | Apache 2.0 | Hugging Face |
| GPT-2 | No disponible en la informacion proporcionada | No disponible | safetensors | No disponible en la informacion proporcionada | Hugging Face |

Los datos de rendimiento comparativo no estan disponibles: no hay benchmarks publicados para este modelo ni en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeno y con ajuste ligero: es esperable una calidad de instrucciones y de coherencia inferior a la de modelos instruct de mayor tamano; la informacion no incluye evaluaciones que lo cuantifiquen.
- Riesgo alto de alucinacion en preguntas factuales y en cadenas de varias peticiones, dado el tamano del modelo base y la naturaleza breve del dataset Alpaca.
- Ventana de contexto corta (segun el modelo base DistilGPT2, 1024 tokens): no soporta conversaciones largas ni documentacion extensa, y el historial de SQLite no amplia el contexto que ve el modelo.
- Solo ingles: la model card declara unicamente language: en y no hay datos de multilingue.
- No se documentan sesgos evaluados; al entrenar con Alpaca cabe esperar los sesgos del dataset y de GPT-2, sin mitigaciones descritas.
- Licencia Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; la autora no indica restricciones adicionales.
- Repositorio con 0 descargas y actualizacion reciente: no hay evidencia de uso en produccion ni de mantenimiento continuo.
- El repositorio de 2,0 GB es desproporcionadamente grande para un modelo de este tamano, lo que puede complicar la descarga y el despliegue; no se detalla el contenido.
- No hay soporte declarado de tool calling ni de uso como agente; no debe asumirse en integraciones.
- Estado de la informacion de la model card: la etiqueta del repositorio indica base_model:distilbert/distilgpt2 mientras que la descripcion menciona DistilGPT2; no se aportan detalles de hiperparametros ni de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Jasleen05/my-local-chatbot
- Dataset Stanford Alpaca: https://github.com/tatsu-lab/stanford_alpaca
- Demo (imagen alojada en uploads de Hugging Face): https://cdn-uploads.huggingface.co/production/uploads/686acf52adf0f81a9ece24c7/vqXOBxgQKlMwSMEiatZlK.png
- Modelo base distilbert/distilgpt2: https://huggingface.co/distilbert/distilgpt2
- Dataset tatsu-lab/alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
