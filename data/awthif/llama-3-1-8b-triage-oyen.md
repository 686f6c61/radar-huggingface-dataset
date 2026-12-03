# awthif/Llama-3.1-8B-triage-Oyen

## Resumen

Llama-3.1-8B-triage-Oyen es un adaptador LoRA (PEFT) construido sobre el modelo base unsloth/Llama-3.1-8B-Instruct, desarrollado por el usuario awthif. Su proposito es muy concreto: clasificar mensajes de clientes de una tienda online ficticia de Malasia en tres etiquetas estructuradas (categoria, urgencia y necesidad de atencion humana), devolviendo exclusivamente un objeto JSON con las claves `category`, `urgency` y `needs_human`. No es un modelo de proposito general, sino un ajuste fino supervisado para una tarea de triaje de atencion al cliente.

El modelo se entrena mediante QLoRA con la libreria Unsloth, cargando el modelo base de 8B en 4 bits y entrenando unicamente adaptadores de rango 16. El repositorio ocupa 5,1 GB y contiene solo los pesos del adaptador, no una copia completa del modelo base. El entrenamiento se realizo en una unica GPU NVIDIA RTX 4090, lo que demuestra que la tarea es accesible con hardware de consumo.

La relevancia de esta ficha es doble: por un lado, muestra un caso practico de ajuste fino eficiente para una tarea de clasificacion estructurada; por otro, sirve como ejemplo de los riesgos de desplegar adaptadores entrenados con datos sinteticos y de alcance limitado en entornos reales. El modelo soporta ingles y bahasa malasio (ms) y hereda la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 16 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens usados durante el entrenamiento (el modelo base Llama 3.1 soporta hasta 128K, pero el adaptador se entreno con max_seq_length 2048) |
| Tipos de cuantizacion | El adaptador se entreno con carga en 4 bits (QLoRA); el repositorio contiene pesos safetensors del adaptador; no se publican versiones GGUF |
| Idiomas soportados | Ingles (en) y bahasa malasio (ms) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y ventana de contexto nativa de 128K tokens. Sobre el se aplica un adaptador LoRA de rango 16, alpha 16 y dropout 0,05 (en la primera ejecucion) o 0,0 (en la segunda), entrenado con QLoRA: el modelo base se carga en 4 bits y solo se actualizan los pesos del adaptador, manteniendo intactos los pesos originales. El entrenamiento se realizo con Unsloth en una RTX 4090.

El proceso tuvo dos etapas. La primera (run 1) partio del modelo base con 4 epocas, batch size 8, learning rate 2e-4, optimizador adamw_8bit y scheduler lineal con 3 pasos de warmup. La segunda (run 2) continuo desde los pesos exportados de la primera, con 1 epoca, batch size 2, learning rate 1e-4 y dropout 0,0. Los datos de entrenamiento combinan 157 filas de un conjunto de clase proporcionado por el instructor, 50 filas de test reservadas y mensajes sinteticos generados con ChatGPT y Claude, deduplicados. El pool combinado de 1.643 filas se dividio 80/20 en 1.314 filas de entrenamiento y 329 de validacion; las 50 filas de test del instructor se mantuvieron fuera para evaluacion. Todos los datos son ficticios y no contienen informacion real de clientes. Las etiquetas son tres por mensaje: categoria (una de seis), urgencia (baja, media, alta) y necesidad de humano (booleano).

## Capacidades

- Clasificacion estructurada de mensajes de clientes en JSON con tres campos: `category`, `urgency` y `needs_human`.
- Categorias soportadas: delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry.
- Niveles de urgencia: low, medium, high.
- Indicador booleano de derivacion a agente humano (`needs_human`).
- Generacion determinista recomendada (greedy decoding, `do_sample=False`) para reproducibilidad.
- Soporte de plantilla de chat (`apply_chat_template`) con system prompt fijo.
- Capacidades multilingues limitadas a ingles y bahasa malasio estandar.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido; es un adaptador de tarea unica.

## Casos de uso

- Triaje automatico de bandeja de entrada de atencion al cliente: el modelo lee cada mensaje y devuelve una categoria y urgencia que permiten enrutar el ticket al equipo adecuado (logistica, devoluciones, facturacion, etc.) sin intervencion manual.
- Priorizacion de colas de soporte: usando el campo `urgency`, el sistema puede ordenar los tickets y garantizar que los casos marcados como `high` se atiendan primero, reduciendo el tiempo de respuesta en incidencias criticas.
- Derivacion a agentes humanos: el campo `needs_human` permite identificar automaticamente los mensajes que requieren intervencion personal (disputas de pago, quejas complejas) y escalarlos, mientras el resto puede gestionarse con respuestas automaticas.
- Clasificacion por lotes para analitica: procesar historicos de mensajes para generar estadisticas por categoria y urgencia, alimentando dashboards de calidad de servicio y deteccion de tendencias.
- Enrutamiento en un sistema de ticketing (Zendesk, Freshdesk, etc.): integracion como paso previo a la asignacion de colas, usando la salida JSON para etiquetar el ticket y aplicar reglas de negocio.
- Prototipado rapido de pipelines de NLP: al ser un adaptador pequeno (5,1 GB) sobre un modelo base conocido, sirve como ejemplo reproducible de ajuste fino QLoRA para tareas de clasificacion con etiquetas multiples, util en docencia y experimentacion.
- Filtrado previo en chatbots: antes de generar una respuesta, el modelo clasifica la intencion del usuario para decidir si el bot puede responder o debe escalar, mejorando la precision del enrutamiento en sistemas conversacionales.

