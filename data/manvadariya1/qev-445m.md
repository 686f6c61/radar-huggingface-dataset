# manvadariya1/Qev-445M

## Resumen

Qev 445M es un modelo encoder de decisión tipada ("typed decision model") en inglés, desarrollado por el usuario manvadariya1 y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo generativo: recibe un estado (texto o JSON), una pregunta de decisión y la descripción de los resultados permitidos, y devuelve la opción seleccionada junto con una distribución de probabilidad sobre cada alternativa. Está afinado a partir de `answerdotai/ModernBERT-large` y cuenta con 445.697.025 parámetros.

El modelo está orientado a enrutamiento de flujos de trabajo, clasificación de intención y puntuación mediante rúbricas. Soporta tres tipos de decisión: `choice` (elegir entre 2 y 160 opciones nombradas), `noul` (responder sí/no bajo una regla dada) y `score` (puntuar en una rúbrica ordinal de 2 a 10 niveles). Cada petición puede contener hasta 64 preguntas sobre un mismo estado, con una longitud de contexto de 4.096 tokens por decisión.

Su relevancia actual radica en que ofrece una alternativa compacta y ejecutable en local a los grandes LLM para tareas de clasificación estructurada, con salida determinista y probabilidades calibradas. El checkpoint se distribuye con un runtime propio en PyTorch que lee el tokenizador y los pesos Safetensors incluidos en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con capas de decisión específicas: dos capas de contexto completo, dos capas sobre marcadores de opción y un scorer de opciones compartido |
| Parámetros totales | 445.697.025 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por decisión |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (runtime PyTorch propio, librería `qev`) |

## Arquitectura y entrenamiento

El modelo parte del backbone ModernBERT-large y añade una cabeza de decisión que puntúa todas las opciones suministradas en un único forward pass por pregunta, con batching gestionado por el runtime. La interfaz devuelve puntuaciones estructuradas: para `choice`, el ID ganador y la distribución sobre los IDs; para `noul`, la probabilidad de "sí" y el ganador booleano; para `score`, el nivel esperado (base cero), el nivel más probable y una leyenda. Cada respuesta incluye `probabilities` y `confidence`, definida como la probabilidad de la opción ganadora. Se aplica una temperatura distinta por tipo de pregunta.

El entrenamiento se desarrolló en tres fases. Primero, destilación de Clef-Flash con replay supervisado sobre un pool de 1.103.762 decisiones, reutilizando 84.478 distribuciones del profesor y aplicando la pérdida de destilación cuando la opción principal del profesor coincidía con la etiqueta de referencia; el checkpoint seleccionado correspondió al paso 10.500, tras 252.000 decisiones muestreadas (50,01% elegibles para pérdida de profesor), con contexto de 1.024 tokens, batch de 24 y BF16 en una NVIDIA H100. Segundo, continuación supervisada de contexto largo hasta 4.096 tokens sobre un pool de 10.724 decisiones (4.500 ejemplos generados y 6.224 de ocho familias procedimentales de Tasksource), cubriendo precedencia de políticas, búsquedas multi-salto, plazos, juicio sumario y compromisos restringidos; se usó AdamW durante 480 pasos, batch efectivo de 8, BF16 en una NVIDIA L40S, learning rates de 1e-5 para el backbone y 3e-5 para la cabeza, semilla 54159 y objetivo de entropía cruzada más una penalización ordinal con peso 0,2. Tercero, interpolación de pesos (75% del checkpoint de continuación y 25% del padre) y calibración de temperaturas por tipo sobre 294 decisiones separadas.

Los datos de entrenamiento provienen de Banking77, CLINC OOS, BoolQ, OASST1 y OASST2, SNLI, MultiNLI, QASC, HelpSteer2, el dataset de soporte al cliente de Bitext y los conjuntos tipados de LocalLLaMA y Tasksource.

## Capacidades

