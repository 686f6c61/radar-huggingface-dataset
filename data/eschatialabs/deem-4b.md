# eschatialabs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4B parametros especializado en clasificacion de texto, enrutamiento y toma de decisiones con probabilidades calibradas. Lo desarrolla Eschatia Labs, un laboratorio independiente sin animo de lucro de IA open source, y se distribuye bajo licencia Apache-2.0. El modelo parte de internlm/Intern-Decision-4B y se ha afinado sobre el conjunto de datos jevalt-data para producir salidas de tipo eleccion multiple, si/no y puntuaciones ordenadas, con soporte de absteccion mediante una opcion "unknown".

Su relevancia actual reside en el enfoque: en lugar de generar texto libre, Deem-4B emite probabilidades calibradas sobre opciones predefinidas, lo que lo hace apto para triaje de tickets, enrutamiento de correo, clasificacion de incidencias y otras tareas de decision donde la incertidumbre debe ser cuantificable. El autor reporta una precision del 94,7 % en decisiones en ingles retenidas y un Brier score de 0,091, frente al 84,7 % y 0,256 de Kev-4B, su comparador directo.

El modelo tiene 4.539.265.536 parametros (aproximadamente 4,5B) y se distribuye en safetensors de precision completa (9,4 GB de repositorio) y en builds GGUF, con un archivo Q4_K_M de 2,71 GB que consume 3,04 GB de RAM en contexto de 4k. Los idiomas declarados son ingles, turco y aleman, si bien la model card indica que las situaciones, preguntas y opciones deben redactarse en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base internlm/Intern-Decision-4B, familia qwen3_5 segun tags) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (los ejemplos usan contexto de 4k) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible; pesos completos en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | en, tr, de (las peticiones deben redactarse en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (precision completa) y GGUF |

## Arquitectura y entrenamiento

Deem-4B es un finetune de internlm/Intern-Decision-4B, un transformer decoder-only de aproximadamente 4,5B parametros. Los tags del repositorio lo asocian a la familia qwen3_5, aunque la model card no detalla la arquitectura interna mas alla del modelo base. El pipeline declarado en Hugging Face es text-classification, y el modelo se ha disenado para emitir tokens de decision en lugar de texto generativo libre, un formato que el backend de JevAlt preserva junto con la calibracion.

El entrenamiento se ha realizado sobre el dataset jevalt-data (mertkayacs/jevalt-data en la informacion de Hugging Face, eschatialabs/jevalt-data en la model card), orientado a decisiones con opciones y criterios. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es la integracion de calibracion y prediccion conforme: el servidor JevAlt lee las probabilidades de decision y carga la calibracion correspondiente, y el modelo admite absteccion explicita mediante la opcion "unknown". La model card reporta ademas un 14,0 % de "planted instruction flips" (frente al 36,0 % de Kev-4B), una metrica de robustez frente a instrucciones inyectadas en el texto de entrada.

## Capacidades

- Clasificacion de texto con opciones multiples y probabilidades por opcion (el ejemplo de widget asigna 0,947664 a "Billing" frente a 0,030092 a "Technical support").
- Preguntas de si/no y puntuaciones ordenadas sobre opciones.
- Absteccion: opcion "unknown" con `abstain: true` para casos sin informacion suficiente (ejemplo registrado: tipo de habitacion no disponible, 97,6 % de confianza en "unknown").
- Enrutamiento y triaje: asignacion de tickets, correos o incidencias a equipos o categorias.
- Modo de razonamiento opcional (`reasoning: "off"` o activado, con traza de razonamiento registrada).
- Robustez frente a instrucciones inyectadas en el texto de entrada (14,0 % de flips plantados).
- Capacidades multilingues declaradas para ingles, turco y aleman, aunque las peticiones deben escribirse en ingles.
- Integracion con API local compatible con endpoints (`/v1/systemone`), Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.
- No se declaran capacidades de vision, audio ni tool calling generico en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe la situacion del ticket y las opciones de equipo (Billing, Technical support, Sales, Account) y devuelve probabilidades calibradas; en el ejemplo registrado asigna 94,8 % a Billing para un cargo duplicado, lo que permite enrutar automaticamente y derivar a revision humana los casos con baja confianza.
- Clasificacion de severidad de incidencias: con opciones como Critical, High, Medium o Low, el modelo clasifica outages y alertas; el ejemplo de checkout outage devuelve Critical con 87,6 %, adecuado para pipelines de on-call y escalado.
- Cualificacion de leads comerciales: con opciones Hot, Warm o Cold, el modelo puntua leads a partir de su descripcion; el ejemplo registrado asigna 92,3 % a Hot, util para priorizar colas de ventas.
- Verificacion de condiciones en atencion al cliente: preguntas de si/no como si una devolucion esta dentro de la ventana de 14 dias (ejemplo: No, 97,9 %), integrable en flujos de postventa y reembolsos.
- Filtrado de correo y deteccion de phishing: con opciones como Quarantine o Inbox, el modelo clasifica correos sospechosos; el ejemplo con instruccion plantada devuelve Quarantine con 94,3 %, y su resistencia a inyecciones lo hace adecuado para preprocesar correo no confiable.
- Absteccion en extraccion de datos incompletos: cuando falta un dato (por ejemplo, el tipo de habitacion en un mensaje de hotel), el modelo devuelve "unknown" con 97,6 %, lo que evita respuestas inventadas en flujos de reservas.
- Despliegue en dispositivo: con el build Q4_K_M (2,71 GB, 3,04 GB de RAM a 4k de contexto) puede ejecutarse en portatiles y equipos sin GPU dedicada mediante Ollama o llama.cpp, para clasificacion local de datos sensibles.

## Benchmarks y rendimiento

| Metrica | Deem-4B | Kev-4B |
|---|---|---|
| Precision en decisiones en ingles retenidas | 94,7 % | 84,7 % |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0 % | 36,0 % |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

El conjunto de test procede del mismo pipeline de datos que el entrenamiento, segun advierte la propia model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el build Q4_K_M ocupa 2,71 GB en disco y consume 3,04 GB de RAM en contexto de 4k; los pesos completos en safetensors suman 9,4 GB de repositorio y requieren aproximadamente 9-10 GB en precision completa (estimacion a partir del tamano del repo, no confirmada por el autor).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una RTX 4090 (24 GB) o A100/H100 son suficientes para los pesos completos, y cualquier GPU consumer con 4-6 GB de VRAM puede ejecutar el build Q4_K_M.
- Cabe en GPU consumer: si, con el build GGUF Q4_K_M en GPUs de gama media y en CPU.
- Opciones de despliegue: servidor JevAlt con backend llama.cpp o Transformers (`jevalt serve`), Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub, ModelScope y Kaggle.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision retenida | Brier | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Deem-4B | 4,5B | no disponible | 94,7 % | 0,091 | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 84,7 % | 0,256 | no disponible | no disponible |
| internlm/Intern-Decision-4B (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La informacion disponible solo permite comparar con Kev-4B, el comparador citado por el autor, y con el modelo base. No se dispone de datos de otros modelos de clasificacion de tamano similar para una comparativa mas amplia.

## Limitaciones y advertencias

- El conjunto de evaluacion procede del mismo pipeline de datos que el entrenamiento, lo que puede inflar la precision reportada del 94,7 %.
- Las peticiones deben redactarse en ingles aunque el modelo declare soporte de turco y aleman; el rendimiento en esos idiomas no se documenta.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinacion mitigado parcialmente por la absteccion con "unknown", pero no eliminado: el modelo puede asignar alta confianza a opciones incorrectas.
- No se especifica la longitud de contexto soportada; los ejemplos se limitan a 4k.
- El pipeline declarado es text-classification, no generacion de texto general; no debe usarse como chatbot ni para generacion libre.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base internlm/Intern-Decision-4B antes de un uso comercial en produccion.
- El ecosistema depende de la herramienta JevAlt para obtener probabilidades calibradas; Ollama responde con la letra de la opcion y el servidor JevAlt anade la API y la calibracion.
- El numero de descargas en Hugging Face es bajo (52 segun la informacion de Hugging Face, 215 segun la model card a 15 de octubre de 2026), lo que indica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deem-4B
- GGUF builds: https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/deem-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Demo Emberwick: https://emberwick.mertkayacs.com
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Guia de ejecucion local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