## Benchmarks y rendimiento

Evaluacion sobre 100 ejemplos reservados no usados en entrenamiento, comparando el modelo base sin ajustar con el adaptador:

| Modelo | Las tres correctas | Categoria | Urgencia | Recall needs_human | Solo JSON |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (sin ajustar) | 27% | 81% | 37% | 95% | 75% |
| Llama-3.1-8B-triage-Oyen | 77% | 91% | 92% | 86% | 100% |

El adaptador mejora notablemente la precision global (del 27% al 77%), la clasificacion de urgencia (del 37% al 92%) y la adherencia al formato JSON (del 75% al 100%). Sin embargo, el recall de `needs_human` baja del 95% al 86%, lo que indica que el modelo ajustado es mas conservador a la hora de marcar casos como que requieren humano.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade poco sobre el modelo base; con el base en bfloat16 se necesitan aproximadamente 16 GB de VRAM; con cuantizacion 4 bits del base, alrededor de 6-8 GB.
- GPU recomendadas: RTX 4090 (16-24 GB), A100 40/80 GB, H100 para despliegues de alto throughput; el entrenamiento se realizo en una RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070/4060 Ti.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF (no se publican pesos fusionados).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser una tarea de generacion corta (max_new_tokens=64) y decodificacion greedy, la latencia por mensaje es baja, pero no se aportan medidas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-Oyen | 8B (base) + LoRA r16 | 2048 en entrenamiento (128K en base) | Triaje de mensajes de clientes en JSON | Llama 3.1 Community | Hugging Face (adaptador) |
| Llama-3.1-8B-Instruct (base) | 8B | 128K | Proposito general, instrucciones | Llama 3.1 Community | Hugging Face |
| Adaptadores de clasificacion genericos (p. ej. modelos BERT/RoBERTa fine-tuned para clasificacion) | 100M-400M | 512-4096 | Clasificacion de texto, no generacion JSON | Variable (MIT, Apache) | Hugging Face |
| Modelos de triaje comerciales (p. ej. APIs de clasificacion) | No disponible | No disponible | Clasificacion de tickets | Comercial | APIs de pago |

La comparativa con modelos de clasificacion tradicionales (BERT/RoBERTa) es relevante porque estos ultimos son mucho mas pequenos y rapidos, aunque no generan JSON estructurado de forma nativa ni manejan contexto conversacional multi-turno. El adaptador de awthif ofrece la ventaja de la generacion estructurada y la herencia del conocimiento del Llama 3.1, pero a costa de un mayor coste computacional y de un alcance muy limitado a la tarea de triaje.

## Limitaciones y advertencias

- Entrenado con un conjunto pequeno y parcialmente sintetico para una tienda ficticia; no esta validado para ningun negocio real.
- Los mensajes reales de clientes son mas ruidosos que los sinteticos, por lo que la precision en produccion probablemente sea inferior a la reportada.
- Urgencia y `needs_human` son etiquetas subjetivas; los casos limite pueden clasificarse de forma incorrecta. No debe usarse para quejas ni disputas de pago.
- Funciona mejor en ingles y bahasa malasio estandar; el argot, el code-switching intenso y otros idiomas pueden degradar el rendimiento.
- Los mensajes son entrada no confiable: siempre hay que validar que la salida sea JSON valido con valores permitidos antes de actuar sobre ella (el propio autor recomienda envolver `json.loads` en try/except).
- El recall de `needs_human` baja respecto al modelo base (86% frente a 95%), lo que puede provocar que casos que requieren humano no se deriven.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribucion; al ser un derivado, se heredan los terminos de la licencia del modelo base.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `unsloth/Llama-3.1-8B-Instruct` por separado para usarlo.
- Solo se publican pesos en safetensors del adaptador; no hay versiones GGUF ni fusionadas, lo que limita el despliegue en llama.cpp/Ollama sin conversion manual.
- Riesgo de alucinacion en la generacion de JSON: aunque el benchmark reporta 100% de salida solo JSON en los ejemplos de evaluacion, no hay garantia en entradas fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/awthif/Llama-3.1-8B-triage-Oyen
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/awathif/Llama-3.1-8B-triage-Oyen
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Curvas de entrenamiento run 1: https://cdn-uploads.huggingface.co/production/uploads/6b0924ed36fe4d0c408585a1/N3nDyCgH7Z0Gu4vLeI6X4.png
- Curvas de entrenamiento run 2: https://cdn-uploads.huggingface.co/production/uploads/6b0924ed36fe4d0c408585a1/SH-tf4d6Vbc0fH5acfFyB.png