- Clasificación de intención y enrutamiento de tickets o consultas hacia colas o etiquetas predefinidas (tipo `choice`, entre 2 y 160 opciones).
- Respuesta a preguntas booleanas bajo una regla explícita (tipo `noul`), con probabilidad de "sí" y decisión booleana.
- Puntuación ordinal contra rúbricas de 2 a 10 niveles (tipo `score`), con nivel esperado y nivel más probable.
- Procesamiento de estado en texto plano o JSON, con hasta 64 preguntas por estado.
- Salida probabilística calibrada por tipo de pregunta, apta para umbrales y abstención.
- Razonamiento multi-paso limitado a la estructura de la petición (precedencia de políticas, búsquedas de registros, plazos), no como generación libre.
- Ejecución local en CPU o CUDA mediante el runtime `qev`.
- No soporta tool calling, function calling, agentes autónomos, visión, audio ni generación de texto libre.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y las descripciones de las colas disponibles (`payments`, `shipping`, etc.) y devuelve la cola ganadora con su probabilidad, lo que permite umbrales de derivación a revisión humana cuando la confianza es baja.
- Clasificación de intención en asistentes conversacionales: con contexto de 4.096 tokens puede clasificar turnos de conversación multi-turno frente a un catálogo de intenciones descritas, sustituyendo a un LLM generativo en el paso de enrutamiento.
- Puntuación de calidad o urgencia con rúbrica: evaluación de reseñas, incidencias o respuestas de agentes en una escala ordinal de 2 a 10, devolviendo nivel esperado y nivel más probable para priorización.
- Verificación de políticas y reglas de negocio: preguntas booleanas del tipo "¿menciona el ticket un cargo duplicado?" o "¿cumple esta solicitud la política de reembolso?", con probabilidad de "sí" para decidir la siguiente acción del flujo.
- Triaje de solicitudes en pipelines de back-office: procesamiento por lotes de estados JSON con hasta 64 preguntas por registro, adecuado para clasificación masiva en CPU sin depender de APIs externas.
- Moderación y etiquetado de contenido: asignación de etiquetas predefinidas con descripciones distintas y distribución de probabilidad sobre las alternativas, útil para anotación asistida y control de calidad.
- Enrutamiento en agentes y sistemas RAG: uso como componente de decisión determinista que selecciona la siguiente herramienta o rama del flujo a partir del estado acumulado, en lugar de delegar la decisión a un modelo generativo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| JevBench public text (231 casos) | Top-choice accuracy (%) | 67,53 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 445,7 M de parámetros en BF16 el peso ronda los 0,9 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor documenta entrenamiento en NVIDIA H100 y L40S; para inferencia basta una GPU consumer con suficiente VRAM para el checkpoint y el batch.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint (0,9 GB en el repositorio); el modelo se ejecuta también en CPU.
- Opciones de despliegue: runtime propio `qev` sobre PyTorch (Python 3.11–3.13), con selección automática de CUDA si está disponible y fallback a CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qev 445M | 445,7 M | 4.096 tokens | Decisión tipada (choice, noul, score) | Apache 2.0 | Hugging Face, runtime propio |
| ModernBERT-large (base) | no disponible en la información | no disponible en la información | Clasificación y encoding general | no disponible en la información | Hugging Face |
| Clef-Flash (profesor de destilación) | no disponible en la información | no disponible en la información | Decisión | no disponible en la información | Hugging Face (Cloudflare) |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado otros idiomas.
- No es un modelo generativo: no produce texto libre, código ni respuestas abiertas, únicamente selecciona entre opciones o niveles suministrados.
- El resultado de JevBench (67,53% de top-choice accuracy) está declarado por el autor y marcado como no verificado.
- El rendimiento depende críticamente de la calidad y distinción de las descripciones de las opciones; descripciones ambiguas degradan la precisión.
- En el tipo `score`, el orden de los niveles debe ir de menor a mayor; un orden incorrecto invalida la salida ordinal.
- La calibración de temperaturas se ajustó sobre 294 decisiones, un conjunto reducido; la confianza puede desviarse en distribuciones distintas.
- Riesgo de alucinación estructural: al forzar una elección entre opciones, el modelo siempre devuelve un ganador aunque ninguna opción sea adecuada; conviene usar umbrales de confianza y opciones de escape.
- No se documentan sesgos conocidos más allá de los heredados de los datasets de entrenamiento (soporte al cliente, NLI, QA y preferencias).
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en dominios no representados en el entrenamiento.
- El despliegue requiere el runtime `qev` incluido en el repositorio; no hay integración documentada con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manvadariya1/Qev-445M
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Revisión fijada del backbone: https://huggingface.co/answerdotai/ModernBERT-large/tree/45bb4654a4d5aaff24dd11d4781fa46d39bf8c13
- Profesor Clef-Flash: https://huggingface.co/Cloudflare/clef-flash
- Revisión fijada del profesor: https://huggingface.co/Cloudflare/clef-flash/tree/22b75507981345858dd152fbd9a6f8c0c4068b0a
- Dataset procedimental de entrenamiento: https://huggingface.co/datasets/tasksource/procedural-typed-decisions
- Revisión fijada del dataset: https://huggingface.co/datasets/tasksource/procedural-typed-decisions/tree/05ca1d0388f57461a634a7caed67145d28e2eca7
- Método de interpolación de pesos (arXiv 2109.01903): https://arxiv.org/abs/2109.01903
- Selector de instalación de PyTorch: https://pytorch.org/get-started/locally/
