# billxbf/Qwen3.5-9B-CLM-adapted

## Resumen

Qwen3.5-9B-CLM-adapted es un ajuste fino por refuerzo (RL) del modelo Qwen3.5-9B, publicado por el usuario billxbf en Hugging Face. El objetivo es que el modelo realice tareas de investigación profunda («deep research») gestionando de forma autónoma su propia ventana de contexto, siguiendo la idea de los Context Language Models (CLM): la conversación se mapea a un fichero, el modelo lo edita con sus herramientas habituales y la versión editada pasa a ser su siguiente entrada.

El modelo cuenta con 9.409.813.744 parámetros en pesos bfloat16 y conserva el codificador de visión del modelo base, aunque este permaneció congelado durante el entrenamiento y las tareas de RL fueron exclusivamente de texto. Se entrenó con el framework MineBrew sobre el conjunto DR Tulu 2 (1.331 preguntas: 1.131 de web, 100 de finanzas y 100 de ciencia), dentro del agente pi con la extensión pi-clm.

Su relevancia radica en que demuestra un enfoque alternativo a las ventanas de contexto gigantes: en lugar de ampliar la ventana, el modelo aprende a compactar y reescribir su propio contexto mediante herramientas, lo que reduce el coste de atención en sesiones largas de agente. Es un checkpoint experimental (paso 50) con cero descargas y sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino por RL del modelo base Qwen3.5-9B; incluye codificador de visión congelado |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana del agente: 65.536 tokens; servido con `--max-model-len` de 98.304 tokens (ventana + 32.768 de generación) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9,4 mil millones de parámetros con codificador de visión integrado. El ajuste se realizó con aprendizaje por refuerzo mediante REINFORCE-K con ventajas `dr_grpo`, descartando grupos con recompensa idéntica y aplicando una penalización KL por token de 1e-3. El lote fue de 30 preguntas × 16 rollouts (480 sesiones por paso), con optimizador Adam, tasa de aprendizaje constante de 2e-6, sin decaimiento de peso y norma de gradiente recortada a 1,0. El checkpoint corresponde al paso 50, tras aproximadamente 1,6 pasadas sobre las preguntas.

Los datos de entrenamiento provienen de DR Tulu 2: 1.331 preguntas (1.131 web, 100 finanzas, 100 ciencia), cada una sobre una colección documental fija consultada offline con BM25. El agente utilizado fue pi 1.8.0 con pi-clm 1.2.0, con herramientas `bash` (comandos `search` y `browse`), `read`, `edit`, `write` y dos herramientas de anotación de pi-clm. La recompensa la asignó un juez LLM (Qwen3.8-27B): binaria (1 o 0) contra una respuesta de referencia en web y finanzas, y proporción ponderada de rúbricas cumplidas en ciencia. El muestreo durante entrenamiento fue temperatura 1,0, top_p 1,0, sin top_k ni penalizaciones, con modo de razonamiento activado y un límite de 3.600 s por sesión. El entrenamiento se ejecutó en 16 GPU GB200 compartidas entre entrenamiento, rollouts y juez.

La innovación principal es el mecanismo CLM: el modelo aprende a mantener su contexto como un fichero editable y a compactarlo cuando pi-clm se lo solicita a partir de 40.960 tokens. No se incluye la cabeza MTP, por lo que la decodificación especulativa con `qwen3_next_mtp` no funciona.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado (etiquetas think).
- Investigación profunda multi-paso: búsqueda, navegación y síntesis sobre colecciones documentales mediante herramientas.
- Gestión autónoma del contexto: edición, escritura y compactación de su propio historial como fichero.
- Soporte de tool calling y function calling con el parser `qwen3_xml` en vLLM.
- Uso como agente dentro del framework pi con la extensión pi-clm.
- Capacidad de visión heredada del modelo base (codificador congelado, no entrenado en las tareas de RL).
- Multilingüismo limitado: solo inglés declarado en la model card.

## Casos de uso

