# budijuarto/airi-cloud-chat-qwen2-5-0-5b-onnx

## Resumen

AIRI Cloud Chat · Qwen2.5-0.5B-Instruct es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct de Alibaba, desarrollado por el usuario budijuarto para el proyecto AIRI. El modelo está especializado en generar respuestas de chat educativo sobre servicios en la nube, concretamente sobre computación en la nube, IaaS, PaaS y elasticidad de la nube. Se trata de un modelo muy pequeno (0,5 mil millones de parametros) entrenado con LoRA sobre el checkpoint base y exportado a formato ONNX para su ejecucion en el navegador mediante Transformers.js.

La relevancia de este modelo reside en su enfoque de despliegue: al estar en formato ONNX con cache de clave/valor, puede ejecutarse integramente en el navegador del usuario a traves de un Web Worker, sin necesidad de servidor de inferencia. AIRI lo utiliza en produccion en Vercel y Hugging Face Spaces, con la posibilidad de que el navegador cachee los archivos publicos del modelo.

El entrenamiento se realizo sobre un conjunto de 72 preguntas sinteticas en indonesio sobre servicios en la nube, con seis epocas sobre una GPU Tesla T4 en Google Colab. El modelo esta pensado para un dominio muy acotado y un unico idioma (indonesio), por lo que su utilidad fuera de ese contexto educativo es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX con cache KV |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, aunque no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo contiene el grafo ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo con cache KV) + tokenizer para Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. Sobre ese checkpoint se aplico un ajuste fino con LoRA durante seis epocas en una Tesla T4 en Google Colab. El adaptador LoRA se fusiono (merge) con el checkpoint base antes de exportar el grafo a ONNX, de modo que el repositorio contiene un unico modelo consolidado con cache de clave/valor para inferencia autorregresiva eficiente en el navegador.

El conjunto de entrenamiento consta de 72 preguntas sinteticas en indonesio sobre servicios en la nube. Cuatro preguntas separadas verifican conceptos de computacion en la nube, IaaS y PaaS, y elasticidad. La loss reportada es la de entrenamiento, no de validacion, y la evaluacion es muy reducida (limitada a esos prompts de aula). No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre el dataset sintetico. La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado: exportacion ONNX con cache KV y tokenizer listos para Transformers.js, lo que permite inferencia en el navegador.

## Capacidades

- Generacion de texto conversacional en indonesio sobre tematicas de computacion en la nube.
- Respuestas educativas sobre IaaS, PaaS y elasticidad de la nube.
- Ejecucion en navegador mediante Transformers.js y ONNX Runtime Web (Web Worker).
- Inferencia con cache de clave/valor para generacion autorregresiva.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del indonesio.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Asistente educativo en el aula sobre servicios cloud: el modelo responde preguntas de estudiantes sobre IaaS, PaaS y elasticidad directamente en el navegador, sin backend, lo que simplifica el despliegue en entornos escolares con conectividad limitada.
- Demo interactiva en Hugging Face Spaces: al ejecutarse en el navegador via Transformers.js, permite mostrar un chatbot funcional sin coste de GPU en servidor, adecuado para prototipos y demostraciones.
- Chat de soporte acotado en aplicaciones web: puede integrarse como widget de ayuda en una pagina sobre servicios cloud, respondiendo a preguntas frecuentes del dominio entrenado.
- Material de formacion autoguiado: el modelo puede generar explicaciones breves sobre conceptos cloud para modulos de e-learning, con la ventaja de funcionar offline una vez cacheado.
- Prueba de concepto de inferencia en el borde (edge): sirve como referencia tecnica para desarrolladores que quieran evaluar el rendimiento de un LLM de 0,5B en ONNX dentro del navegador.
- Base para nuevos ajustes de dominio: al estar bajo Apache 2.0 y con el notebook de entrenamiento publicado, puede reutilizarse como punto de partida para fine-tunes en otros dominios educativos.
- Prototipado rapido de asistentes en indonesio: para equipos que necesiten un chatbot minimo en ese idioma sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la loss de entrenamiento y una evaluacion cualitativa sobre cuatro prompts de aula; no se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,5B en ONNX, el grafo ocupa aproximadamente 0,6 GB en el repositorio; la inferencia en navegador depende de la memoria del dispositivo, no de VRAM de GPU dedicada.
- GPU recomendadas: no requiere GPU dedicada para el despliegue objetivo (navegador). Para entrenamiento o inferencia en servidor, una Tesla T4 fue suficiente para el fine-tune; cualquier GPU consumer moderna puede ejecutarlo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de memoria si se ejecuta via ONNX Runtime o llama.cpp con una conversion adecuada; el despliegue previsto es en CPU/navegador.
- Opciones de despliegue: Transformers.js (objetivo principal), ONNX Runtime Web; para servidor seria necesaria una conversion a otro runtime (no incluida en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| AIRI Cloud Chat Qwen2.5-0.5B (este) | 0,5B | no disponible | indonesio | Apache 2.0 | ONNX / Transformers.js |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | hasta 32 768 tokens (segun documentacion del base) | multilingue | Apache 2.0 | safetensors, GGUF, ONNX |
| SmolLM2-360M-Instruct | 0,36B | 8 192 tokens (segun documentacion del modelo) | ingles principalmente | Apache 2.0 | safetensors, GGUF, ONNX |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 tokens (segun documentacion del modelo) | ingles | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a modelos de la misma categoria (menos de 1,5B parametros). Este modelo se distingue por su especializacion en indonesio y su empaquetado ONNX para navegador; el resto de alternativas son modelos generalistas. No se dispone de datos de rendimiento comparativo para este fine-tune.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con 72 preguntas sinteticas sobre servicios cloud; fuera de ese ambito las respuestas pueden ser irrelevantes o incorrectas.
- Idioma unico: solo indonesio; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion elevado: al ser un modelo de 0,5B con un dataset minimo, es probable que invente detalles tecnicos sobre IaaS, PaaS o precios de servicios cloud.
- Evaluacion insuficiente: la loss reportada es de entrenamiento y la evaluacion cubre solo cuatro prompts; no hay validacion independiente.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5 y de un dataset sintetico, puede heredar sesgos del modelo base y del generador de datos.
- Limitaciones de contexto: no se especifica la ventana efectiva tras el fine-tune; el modelo base soporta contextos largos, pero el ajuste no garantiza su uso correcto.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; el aviso de licencia upstream se conserva en el repositorio.
- Produccion: no recomendado para uso general sin validacion adicional; su proposito es educativo y de demostracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/budijuarto/airi-cloud-chat-qwen2-5-0-5b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Notebook de entrenamiento y proyecto AIRI: https://github.com/SeedFlora/airi-cloud-services/blob/main/docs/airi-cloud-chat-colab.ipynb
- NIST SP 800-145 (referencia de contenido): https://csrc.nist.gov/pubs/sp/800/145/final
- Microsoft Learn, responsabilidad compartida: https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility
- Documentacion de AWS Lambda: https://docs.aws.amazon.com/lambda/latest/dg/welcome.html