- Investigación documental automatizada: el modelo puede responder preguntas complejas recorriendo una colección de documentos con `search` y `browse`, sintetizando la respuesta y citando las fuentes consultadas, gracias a su entrenamiento específico sobre DR Tulu 2.
- Agentes de larga duración con coste de contexto controlado: en sesiones que superan los 40.960 tokens, pi-clm solicita al modelo que compacte su fichero de contexto, evitando el crecimiento lineal del coste de atención frente a ventanas de 128k o mayores.
- Asistentes de análisis financiero: las 100 preguntas de finanzas del conjunto de entrenamiento le permiten manejar consultas sobre informes y documentos financieros con búsqueda offline y respuesta verificada contra referencia.
- Preguntas científicas con rúbricas: en el dominio de ciencia la recompensa fue proporcional a rúbricas cumplidas, lo que lo hace adecuado para tareas de evaluación abierta donde se valora la cobertura de puntos concretos.
- Integración en pipelines de CI/CD para tareas de revisión documental: al exponer una API compatible con OpenAI vía vLLM, puede insertarse en flujos automatizados de comprobación de documentación técnica o normativa.
- Prototipado de agentes con edición de memoria: sirve como referencia para desarrolladores que quieran implementar el patrón CLM en sus propios agentes, ya que el código de pi-clm y MineBrew son públicos.
- Evaluación de estrategias de compactación: útil en investigación para comparar la gestión de contexto basada en edición de fichero frente a truncado o sumarización clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La sección de evaluación de la model card indica literalmente «To be added».

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 19 GB solo para pesos (9,41 mil millones de parámetros × 2 bytes), más la caché KV correspondiente a 98.304 tokens de ventana servida, que puede superar ampliamente los pesos en sesiones largas.
- GPU recomendadas para el contexto completo: H100, H200 o GB200; el entrenamiento se hizo en 16 GB200, pero la inferencia con 98k de contexto cabe en una sola GPU de 80 GB.
- En GPU de consumo: los pesos en bfloat16 (≈19 GB) entran en una RTX 4090 de 24 GB solo con contextos cortos; para el flujo CLM completo con 65k de contexto se requiere cuantización a 4 bits (≈5-6 GB de pesos) más caché KV, lo que aún exige gestión cuidadosa de memoria o descarga a RAM/SSD.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`. También es compatible con transformers. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo recomendado (temperatura 1,0, top_p 1,0, sin top_k ni penalizaciones) genera hasta 32.768 tokens por llamada, pensados para sesiones de agente con razonamiento extenso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CLM-adapted | 9,41B | 65.536 (agente) / 98.304 (servidor) | RL para deep research con gestión de contexto tipo CLM | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B | 9,41B | No disponible en la información | Modelo base generalista, con visión y MTP | Apache 2.0 | Hugging Face |
| DR Tulu 2 (conjunto de datos de allenai) | No disponible | No disponible | Colección de preguntas de deep research usada como datos de entrenamiento | No disponible | Hugging Face (colección allenai) |

No se dispone de datos de rendimiento comparativo para ninguno de los modelos de la tabla en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental del paso 50, recién publicado (29 de diciembre de 2026), sin evaluación ni benchmarks públicos.
- Solo inglés declarado como idioma soportado.
- El muestreo recomendado difiere del de Qwen3.5-9B (top_p 1,0 y sin penalizaciones frente a top_p 0,95, top_k 20 y presence_penalty 1,5): usar los parámetros del modelo base degrada el comportamiento esperado.
- No incluye cabeza MTP: la decodificación especulativa con `qwen3_next_mtp` no funciona.
- El patrón CLM está pensado para ejecutarse dentro de pi 1.8.0 con pi-clm; fuera de ese agente, la gestión de contexto que aprendió durante el RL no se activa igual.
- Con ventanas del agente mucho mayores de 65.536 tokens el modelo rara vez tiene motivo para editar su contexto, lo que anula parte de la estrategia entrenada.
- Riesgo de alucinación inherente a los modelos de 9B y al uso de un juez LLM (Qwen3.8-27B) como única señal de recompensa, sin RLHF humano posterior documentado.
- La ventana de visión está presente pero no fue entrenada en las tareas de RL, por lo que su calidad en tareas visuales no está verificada.
- Licencia Apache 2.0 (heredada del modelo base): uso comercial permitido, con las obligaciones de atribución y aviso de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billxbf/Qwen3.5-9B-CLM-adapted
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Artículo Context Language Models: https://arxiv.org/abs/2609.37725
- Framework MineBrew: https://github.com/NVlabs/MineBrew
- Extensión pi-clm: https://github.com/lolipopshock/pi-clm
- Agente pi: https://www.npmjs.com/package/@earendil-works/pi-coding-agent
- Colección DR Tulu 2: https://huggingface.co/collections/allenai/dr-tulu-2
- Conjuntos de datos de entrenamiento: https://huggingface.co/datasets/allenai/dr-tulu2-web, https://huggingface.co/datasets/allenai/dr-tulu2-finance y https://huggingface.co/datasets/allenai/dr-tulu2-science
- vLLM: https://github.com/vllm-project/vllm
